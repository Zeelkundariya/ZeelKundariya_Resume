with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_str = '<h3><a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>AIDTM Hackathon - AI Logistics Routing</a></h3>'
end_str = 'last-mile delivery efficiency.</p>'

if start_str in html and end_str in html:
    # Find the start index of the <div class="item">
    h3_idx = html.find(start_str)
    div_start = html.rfind('<div class="item">', 0, h3_idx)
    
    # Find the end of the block
    end_p_idx = html.find(end_str) + len(end_str)
    div_end = html.find('</div>', end_p_idx) + 6
    
    # Slice it out!
    html = html[:div_start] + html[div_end:]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Project successfully removed.")
else:
    print("Could not find the project strings.")
