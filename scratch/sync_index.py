with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()

with open('views/home.html', 'r', encoding='utf-8') as f:
    home_content = f.read()

# 1. Update Navbar buttons
# Desktop:
idx_content = idx_content.replace(
    'ng-click="scrollToAnchor(\'hero\', $event)" href="#hero" class="btn btn-primary" style="padding: 8px 22px; font-size: 0.88rem; border-radius: 999px;">\n              Talk to us',
    'ng-click="scrollToAnchor(\'contact\', $event)" href="#contact" class="btn btn-primary" style="padding: 8px 22px; font-size: 0.88rem; border-radius: 999px;">\n              Talk to us'
)

# Mobile:
idx_content = idx_content.replace(
    'ng-click="scrollToAnchor(\'hero\', $event); closeMobileMenu()" href="#hero" class="btn btn-primary btn-block">\n          Talk to us',
    'ng-click="scrollToAnchor(\'contact\', $event); closeMobileMenu()" href="#contact" class="btn btn-primary btn-block">\n          Talk to us'
)

# 2. Sync views/home.html template
tpl_start_marker = '<script type="text/ng-template" id="views/home.html">'
tpl_end_marker = '</script>'

tpl_start = idx_content.find(tpl_start_marker)
if tpl_start != -1:
    content_after_start = idx_content[tpl_start + len(tpl_start_marker):]
    tpl_end = content_after_start.find(tpl_end_marker)
    if tpl_end != -1:
        new_idx_content = (
            idx_content[:tpl_start + len(tpl_start_marker)]
            + '\n'
            + home_content
            + '\n  '
            + content_after_start[tpl_end:]
        )
        idx_content = new_idx_content
        print("Synchronized inline home.html template in index.html!")
    else:
        print("ERROR: could not find template end marker")
else:
    print("ERROR: could not find template start marker")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_content)

print("Updated index.html successfully!")

