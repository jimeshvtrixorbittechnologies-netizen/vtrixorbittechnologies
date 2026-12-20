# VtrixOrbit Technologies website

HTML/CSS/JS front end with three.js 3D scenes, Python (Flask) back end.
Pages: Home, About and products, Services, Pricing, Contact us (+ 404).

## Run locally
    python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python app.py                                        # open http://localhost:5000

## Connect the enquiry form to your Google Sheet
A web link alone cannot write to a sheet, so pick ONE of these:

**A. Apps Script (easiest, no keys)**
1. Open the sheet > Extensions > Apps Script, paste `apps_script.gs`.
2. Deploy > New deployment > Web app > Execute as "Me", access "Anyone". Copy the /exec URL.
3. Set it before starting the app:
   `export GOOGLE_SCRIPT_URL="https://script.google.com/macros/s/XXXX/exec"`   (Windows: `set ...`)

**B. Service account**
1. Create a Google Cloud service account with the Sheets API enabled, download its JSON key.
2. Share the sheet with the service account's e-mail as Editor.
3. `export GOOGLE_SERVICE_ACCOUNT_JSON=/path/to/key.json`

Every enquiry is also saved to `inquiries_backup.csv`, so nothing is lost if Google is unreachable.
Optional spam token: set `INQUIRY_TOKEN` in both the environment and `apps_script.gs`.

## Edit content and prices
All text, products and prices are in `data.py` (pricing numbers are placeholders: change them).

## Deploy
    gunicorn -w 2 -b 0.0.0.0:8000 app:app     # put Nginx/HTTPS in front, or use Render, Railway, PythonAnywhere
