/**
 * Lavira - Web Application & Enquiries API Server
 * Node.js Native HTTP Server with SQLite persistence and Nodemailer notification
 */

require('dotenv').config();

const http = require('http');
const fs = require('fs');
const path = require('path');
const dbLayer = require('./server/db');
const emailService = require('./server/email');
const travelPackages = require('./data/travelPackages');
const giftCards = require('./data/giftCards');

const PORT = process.env.PORT || 8080;
const ROOT = __dirname;

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.png': 'image/png',
  '.webp': 'image/webp',
  '.mp4': 'video/mp4',
  '.ico': 'image/x-icon',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2'
};

// In-Memory Rate Limiting: Max 5 enquiries per IP per 10 minutes
const ipRateLimits = new Map();
const RATE_LIMIT_WINDOW_MS = 10 * 60 * 1000;
const MAX_ENQUIRIES_PER_WINDOW = 5;

function checkRateLimit(ip) {
  const now = Date.now();
  const record = ipRateLimits.get(ip);
  if (!record || now - record.startTime > RATE_LIMIT_WINDOW_MS) {
    ipRateLimits.set(ip, { count: 1, startTime: now });
    return true;
  }
  if (record.count >= MAX_ENQUIRIES_PER_WINDOW) {
    return false;
  }
  record.count += 1;
  return true;
}

// Background email retry queue
async function retryEmailNotification(saved, attemptsLeft = 3, delayMs = 5000) {
  if (attemptsLeft <= 0) return;
  setTimeout(async () => {
    try {
      const res = await emailService.sendSalesNotification(saved);
      if (res.delivered) {
        dbLayer.updateEmailStatus(saved.reference, 'sent', null);
      } else {
        dbLayer.updateEmailStatus(saved.reference, res.status || 'failed', res.error || 'Retry pending');
        if (attemptsLeft > 1) {
          retryEmailNotification(saved, attemptsLeft - 1, delayMs * 2);
        }
      }
    } catch (e) {
      if (attemptsLeft > 1) {
        retryEmailNotification(saved, attemptsLeft - 1, delayMs * 2);
      }
    }
  }, delayMs);
}

// Helper: send JSON response
function sendJson(res, statusCode, data) {
  res.writeHead(statusCode, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store, no-cache, must-revalidate',
    'X-Robots-Tag': 'noindex, nofollow'
  });
  res.end(JSON.stringify(data));
}

// Helper: read request body
function parseRequestBody(req) {
  return new Promise((resolve, reject) => {
    let body = '';
    const maxBytes = 256 * 1024; // 256 KB limit
    req.on('data', chunk => {
      body += chunk;
      if (body.length > maxBytes) {
        reject(new Error('Payload too large'));
      }
    });
    req.on('end', () => {
      if (!body) return resolve({});
      try {
        resolve(JSON.parse(body));
      } catch (err) {
        reject(new Error('Invalid JSON format'));
      }
    });
    req.on('error', reject);
  });
}

// Validation Helper
function validatePayload(data) {
  const errors = [];

  // First name
  if (!data.firstName || !String(data.firstName).trim()) {
    errors.push('First name is required.');
  } else {
    const fn = String(data.firstName).trim();
    if (fn.length < 2 || fn.length > 40) {
      errors.push('First name must be between 2 and 40 characters.');
    }
    if (!/^[a-zA-Z\s.'-]+$/.test(fn)) {
      errors.push('First name can only contain letters, spaces, and .\'- characters.');
    }
  }

  // Last name
  if (!data.lastName || !String(data.lastName).trim()) {
    errors.push('Last name is required.');
  } else {
    const ln = String(data.lastName).trim();
    if (ln.length < 2 || ln.length > 40) {
      errors.push('Last name must be between 2 and 40 characters.');
    }
    if (!/^[a-zA-Z\s.'-]+$/.test(ln)) {
      errors.push('Last name can only contain letters, spaces, and .\'- characters.');
    }
  }

  // Mobile: 10 digits starting with 6-9
  const cleanMobile = String(data.mobile || '').replace(/[\s\-\(\)\.]/g, '').replace(/^(\+91|91|0)/, '');
  if (!cleanMobile || !/^[6-9]\d{9}$/.test(cleanMobile)) {
    errors.push('Valid 10-digit Indian mobile number starting with 6-9 is required.');
  }

  // Email
  const emailRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
  if (!data.email || !emailRegex.test(String(data.email).trim())) {
    errors.push('Valid email address is required.');
  }

  // PIN code (optional, but if provided must be 6 digits not starting with 0)
  if (data.pin && String(data.pin).trim()) {
    const cleanPin = String(data.pin).trim();
    if (!/^[1-9]\d{5}$/.test(cleanPin)) {
      errors.push('PIN code must be a valid 6-digit Indian PIN.');
    }
  }

  // Consent
  if (!data.consent) {
    errors.push('Consent to be contacted is required.');
  }

  // Travel Package specific validation
  const isTravel = data.type === 'travel' || data.interestedIn === 'Travel packages' || !!data.packageId;
  if (isTravel) {
    if (!data.travelDate || !String(data.travelDate).trim()) {
      errors.push('Preferred travel date or month is required for travel packages.');
    }
    const adults = Number(data.adults || 1);
    if (isNaN(adults) || adults < 1 || adults > 20) {
      errors.push('Number of adults must be between 1 and 20.');
    }
  }

  // Gift Card specific validation
  const isGiftCard = data.type === 'gift_card' || data.interestedIn === 'Gift cards' || !!data.giftCardId;
  if (isGiftCard) {
    const qty = Number(data.quantity || 1);
    if (isNaN(qty) || qty < 1 || qty > 1000) {
      errors.push('Gift card quantity must be between 1 and 1000.');
    }
  }

  return errors;
}

// Clean & escape string
function cleanStr(val, maxLen = 500) {
  if (val === undefined || val === null) return null;
  return String(val).trim().slice(0, maxLen);
}

// HTTP Server
const server = http.createServer(async (req, res) => {
  const urlParts = req.url.split('?');
  const reqPath = decodeURI(urlParts[0]);
  const clientIp = req.headers['x-forwarded-for'] || req.socket.remoteAddress || 'unknown';

  // API Route: POST /api/enquiries
  if (reqPath === '/api/enquiries' && req.method === 'POST') {
    // Rate limit check
    if (!checkRateLimit(clientIp)) {
      return sendJson(res, 429, {
        ok: false,
        error: 'Too many enquiries submitted from this IP. Please wait a few minutes before trying again.'
      });
    }

    try {
      const payload = await parseRequestBody(req);

      // Bot protection 1: Honeypot field
      if (payload.honeypot && String(payload.honeypot).trim() !== '') {
        console.warn(`[LAVIRA BOT REJECTED] Honeypot triggered from ${clientIp}`);
        return sendJson(res, 200, { ok: true, reference: 'ENQ-2026-0000', message: 'Enquiry received.' });
      }

      // Bot protection 2: Fill time < 2s
      if (payload.initTime && (Date.now() - Number(payload.initTime) < 2000)) {
        console.warn(`[LAVIRA BOT REJECTED] Fast submission (<2s) from ${clientIp}`);
        return sendJson(res, 200, { ok: true, reference: 'ENQ-2026-0000', message: 'Enquiry received.' });
      }

      // Server-side field validation
      const validationErrors = validatePayload(payload);
      if (validationErrors.length > 0) {
        return sendJson(res, 400, {
          ok: false,
          error: validationErrors.join(' ')
        });
      }

      // Sanitize fields
      const cleanMobile = String(payload.mobile).replace(/[\s\-\(\)\.]/g, '').replace(/^(\+91|91|0)/, '');
      const sanitized = {
        type: cleanStr(payload.type || (payload.packageId ? 'travel' : (payload.giftCardId ? 'gift_card' : 'general')), 50),
        sourcePage: cleanStr(payload.sourcePage || '/', 100),
        firstName: cleanStr(payload.firstName, 40),
        lastName: cleanStr(payload.lastName, 40),
        mobile: cleanMobile,
        email: cleanStr(payload.email, 100),
        userType: cleanStr(payload.userType || 'Customer', 50),
        businessName: cleanStr(payload.businessName, 100),
        city: cleanStr(payload.city, 60),
        pin: cleanStr(payload.pin, 10),
        interestedIn: cleanStr(payload.interestedIn || 'Payment services', 100),
        message: cleanStr(payload.message, 500),
        consent: true,

        // Travel fields
        packageId: cleanStr(payload.packageId, 50),
        packageTitle: cleanStr(payload.packageTitle, 100),
        packageType: cleanStr(payload.packageType, 20),
        travelDate: cleanStr(payload.travelDate, 50),
        adults: payload.adults ? Number(payload.adults) : 1,
        children: payload.children ? Number(payload.children) : 0,
        departureCity: cleanStr(payload.departureCity, 60),
        budgetRange: cleanStr(payload.budgetRange, 50),
        hotelPreference: cleanStr(payload.hotelPreference, 30),

        // Gift card fields
        giftCardId: cleanStr(payload.giftCardId, 50),
        giftCardName: cleanStr(payload.giftCardName, 100),
        amount: payload.amount ? Number(payload.amount) : 500,
        quantity: payload.quantity ? Number(payload.quantity) : 1,
        purpose: cleanStr(payload.purpose, 50),
        requiredBy: cleanStr(payload.requiredBy, 50)
      };

      // Save into SQLite
      const saved = dbLayer.saveEnquiry(sanitized);

      // Send email to sales team
      emailService.sendSalesNotification(saved).then(emailRes => {
        if (emailRes.delivered) {
          dbLayer.updateEmailStatus(saved.reference, 'sent', null);
        } else {
          dbLayer.updateEmailStatus(saved.reference, emailRes.status || 'failed', emailRes.error || null);
          if (emailRes.status === 'failed') {
            retryEmailNotification(saved, 3, 5000);
          }
        }
      }).catch(err => {
        dbLayer.updateEmailStatus(saved.reference, 'failed', err.message);
        retryEmailNotification(saved, 3, 5000);
      });

      return sendJson(res, 200, {
        ok: true,
        reference: saved.reference,
        message: 'Your enquiry has been received. Our sales team has been notified and will contact you soon.'
      });
    } catch (err) {
      console.error('[LAVIRA API ERROR]', err);
      return sendJson(res, 500, { ok: false, error: 'Internal server error processing enquiry.' });
    }
  }

  // API Route: GET /api/travel-packages
  if (reqPath === '/api/travel-packages' && req.method === 'GET') {
    return sendJson(res, 200, travelPackages);
  }

  // API Route: GET /api/gift-cards
  if (reqPath === '/api/gift-cards' && req.method === 'GET') {
    return sendJson(res, 200, giftCards);
  }

  // Static File Serving with SPA fallback
  let filePath = path.join(ROOT, reqPath === '/' ? 'index.html' : reqPath);

  // Security check: path traversal
  if (!filePath.startsWith(ROOT)) {
    res.writeHead(403, { 'Content-Type': 'text/plain' });
    res.end('403 Forbidden');
    return;
  }

  fs.stat(filePath, (err, stats) => {
    if (err || !stats.isFile()) {
      // SPA Fallback: If not found, serve index.html
      filePath = path.join(ROOT, 'index.html');
    }

    const ext = path.extname(filePath).toLowerCase();
    const contentType = MIME_TYPES[ext] || 'application/octet-stream';

    // Handle range requests for MP4 video streaming if present
    if (ext === '.mp4') {
      const range = req.headers.range;
      const fileSize = fs.statSync(filePath).size;

      if (range) {
        const parts = range.replace(/bytes=/, '').split('-');
        const start = parseInt(parts[0], 10);
        const end = parts[1] ? parseInt(parts[1], 10) : fileSize - 1;
        const chunksize = end - start + 1;
        const file = fs.createReadStream(filePath, { start, end });
        res.writeHead(206, {
          'Content-Range': `bytes ${start}-${end}/${fileSize}`,
          'Accept-Ranges': 'bytes',
          'Content-Length': chunksize,
          'Content-Type': 'video/mp4'
        });
        file.pipe(res);
        return;
      } else {
        res.writeHead(200, {
          'Content-Length': fileSize,
          'Content-Type': 'video/mp4'
        });
        fs.createReadStream(filePath).pipe(res);
        return;
      }
    }

    fs.readFile(filePath, (readErr, data) => {
      if (readErr) {
        res.writeHead(500, { 'Content-Type': 'text/plain' });
        res.end('500 Internal Server Error');
        return;
      }
      res.writeHead(200, { 'Content-Type': contentType });
      res.end(data);
    });
  });
});

server.listen(PORT, () => {
  console.log(`\n======================================================`);
  console.log(`  LAVIRA Platform is running at http://localhost:${PORT}`);
  console.log(`  Sales enquiries notification target: ${process.env.SALES_NOTIFY_EMAIL || 'belhekarsakshi@gmail.com'}`);
  console.log(`======================================================\n`);
});
