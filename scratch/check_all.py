import json

with open('data/giftCards.js', 'r', encoding='utf-8') as f:
    text = f.read()

print("Length of giftCards.js:", len(text))
# Find cards array
start = text.find('var cards = [')
end = text.find('];', start)
print("cards definition snippet:")
print(text[start:start+500])

with open('data/travelPackages.js', 'r', encoding='utf-8') as f:
    tp_text = f.read()

print("Length of travelPackages.js:", len(tp_text))
dest_start = tp_text.find('var destinations = [')
print("destinations snippet:")
print(tp_text[dest_start:dest_start+500])
