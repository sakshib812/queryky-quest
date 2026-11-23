with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Replace the inner div id="contact" in the bottom contact section with just a clean wrapper
# Let's see: <div id="contact" class="hero-card-col fade-in-on-load fade-in-on-load-delay-1" style="position: relative;">
# We want to remove that outer div and its matching closing div, or just remove the id="contact" and class="hero-card-col..."

old_snippet = '<div id="contact" class="hero-card-col fade-in-on-load fade-in-on-load-delay-1" style="position: relative;">'
if old_snippet in c:
    c = c.replace(old_snippet, '<div class="home-contact-form-wrap">')
    print("Replaced old_snippet")

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Saved views/home.html")

