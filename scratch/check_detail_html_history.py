import json

with open('C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/.system_generated/logs/transcript_full.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        if 'views/gift-card-detail.html' in line and ('"write_file"' in line or '"edit_file"' in line):
            obj = json.loads(line)
            print(obj.get('step_index'))
            t = obj.get('tool_calls', [])
            for call in t:
                if 'gift-card-detail.html' in str(call):
                    print(str(call)[:500])

