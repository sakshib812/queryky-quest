/**
 * Lavira - SQLite Database Layer
 * Stores and manages B2B customer & partner enquiries using Node 24 native SQLite
 */

const fs = require('fs');
const path = require('path');
const { DatabaseSync } = require('node:sqlite');

const DB_PATH = process.env.DATABASE_PATH || path.join(__dirname, '..', 'data', 'enquiries.sqlite');

// Ensure data directory exists
const dbDir = path.dirname(DB_PATH);
if (!fs.existsSync(dbDir)) {
  fs.mkdirSync(dbDir, { recursive: true });
}

const db = new DatabaseSync(DB_PATH);

// Initialize schema
db.exec(`
  CREATE TABLE IF NOT EXISTS enquiries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reference TEXT UNIQUE NOT NULL,
    createdAt TEXT NOT NULL,
    updatedAt TEXT NOT NULL,
    type TEXT NOT NULL,
    sourcePage TEXT,
    status TEXT DEFAULT 'new',
    priority TEXT DEFAULT 'normal',
    assignedTo TEXT,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    mobile TEXT NOT NULL,
    email TEXT NOT NULL,
    userType TEXT,
    businessName TEXT,
    city TEXT,
    pin TEXT,
    interestedIn TEXT NOT NULL,
    message TEXT,
    consent INTEGER NOT NULL DEFAULT 1,
    packageId TEXT,
    packageTitle TEXT,
    packageType TEXT,
    travelDate TEXT,
    adults INTEGER,
    children INTEGER,
    departureCity TEXT,
    budgetRange TEXT,
    hotelPreference TEXT,
    giftCardId TEXT,
    giftCardName TEXT,
    amount REAL,
    quantity INTEGER,
    purpose TEXT,
    requiredBy TEXT,
    emailStatus TEXT DEFAULT 'pending',
    emailError TEXT,
    followUpDate TEXT
  );

  CREATE TABLE IF NOT EXISTS enquiry_notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    enquiryId INTEGER NOT NULL,
    text TEXT NOT NULL,
    author TEXT NOT NULL,
    createdAt TEXT NOT NULL
  );

  CREATE TABLE IF NOT EXISTS enquiry_activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    enquiryId INTEGER NOT NULL,
    action TEXT NOT NULL,
    fromStatus TEXT,
    toStatus TEXT,
    byUser TEXT,
    createdAt TEXT NOT NULL
  );

  CREATE INDEX IF NOT EXISTS idx_enquiries_ref ON enquiries(reference);
  CREATE INDEX IF NOT EXISTS idx_enquiries_type ON enquiries(type);
  CREATE INDEX IF NOT EXISTS idx_enquiries_status ON enquiries(status);
`);

/**
 * Generate sequential reference: ENQ-YYYY-NNNN
 */
function getNextReference() {
  const year = new Date().getFullYear();
  const prefix = `ENQ-${year}-`;
  
  const row = db.prepare(`
    SELECT reference FROM enquiries 
    WHERE reference LIKE ? 
    ORDER BY id DESC LIMIT 1
  `).get(`${prefix}%`);

  let nextNum = 1;
  if (row && row.reference) {
    const parts = row.reference.split('-');
    const lastNum = parseInt(parts[2], 10);
    if (!isNaN(lastNum)) {
      nextNum = lastNum + 1;
    }
  }

  return `${prefix}${String(nextNum).padStart(4, '0')}`;
}

/**
 * Save new enquiry
 */
function saveEnquiry(payload) {
  const now = new Date().toISOString();
  const reference = getNextReference();

  const stmt = db.prepare(`
    INSERT INTO enquiries (
      reference, createdAt, updatedAt, type, sourcePage, status, priority, assignedTo,
      firstName, lastName, mobile, email, userType, businessName, city, pin,
      interestedIn, message, consent, packageId, packageTitle, packageType,
      travelDate, adults, children, departureCity, budgetRange, hotelPreference,
      giftCardId, giftCardName, amount, quantity, purpose, requiredBy,
      emailStatus, emailError, followUpDate
    ) VALUES (
      ?, ?, ?, ?, ?, ?, ?, ?,
      ?, ?, ?, ?, ?, ?, ?, ?,
      ?, ?, ?, ?, ?, ?,
      ?, ?, ?, ?, ?, ?,
      ?, ?, ?, ?, ?, ?,
      ?, ?, ?
    )
  `);

  stmt.run(
    reference,
    now,
    now,
    payload.type || 'general',
    payload.sourcePage || '/',
    'new',
    payload.priority || 'normal',
    payload.assignedTo || null,
    payload.firstName,
    payload.lastName,
    payload.mobile,
    payload.email,
    payload.userType || 'Customer',
    payload.businessName || null,
    payload.city || null,
    payload.pin || null,
    payload.interestedIn,
    payload.message || null,
    payload.consent ? 1 : 0,
    payload.packageId || null,
    payload.packageTitle || null,
    payload.packageType || null,
    payload.travelDate || null,
    payload.adults ? Number(payload.adults) : null,
    payload.children ? Number(payload.children) : null,
    payload.departureCity || null,
    payload.budgetRange || null,
    payload.hotelPreference || null,
    payload.giftCardId || null,
    payload.giftCardName || null,
    payload.amount ? Number(payload.amount) : null,
    payload.quantity ? Number(payload.quantity) : null,
    payload.purpose || null,
    payload.requiredBy || null,
    payload.emailStatus || 'pending',
    payload.emailError || null,
    null
  );

  const saved = db.prepare(`SELECT * FROM enquiries WHERE reference = ?`).get(reference);
  return saved;
}

/**
 * Update email status
 */
function updateEmailStatus(reference, status, errorText) {
  const now = new Date().toISOString();
  db.prepare(`
    UPDATE enquiries 
    SET emailStatus = ?, emailError = ?, updatedAt = ? 
    WHERE reference = ?
  `).run(status, errorText || null, now, reference);
}

/**
 * Get single enquiry
 */
function getEnquiryByReference(ref) {
  return db.prepare(`SELECT * FROM enquiries WHERE reference = ?`).get(ref);
}

/**
 * List enquiries with optional filtering
 */
function listEnquiries(limit, offset) {
  limit = limit || 50;
  offset = offset || 0;
  return db.prepare(`SELECT * FROM enquiries ORDER BY id DESC LIMIT ? OFFSET ?`).all(limit, offset);
}

module.exports = {
  db,
  saveEnquiry,
  updateEmailStatus,
  getEnquiryByReference,
  listEnquiries
};

