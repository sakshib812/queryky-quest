# How to Set Up Google Apps Script for Email & Google Sheet Leads

This setup enables **100% serverless, zero-backend form submissions**:
1. Every enquiry is automatically logged as a new row in your private **Google Sheet**.
2. A beautiful Lavender-branded HTML notification email is sent to **`belhekarsakshi@gmail.com`**.
3. It includes one-click buttons to **Reply Directly** or chat on **WhatsApp**.

---

## Step 1: Create a New Google Sheet

1. Open [Google Sheets](https://sheets.new) in your browser.
2. Name your spreadsheet: **`Lavira Enquiries`**.

---

## Step 2: Open the Script Editor & Paste Code

1. In the Google Sheets menu, click **Extensions** > **Apps Script**.
2. A new tab will open with the code editor.
3. Delete any default code inside the editor (e.g., `function myFunction() {}`).
4. Copy the entire content of [`Code.gs`](./Code.gs) and paste it into the editor.
5. Click the **Save** icon (disk icon or `Ctrl + S`).

---

## Step 2B (Recommended): Test & Authorize Access with 1 Click

> [!IMPORTANT]
> **Do NOT go to your Google Account settings (`myaccount.google.com`) or "Linked Apps".**
> Authorization happens right inside the Apps Script tab in your browser!

1. In the Apps Script toolbar at the top, find the function dropdown (it currently says `doPost` or `testEmail`).
2. Select **`testEmail`** from the dropdown.
3. Click the **`Run`** button (the play ▶ icon next to it).
4. Google will immediately pop up an **"Authorization required"** window:
   - Click **Review permissions** (or **Authorize access**).
   - Select your Google Account (**`belhekarsakshi@gmail.com`**).
   - When you see *"Google hasn't verified this app"*, click the small text at the bottom that says **Advanced**.
   - Click **Go to Untitled project (unsafe)** (this is 100% safe because it is your own code).
   - Click **Allow**.
5. The script will execute! Check your inbox at **`belhekarsakshi@gmail.com`**: you will see the test confirmation email immediately.

---

## Step 3: Deploy as a Web App

1. In the top-right corner, click the blue **Deploy** button > **New deployment**.
2. Click the gear icon next to *Select type* and select **Web app**.
3. Fill in the deployment details:
   - **Description:** `Lavira Form Submissions`
   - **Execute as:** **`Me (your email address)`** *(Important!)*
   - **Who has access:** **`Anyone`** *(Important! This allows the website form to submit without requiring users to log into Google)*
4. Click **Deploy**.
5. Google will ask you to **Authorize access**:
   - Click **Authorize access**.
   - Select your Google account (`belhekarsakshi@gmail.com`).
   - If you see *"Google hasn't verified this app"*, click **Advanced** (bottom left), then click **Go to Untitled project (unsafe)**.
   - Click **Allow**.
6. Google will provide your **Web App URL**. It looks like this:
   ```
   https://script.google.com/macros/s/AKfycbx.../exec
   ```
7. Click **Copy** to copy this URL.

---

## Step 4: Add the URL to your Website

Open `js/siteContent.js` and paste your copied URL into `googleScriptUrl`:

```javascript
// In js/siteContent.js:
googleScriptUrl: "https://script.google.com/macros/s/AKfycbx.../exec",
```

You can also paste it in your `.env` file if running Node.js:
```env
GOOGLE_SCRIPT_URL=https://script.google.com/macros/s/AKfycbx.../exec
```

---

## Step 5: Test It!

1. Open your website (`index.html` or `http://localhost:8080`).
2. Submit any enquiry (Travel Package, Gift Card, or Hero form).
3. Check your **Google Sheet**: A new row will appear in real time under the tab `Enquiries`!
4. Check your inbox at **`belhekarsakshi@gmail.com`**: The email alert will be waiting with all customer details and WhatsApp links.

