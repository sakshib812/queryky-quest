import os
import glob
from playwright.sync_api import sync_playwright

files = sorted(
    [f for f in os.listdir("offers.myhubble.money-assets/images") if f.startswith("active-") and f.endswith(".webp")],
    key=lambda x: int(x.replace("active-", "").replace(".webp", ""))
)

print(f"Total active images: {len(files)}")

# Create contact sheet HTML
html_content = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body { font-family: sans-serif; background: #222; color: #fff; padding: 20px; }
  .grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px; }
  .item { background: #333; border-radius: 8px; padding: 8px; text-align: center; }
  img { max-width: 100%; height: 90px; object-fit: contain; background: #fff; border-radius: 4px; }
  .name { font-size: 13px; font-weight: bold; margin-top: 6px; color: #ffeb3b; }
</style>
</head>
<body>
"""

# Let's break into batches of 48 images
batches = [files[i:i + 48] for i in range(0, len(files), 48)]

for b_idx, batch in enumerate(batches):
    batch_html = html_content + f"<h2>Batch {b_idx + 1} (Images {b_idx*48 + 1} - {b_idx*48 + len(batch)})</h2><div class='grid'>"
    for f in batch:
        abs_path = os.path.abspath(os.path.join("offers.myhubble.money-assets/images", f)).replace("\\", "/")
        batch_html += f"<div class='item'><img src='file:///{abs_path}'><div class='name'>{f}</div></div>"
    batch_html += "</div></body></html>"
    
    with open(f"scratch/contact_batch_{b_idx+1}.html", "w", encoding="utf-8") as out:
        out.write(batch_html)

print(f"Generated {len(batches)} batches.")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 1200})
    for b_idx in range(len(batches)):
        fpath = os.path.abspath(f"scratch/contact_batch_{b_idx+1}.html").replace("\\", "/")
        page.goto(f"file:///{fpath}")
        page.screenshot(path=f"scratch/contact_batch_{b_idx+1}.png", full_page=True)
        print(f"Captured scratch/contact_batch_{b_idx+1}.png")
    browser.close()

