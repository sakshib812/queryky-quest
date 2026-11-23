/**
 * Lavira - Gift Cards Data
 * 4 Categories with 10 brands
 * Clean 1:1 square artwork in public/giftcards/
 * Blinkit uses plain dashed fallback tile
 */

(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.LaviraData = root.LaviraData || {};
    root.LaviraData.giftCards = factory();
  }
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var categories = [
    { id: "e-commerce", slug: "e-commerce", title: "E-commerce" },
    { id: "travel", slug: "travel", title: "Travel" },
    { id: "food", slug: "food", title: "Food" },
    { id: "hot-deals", slug: "hot-deals", title: "Hot Deals" }
  ];

  var giftCards = [
    // 1. E-commerce
    {
      id: "amazon",
      slug: "amazon",
      name: "Amazon",
      category: "E-commerce",
      categorySlug: "e-commerce",
      image: "public/giftcards/amazon.webp",
      voucherImage: "public/giftcards/vouchers/amazon.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "flipkart",
      slug: "flipkart",
      name: "Flipkart",
      category: "E-commerce",
      categorySlug: "e-commerce",
      image: "public/giftcards/flipkart.webp",
      voucherImage: "public/giftcards/vouchers/flipkart.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "blinkit",
      slug: "blinkit",
      name: "Blinkit",
      category: "E-commerce",
      categorySlug: "e-commerce",
      image: null,
      voucherImage: "public/giftcards/vouchers/blinkit.webp",
      logo: null,
      isPlaceholder: true,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "swiggy-instamart",
      slug: "swiggy-instamart",
      name: "Swiggy Instamart",
      category: "E-commerce",
      categorySlug: "e-commerce",
      image: "public/giftcards/swiggy-instamart.webp",
      voucherImage: "public/giftcards/vouchers/swiggy-instamart.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },

    // 2. Travel
    {
      id: "redbus",
      slug: "redbus",
      name: "RedBus",
      category: "Travel",
      categorySlug: "travel",
      image: "public/giftcards/redbus.webp",
      voucherImage: "public/giftcards/vouchers/redbus.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "uber",
      slug: "uber",
      name: "Uber",
      category: "Travel",
      categorySlug: "travel",
      image: "public/giftcards/uber.webp",
      voucherImage: "public/giftcards/vouchers/uber.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "cleartrip",
      slug: "cleartrip",
      name: "Cleartrip",
      category: "Travel",
      categorySlug: "travel",
      image: "public/giftcards/cleartrip.webp",
      voucherImage: "public/giftcards/vouchers/cleartrip.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },

    // 3. Food
    {
      id: "zomato",
      slug: "zomato",
      name: "Zomato",
      category: "Food",
      categorySlug: "food",
      image: "public/giftcards/zomato.webp",
      voucherImage: "public/giftcards/vouchers/zomato.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },

    // 4. Hot Deals
    {
      id: "ikea",
      slug: "ikea",
      name: "IKEA",
      category: "Hot Deals",
      categorySlug: "hot-deals",
      image: "public/giftcards/ikea.webp",
      voucherImage: "public/giftcards/vouchers/ikea.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    },
    {
      id: "starbucks",
      slug: "starbucks",
      name: "Starbucks",
      category: "Hot Deals",
      categorySlug: "hot-deals",
      image: "public/giftcards/starbucks.webp",
      voucherImage: "public/giftcards/vouchers/starbucks.webp",
      logo: null,
      aspectRatio: 1.0,
      amounts: [1000, 2000, 5000, 10000]
    }
  ];

  giftCards.categories = categories;
  giftCards.getCategorySlug = function (catName) {
    if (!catName) return "all";
    var found = categories.find(function (c) {
      return c.title.toLowerCase() === catName.toLowerCase();
    });
    return found ? found.slug : "all";
  };

  return giftCards;
}));
