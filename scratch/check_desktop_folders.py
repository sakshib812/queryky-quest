import os

# Search across the entire C:\Users\vaish\OneDrive\Desktop\Travel_GC and also check if there are other folders in C:\Users\vaish\OneDrive\Desktop
desktop_path = r'C:\Users\vaish\OneDrive\Desktop'
print('Folders in Desktop:')
for item in os.listdir(desktop_path):
    p = os.path.join(desktop_path, item)
    if os.path.isdir(p):
        print(' ', item)

