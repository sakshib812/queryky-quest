import os
import time
from playwright.sync_api import sync_playwright

VIEWPORTS = [
    {"name": "360", "width": 360, "height": 800},
    {"name": "768", "width": 768, "height": 1024},
    {"name": "1280", "width": 1280, "height": 900},
    {"name": "1536", "width": 1536, "height": 960},
]

PAGES = [
    {"name": "home", "url": "http://localhost:8080/#/"},
    {"name": "travel", "url": "http://localhost:8080/#/travel"},
    {"name": "travel_detail", "url": "http://localhost:8080/#/travel/kashmir-paradise"},
    {"name": "gift_cards", "url": "http://localhost:8080/#/gift-cards"},
    {"name": "contact", "url": "http://localhost:8080/#/contact"},
    {"name": "privacy", "url": "http://localhost:8080/#/privacy-policy"}
]

SECTIONS = [
    {"name": "hero", "selector": "#hero"},
    {"name": "ticker", "selector": ".partner-ticker-section"},
    {"name": "services", "selector": "#services"},
    {"name": "bill_categories", "selector": "#bill-categories"},
    {"name": "why_us", "selector": "#why-us"},
    {"name": "roles", "selector": "#roles"},
    {"name": "how_we_work", "selector": "#how-we-work"},
    {"name": "stats", "selector": "#stats"},
    {"name": "faq", "selector": "#faq"},
    {"name": "contact_section", "selector": "#contact"},
    {"name": "footer", "selector": ".site-footer"}
]

def run():
    out_dir = "scratch/screenshots/before"
    os.makedirs(out_dir, exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        
        for vp in VIEWPORTS:
            print(f"=== Capturing Viewport {vp['name']} ({vp['width']}x{vp['height']}) ===")
            context = browser.new_context(viewport={"width": vp["width"], "height": vp["height"]})
            page = context.new_page()
            
            console_errors = []
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
            
            for pg in PAGES:
                print(f"Loading {pg['name']} at {vp['name']}...")
                page.goto(pg["url"], wait_until="networkidle")
                time.sleep(1.0)
                
                # Full page screenshot
                fp_path = os.path.join(out_dir, f"{pg['name']}_{vp['name']}_full.png")
                page.screenshot(path=fp_path, full_page=True)
                print(f"Saved {fp_path}")
                
                # If home page, also capture individual sections
                if pg["name"] == "home":
                    for sec in SECTIONS:
                        elem = page.locator(sec["selector"]).first
                        if elem.count() > 0:
                            try:
                                sec_path = os.path.join(out_dir, f"home_{sec['name']}_{vp['name']}.png")
                                elem.screenshot(path=sec_path)
                                print(f"Saved section {sec['name']}")
                            except Exception as e:
                                print(f"Could not screenshot section {sec['name']}: {e}")
            
            context.close()
        browser.close()
    print("Done capturing before screenshots!")

if __name__ == "__main__":
    run()

