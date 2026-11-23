import asyncio
import os
from playwright.async_api import async_playwright

output_dir = r"C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\hero_visual_after"
os.makedirs(output_dir, exist_ok=True)

viewports = [
    {"name": "360px", "width": 360, "height": 800},
    {"name": "768px", "width": 768, "height": 1024},
    {"name": "1280px", "width": 1280, "height": 800},
    {"name": "1536px", "width": 1536, "height": 900},
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        
        for vp in viewports:
            page = await browser.new_page(viewport={"width": vp["width"], "height": vp["height"]})
            
            # Listen to console errors
            page.on("console", lambda msg: print(f"Browser console [{msg.type}]: {msg.text}") if msg.type == "error" else None)
            page.on("pageerror", lambda err: print(f"Browser pageerror: {err}"))
            
            print(f"Loading page at {vp['name']}...")
            await page.goto("http://localhost:8080/#/", wait_until="domcontentloaded")
            await page.wait_for_timeout(1500)
            
            hero_el = await page.query_selector("#hero")
            if hero_el:
                shot_path = os.path.join(output_dir, f"hero_after_{vp['name']}.png")
                await hero_el.screenshot(path=shot_path)
                print(f"Captured: {shot_path}")
            else:
                print(f"ERROR: #hero not found at {vp['name']}")
                
            if vp["width"] == 1280:
                contact_el = await page.query_selector("#contact")
                if contact_el:
                    contact_path = os.path.join(output_dir, "contact_section_1280px.png")
                    await contact_el.screenshot(path=contact_path)
                    print(f"Captured contact section: {contact_path}")
                
                # Test click on "Talk to us" button to verify smooth scroll and glow pulse
                talk_btn = await page.query_selector("header a[href='#contact']")
                if talk_btn:
                    print("Clicking Talk to us button...")
                    await talk_btn.click()
                    await page.wait_for_timeout(800)
                    glow_shot = os.path.join(output_dir, "contact_after_scroll_glow.png")
                    await contact_el.screenshot(path=glow_shot)
                    print(f"Captured scroll to contact with glow: {glow_shot}")
            
            await page.close()
            
        await browser.close()
        print("All after screenshots captured successfully!")

if __name__ == "__main__":
    asyncio.run(main())

