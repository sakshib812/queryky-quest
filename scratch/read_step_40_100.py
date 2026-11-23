import json

with open('C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/.system_generated/logs/transcript_full.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        if '"step_index":2394' in line or '"step_index": 2394' in line:
            obj = json.loads(line)
            c = obj.get('content', '')
            print(c[1000:2500])

