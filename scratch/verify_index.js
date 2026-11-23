const fs = require('fs');
const content = fs.readFileSync('index.html', 'utf8');
console.log('Has travel dropdown:', content.includes('isTravelDropdownOpen'));
console.log('Has travel-detail template:', content.includes('views/travel-detail.html'));
console.log('Has gift-card-detail template:', content.includes('views/gift-card-detail.html'));
console.log('Has shared modal backdrop:', content.includes('class="shared-modal-backdrop"'));

