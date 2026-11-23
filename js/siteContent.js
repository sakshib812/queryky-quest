/**
 * Lavira - Site Content & Configuration
 * Single Source of Truth for brand constants, copy, roles, FAQs and placeholders.
 */

(function () {
  'use strict';

  var BRAND = "Lavira";

  var content = {
    brand: {
      name: BRAND,
      tagline: "Payments, travel & gifting for retailers & partners",
      descriptor: "Payments · Travel · Gifting",
      metaTitle: "Lavira | Payments, Travel & Gifting for Retailers & Partners",
      metaDescription: "Lavira helps retailers, travel agents and local businesses offer recharges, bill payments, holiday packages and gift cards, all from one simple platform."
    },

    contact: {
      phone: "[PHONE]",
      publicEmail: "[PUBLIC_EMAIL]",
      address: "[ADDRESS]"
    },

    // Google Apps Script Webhook URL for serverless mail & Google Sheets logging.
    // Follow google-script/SETUP_GUIDE.md to deploy your web app and paste the URL here:
    googleScriptUrl: "https://script.google.com/macros/s/AKfycbw2iJbovCidtyxjEsf_C1zc9BXC-TJ7-v1h182PfrFI-z2lKy6mxgst2CHYw9px2fHU/exec",

    placeholders: {
      phone: "[PHONE]",
      publicEmail: "[PUBLIC_EMAIL]",
      address: "[ADDRESS]",
      salesTeam: ["Anand Verma", "Priya Nair", "Rohit Sen", "Kavita Rao"], // [CONFIRM names]
      whitelabelButtonLabel: "Enquire as Whitelabel",
      activationTime: "1 to 2 working days after verification [CONFIRM]",
      gstRequirement: "GST registration (if applicable) [CONFIRM per role]",
      travelCancellation: "Cancellation and refund terms are shared with each quote [CONFIRM]",
      giftCardRefund: "Once issued, gift cards are non-refundable except where required by law [CONFIRM]",
      giftCardDelivery: "Digital delivery via email or SMS within minutes [CONFIRM]",
      bulkGiftingTerms: "Custom branding and volume pricing available for orders over ₹50,000 [CONFIRM]",
      visaAssistance: "Visa assistance available on request. Fee extra. [CONFIRM]"
    },

    // Hero Section Copy
    hero: {
      eyebrow: "PAYMENTS · TRAVEL · GIFTING",
      heading: "One partner for every payment, trip and gift.",
      text: "Lavira helps retailers, travel agents and local businesses offer recharges, bill payments, holiday packages and gift cards, all from one simple platform.",
      ctaPrimary: "Explore Services",
      ctaSecondary: "Plan a Trip",
      ctaTertiary: "Become a Partner",
      trustChips: [
        { label: "Bills & recharges", icon: "zap" },
        { label: "Holiday packages", icon: "palmtree" },
        { label: "Gift cards", icon: "gift" }
      ],
      formHeading: "Talk to our team",
      formSubtext: "Tell us what you need and we'll call you back."
    },

    // Services Section Copy
    services: {
      eyebrow: "OUR SERVICES",
      title: "Everything your counter can offer",
      subtitle: "From everyday bills to dream holidays and thoughtful gifts."
    },

    // Bill Payments Section Copy
    billPayments: {
      eyebrow: "BILL PAYMENTS",
      heading: "Every everyday bill, one friendly counter",
      paragraph: "Let customers pay their utility and municipal dues right at your shop. Fetch bill details in real time, process instant settlements, and provide immediate digital confirmation.",
      bullets: [
        "Fetch verified consumer bill details before collecting payment",
        "Instant settlement notifications and printable transaction slips",
        "Funded securely from your unified Lavira working wallet"
      ],
      ctaLabel: "Start Collecting Payments",
      tiles: [
        { id: "electricity", label: "Electricity", icon: "zap", row: 0, col: 0 },
        { id: "water", label: "Water", icon: "droplets", row: 0, col: 1 },
        { id: "gas", label: "Piped Gas", icon: "flame", row: 0, col: 2 },
        { id: "lpg-gas", label: "LPG Cylinder", icon: "cylinder", row: 0, col: 3 },
        { id: "mobile-prepaid", label: "Mobile Prepaid", icon: "smartphone", row: 1, col: 0 },
        { id: "mobile-postpaid", label: "Mobile Postpaid", icon: "smartphone-nfc", row: 1, col: 1 },
        { id: "dth", label: "DTH Connection", icon: "tv", row: 1, col: 2 },
        { id: "cable-tv", label: "Cable TV", icon: "tv-minimal", row: 1, col: 3 },
        { id: "broadband", label: "Broadband", icon: "wifi", row: 2, col: 0 },
        { id: "landline-postpaid", label: "Landline Bill", icon: "phone", row: 2, col: 1 },
        { id: "fastag", label: "FASTag Toll", icon: "car", row: 2, col: 2 },
        { id: "municipal-taxes", label: "Municipal Tax", icon: "landmark", row: 2, col: 3 },
        { id: "municipal-services", label: "Civic Services", icon: "building-2", row: 3, col: 0 },
        { id: "education-fees", label: "College Fees", icon: "graduation-cap", row: 3, col: 1 },
        { id: "school-fees", label: "School Fees", icon: "school", row: 3, col: 2 },
        { id: "life-insurance", label: "Life Insurance", icon: "heart-pulse", row: 3, col: 3 },
        { id: "health-insurance", label: "Health Cover", icon: "stethoscope", row: 4, col: 0 },
        { id: "general-insurance", label: "General Policy", icon: "shield-check", row: 4, col: 1 },
        { id: "insurance-renewals", label: "Policy Renewals", icon: "refresh-cw", row: 4, col: 2 },
        { id: "wallet-topup", label: "Wallet Top-up", icon: "wallet", row: 4, col: 3 }
      ]
    },

    // Travel Teaser Copy
    travelTeaser: {
      eyebrow: "TRAVEL",
      heading: "Holidays your customers will remember",
      subtitle: "Browse domestic and international packages and send an enquiry in seconds.",
      ctaLabel: "View all packages"
    },

    // Gift Card Teaser Copy
    giftCardTeaser: {
      eyebrow: "GIFTING",
      heading: "A gift for every occasion",
      subtitle: "Choose from cards across shopping, dining, travel and more.",
      ctaLabel: "View all gift cards"
    },

    // Why Choose Us Section (Bento Grid)
    whyUs: {
      eyebrow: "WHY LAVIRA",
      title: "Simple tools that help your business grow",
      subtitle: "Deliver more to your local community and grow your counter earnings without operational hassle.",
      tiles: [
        {
          id: "layers",
          icon: "layers",
          title: "Many Services, One Unified Platform",
          desc: "Offer mobile recharges, utility bill payments, curated holiday travel packages, and digital gift cards through a single clean dashboard.",
          isLarge: true
        },
        {
          id: "commission",
          icon: "badge-percent",
          title: "Transparent Commission on Every Transaction",
          desc: "Boost your retail revenue with upfront commission slabs, instant wallet credits on successful operations, and zero hidden deductions.",
          isLarge: true
        },
        {
          id: "wallet",
          icon: "wallet",
          title: "Single Wallet Simplicity",
          desc: "Top up your business balance through instant UPI or bank transfer to power every service seamlessly without multiple lock-ins."
        },
        {
          id: "onboarding",
          icon: "file-check",
          title: "Paperless Digital Onboarding",
          desc: "Complete your partner verification online with prompt KYC guidance and start serving customers within 1 to 2 business days."
        },
        {
          id: "reports",
          icon: "bar-chart-3",
          title: "Real-Time Business Reports",
          desc: "Track transaction status, sales volume, customer inquiries, and earned commissions with instant downloadable summaries."
        },
        {
          id: "support",
          icon: "headset",
          title: "Dedicated Partner Desk",
          desc: "Get prompt human assistance for operational queries, reconciliation checks, and booking support from our specialized desk."
        }
      ]
    },

    // Roles & Hierarchy Section
    roles: {
      eyebrow: "PARTNER NETWORK",
      title: "Find your place in the network",
      subtitle: "Our ecosystem offers transparent tiers with distinct operational tools, territory options, and earnings potential.",
      footnote: "Role availability may vary by district. Reach out to our partner acquisition team to explore open territories.",
      cards: [
        {
          id: "whitelabel",
          title: "Whitelabel Partner",
          tag: "Brand Owner",
          icon: "crown",
          description: "Deploy the complete fintech, travel, and gifting platform under your own proprietary brand and domain. Structure customized commission models for distributors and retailers across your territory.",
          bullets: [
            "Operate custom web portals under your enterprise brand",
            "Establish and govern master distributor, distributor and agent tiers",
            "Define custom margin schedules and commission payouts across services"
          ],
          ctaLabel: "Enquire as Whitelabel",
          interestValue: "Whitelabel partnership"
        },
        {
          id: "master-distributor",
          title: "Master Distributor",
          tag: "Regional Leader",
          icon: "network",
          description: "Build and oversee large distributor clusters across regional territories. Oversee working balance allocation and monitor consolidated transaction volumes.",
          bullets: [
            "Onboard and guide area distributors and high-volume retail agents",
            "Distribute operational liquidity and manage credit cycles smoothly",
            "Gain holistic visibility over regional counter volumes and override margins"
          ],
          ctaLabel: "Apply as Master Distributor",
          interestValue: "Become a Master Distributor"
        },
        {
          id: "distributor",
          title: "Area Distributor",
          tag: "Territory Builder",
          icon: "users",
          description: "Connect retail stores, internet kiosks, and travel desks in your locality to Lavira. Assist new retailers with setup and earn overriding margins on daily transactions.",
          bullets: [
            "Enroll local shopkeepers, agents, and boutique stores",
            "Provide ongoing operational assistance and credit distribution",
            "Earn perpetual commissions on all recharge, bill, travel and gift sales in your area"
          ],
          ctaLabel: "Apply as Distributor",
          interestValue: "Become a Distributor"
        },
        {
          id: "retailer",
          title: "Retailer / Agent",
          tag: "Counter Partner",
          icon: "store",
          description: "Turn your local shop into an all-in-one community hub for bill payments, mobile recharges, holiday package bookings, and gift vouchers.",
          bullets: [
            "Process mobile & DTH top-ups, FASTag recharges, and utility bills",
            "Offer holiday packages and gift cards to your customers",
            "Earn dependable commissions on every completed customer request"
          ],
          ctaLabel: "Apply as Retailer",
          interestValue: "Become a Retailer / Agent"
        }
      ]
    },

    // How We Work (Zigzag timeline)
    howItWorks: {
      eyebrow: "HOW IT WORKS",
      title: "From first hello to first sale",
      subtitle: "Four simple, guided milestones to launching your multi-service counter.",
      steps: [
        {
          number: "01",
          title: "Submit an Enquiry",
          text: "Share your business details and contact preferences through our quick form. A regional partnership manager connects with you directly."
        },
        {
          number: "02",
          title: "Digital Verification",
          text: "Upload standard business identity and address credentials securely. Our compliance team verifies your profile with minimal turnaround."
        },
        {
          number: "03",
          title: "Account Activation",
          text: "Receive authenticated credentials, fund your initial working balance, and enable payment, travel, and gift card capabilities."
        },
        {
          number: "04",
          title: "Serve & Earn",
          text: "Start catering to neighbourhood walk-ins and customers, tracking commissions and inquiries transparently in real time."
        }
      ],
      ctaLabel: "Request a Callback"
    },

    // Documents Checklist Section
    documents: {
      eyebrow: "ONBOARDING READY",
      title: "Keep these handy",
      subtitle: "Standard verification records required for seamless account activation.",
      items: [
        "Aadhaar card with linked active mobile number",
        "Permanent Account Number (PAN) card",
        "Recent passport-sized photograph",
        "Clear photograph of commercial storefront or office premises",
        "GST certificate (if registered and applicable) [CONFIRM per role]"
      ],
      tips: [
        "Ensure scans or photos are crisp, well-lit, and uncropped",
        "Name and date of birth must match consistently across documents",
        "Registered business address must align with operational premises"
      ],
      note: "Documentation prerequisites can vary slightly based on selected partner tier. Our representative will confirm exact checklist details."
    },

    // FAQ Section
    faq: {
      eyebrow: "GOT QUESTIONS?",
      title: "Questions, answered",
      subtitle: "Find answers to common queries regarding partner onboarding, payment handling, travel inquiries, and gift vouchers.",
      items: [
        {
          q: "Who is eligible to partner with Lavira?",
          a: "Retail shop owners, travel agents, digital service center operators, and regional business entrepreneurs can register as partner agents or distributors. Eligibility depends on basic document verification and local zone allocation. [CONFIRM]"
        },
        {
          q: "What services can I offer from my counter?",
          a: "You can process mobile and DTH recharges, settle electricity, water, gas, FASTag, broadband, and institutional fee dues, offer curated holiday tour packages, and distribute popular brand gift vouchers."
        },
        {
          q: "How are partner commissions structured and paid?",
          a: "Partners receive a commission on every successful bill and recharge transaction, credited straight into their working wallet. Distributor tiers also receive overriding commissions on network activity. Holiday package bookings and bulk gift vouchers earn attractive partner margins."
        },
        {
          q: "Is there any upfront joining or enrollment fee?",
          a: "There are no undisclosed application charges. Role-specific onboarding deposits or minimum wallet funding thresholds are shared openly upfront before you start. [CONFIRM]"
        },
        {
          q: "How do I top up my working wallet balance?",
          a: "You can add liquidity to your operational wallet through instant UPI handles, virtual accounts, IMPS/NEFT transfers, or cash-in arrangements with your assigned area distributor. [CONFIRM]"
        },
        {
          q: "How long does partner verification and activation take?",
          a: "Activation typically finishes within 1 to 2 business days after our compliance desk reviews your KYC documents. [CONFIRM]"
        },
        {
          q: "What is the procedure when a recharge or bill payment is interrupted?",
          a: "Pending and failed transactions are handled automatically according to our transparent Refund Policy, and our support desk is on hand to assist with tracking and reconciliations.",
          linkText: "Read our Refund Policy",
          linkUrl: "#/refund-policy"
        },
        {
          q: "Can a retail agent expand into an area distributor later?",
          a: "Yes. High-performing retailers with consistent transaction momentum and local network relationships can be elevated to area distributors. [CONFIRM]"
        },
        {
          q: "How do I enquire about a holiday package?",
          a: "Open any package, press Enquire Now and share your travel plans. Our team will contact you with a tailored quote."
        },
        {
          q: "Can a package be customised?",
          a: "Yes. Tell us your dates and group size and we will adjust hotels, activities and the itinerary where possible."
        },
        {
          q: "Are flights and visas included?",
          a: "Each package lists its inclusions and exclusions. Flights and visas are usually extra unless stated. [CONFIRM]"
        },
        {
          q: "How do I order gift cards?",
          a: "Pick a card and send us a short enquiry with the amount and quantity. We'll confirm availability and pricing. [CONFIRM delivery method]"
        },
        {
          q: "Do you offer bulk or corporate gifting?",
          a: "Yes, share your requirement and we'll get back to you with options. [CONFIRM]"
        }
      ]
    },

    // Partner Ticker / Marquee
    partnerTicker: {
      row1: {
        label: "WHO CAN PARTNER WITH US",
        chips: [
          "Travel Agents",
          "Tour Operators",
          "Gift Shops",
          "Corporate Buyers",
          "Retail Shopkeepers",
          "Kirana & General Stores",
          "Mobile Stores",
          "Cyber Cafes",
          "Common Service Centres",
          "Stationery Stores",
          "Pharmacy Outlets",
          "Local Entrepreneurs"
        ]
      },
      row2: {
        label: "SERVICES YOU CAN OFFER YOUR CUSTOMERS",
        chips: [
          "Holiday Packages",
          "Gift Cards",
          "Mobile Recharge",
          "DTH Recharge",
          "Electricity Bills",
          "Broadband Bills",
          "FASTag Tolls",
          "Piped Gas & LPG",
          "Water Dues",
          "School & College Fees",
          "Insurance Premiums"
        ]
      }
    },

    // Stats Panel (Values computed dynamically or from constants)
    stats: {
      items: [
        {
          id: "core-services",
          icon: "layers",
          number: 10,
          suffix: "",
          label: "Core services",
          text: "Payments, utility bills, holiday packages, gift cards & partner support."
        },
        {
          id: "bill-types",
          icon: "receipt",
          number: 20,
          suffix: "+",
          label: "Bill & recharge types",
          text: "Power, water, gas, telecom, FASTag, education fees & policies."
        },
        {
          id: "holiday-packages",
          icon: "palmtree",
          number: 10,
          suffix: "",
          label: "Holiday packages listed",
          text: "Curated holiday itineraries."
        },
        {
          id: "gift-categories",
          icon: "gift",
          number: 4,
          suffix: "",
          label: "Gift card categories",
          text: "E-commerce, travel, food & hot deals."
        }
      ]
    },

    // Service Orbit chips
    serviceOrbit: {
      innerRing: [
        { name: "Mobile Recharge", icon: "smartphone" },
        { name: "Bill Payments", icon: "receipt" },
        { name: "Travel Packages", icon: "plane" },
        { name: "Gift Cards", icon: "gift" }
      ],
      outerRing: [
        { name: "DTH", icon: "tv" },
        { name: "Electricity", icon: "zap" },
        { name: "FASTag", icon: "car" },
        { name: "Gas & Water", icon: "droplets" },
        { name: "Insurance", icon: "shield-check" },
        { name: "Holiday Packages", icon: "palmtree" },
        { name: "Broadband", icon: "wifi" }
      ]
    },

    // Final CTA Band
    finalCta: {
      heading: "Ready to grow with Lavira?",
      text: "Share a few details and our team will get back to you soon.",
      ctaLabel: "Request a Callback"
    },

    corporateAddress: {
      label: "REGISTERED OFFICE",
      company: BRAND,
      full: "[ADDRESS]"
    }
  };

  // Expose globally and as AngularJS constant
  if (typeof window !== 'undefined') {
    window.SITE_CONTENT = content;
    window.BRAND = BRAND;
  }
  if (typeof angular !== 'undefined') {
    try {
      angular.module('paisaraApp').constant('SITE_CONTENT', content);
      angular.module('paisaraApp').constant('BRAND', BRAND);
    } catch (e) {
      // module attaches when loaded
    }
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = content;
  }
})();
