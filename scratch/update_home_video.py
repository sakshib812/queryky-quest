with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

# Replace bg_video.mp4 with bg_video_home_page.mp4
home_html = home_html.replace('src="bg_video.mp4"', 'src="bg_video_home_page.mp4"')
home_html = home_html.replace('src="public/bg_video.mp4"', 'src="public/bg_video_home_page.mp4"')

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_html)
print('Updated views/home.html with bg_video_home_page.mp4')

