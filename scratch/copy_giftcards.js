const fs = require('fs');
const path = require('path');

const srcDir = 'offers.myhubble.money-assets/images';
const destDir = 'giftcards';

if (!fs.existsSync(destDir)) {
  fs.mkdirSync(destDir, { recursive: true });
}

// Map of 10 brands to their source files in offers.myhubble.money-assets/images
const assetMap = {
  'amazon': {
    artwork: 'active-179.webp', // Amazon Pay Gift Card
    logo: 'active-204.webp'     // Amazon shopping voucher logo
  },
  'flipkart': {
    artwork: 'active-180.webp', // Flipkart Gift Card
    logo: null
  },
  'blinkit': {
    artwork: null, // Missing in asset folder -> placeholder
    logo: null
  },
  'swiggy-instamart': {
    artwork: 'active-82.webp', // Swiggy
    logo: null
  },
  'redbus': {
    artwork: 'active-29.webp',  // RedBus scenic road artwork
    logo: 'active-251.webp'     // RedBus bus logo
  },
  'uber': {
    artwork: 'active-105.webp', // Uber car artwork
    logo: null
  },
  'cleartrip': {
    artwork: 'active-4.webp',   // Cleartrip family luggage travel artwork
    logo: 'active-208.webp'     // Cleartrip logo
  },
  'zomato': {
    artwork: 'active-233.webp', // Zomato gift card ribbon artwork
    logo: 'active-232.webp'     // Zomato logo
  },
  'ikea': {
    artwork: 'active-211.webp', // IKEA gift card ribbon artwork
    logo: 'active-210.webp'     // IKEA logo
  },
  'starbucks': {
    artwork: 'active-80.webp',  // Starbucks frappe artwork
    logo: null
  }
};

const report = [];

for (const [slug, item] of Object.entries(assetMap)) {
  if (item.artwork) {
    const srcPath = path.join(srcDir, item.artwork);
    const destPath = path.join(destDir, `${slug}.webp`);
    fs.copyFileSync(srcPath, destPath);
    report.push({ brand: slug, type: 'artwork', src: srcPath, dest: destPath });
  } else {
    report.push({ brand: slug, type: 'artwork', src: 'MISSING', dest: 'PLACEHOLDER' });
  }

  if (item.logo) {
    const srcPath = path.join(srcDir, item.logo);
    const destPath = path.join(destDir, `${slug}-logo.webp`);
    fs.copyFileSync(srcPath, destPath);
    report.push({ brand: slug, type: 'logo', src: srcPath, dest: destPath });
  }
}

console.log('--- ASSET COPY REPORT ---');
console.table(report);

