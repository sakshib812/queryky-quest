# Lavira - Payments, Travel & Gifting Platform

Lavira is a modern, lavender-and-white branded B2B platform that provides retailers, travel agents, and commercial partners with unified access to:
1. **Core Payment & Fintech Services**: Mobile & DTH recharges, electricity & municipal bills, utility & fee settlements, and insurance distributions.
2. **Travel Packages**: Curated domestic and international holiday tour packages with full day-by-day itineraries, inclusions/exclusions, and instant enquiry capture.
3. **Gift Cards**: Fictional brand digital vouchers across 7 lifestyle categories (Shopping, Food & Dining, Travel & Stay, Entertainment, Wellness, Groceries, and Electronics).
4. **Automated Notification Service**: Every customer and partner enquiry is recorded in a secure local SQLite database and immediately dispatched via responsive branded HTML email to the sales team inbox (`belhekarsakshi@gmail.com`).

---

## 🚀 Quick Start & How to Run

### 1. Prerequisites
- Node.js (v18+ or v24+ recommended, zero native build tools required)
- npm

### 2. Installation
Install runtime dependencies (`nodemailer`, `dotenv`):
```bash
npm install
```

### 3. Environment Configuration
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Default `.env` configuration:
```env
PORT=8080
SALES_NOTIFY_EMAIL=belhekarsakshi@gmail.com
MAIL_FROM="Lavira Team <no-reply@lavira.example>"

# SMTP Credentials (leave blank for local dev mode with outbox preview)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_SECURE=true
SMTP_USER=
SMTP_PASS=

AUTO_REPLY_ENABLED=false
DATABASE_PATH=./data/enquiries.sqlite
SITE_URL=http://localhost:8080
```

### 4. Start the Application
Run the Node.js server:
```bash
npm start
```
Or directly:
```bash
node server.js
```
Open your browser and navigate to:
**`http://localhost:8080`**

---

## 📧 Email Notification Options

Every enquiry submitted via the website (Hero callback form, Contact section, Travel Package modal, Travel Detail sidebar, or Gift Card enquiry) triggers an email notification to **`belhekarsakshi@gmail.com`**. You can deliver these using **Google Apps Script (serverless)** or **Direct SMTP**.

### Option 1: Google Apps Script + Google Sheet (Recommended & Simplest)
This setup allows the entire website to send emails and save leads to a Google Sheet **without requiring any backend server or SMTP password**:
1. Open Google Sheets and create a new sheet: `Lavira Enquiries`.
2. Go to **Extensions > Apps Script**, delete existing code, and paste the code from [`google-script/Code.gs`](./google-script/Code.gs).
3. Click **Deploy > New deployment**, select **Web app**, choose **Execute as: Me** and **Who has access: Anyone**.
4. Authorize Google access and copy the generated **Web App URL** (`https://script.google.com/macros/s/.../exec`).
5. Paste your URL into `js/siteContent.js` (`googleScriptUrl: "..."`) or in `.env` (`GOOGLE_SCRIPT_URL=...`).
6. *That's it!* Every enquiry is automatically appended to your Google Sheet and an email is delivered to `belhekarsakshi@gmail.com`. See [`google-script/SETUP_GUIDE.md`](./google-script/SETUP_GUIDE.md) for full screenshots and walkthrough.

### Option 2: Direct SMTP / Gmail App Password Configuration
If you prefer running the local Node.js server to send emails directly via SMTP:
1. Go to your **Google Account**: [https://myaccount.google.com/](https://myaccount.google.com/)
2. Navigate to **Security** and ensure **2-Step Verification** is turned ON.
3. In the search bar at the top of your Google Account, search for **"App passwords"** (or go to `Security > 2-Step Verification > App passwords`).
4. Enter an application name (e.g. `Lavira Website`) and click **Create**.
5. Copy the generated 16-character password (e.g. `abcd efgh ijkl mnop`).
6. Update your `.env` file:
   ```env
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=465
   SMTP_SECURE=true
   SMTP_USER=your-email@gmail.com
   SMTP_PASS=abcdefghijklmnop
   ```
7. Restart the server: `npm start`.

### Option 3: Development Mode (Offline Preview)
If neither Google Script nor SMTP credentials are configured:
- The system safely logs the enquiry in SQLite (`./data/enquiries.sqlite`).
- The responsive HTML email preview is saved directly to:
  `./outbox/{reference}.html` (e.g., `./outbox/ENQ-2026-0001.html`).
- The console logs the recipient (`belhekarsakshi@gmail.com`), subject line, and file path.

---

## 🗄️ Database & Enquiry Persistence

Enquiries are persisted using Node 24 native SQLite (`node:sqlite`) in `./data/enquiries.sqlite`.

### Data Schema (`enquiries` table)
- `id`: Auto-incrementing primary key
- `reference`: Unique sequential code `ENQ-YYYY-NNNN` (e.g. `ENQ-2026-0001`)
- `createdAt`, `updatedAt`: ISO timestamps
- `type`: `travel` | `gift_card` | `partner` | `payment_services` | `general`
- `sourcePage`: Originating path (e.g. `/`, `/travel`, `/travel/kashmir-paradise`, `/gift-cards`, `/contact`)
- `firstName`, `lastName`, `mobile`, `email`, `userType`, `businessName`, `city`, `pin`
- `interestedIn`, `message`, `consent`
- **Travel Fields**: `packageId`, `packageTitle`, `packageType`, `travelDate`, `adults`, `children`, `departureCity`, `budgetRange`, `hotelPreference`
- **Gift Card Fields**: `giftCardId`, `giftCardName`, `amount`, `quantity`, `purpose`, `requiredBy`
- `emailStatus`: `sent` | `failed` | `dev`
- `emailError`: Diagnostic error text if delivery was delayed or failed

---

## 🎨 Design System & Palette

- **Brand Tokens**:
  - Primary Violet: `--brand-600: #6D4FC9`
  - Dark Header/Footer: `--brand-900: #2B1B54`
  - Lavender Accent: `--brand-300: #C4B5F5`
  - Neutral Surface: `--surface: #F7F4FD`
  - Border: `--border: #E5DFF5`
- **Typography**:
  - Headings: `Outfit` (600-700)
  - Body: `DM Sans` (400-500)
- **Glassmorphism**: Soft lavender glass cards, 20px radius, 1px subtle borders, gentle hover elevation.

---

## 📋 Configurable Placeholders ([CONFIRM] & [PLACEHOLDER])

To customize contact info or commercial terms in one central place, update `js/siteContent.js`:
- `[PHONE]`: Official support telephone / hotline.
- `[PUBLIC_EMAIL]`: Public inquiry and customer service email.
- `[ADDRESS]`: Registered corporate and operational address.
- `[CONFIRM] travelCancellation`: Specific travel package cancellation windows and penalty slabs.
- `[CONFIRM] giftCardDelivery`: Exact digital delivery timeframe and SMS/email gateway specifics.
- `[CONFIRM] visaAssistance`: Visa fee structures and consular biometrics requirements.
- `[CONFIRM] gstRequirement`: Role-specific GST prerequisites.

