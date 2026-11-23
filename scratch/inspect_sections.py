with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Check marquee section
start_m = c.find('WHO CAN PARTNER')
if start_m != -1:
    print('=== MARQUEE SECTION ===')
    print(c[max(0, start_m-200):start_m+1200])

# Check hierarchy diagram
start_h = c.find('role-hierarchy-diagram')
if start_h != -1:
    print('=== HIERARCHY DIAGRAM ===')
    print(c[max(0, start_h-100):start_h+400])

# Check FAQ section
start_f = c.find('id="faq"')
if start_f != -1:
    print('=== FAQ SECTION ===')
    print(c[start_f:start_f+1200])

