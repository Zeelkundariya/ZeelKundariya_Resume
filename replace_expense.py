with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_str = '<h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>Smart Expense Management System</a></h3>'
end_str = 'reduced manual processing time.</p>'

elearning_html = """<div class="item">
                        <h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all/tree/main/E-LeaningPath/FinalEDTech%20Push" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>E-Learning Path Platform</a></h3>
                        <p class="tech-line">Tech: HTML5, CSS3, JavaScript</p>
                        <p>Developed a comprehensive education portal that guides users through structured learning paths for modern web technologies. Engineered separate workflows for React, Python, JavaScript, CSS, and Data Structures, complete with interactive assignments and integrated progress tracking.</p>
                    </div>"""

if start_str in html and end_str in html:
    # Find the start index of the <div class="item">
    h3_idx = html.find(start_str)
    div_start = html.rfind('<div class="item">', 0, h3_idx)
    
    # Find the end of the block
    end_p_idx = html.find(end_str) + len(end_str)
    div_end = html.find('</div>', end_p_idx) + 6
    
    # Replace!
    html = html[:div_start] + elearning_html + html[div_end:]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Project successfully swapped.")
else:
    print("Could not find the project strings.")
