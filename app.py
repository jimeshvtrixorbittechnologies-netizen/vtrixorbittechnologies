"""VtrixOrbit Technologies website - Flask backend.

Run:   pip install -r requirements.txt && python app.py      (http://localhost:5000)
Prod:  gunicorn -w 2 -b 0.0.0.0:8000 app:app
"""
import csv
import json
import os
import re
import threading
import time
from collections import defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path

import requests
from flask import Flask, jsonify, render_template, request

import data

BASE = Path(__file__).parent
BACKUP_CSV = BASE / "inquiries_backup.csv"
SHEET_ID = "1P8H65eP7xYqglOFmMgToFVth7Szfvf2X24NZbzs2wOg"  # your Google Sheet
GOOGLE_SCRIPT_URL = os.getenv("GOOGLE_SCRIPT_URL", "")             # Apps Script web-app URL (easiest)
SERVICE_ACCOUNT_JSON = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "")  # path to service-account key (alternative)
INQUIRY_TOKEN = os.getenv("INQUIRY_TOKEN", "")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024

FIELDS = [
    ("company", "Company name", 120, True),
    ("contact_person", "Contact person name", 80, True),
    ("designation", "Designation", 80, True),
    ("industry", "Industry type", 80, True),
    ("location", "Company location", 120, True),
    ("mobile", "Mobile number", 20, True),
    ("email", "Email ID", 120, True),
    ("current_software", "Current software / ERP", 200, False),
    ("challenges", "Major business challenges", 1500, True),
]
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MOBILE_RE = re.compile(r"^\+?[0-9][0-9\s-]{7,16}$")
_lock = threading.Lock()
_hits = defaultdict(deque)


def ctx(page, scene, title, desc=""):
    return dict(page=page, scene=scene, title=title, desc=desc, c=data.COMPANY, social=data.SOCIAL)


@app.route("/")
def home():
    return render_template("home.html", partners=data.PARTNERS, why=data.WHY, industries=data.INDUSTRIES,
                           **ctx("home", "orbit", "ERP consulting and smart automation",
                                 "VtrixOrbit Technologies: ERP consulting, implementation, integration and support. Partner of Aasaan ERP and Solver Solutions."))


@app.route("/about")
def about():
    return render_template("about.html", partners=data.PARTNERS, industry_map=data.INDUSTRY_MAP, industries=data.INDUSTRIES,
                           **ctx("about", "nodes", "About us, segments and products",
                                 "Who we are and the Aasaan ERP and Solver Solutions products we implement."))


@app.route("/services")
def services():
    return render_template("services.html", services=data.SERVICES, process=data.PROCESS, why=data.WHY,
                           **ctx("services", "nodes", "Services we provide",
                                 "ERP consulting, implementation, customisation, integration, training and support."))


@app.route("/pricing")
def pricing():
    return render_template("pricing.html", p=data.PRICING,
                           **ctx("pricing", "rings", "Implementation pricing",
                                 "Indicative pricing for ERP implementation services."))


@app.route("/contact")
def contact():
    return render_template("contact.html", fields=FIELDS, industries=data.INDUSTRY_OPTIONS,
                           **ctx("contact", "rings", "Contact us", "Tell us about your business and get a callback."))


# ---------------------------------------------------------------- enquiry backend
def rate_limited(ip, limit=6, window=3600):
    now = time.time()
    q = _hits[ip]
    while q and now - q[0] > window:
        q.popleft()
    if len(q) >= limit:
        return True
    q.append(now)
    return False


def clean(value, n):
    return re.sub(r"\s+", " ", str(value or "")).strip()[:n]


def save_backup(row):
    with _lock:
        new = not BACKUP_CSV.exists()
        with open(BACKUP_CSV, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["submitted_at"] + [k for k, *_ in FIELDS] + ["source"])
            w.writerow([row["submitted_at"]] + [row[k] for k, *_ in FIELDS] + [row["source"]])


def push_to_sheet(row):
    """Send the enquiry to the Google Sheet. Returns True on success."""
    if GOOGLE_SCRIPT_URL:
        r = requests.post(GOOGLE_SCRIPT_URL, json={**row, "token": INQUIRY_TOKEN}, timeout=20)
        r.raise_for_status()
        return bool(r.json().get("ok"))
    if SERVICE_ACCOUNT_JSON:
        import gspread  # share the sheet with the service-account e-mail as Editor
        ws = gspread.service_account(filename=SERVICE_ACCOUNT_JSON).open_by_key(SHEET_ID).sheet1
        if not ws.get_all_values():
            ws.append_row(["Submitted at (UTC)"] + [label for _, label, _, _ in FIELDS] + ["Source page"])
        ws.append_row([row["submitted_at"]] + [row[k] for k, *_ in FIELDS] + [row["source"]],
                      value_input_option="USER_ENTERED")
        return True
    app.logger.warning("No Google Sheet connection configured; saved to local CSV only.")
    return False


@app.post("/api/inquiry")
def inquiry():
    payload = request.get_json(silent=True) or request.form.to_dict()
    if payload.get("website"):  # honeypot: bots fill this
        return jsonify(ok=True, message="Thank you.")
    ip = request.headers.get("X-Forwarded-For", request.remote_addr or "?").split(",")[0].strip()
    if rate_limited(ip):
        return jsonify(ok=False, errors={"form": "Too many submissions. Please try again later."}), 429

    row, errors = {}, {}
    for key, label, n, required in FIELDS:
        row[key] = clean(payload.get(key), n)
        if required and not row[key]:
            errors[key] = f"{label} is required."
    if row["email"] and not EMAIL_RE.match(row["email"]):
        errors["email"] = "Enter a valid email address."
    if row["mobile"] and not MOBILE_RE.match(row["mobile"]):
        errors["mobile"] = "Enter a valid mobile number, e.g. +91 98765 43210."
    if errors:
        return jsonify(ok=False, errors=errors), 400

    row["submitted_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    row["source"] = clean(payload.get("source") or request.referrer, 200)
    save_backup(row)
    try:
        push_to_sheet(row)
    except Exception as exc:  # the enquiry is still safe in the CSV backup
        app.logger.error("Google Sheet push failed: %s", exc)
    return jsonify(ok=True, message="Thank you. We have received your enquiry and will call you shortly.")


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html", **ctx("", "rings", "Page not found")), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=os.getenv("FLASK_DEBUG") == "1")
