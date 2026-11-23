import asyncio
import os
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8080"
SHOTS_DIR = r"C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\minimal_before"
os.makedirs(SHOTS_DIR, exist_ok=True)

VIEWPORTS = [
    (360, 740, "360px"),
    (768, 1024, "768px"),
    (1280, 800, "1280px"),
    (1536, 960, "1536px")
]

PAGES = [
    ("/#/travel", "travel"),
    ("/#/gift-cards", "giftcards"),
    ("/#/gift-cards/amazon", "giftcard_amazon")
]

async def capture():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for w, h, vp_label in VIEWPORTS:
            context = await browser.new_context(viewport={"width": w, "height": h})
            page = await context.new_page()
            for route, name in PAGES:
                url = f"{BASE_URL}{route}"
                print(f"Navigating to {url} at {vp_label}...")
                await page.goto(url, wait_until="networkidle")
                await page.wait_for_timeout(600)
                out_path = os.path.join(SHOTS_DIR, f"{name}_{vp_label}.png")
                await page.screenshot(path=out_path)
                print(f"Saved: {out_path}")
            await context.close()
        await browser.close()
    print("ALL BEFORE SCREENSHOTS CAPTURED.")

if __name__ == "__main__":
    asyncio.run(capture())

