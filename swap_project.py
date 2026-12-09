import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Identify and remove 'Adaptive Learning Platform'
# Using regex to capture the whole item div.
adaptive_pattern = r'<div class="item">\s*<h3[^>]*>.*?Adaptive Learning Platform.*?</h3>\s*<p class="tech-stack">.*?</p>\s*<p>.*?</p>\s*</div>'
html = re.sub(adaptive_pattern, '', html, flags=re.DOTALL)

# 2. Create 'Rupiya' HTML
rupiya_html = """<div class="item">
                    <h3 style="display: flex; align-items: center; gap: 1mm;"><a href="https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/rupiya" style="color: inherit; text-decoration: none; border-bottom: 1px solid transparent;" onmouseover="this.style.borderBottom='1px solid var(--accent-color)'" onmouseout="this.style.borderBottom='1px solid transparent'"><i class="fab fa-github" style="margin-right: 1mm;"></i>Rupiya - Smart Agriculture Platform</a></h3>
                    <p class="tech-stack">Tech: JavaScript, HTML/CSS, REST APIs, Data Analytics, Responsive UI</p>
                    <p>Engineered a comprehensive AgTech web application featuring real-time weather forecasting, intelligent fertilizer recommendations, and interactive product scanning capabilities. Designed an accessible, rural-friendly dashboard to empower farmers with actionable insights, improving crop yield planning and resource management.</p>
                </div>"""

# 3. Insert 'Rupiya' at the beginning of the projects list.
# We find the <h2>PROJECTS</h2> section and the first <div class="item"> inside it.
project_sec_idx = html.find('<h2>PROJECTS</h2>')
first_item_idx = html.find('<div class="item">', project_sec_idx)

if first_item_idx != -1:
    html = html[:first_item_idx] + rupiya_html + "\n                " + html[first_item_idx:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
