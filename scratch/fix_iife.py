with open('js/app.js', 'r', encoding='utf-8') as f:
    c = f.read()

# Find the end of the IIFE
iife_end_marker = '})();\n\n  \n  // HeroVisualController\napp.controller('
if iife_end_marker in c:
    # Remove })(); from before HeroVisualController and put it at the very end of the file
    c = c.replace(iife_end_marker, '\n  // HeroVisualController\n  app.controller(')
    c = c.strip() + '\n\n})();\n'
    print("Moved HeroVisualController inside IIFE successfully!")
else:
    # Alternative replace
    c = c.replace("app.controller('HeroVisualController'", "angular.module('paisaraApp').controller('HeroVisualController'")
    print("Replaced with angular.module('paisaraApp').controller")

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(c)

print("Saved js/app.js!")

