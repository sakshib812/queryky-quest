import urllib.request

try:
    req = urllib.request.Request('http://localhost:8080/bg_video.mp4')
    with urllib.request.urlopen(req) as resp:
        print('Status:', resp.status)
        print('Headers:', resp.headers)
        data = resp.read(1024)
        print('Read bytes:', len(data))
except Exception as e:
    print('Error:', e)

