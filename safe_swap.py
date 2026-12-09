with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Remove Adaptive Learning Platform using string slices to be 100% safe
start_str = '<h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>Adaptive Learning Platform</a></h3>'
end_str = 'zero downtime.</p>\n                        \n                    </div>'

if start_str in html and end_str in html:
    start_idx = html.find(start_str) - 20 # go back to <div class="item"> roughly
    div_start = html.rfind('<div class="item">', 0, start_idx + 10)
    end_idx = html.find(end_str) + len(end_str)
    
    html = html[:div_start] + html[end_idx:]
else:
    print("Could not find Adaptive Learning Platform strings")

# 2. Insert Rupiya right after <h2>Projects </h2>
rupiya_html = """<div class="item">
                        <h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/rupiya" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>Rupiya - Smart Agriculture Platform</a></h3>
                        <p class="tech-line">Tech: JavaScript, HTML/CSS, REST APIs, Data Analytics, Weather APIs</p>
                        <p>Engineered a comprehensive AgTech web application featuring real-time weather forecasting, intelligent fertilizer recommendations, and interactive product scanning capabilities. Designed an accessible, rural-friendly dashboard to empower farmers with actionable insights, improving crop yield planning.</p>
                    </div>\n                    """

if "<h2>Projects </h2>" in html:
    html = html.replace('<h2>Projects </h2>\n                    <div class="item">', '<h2>Projects </h2>\n                    ' + rupiya_html + '<div class="item">')
else:
    print("Could not find Projects header")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
