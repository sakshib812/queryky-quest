/**
 * Lavira - Email Notification Service
 * Sends notification emails to sales team (belhekarsakshi@gmail.com) via Nodemailer SMTP
 * with fallback to ./outbox/{reference}.html in dev mode or when SMTP credentials are unset.
 */

const fs = require('fs');
const path = require('path');
const nodemailer = require('nodemailer');

const OUTBOX_DIR = path.join(__dirname, '..', 'outbox');
if (!fs.existsSync(OUTBOX_DIR)) {
  fs.mkdirSync(OUTBOX_DIR, { recursive: true });
}

function formatIST(dateString) {
  const d = dateString ? new Date(dateString) : new Date();
  return d.toLocaleString('en-IN', {
    timeZone: 'Asia/Kolkata',
    dateStyle: 'full',
    timeStyle: 'medium'
  });
}

function escapeHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

/**
 * Build Lavender-styled responsive HTML email
 */
function buildEnquiryEmailHtml(enquiry) {
  const istTime = formatIST(enquiry.createdAt);
  const typeLabel = (enquiry.type || 'General').toUpperCase();
  const interest = enquiry.packageTitle || enquiry.giftCardName || enquiry.interestedIn || 'General';

  // Section 1: Contact Details Rows
  let contactRows = `
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; width: 35%;">Name</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.firstName)} ${escapeHtml(enquiry.lastName)}</td></tr>
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Mobile</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;"><a href="tel:+91${escapeHtml(enquiry.mobile)}" style="color: #6D4FC9; text-decoration: none;">+91 ${escapeHtml(enquiry.mobile)}</a></td></tr>
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Email</td><td style="padding: 8px 12px; color: #1D1533;"><a href="mailto:${escapeHtml(enquiry.email)}" style="color: #6D4FC9; text-decoration: none;">${escapeHtml(enquiry.email)}</a></td></tr>
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">I am a</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.userType || 'Customer')}</td></tr>
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">City / PIN</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.city || 'Not specified')}${enquiry.pin ? ' (' + escapeHtml(enquiry.pin) + ')' : ''}</td></tr>
  `;

  // Section 2: Business Details Rows
  let businessRows = '';
  if (enquiry.businessName) {
    businessRows = `
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; width: 35%;">Business / Shop Name</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.businessName)}</td></tr>
    `;
  }

  // Section 3: Enquiry Details Rows
  let enquiryRows = `
    <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; width: 35%;">Primary Interest</td><td style="padding: 8px 12px; color: #6D4FC9; font-weight: 700;">${escapeHtml(enquiry.interestedIn)}</td></tr>
  `;

  if (enquiry.packageTitle || enquiry.packageId) {
    enquiryRows += `
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Travel Package</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.packageTitle || enquiry.packageId)} ${enquiry.packageType ? '(' + escapeHtml(enquiry.packageType) + ')' : ''}</td></tr>
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Preferred Travel Date</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.travelDate || 'Not specified')}</td></tr>
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Travelers</td><td style="padding: 8px 12px; color: #1D1533;">Adults: <strong>${enquiry.adults || 1}</strong> | Children: <strong>${enquiry.children || 0}</strong></td></tr>
      ${enquiry.departureCity ? `<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Departure City</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.departureCity)}</td></tr>` : ''}
      ${enquiry.budgetRange ? `<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Budget Per Person</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.budgetRange)}</td></tr>` : ''}
      ${enquiry.hotelPreference ? `<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Hotel Preference</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.hotelPreference)}</td></tr>` : ''}
    `;
  }

  if (enquiry.giftCardName || enquiry.giftCardId) {
    enquiryRows += `
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Gift Card</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.giftCardName || enquiry.giftCardId)}</td></tr>
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Amount per Card</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">₹${escapeHtml(enquiry.amount || '500')}</td></tr>
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Quantity</td><td style="padding: 8px 12px; color: #1D1533; font-weight: 600;">${escapeHtml(enquiry.quantity || '1')}</td></tr>
      ${enquiry.purpose ? `<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Purpose</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.purpose)}</td></tr>` : ''}
      ${enquiry.requiredBy ? `<tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Required By</td><td style="padding: 8px 12px; color: #1D1533;">${escapeHtml(enquiry.requiredBy)}</td></tr>` : ''}
    `;
  }

  if (enquiry.message) {
    enquiryRows += `
      <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500; vertical-align: top;">Customer Message</td><td style="padding: 8px 12px; color: #1D1533; background: #F8F6FF; border-radius: 8px;">${escapeHtml(enquiry.message)}</td></tr>
    `;
  }

  return `
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>New Enquiry: ${escapeHtml(enquiry.reference)}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="margin: 0; padding: 24px; background-color: #F7F4FD; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; color: #1D1533; line-height: 1.5;">
  <table width="100%" border="0" cellpadding="0" cellspacing="0" style="max-width: 640px; margin: 0 auto; background: #FFFFFF; border: 1px solid #E5DFF5; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 30px rgba(83, 54, 168, 0.08);">
    <!-- Lavender Brand Header -->
    <tr>
      <td style="background: linear-gradient(135deg, #5336A8 0%, #6D4FC9 50%, #9C82EA 100%); padding: 32px 28px; text-align: left;">
        <table width="100%" border="0" cellpadding="0" cellspacing="0">
          <tr>
            <td>
              <div style="display: inline-block; background: #FFFFFF; color: #5336A8; font-weight: 800; font-size: 22px; padding: 6px 14px; border-radius: 12px; letter-spacing: -0.5px;">Lavira</div>
              <p style="color: #DDD3FA; font-size: 13px; margin: 8px 0 0; letter-spacing: 0.5px;">Payments · Travel · Gifting</p>
            </td>
            <td style="text-align: right; vertical-align: middle;">
              <span style="display: inline-block; background: rgba(255, 255, 255, 0.22); color: #FFFFFF; font-size: 12px; font-weight: 700; padding: 6px 14px; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.8px;">
                ${escapeHtml(typeLabel)} ENQUIRY
              </span>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <!-- Summary Callout -->
    <tr>
      <td style="padding: 24px 28px 12px;">
        <table width="100%" border="0" cellpadding="0" cellspacing="0" style="background: #F8F6FF; border: 1px solid #EFEAFD; border-radius: 14px; padding: 16px 20px;">
          <tr>
            <td>
              <div style="font-size: 12px; color: #6F6890; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Reference ID</div>
              <div style="font-size: 20px; font-weight: 700; color: #5336A8;">${escapeHtml(enquiry.reference)}</div>
            </td>
            <td style="text-align: right;">
              <div style="font-size: 12px; color: #6F6890; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Received At (IST)</div>
              <div style="font-size: 13px; font-weight: 600; color: #1D1533;">${escapeHtml(istTime)}</div>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <!-- Body Tables -->
    <tr>
      <td style="padding: 12px 28px 24px;">
        <!-- Contact Details -->
        <h3 style="font-size: 15px; color: #5336A8; text-transform: uppercase; letter-spacing: 0.6px; margin: 20px 0 10px; border-bottom: 2px solid #EFEAFD; padding-bottom: 6px;">
          1. Contact Information
        </h3>
        <table width="100%" border="0" cellpadding="0" cellspacing="0" style="font-size: 14px; border-collapse: collapse;">
          ${contactRows}
        </table>

        ${businessRows ? `
          <h3 style="font-size: 15px; color: #5336A8; text-transform: uppercase; letter-spacing: 0.6px; margin: 20px 0 10px; border-bottom: 2px solid #EFEAFD; padding-bottom: 6px;">
            2. Business Profile
          </h3>
          <table width="100%" border="0" cellpadding="0" cellspacing="0" style="font-size: 14px; border-collapse: collapse;">
            ${businessRows}
          </table>
        ` : ''}

        <!-- Enquiry Details -->
        <h3 style="font-size: 15px; color: #5336A8; text-transform: uppercase; letter-spacing: 0.6px; margin: 20px 0 10px; border-bottom: 2px solid #EFEAFD; padding-bottom: 6px;">
          ${businessRows ? '3.' : '2.'} Enquiry Details
        </h3>
        <table width="100%" border="0" cellpadding="0" cellspacing="0" style="font-size: 14px; border-collapse: collapse;">
          ${enquiryRows}
          <tr><td style="padding: 8px 12px; color: #6F6890; font-weight: 500;">Source Page</td><td style="padding: 8px 12px; color: #6F6890;">${escapeHtml(enquiry.sourcePage || '/')}</td></tr>
        </table>

        <!-- Direct Reply Action -->
        <div style="margin-top: 28px; padding: 20px; background: #F7F4FD; border: 1px solid #E5DFF5; border-radius: 14px; text-align: center;">
          <a href="mailto:${escapeHtml(enquiry.email)}?subject=Re:%20Your%20Lavira%20Enquiry%20${escapeHtml(enquiry.reference)}" style="display: inline-block; background: #6D4FC9; color: #FFFFFF; font-weight: 600; font-size: 15px; text-decoration: none; padding: 12px 28px; border-radius: 999px; margin-right: 12px; box-shadow: 0 4px 14px rgba(109, 79, 201, 0.3);">
            Reply Directly to Customer &rarr;
          </a>
          <a href="https://wa.me/91${escapeHtml(enquiry.mobile)}" style="display: inline-block; background: #16803C; color: #FFFFFF; font-weight: 600; font-size: 15px; text-decoration: none; padding: 12px 24px; border-radius: 999px;">
            WhatsApp
          </a>
        </div>
      </td>
    </tr>

    <!-- Footer -->
    <tr>
      <td style="background: #2B1B54; color: #DDD3FA; padding: 20px 28px; text-align: center; font-size: 12px;">
        <p style="margin: 0 0 6px;">This enquiry was submitted on <strong>Lavira</strong> platform and delivered to sales team.</p>
        <p style="margin: 0; color: #A890EE;">&copy; ${new Date().getFullYear()} Lavira. Confidential sales communication.</p>
      </td>
    </tr>
  </table>
</body>
</html>
  `;
}

/**
 * Plain-text fallback email
 */
function buildEnquiryPlainText(enquiry) {
  const istTime = formatIST(enquiry.createdAt);
  return `
[LAVIRA] NEW ENQUIRY RECEIVED
Reference: ${enquiry.reference}
Date (IST): ${istTime}
Type: ${enquiry.type}
Primary Interest: ${enquiry.interestedIn}

--- CONTACT DETAILS ---
Name: ${enquiry.firstName} ${enquiry.lastName}
Mobile: +91 ${enquiry.mobile}
Email: ${enquiry.email}
User Type: ${enquiry.userType || 'Customer'}
City: ${enquiry.city || 'N/A'} (PIN: ${enquiry.pin || 'N/A'})

${enquiry.businessName ? `--- BUSINESS DETAILS ---\nBusiness Name: ${enquiry.businessName}\n` : ''}

--- ENQUIRY DETAILS ---
${enquiry.packageTitle ? `Travel Package: ${enquiry.packageTitle} (${enquiry.packageType || 'domestic'})\nPreferred Date: ${enquiry.travelDate || 'N/A'}\nAdults: ${enquiry.adults || 1}, Children: ${enquiry.children || 0}\nDeparture City: ${enquiry.departureCity || 'N/A'}\nBudget: ${enquiry.budgetRange || 'N/A'}\nHotel Pref: ${enquiry.hotelPreference || 'N/A'}\n` : ''}
${enquiry.giftCardName ? `Gift Card: ${enquiry.giftCardName}\nAmount: ₹${enquiry.amount || 500}\nQuantity: ${enquiry.quantity || 1}\nPurpose: ${enquiry.purpose || 'N/A'}\nRequired By: ${enquiry.requiredBy || 'N/A'}\n` : ''}
${enquiry.message ? `Message: ${enquiry.message}\n` : ''}
Source Page: ${enquiry.sourcePage || '/'}

Direct WhatsApp: https://wa.me/91${enquiry.mobile}
Reply-To: ${enquiry.email}
  `.trim();
}

/**
 * Send email notification to sales team
 */
async function sendSalesNotification(enquiry) {
  const salesNotifyEmail = process.env.SALES_NOTIFY_EMAIL || 'belhekarsakshi@gmail.com';
  const mailFrom = process.env.MAIL_FROM || 'Lavira <no-reply@lavira.example>';

  const typeName = (enquiry.type || 'general').replace(/_/g, ' ').toUpperCase();
  const itemName = enquiry.packageTitle || enquiry.giftCardName || enquiry.interestedIn || 'General';
  const subject = `[New Enquiry] ${typeName} - ${itemName} - ${enquiry.firstName} ${enquiry.lastName} (${enquiry.reference})`;

  const htmlContent = buildEnquiryEmailHtml(enquiry);
  const textContent = buildEnquiryPlainText(enquiry);

  // 1. Check if Google Apps Script webhook is configured
  const googleScriptUrl = process.env.GOOGLE_SCRIPT_URL;
  if (googleScriptUrl && googleScriptUrl.trim().startsWith('http')) {
    try {
      console.log(`[LAVIRA GOOGLE SCRIPT] Sending enquiry ${enquiry.reference} to Google Apps Script...`);
      const gRes = await fetch(googleScriptUrl.trim(), {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(enquiry)
      });
      const gData = await gRes.json().catch(() => ({ ok: true }));
      console.log(`[LAVIRA GOOGLE SCRIPT SUCCESS] Enquiry ${enquiry.reference} logged to Google Sheet & emailed to ${salesNotifyEmail}`);
      
      return {
        status: 'sent',
        delivered: true,
        service: 'google_apps_script',
        message: `Enquiry recorded in Google Sheets and email sent via Google Apps Script to ${salesNotifyEmail}`
      };
    } catch (gErr) {
      console.error(`[LAVIRA GOOGLE SCRIPT ERROR]`, gErr.message);
    }
  }

  // 2. Check if SMTP is configured
  const smtpHost = process.env.SMTP_HOST;
  const smtpPort = process.env.SMTP_PORT || 465;
  const smtpSecure = process.env.SMTP_SECURE === 'true' || smtpPort == 465;
  const smtpUser = process.env.SMTP_USER;
  const smtpPass = process.env.SMTP_PASS;

  const isSmtpReady = smtpUser && smtpPass && smtpHost;

  if (!isSmtpReady) {
    // Dev Mode Fallback: write to ./outbox/{reference}.html and console
    const outboxPath = path.join(OUTBOX_DIR, `${enquiry.reference}.html`);
    fs.writeFileSync(outboxPath, htmlContent, 'utf8');

    console.log(`\n======================================================`);
    console.log(`[LAVIRA DEV EMAIL] SMTP credentials not set in .env`);
    console.log(`To: ${salesNotifyEmail}`);
    console.log(`Subject: ${subject}`);
    console.log(`Saved email preview to: ${outboxPath}`);
    console.log(`======================================================\n`);

    return {
      status: 'dev',
      delivered: false,
      outboxFile: outboxPath,
      message: `Saved email to outbox/${enquiry.reference}.html. Provide SMTP credentials in .env to deliver live emails to ${salesNotifyEmail}.`
    };
  }

  // Production SMTP transport
  const transporter = nodemailer.createTransport({
    host: smtpHost,
    port: Number(smtpPort),
    secure: smtpSecure,
    auth: {
      user: smtpUser,
      pass: smtpPass
    }
  });

  try {
    const info = await transporter.sendMail({
      from: mailFrom,
      to: salesNotifyEmail,
      replyTo: enquiry.email,
      subject: subject,
      text: textContent,
      html: htmlContent
    });

    console.log(`[LAVIRA EMAIL SENT] Notification for ${enquiry.reference} sent to ${salesNotifyEmail}: ${info.messageId}`);
    return { status: 'sent', delivered: true, messageId: info.messageId };
  } catch (err) {
    console.error(`[LAVIRA EMAIL FAILED] Error sending notification for ${enquiry.reference}:`, err.message);
    
    // Save backup to outbox even on failure so no enquiry is lost
    const outboxPath = path.join(OUTBOX_DIR, `${enquiry.reference}_FAILED.html`);
    fs.writeFileSync(outboxPath, htmlContent, 'utf8');

    return { status: 'failed', delivered: false, error: err.message, outboxFile: outboxPath };
  }
}

module.exports = {
  sendSalesNotification,
  buildEnquiryEmailHtml,
  buildEnquiryPlainText
};

