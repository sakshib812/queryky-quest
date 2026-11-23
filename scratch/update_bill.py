import re

with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

old_bill = '''<section id="bill-payments" class="bill-payments-section" aria-labelledby="bill-heading">
  <div class="container relative-z">
    <div class="bill-payments-layout">
      <!-- Left Content -->
      <div class="bill-left-col">
        <span class="section-eyebrow">BILL PAYMENTS</span>
        <h2 id="bill-heading" class="section-title">Every everyday bill, one friendly counter</h2>
        <p class="section-subtitle">
          Let customers pay their utility and municipal dues right at your shop. Fetch bill details in real time, process instant settlements, and provide immediate digital confirmation.
        </p>'''

new_bill = '''<section id="bill-payments" class="bill-payments-section" aria-labelledby="bill-heading">
  <div class="container relative-z">
    <div class="section-header text-center" style="margin-bottom: 40px;">
      <span class="section-eyebrow">BILL PAYMENTS</span>
      <h2 id="bill-heading" class="section-title">Every everyday bill, one friendly counter</h2>
      <p class="section-subtitle">
        Let customers pay their utility and municipal dues right at your shop. Fetch bill details in real time, process instant settlements, and provide immediate digital confirmation.
      </p>
    </div>
    <div class="bill-payments-layout">
      <!-- Left Content -->
      <div class="bill-left-col">'''

if old_bill in text:
    text = text.replace(old_bill, new_bill)
    with open('views/home.html', 'w', encoding='utf-8') as f:
        f.write(text)
    print('views/home.html bill-payments updated successfully!')
else:
    print('old_bill not found in views/home.html')

# Sync with index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

idx = re.sub(
    r'<script type="text/ng-template" id="views/home\.html">.*?</script>',
    '<script type="text/ng-template" id="views/home.html">\n' + text + '\n  </script>',
    idx,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx)
print('index.html re-synced!')

