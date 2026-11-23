with open('js/app.js', 'r', encoding='utf-8') as f:
    c = f.read()

# Let's find HeroVisualController
pos = c.find("app.controller('HeroVisualController'")
if pos == -1:
    pos = c.find("HeroVisualController")
print("Position:", pos)
print("Snippet around it:")
print(c[pos-100:pos+200])

