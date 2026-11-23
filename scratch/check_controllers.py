with open('js/app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in js/app.js: {len(lines)}")

# Let's find occurrences of "app.controller('TravelController'"
travel_indices = [i for i, line in enumerate(lines) if "app.controller('TravelController'" in line]
print(f"TravelController defined at lines: {[i+1 for i in travel_indices]}")

# Let's find occurrences of "app.controller('GiftCardsController'"
gc_indices = [i for i, line in enumerate(lines) if "app.controller('GiftCardsController'" in line]
print(f"GiftCardsController defined at lines: {[i+1 for i in gc_indices]}")

