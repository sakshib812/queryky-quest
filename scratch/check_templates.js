const fs = require('fs');

const html = fs.readFileSync('index.html', 'utf8');
const regex = /<script\s+type=["']text\/ng-template["']\s+id=["']([^"']+)["']/g;
let m;
const templates = [];
while ((m = regex.exec(html)) !== null) {
  templates.push(m[1]);
}
console.log('Templates in index.html:', templates);

