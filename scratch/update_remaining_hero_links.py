for filename in ['views/home.html', 'index.html']:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Footer talk link
    content = content.replace(
        '<a ng-click="scrollToAnchor(\'hero\', $event)" href="#hero" class="footer-talk-link">',
        '<a ng-click="scrollToAnchor(\'contact\', $event)" href="#contact" class="footer-talk-link">'
    )
    # Why partner cta
    content = content.replace(
        '<a ng-click="scrollToAnchor(\'hero\', $event)" href="#hero" class="btn btn-primary">\n            Start Collecting Payments',
        '<a ng-click="scrollToAnchor(\'contact\', $event)" href="#contact" class="btn btn-primary">\n            Start Collecting Payments'
    )

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated footer and why-partner links to target contact in both files!")

