/**
 * ============================================================================
 * LAVIRA - Google Apps Script Enquiry Processor & Email Notifier
 * ============================================================================
 * 
 * Target Notification Email: belhekarsakshi@gmail.com
 * Brand: Lavira (Payments, Travel & Gifting)
 * 
 * This script runs in Google Apps Script (connected to a Google Sheet):
 * 1. Receives form submissions from the Lavira website (Travel, Gift Cards, Callback, Contact).
 * 2. Saves all enquiry fields into a structured Google Sheet (acts as your database).
 * 3. Sends a styled Lavender-themed HTML notification email to belhekarsakshi@gmail.com.
 * 4. Supports direct customer reply and WhatsApp one-click action buttons.
 */

// --- CONFIGURATION ---
var RECIPIENT_EMAIL = "belhekarsakshi@gmail.com";
var BRAND_NAME = "Lavira";
var SHEET_TAB_NAME = "Enquiries";

/**
 * ----------------------------------------------------------------------------
 * ONE-CLICK TEST & AUTHORIZATION FUNCTION
 * ----------------------------------------------------------------------------
 * Select "testEmail" from the function dropdown at the top of the Apps Script
 * toolbar and click the Run (▶) button.
 * 
 * 1. Google will immediately open the permission popup right on screen.
 * 2. Click "Review permissions" or "Authorize access".
 * 3. Choose your account (belhekarsakshi@gmail.com).
 * 4. Click "Advanced" -> "Go to Untitled project (unsafe)" -> "Allow".
 * 5. A test email will instantly arrive in your inbox at belhekarsakshi@gmail.com!
 */
function testEmail() {
  Logger.log("Testing email authorization for: " + RECIPIENT_EMAIL);
  
  // Test Sheet initialization
  var sheet = getOrCreateSheet();
  Logger.log("Google Sheet verified: " + sheet.getName());

  // Test MailApp sending
  MailApp.sendEmail({
    to: RECIPIENT_EMAIL,
    subject: "✅ [" + BRAND_NAME + "] Google Apps Script Email Access Verified!",
    body: "Congratulations!\n\nYour Google Apps Script is now authorized and successfully sending emails to " + RECIPIENT_EMAIL + ".\n\nYou can now deploy it as a Web App (Deploy > New deployment > Web app > Anyone).",
    name: BRAND_NAME + " System"
  });
  
  Logger.log("Success! Test email sent to: " + RECIPIENT_EMAIL);
}

/**
 * Handle HTTP POST requests from the website
 */
function doPost(e) {
  try {
    var data = {};

    // 1. Parse incoming request data (handles JSON string, URL-encoded, or raw postData)
    if (e && e.postData && e.postData.contents) {
      try {
        data = JSON.parse(e.postData.contents);
      } catch (jsonErr) {
        // Fallback for form-url-encoded or plain string
        if (e.parameter) {
          data = e.parameter;
        } else {
          data = parseQueryString(e.postData.contents);
        }
      }
    } else if (e && e.parameter) {
      data = e.parameter;
    }

    // 2. Anti-spam honeypot check
    if (data.honeypot && String(data.honeypot).trim() !== "") {
      return jsonResponse({
        ok: true,
        reference: "ENQ-SPAM-BLOCKED",
        message: "Enquiry filtered."
      });
    }

    // 3. Format Date and generate reference ID (e.g. ENQ-2026-0001)
    var now = new Date();
    var istDateStr = Utilities.formatDate(now, "Asia/Kolkata", "yyyy-MM-dd HH:mm:ss");
    var year = Utilities.formatDate(now, "Asia/Kolkata", "yyyy");
    
    // Get or initialize the spreadsheet tab
    var sheet = getOrCreateSheet();
    var lastRow = sheet.getLastRow();
    var seqNumber = ("0000" + Math.max(1, lastRow)).slice(-4);
    var reference = "ENQ-" + year + "-" + seqNumber;

    // 4. Extract & clean fields
    var firstName = cleanText(data.firstName || "");
    var lastName = cleanText(data.lastName || "");
    var fullName = (firstName + " " + lastName).trim() || "Customer";
    var mobile = cleanText(data.mobile || "");
    var email = cleanText(data.email || "");
    var userType = cleanText(data.userType || "Customer");
    var businessName = cleanText(data.businessName || "");
    var city = cleanText(data.city || "");
    var pin = cleanText(data.pin || "");
    var enquiryType = cleanText(data.type || "general").toUpperCase();
    var interestedIn = cleanText(data.interestedIn || (data.packageId ? "Travel packages" : (data.giftCardId ? "Gift cards" : "Payment services")));
    var message = cleanText(data.message || "");
    var sourcePage = cleanText(data.sourcePage || "/");

    // Travel specific fields
    var packageTitle = cleanText(data.packageTitle || data.packageId || "");
    var packageType = cleanText(data.packageType || "");
    var travelDate = cleanText(data.travelDate || "");
    var adults = data.adults || (data.packageId ? 1 : "");
    var children = data.children !== undefined ? data.children : "";
    var departureCity = cleanText(data.departureCity || "");
    var budgetRange = cleanText(data.budgetRange || "");
    var hotelPreference = cleanText(data.hotelPreference || "");

    // Gift card specific fields
    var giftCardName = cleanText(data.giftCardName || data.giftCardId || "");
    var amount = data.amount || (data.giftCardId ? 500 : "");
    var quantity = data.quantity || (data.giftCardId ? 1 : "");
    var purpose = cleanText(data.purpose || "");
    var requiredBy = cleanText(data.requiredBy || "");

    // Primary Item Name
    var itemName = packageTitle || giftCardName || interestedIn;

    // 5. Append to Google Sheet
    sheet.appendRow([
      reference,
      istDateStr,
      enquiryType,
      fullName,
      mobile,
      email,
      userType,
      businessName,
      city,
      pin,
      interestedIn,
      packageTitle,
      packageType,
      travelDate,
      adults,
      children,
      departureCity,
      budgetRange,
      hotelPreference,
      giftCardName,
      amount,
      quantity,
      purpose,
      requiredBy,
      message,
      sourcePage,
      "New" // Lead Status
    ]);

    // 6. Send Lavender HTML Email Notification to belhekarsakshi@gmail.com
    sendEmailAlert({
      reference: reference,
      istDateStr: istDateStr,
      enquiryType: enquiryType,
      fullName: fullName,
      firstName: firstName,
      mobile: mobile,
      email: email,
      userType: userType,
      businessName: businessName,
      city: city,
      pin: pin,
      interestedIn: interestedIn,
      packageTitle: packageTitle,
      packageType: packageType,
      travelDate: travelDate,
      adults: adults,
      children: children,
      departureCity: departureCity,
      budgetRange: budgetRange,
      hotelPreference: hotelPreference,
      giftCardName: giftCardName,
      amount: amount,
      quantity: quantity,
      purpose: purpose,
      requiredBy: requiredBy,
      message: message,
      sourcePage: sourcePage,
      itemName: itemName
    });

    // 7. Return success response to the website
    return jsonResponse({
      ok: true,
      status: "success",
      reference: reference,
      message: "Enquiry submitted successfully. Our team will contact you soon."
    });

  } catch (error) {
    Logger.log("Error in doPost: " + error.toString());
    return jsonResponse({
      ok: false,
      status: "error",
      message: error.toString()
    });
  }
}

/**
 * Handle HTTP GET (e.g. for testing the deployment in a browser)
 */
function doGet(e) {
  return jsonResponse({
    ok: true,
    service: "Lavira Google Apps Script Enquiry Webhook",
    status: "active",
    recipient: RECIPIENT_EMAIL,
    timestamp: new Date().toISOString()
  });
}

/**
 * Sends formatted HTML notification email to sales inbox
 */
function sendEmailAlert(d) {
  var subject = "[" + BRAND_NAME + " Enquiry] " + d.enquiryType + " - " + d.itemName + " - " + d.fullName + " (" + d.reference + ")";

  // Direct actions
  var waUrl = "https://wa.me/91" + d.mobile.replace(/[^0-9]/g, "");
  var replyMailUrl = "mailto:" + d.email + "?subject=Re:%20Your%20" + encodeURIComponent(BRAND_NAME) + "%20Enquiry%20" + encodeURIComponent(d.reference);

  // Optional travel section
  var travelRows = "";
  if (d.packageTitle) {
    travelRows = 
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Holiday Package</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 700;">' + escapeHtml(d.packageTitle) + ' (' + escapeHtml(d.packageType || 'standard') + ')</td></tr>' +
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Travel Date</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">' + escapeHtml(d.travelDate || 'Not specified') + '</td></tr>' +
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Travelers</td><td style="padding: 8px 12px; color: #1D1533;">Adults: <strong>' + (d.adults || 1) + '</strong> | Children: <strong>' + (d.children || 0) + '</strong></td></tr>' +
      (d.departureCity ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Departure City</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.departureCity) + '</td></tr>' : '') +
      (d.budgetRange ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Budget Per Person</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.budgetRange) + '</td></tr>' : '') +
      (d.hotelPreference ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Hotel Preference</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.hotelPreference) + '</td></tr>' : '');
  }

  // Optional gift card section
  var giftCardRows = "";
  if (d.giftCardName) {
    giftCardRows = 
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Gift Card</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 700;">' + escapeHtml(d.giftCardName) + '</td></tr>' +
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Denomination</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">₹' + escapeHtml(d.amount || '500') + '</td></tr>' +
      '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Quantity</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">' + escapeHtml(d.quantity || '1') + '</td></tr>' +
      (d.purpose ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Purpose</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.purpose) + '</td></tr>' : '') +
      (d.requiredBy ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Required By</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.requiredBy) + '</td></tr>' : '');
  }

  // Optional business name row
  var businessRow = d.businessName ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Business Name</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">' + escapeHtml(d.businessName) + '</td></tr>' : '';

  // Optional message row
  var messageRow = d.message ? '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; vertical-align: top;">Customer Note</td><td style="padding: 8px 12px; color: #1D1533; background: #F8F6FF; border-radius: 8px;">' + escapeHtml(d.message) + '</td></tr>' : '';

  // HTML Body
  var htmlBody = 
    '<!DOCTYPE html>' +
    '<html><head><meta charset="utf-8"></head>' +
    '<body style="margin: 0; padding: 20px; background-color: #F7F4FD; font-family: -apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Arial, sans-serif; color: #1D1533; line-height: 1.5;">' +
      '<table width="100%" border="0" cellpadding="0" cellspacing="0" style="max-width: 620px; margin: 0 auto; background: #FFFFFF; border-radius: 18px; border: 1px solid #E5DFF5; overflow: hidden; box-shadow: 0 10px 30px rgba(83, 54, 168, 0.08);">' +
        // Header
        '<tr>' +
          '<td style="background: linear-gradient(135deg, #5336A8 0%, #6D4FC9 50%, #8A6FE0 100%); padding: 26px 30px; color: #FFFFFF;">' +
            '<table width="100%" border="0" cellpadding="0" cellspacing="0">' +
              '<tr>' +
                '<td>' +
                  '<div style="font-size: 11px; text-transform: uppercase; letter-spacing: 1.5px; opacity: 0.9; margin-bottom: 4px;">' + BRAND_NAME + ' · Lead Alert</div>' +
                  '<h1 style="margin: 0; font-size: 22px; font-weight: 700; color: #FFFFFF;">New Enquiry Received</h1>' +
                '</td>' +
                '<td align="right">' +
                  '<div style="background: rgba(255, 255, 255, 0.2); border-radius: 999px; padding: 6px 14px; font-size: 13px; font-weight: 700; letter-spacing: 0.5px;">' + d.reference + '</div>' +
                '</td>' +
              '</tr>' +
            '</table>' +
          '</td>' +
        '</tr>' +

        // Body content
        '<tr>' +
          '<td style="padding: 26px 30px;">' +
            '<div style="background: #F8F6FF; border-left: 4px solid #6D4FC9; padding: 12px 16px; border-radius: 0 10px 10px 0; margin-bottom: 22px;">' +
              '<p style="margin: 0; font-size: 14px; color: #4A4268;">' +
                'Submitted on <strong>' + d.istDateStr + ' IST</strong> &middot; Category: <strong style="color: #6D4FC9;">' + d.enquiryType + '</strong>' +
              '</p>' +
            '</div>' +

            // Customer Details Table
            '<h3 style="font-size: 14px; color: #5336A8; text-transform: uppercase; letter-spacing: 0.6px; margin: 18px 0 10px; border-bottom: 2px solid #EFEAFD; padding-bottom: 6px;">1. Customer Details</h3>' +
            '<table width="100%" border="0" cellpadding="0" cellspacing="0" style="font-size: 14px; border-collapse: collapse; margin-bottom: 16px;">' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; width: 35%;">Name</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">' + escapeHtml(d.fullName) + '</td></tr>' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Mobile</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;"><a href="tel:+91' + escapeHtml(d.mobile) + '" style="color: #6D4FC9; text-decoration: none;">+91 ' + escapeHtml(d.mobile) + '</a></td></tr>' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Email</td><td style="padding: 8px 12px; color: #1D1533;"><a href="mailto:' + escapeHtml(d.email) + '" style="color: #6D4FC9; text-decoration: none;">' + escapeHtml(d.email) + '</a></td></tr>' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Role / User Type</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.userType) + '</td></tr>' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Location</td><td style="padding: 8px 12px; color: #1D1533;">' + escapeHtml(d.city || 'Not specified') + (d.pin ? ' (' + escapeHtml(d.pin) + ')' : '') + '</td></tr>' +
              businessRow +
            '</table>' +

            // Enquiry Details Table
            '<h3 style="font-size: 14px; color: #5336A8; text-transform: uppercase; letter-spacing: 0.6px; margin: 18px 0 10px; border-bottom: 2px solid #EFEAFD; padding-bottom: 6px;">2. Enquiry Details</h3>' +
            '<table width="100%" border="0" cellpadding="0" cellspacing="0" style="font-size: 14px; border-collapse: collapse;">' +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; width: 35%;">Interested In</td><td style="padding: 8px 12px; color: #6D4FC9; font-weight: 700;">' + escapeHtml(d.interestedIn) + '</td></tr>' +
              travelRows +
              giftCardRows +
              messageRow +
              '<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Page Submitted</td><td style="padding: 8px 12px; color: #6F6890;">' + escapeHtml(d.sourcePage) + '</td></tr>' +
            '</table>' +

            // Action Buttons (Reply Email & WhatsApp)
            '<div style="margin-top: 26px; padding: 18px; background: #F7F4FD; border: 1px solid #E5DFF5; border-radius: 12px; text-align: center;">' +
              '<a href="' + replyMailUrl + '" style="display: inline-block; background: #6D4FC9; color: #FFFFFF; font-weight: 600; font-size: 14px; text-decoration: none; padding: 10px 22px; border-radius: 999px; margin-right: 10px; margin-bottom: 8px;">Reply Directly &rarr;</a>' +
              '<a href="' + waUrl + '" target="_blank" style="display: inline-block; background: #16803C; color: #FFFFFF; font-weight: 600; font-size: 14px; text-decoration: none; padding: 10px 20px; border-radius: 999px;">WhatsApp Chat</a>' +
            '</div>' +
          '</td>' +
        '</tr>' +

        // Footer
        '<tr>' +
          '<td style="background: #2B1B54; color: #DDD3FA; padding: 18px 26px; text-align: center; font-size: 12px;">' +
            '<p style="margin: 0 0 4px;">Logged to Google Sheet and delivered by <strong>' + BRAND_NAME + ' Automated System</strong>.</p>' +
            '<p style="margin: 0; color: #A890EE;">&copy; ' + new Date().getFullYear() + ' ' + BRAND_NAME + '. Confidential sales communication.</p>' +
          '</td>' +
        '</tr>' +
      '</table>' +
    '</body></html>';

  // Plain Text Version
  var plainBody = 
    "[" + BRAND_NAME + "] NEW ENQUIRY RECEIVED\n" +
    "Reference: " + d.reference + "\n" +
    "Date: " + d.istDateStr + " IST\n" +
    "Category: " + d.enquiryType + "\n\n" +
    "--- CUSTOMER DETAILS ---\n" +
    "Name: " + d.fullName + "\n" +
    "Mobile: +91 " + d.mobile + "\n" +
    "Email: " + d.email + "\n" +
    "Role: " + d.userType + "\n" +
    "City: " + (d.city || "N/A") + " (PIN: " + (d.pin || "N/A") + ")\n" +
    (d.businessName ? "Business: " + d.businessName + "\n" : "") +
    "\n--- ENQUIRY DETAILS ---\n" +
    "Interested In: " + d.interestedIn + "\n" +
    (d.packageTitle ? "Package: " + d.packageTitle + " (" + d.packageType + ")\nDate: " + d.travelDate + "\nAdults: " + d.adults + ", Children: " + d.children + "\nDeparture: " + d.departureCity + "\nBudget: " + d.budgetRange + "\n" : "") +
    (d.giftCardName ? "Gift Card: " + d.giftCardName + "\nAmount: Rs." + d.amount + "\nQty: " + d.quantity + "\n" : "") +
    (d.message ? "Message: " + d.message + "\n" : "") +
    "\nReply-To: " + d.email + "\n" +
    "WhatsApp: " + waUrl;

  // Send the email via Google MailApp
  MailApp.sendEmail({
    to: RECIPIENT_EMAIL,
    replyTo: d.email,
    subject: subject,
    body: plainBody,
    htmlBody: htmlBody,
    name: BRAND_NAME + " Notifications"
  });
}

/**
 * Ensures the Google Sheet has the required columns
 */
function getOrCreateSheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(SHEET_TAB_NAME);

  if (!sheet) {
    sheet = ss.insertSheet(SHEET_TAB_NAME);
  }

  // If sheet is empty, create headers
  if (sheet.getLastRow() === 0) {
    var headers = [
      "Reference", "Timestamp (IST)", "Type", "Full Name", "Mobile", "Email",
      "User Type", "Business Name", "City", "PIN", "Interested In",
      "Package Title", "Package Type", "Travel Date", "Adults", "Children",
      "Departure City", "Budget Range", "Hotel Preference",
      "Gift Card Name", "Card Amount", "Quantity", "Purpose", "Required By",
      "Customer Message", "Source Page", "Status"
    ];
    sheet.appendRow(headers);

    // Style header row
    var headerRange = sheet.getRange(1, 1, 1, headers.length);
    headerRange.setBackground("#5336A8");
    headerRange.setFontColor("#FFFFFF");
    headerRange.setFontWeight("bold");
    sheet.setFrozenRows(1);
  }

  return sheet;
}

/**
 * Return JSON output with CORS
 */
function jsonResponse(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Clean string helper
 */
function cleanText(val) {
  if (val === undefined || val === null) return "";
  return String(val).trim();
}

/**
 * Basic HTML escaping
 */
function escapeHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/**
 * Helper to parse URL encoded body if needed
 */
function parseQueryString(str) {
  var out = {};
  if (!str) return out;
  var pairs = str.split("&");
  for (var i = 0; i < pairs.length; i++) {
    var pair = pairs[i].split("=");
    var key = decodeURIComponent(pair[0] || "");
    var val = decodeURIComponent(pair[1] || "");
    if (key) out[key] = val;
  }
  return out;
}

