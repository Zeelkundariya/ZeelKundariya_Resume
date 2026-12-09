with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Update Right Column (Technical Experience) link
old_right_link = '<h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>GitHub Portfolio Analyzer</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Mar 2026 - Apr 2026</span></h3>'
new_right_link = '<h3><a href="https://github.com/Zeelkundariya/github-portfolio-analyzer" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>GitHub Portfolio Analyzer</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Mar 2026 - Apr 2026</span></h3>'
html = html.replace(old_right_link, new_right_link)

# Update Left Column (Hackathon) link
old_left_link = '<a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a> | <a href="https://zeel-kundariya-portfolio.vercel.app/" target="_blank">Portfolio</a>'
new_left_link = '<a href="https://github.com/Zeelkundariya/github-portfolio-analyzer" target="_blank">Github</a> | <a href="https://zeel-kundariya-portfolio.vercel.app/" target="_blank">Portfolio</a>'

# Since the previous hackathon entry replacement might have specific spacing, 
# I will use a simple targeted replace for the specific GitHub Portfolio Analyzer block.
# Actually, the string <a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a> appears multiple times (for VahanSetu, etc. maybe? No, VahanSetu has its own link).
# Wait, let's just do a targeted replace for that exact block in the Hackathon section.

if 'Live Demo</a> | <a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a>' in html:
    html = html.replace('Live Demo</a> | <a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a>', 'Live Demo</a> | <a href="https://github.com/Zeelkundariya/github-portfolio-analyzer" target="_blank">Github</a>')


with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
