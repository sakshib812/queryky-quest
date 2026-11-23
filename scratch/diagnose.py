import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto("http://localhost:8080/#/", wait_until="networkidle")
    
    # 1. Inspect FAQ section DOM & visibility
    faq_data = page.evaluate("""() => {
        const faqSection = document.querySelector('#faq');
        const items = document.querySelectorAll('.faq-item, [ng-repeat*="faq"], .faq-accordion, .accordion-item');
        const rightCol = document.querySelector('.faq-accordion-col, .faq-right, .faq-accordion');
        return {
            faqFound: !!faqSection,
            faqInnerHtmlSnippet: faqSection ? faqSection.innerHTML.slice(0, 500) : '',
            itemsCount: items.length,
            itemsHtml: Array.from(items).map(i => ({
                tag: i.tagName,
                cls: i.className,
                display: window.getComputedStyle(i).display,
                visibility: window.getComputedStyle(i).visibility,
                opacity: window.getComputedStyle(i).opacity,
                text: i.innerText.slice(0, 50)
            })),
            rightColFound: !!rightCol,
            rightColStyle: rightCol ? {
                display: window.getComputedStyle(rightCol).display,
                width: window.getComputedStyle(rightCol).width,
                innerHTMLSnippet: rightCol.innerHTML.slice(0, 300)
            } : null
        };
    }""")
    print("=== FAQ DIAGNOSIS ===")
    print(json.dumps(faq_data, indent=2))
    
    # 2. Inspect Hero Mini Cards positioning & bounding boxes
    hero_data = page.evaluate("""() => {
        const hero = document.querySelector('#hero') || document.querySelector('.hero');
        const h1 = document.querySelector('h1');
        const p = document.querySelector('.hero-text') || document.querySelector('.hero-lead') || (h1 ? h1.nextElementSibling : null);
        const btns = document.querySelectorAll('.hero-cta a, .hero-cta button, .hero-actions a');
        const miniCards = document.querySelectorAll('.hero-mini-card, [class*="mini-card"], [class*="floating-card"]');
        const formCard = document.querySelector('.hero-form-card, .hero-form, .enquiry-card');
        
        const getBox = el => el ? el.getBoundingClientRect() : null;
        
        return {
            heroStyle: hero ? {
                position: window.getComputedStyle(hero).position,
                overflow: window.getComputedStyle(hero).overflow
            } : null,
            h1Box: getBox(h1),
            pBox: getBox(p),
            miniCards: Array.from(miniCards).map(mc => ({
                text: mc.innerText.trim(),
                box: getBox(mc),
                computed: {
                    position: window.getComputedStyle(mc).position,
                    top: window.getComputedStyle(mc).top,
                    left: window.getComputedStyle(mc).left,
                    transform: window.getComputedStyle(mc).transform,
                    zIndex: window.getComputedStyle(mc).zIndex
                }
            })),
            formCardBox: getBox(formCard)
        };
    }""")
    print("=== HERO MINI CARDS DIAGNOSIS ===")
    print(json.dumps(hero_data, indent=2))
    
    # 3. Inspect Navbar & Contact Link
    nav_data = page.evaluate("""() => {
        const nav = document.querySelector('.site-nav, .site-header, header');
        const links = document.querySelectorAll('.site-header a, .nav-link, nav a');
        const strayDots = document.querySelectorAll('.site-header-pill *:empty');
        return {
            links: Array.from(links).map(l => ({
                text: l.innerText.trim(),
                href: l.getAttribute('href'),
                cls: l.className
            })),
            pillHtml: document.querySelector('.site-header-pill') ? document.querySelector('.site-header-pill').innerHTML : ''
        };
    }""")
    print("=== NAVBAR DIAGNOSIS ===")
    print(json.dumps(nav_data, indent=2))
    
    # 4. Inspect Hero Form elements and labels
    form_data = page.evaluate("""() => {
        const form = document.querySelector('.hero-form-card form, #hero form, .enquiry-form');
        if (!form) return { error: 'No form found' };
        const inputs = form.querySelectorAll('input, select, textarea');
        const labels = form.querySelectorAll('label');
        return {
            inputsCount: inputs.length,
            labelsCount: labels.length,
            labels: Array.from(labels).map(lbl => ({
                text: lbl.innerText.trim(),
                for: lbl.getAttribute('for'),
                pos: window.getComputedStyle(lbl).position,
                top: window.getComputedStyle(lbl).top,
                left: window.getComputedStyle(lbl).left
            })),
            formHtml: form.innerHTML.slice(0, 1000)
        };
    }""")
    print("=== FORM DIAGNOSIS ===")
    print(json.dumps(form_data, indent=2))
    
    browser.close()

