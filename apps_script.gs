/**
 * Google Apps Script web app that appends website enquiries to your Google Sheet.
 * Setup: open the sheet > Extensions > Apps Script > paste this > Deploy > New deployment >
 * type "Web app", Execute as: Me, Who has access: Anyone > copy the /exec URL into GOOGLE_SCRIPT_URL.
 */
const SHEET_ID = "1P8H65eP7xYqglOFmMgToFVth7Szfvf2X24NZbzs2wOg";
const TOKEN = "";  // optional: set the same value in the INQUIRY_TOKEN environment variable
const HEADERS = ["Submitted at (UTC)", "Company name", "Contact person name", "Designation", "Industry type",
                 "Company location", "Mobile number", "Email ID", "Current software / ERP", "Major business challenges", "Source page"];

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (TOKEN && d.token !== TOKEN) return out({ok: false, error: "bad token"});
    const ss = SpreadsheetApp.openById(SHEET_ID);
    const sh = ss.getSheets().filter(s => s.getSheetId() === 0)[0] || ss.getSheets()[0];
    if (sh.getLastRow() === 0) sh.appendRow(HEADERS);
    sh.appendRow([d.submitted_at, d.company, d.contact_person, d.designation, d.industry,
                  d.location, "'" + d.mobile, d.email, d.current_software, d.challenges, d.source]);
    return out({ok: true});
  } catch (err) {
    return out({ok: false, error: String(err)});
  }
}
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
