/**
 * Lavira - Travel Packages Data
 * 5 destinations with exactly 2 packages each (10 packages total)
 * High-quality destination photography in public/travel/
 * Bali Honeymoon uses neutral placeholder (no second asset exists)
 */

(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.LaviraData = root.LaviraData || {};
    var data = factory();
    root.LaviraData.travelPackages = data.packages;
    root.LaviraData.travelDestinations = data.destinations;
  }
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var destinations = [
    {
      id: "dubai",
      name: "Dubai",
      tagline: "Skyline, desert and shopping",
      packages: [
        {
          id: "dubai-city-desert",
          slug: "dubai-city-desert",
          title: "Dubai City & Desert",
          destination: "Dubai",
          duration: "4 Nights / 5 Days",
          description: "Skyline views, a dhow cruise dinner and an evening desert safari.",
          image: "public/travel/dubai-city-desert.jpg",
          focalPoint: "50% 15%",
          accent: "#6D4FC9",
          alt: "Dubai City & Desert"
        },
        {
          id: "dubai-abu-dhabi",
          slug: "dubai-abu-dhabi",
          title: "Dubai & Abu Dhabi Explorer",
          destination: "Dubai",
          duration: "5 Nights / 6 Days",
          description: "City highlights in Dubai plus a day trip to Abu Dhabi's grand mosque.",
          image: "public/travel/dubai-abu-dhabi.jpg",
          focalPoint: "50% 40%",
          accent: "#5336A8",
          alt: "Dubai & Abu Dhabi Explorer"
        }
      ]
    },
    {
      id: "thailand",
      name: "Thailand",
      tagline: "Islands, beaches and city fun",
      packages: [
        {
          id: "bangkok-pattaya",
          slug: "bangkok-pattaya",
          title: "Bangkok & Pattaya Fun",
          destination: "Thailand",
          duration: "5 Nights / 6 Days",
          description: "Temples and markets in Bangkok, beaches and shows in Pattaya.",
          image: "public/travel/bangkok-pattaya.jpg",
          focalPoint: "50% 20%",
          accent: "#6D4FC9",
          alt: "Bangkok & Pattaya Fun"
        },
        {
          id: "phuket-krabi",
          slug: "phuket-krabi",
          title: "Phuket & Krabi Island Escape",
          destination: "Thailand",
          duration: "5 Nights / 6 Days",
          description: "Island hopping, beaches and relaxed resort days on the Andaman coast.",
          image: "public/travel/phuket-krabi.jpg",
          focalPoint: "50% 45%",
          accent: "#8A6FE0",
          alt: "Phuket & Krabi Island Escape"
        }
      ]
    },
    {
      id: "bali",
      name: "Bali",
      tagline: "Temples, beaches and island calm",
      packages: [
        {
          id: "bali-island-escape",
          slug: "bali-island-escape",
          title: "Bali Island Escape",
          destination: "Bali",
          duration: "5 Nights / 6 Days",
          description: "Temples, rice terraces and beach time across Ubud and Seminyak.",
          image: "public/travel/bali-island-escape.jpg",
          focalPoint: "50% 40%",
          accent: "#6D4FC9",
          alt: "Bali Island Escape"
        },
        {
          id: "bali-honeymoon",
          slug: "bali-honeymoon",
          title: "Bali Honeymoon Retreat",
          destination: "Bali",
          duration: "4 Nights / 5 Days",
          description: "Villa stays, sunset dinners and quiet island moments for two.",
          image: null,
          isPlaceholder: true,
          focalPoint: "50% 50%",
          accent: "#A890EE",
          alt: "Bali Honeymoon Retreat"
        }
      ]
    },
    {
      id: "kashmir",
      name: "Kashmir",
      tagline: "Lakes, valleys and snow-capped views",
      packages: [
        {
          id: "kashmir-paradise",
          slug: "kashmir-paradise",
          title: "Kashmir Paradise",
          destination: "Kashmir",
          duration: "5 Nights / 6 Days",
          description: "Dal Lake, Gulmarg meadows and the valleys of Pahalgam.",
          image: "public/travel/kashmir-paradise.jpg",
          focalPoint: "50% 35%",
          accent: "#5336A8",
          alt: "Kashmir Paradise"
        },
        {
          id: "srinagar-gulmarg",
          slug: "srinagar-gulmarg",
          title: "Srinagar & Gulmarg Short Break",
          destination: "Kashmir",
          duration: "3 Nights / 4 Days",
          description: "A short escape to houseboats, gardens and snow-view meadows.",
          image: "public/travel/srinagar-gulmarg.jpg",
          focalPoint: "50% 30%",
          accent: "#6D4FC9",
          alt: "Srinagar & Gulmarg Short Break"
        }
      ]
    },
    {
      id: "goa",
      name: "Goa",
      tagline: "Beaches, cafes and coastal charm",
      packages: [
        {
          id: "goa-beach-escape",
          slug: "goa-beach-escape",
          title: "Goa Beach Escape",
          destination: "Goa",
          duration: "3 Nights / 4 Days",
          description: "North and South Goa beaches, heritage forts and sunset spots.",
          image: "public/travel/goa-beach-escape.jpg",
          focalPoint: "50% 40%",
          accent: "#6D4FC9",
          alt: "Goa Beach Escape"
        },
        {
          id: "goa-family",
          slug: "goa-family",
          title: "Goa Family Holiday",
          destination: "Goa",
          duration: "4 Nights / 5 Days",
          description: "Easy-paced sightseeing, beach days and family-friendly stays.",
          image: "public/travel/goa-family.jpg",
          focalPoint: "50% 30%",
          accent: "#5336A8",
          alt: "Goa Family Holiday"
        }
      ]
    }
  ];

  var flatPackages = [];
  destinations.forEach(function (d) {
    d.packages.forEach(function (p) {
      flatPackages.push(p);
    });
  });

  flatPackages.destinations = destinations;
  flatPackages.packages = flatPackages;

  return flatPackages;
}));
