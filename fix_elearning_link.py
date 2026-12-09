with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the specific E-Learning Path Platform link
old_link = 'https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/E-LeaningPath/FinalEDTech%20Push'
new_link = 'https://github.com/Zeelkundariya/LearnSmart.git'

if old_link in html:
    html = html.replace(old_link, new_link)
    print("Successfully replaced E-Learning Path link!")
else:
    print("Could not find the old link.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
