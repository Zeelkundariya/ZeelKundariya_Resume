import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

adaptive_pattern = r'<div class="item">\s*<h3[^>]*>.*?Adaptive Learning Platform.*?</h3>\s*<p class="tech-line">.*?</p>\s*<p>.*?</p>\s*</div>'
html = re.sub(adaptive_pattern, '', html, flags=re.DOTALL)

rupiya_html = """<div class="item">
                        <h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/rupiya" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>Rupiya - Smart Agriculture Platform</a></h3>
                        <p class="tech-line">Tech: JavaScript, HTML/CSS, REST APIs, Data Analytics, Weather APIs</p>
                        <p>Engineered a comprehensive AgTech web application featuring real-time weather forecasting, intelligent fertilizer recommendations, and interactive product scanning capabilities. Designed an accessible, rural-friendly dashboard to empower farmers with actionable insights, improving crop yield planning.</p>
                    </div>"""

project_sec_idx = html.find('<h2>PROJECTS</h2>')
first_item_idx = html.find('<div class="item">', project_sec_idx)

if first_item_idx != -1:
    html = html[:first_item_idx] + rupiya_html + "\n\n                    " + html[first_item_idx:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
