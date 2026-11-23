const fs = require('fs');

let index = fs.readFileSync('index.html', 'utf8');

// 1. Sync views/travel.html
const travelHtml = fs.readFileSync('views/travel.html', 'utf8');
const travelStartTag = '<script type="text/ng-template" id="views/travel.html">';
const travelDetailStartTag = '<script type="text/ng-template" id="views/travel-detail.html">';

const tIdx = index.indexOf(travelStartTag);
const tdIdx = index.indexOf(travelDetailStartTag, tIdx);
const travelEndIdx = index.lastIndexOf('</script>', tdIdx);

index = index.slice(0, tIdx) + travelStartTag + '\n' + travelHtml + '\n' + index.slice(travelEndIdx);

// 2. Sync views/home.html
const homeHtml = fs.readFileSync('views/home.html', 'utf8');
const homeStartTag = '<script type="text/ng-template" id="views/home.html">';
const hIdx = index.indexOf(homeStartTag);
const tIdxAfter = index.indexOf(travelStartTag, hIdx);
const homeEndIdx = index.lastIndexOf('</script>', tIdxAfter);

index = index.slice(0, hIdx) + homeStartTag + '\n' + homeHtml + '\n' + index.slice(homeEndIdx);

// 3. Sync views/travel-detail.html
const travelDetailHtml = fs.readFileSync('views/travel-detail.html', 'utf8');
const giftCardsStartTag = '<script type="text/ng-template" id="views/gift-cards.html">';
const tdIdxAfter = index.indexOf(travelDetailStartTag);
const gcIdx = index.indexOf(giftCardsStartTag, tdIdxAfter);
const tdEndIdx = index.lastIndexOf('</script>', gcIdx);

index = index.slice(0, tdIdxAfter) + travelDetailStartTag + '\n' + travelDetailHtml + '\n' + index.slice(tdEndIdx);

fs.writeFileSync('index.html', index, 'utf8');
console.log('Successfully synchronized all templates into index.html');
