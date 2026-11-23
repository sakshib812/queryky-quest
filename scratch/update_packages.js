const fs = require('fs');

const routeData = {
  'pkg-kashmir': {
    route: [{ city: 'Srinagar', nights: 2 }, { city: 'Gulmarg', nights: 1 }, { city: 'Pahalgam', nights: 2 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-goa': {
    route: [{ city: 'North Goa', nights: 2 }, { city: 'South Goa', nights: 1 }],
    hotelStars: 3,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-kerala': {
    route: [{ city: 'Munnar', nights: 2 }, { city: 'Thekkady', nights: 1 }, { city: 'Alleppey', nights: 1 }, { city: 'Kochi', nights: 1 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-rajasthan': {
    route: [{ city: 'Jaipur', nights: 2 }, { city: 'Jodhpur', nights: 1 }, { city: 'Udaipur', nights: 3 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-himachal': {
    route: [{ city: 'Shimla', nights: 2 }, { city: 'Manali', nights: 3 }],
    hotelStars: 3,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-andaman': {
    route: [{ city: 'Port Blair', nights: 2 }, { city: 'Havelock', nights: 3 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: false }
  },
  'pkg-dubai': {
    route: [{ city: 'Dubai', nights: 3 }, { city: 'Abu Dhabi', nights: 1 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  },
  'pkg-bali': {
    route: [{ city: 'Ubud', nights: 3 }, { city: 'Seminyak', nights: 2 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  },
  'pkg-thailand': {
    route: [{ city: 'Pattaya', nights: 2 }, { city: 'Bangkok', nights: 3 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  },
  'pkg-singapore-malaysia': {
    route: [{ city: 'Singapore', nights: 3 }, { city: 'Kuala Lumpur', nights: 2 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  },
  'pkg-maldives': {
    route: [{ city: 'Beach Villa', nights: 2 }, { city: 'Water Villa', nights: 1 }],
    hotelStars: 5,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  },
  'pkg-europe': {
    route: [{ city: 'Interlaken', nights: 2 }, { city: 'Lucerne', nights: 2 }, { city: 'Paris', nights: 3 }],
    hotelStars: 4,
    inclusionFlags: { hotel: true, meals: true, transfers: true, sightseeing: true, flights: false, visa: true }
  }
};

let content = fs.readFileSync('data/travelPackages.js', 'utf8');

for (const [id, extra] of Object.entries(routeData)) {
  const idRegex = new RegExp('(id:\\s*"' + id + '"[\\s\\S]*?)(featured:\\s*(?:true|false))');
  if (!idRegex.test(content)) {
    console.error('Failed to match ID:', id);
    process.exit(1);
  }
  const extraStr = 'route: ' + JSON.stringify(extra.route) + ',\n      hotelStars: ' + extra.hotelStars + ',\n      inclusionFlags: ' + JSON.stringify(extra.inclusionFlags) + ',\n      ';
  content = content.replace(idRegex, '$1' + extraStr + '$2');
}

fs.writeFileSync('data/travelPackages.js', content, 'utf8');
console.log('Successfully updated data/travelPackages.js');

const loaded = require('../data/travelPackages.js');
console.log('Loaded packages count:', loaded.length);
console.log('Sample package route & stars:', loaded[0].title, loaded[0].route, loaded[0].hotelStars, loaded[0].inclusionFlags);

