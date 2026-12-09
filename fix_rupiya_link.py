with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the specific Rupiya link
old_link = 'https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/rupiya'
new_link = 'https://github.com/Zeelkundariya/Rupiya.app_Rebooster'

if old_link in html:
    html = html.replace(old_link, new_link)
    print("Successfully replaced Rupiya link!")
else:
    print("Could not find the old link.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
