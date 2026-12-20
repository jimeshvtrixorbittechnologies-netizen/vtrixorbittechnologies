(function () {
  /* mobile menu */
  var btn = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
  if (btn) btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open"); btn.setAttribute("aria-expanded", open);
  });

  /* contact form -> /api/inquiry (Flask) -> Google Sheet */
  var form = document.getElementById("inquiry");
  if (!form) return;
  var status = document.getElementById("form-status");
  form.elements.source.value = location.href;

  // pre-fill the challenge box when arriving from a product or pricing button
  var q = new URLSearchParams(location.search), hint = q.get("product") || q.get("plan");
  if (hint && !form.elements.challenges.value) {
    form.elements.challenges.value = (q.get("product") ? "Interested in: " : "Interested in the plan: ") + hint + ". ";
  }

  function setError(el, text) {
    var f = el.closest(".field"), m = f.querySelector(".msg");
    if (!text) { f.classList.remove("err"); if (m) m.remove(); el.removeAttribute("aria-invalid"); return; }
    f.classList.add("err"); el.setAttribute("aria-invalid", "true");
    if (!m) { m = document.createElement("p"); m.className = "msg"; f.appendChild(m); }
    m.textContent = text;
  }
  function validate() {
    var ok = true;
    Array.prototype.forEach.call(form.querySelectorAll("input[required],select[required],textarea[required]"), function (el) {
      var v = el.value.trim(), msg = "";
      if (!v) msg = "This field is required.";
      else if (el.name === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) msg = "Enter a valid email address.";
      else if (el.name === "mobile" && !/^\+?[0-9][0-9\s-]{7,16}$/.test(v)) msg = "Enter a valid mobile number, e.g. +91 98765 43210.";
      setError(el, msg); if (msg) ok = false;
    });
    return ok;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    status.className = "status"; status.textContent = "";
    if (!validate()) { status.className = "status bad"; status.textContent = "Please fix the highlighted fields."; var bad = form.querySelector("[aria-invalid]"); if (bad) bad.focus(); return; }
    var submit = form.querySelector("button[type=submit]"); submit.disabled = true; submit.textContent = "Sending...";
    var body = {}; new FormData(form).forEach(function (v, k) { body[k] = v; });
    fetch("/api/inquiry", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        if (res.ok && res.j.ok) { form.reset(); form.elements.source.value = location.href; status.className = "status ok"; status.textContent = res.j.message; }
        else {
          var errs = res.j.errors || {};
          Object.keys(errs).forEach(function (k) { if (form.elements[k] && k !== "form") setError(form.elements[k], errs[k]); });
          status.className = "status bad"; status.textContent = errs.form || "Please check the form and try again.";
        }
      })
      .catch(function () { status.className = "status bad"; status.textContent = "Could not reach the server. Call us on +91 8140633796 or message us on WhatsApp."; })
      .finally(function () { submit.disabled = false; submit.textContent = "Send enquiry"; });
  });
})();
