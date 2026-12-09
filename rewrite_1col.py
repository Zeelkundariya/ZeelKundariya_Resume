import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the 2-column CSS with 1-column CSS
html = html.replace('.content-grid {\n            display: grid;\n            grid-template-columns: 1fr 1fr;\n            gap: 8mm;\n        }', '.content-grid {\n            display: flex;\n            flex-direction: column;\n            gap: 2mm;\n        }')

# We need to extract the sections and reorder them sequentially.
# This requires a bit of parsing. It's safer to just let the flex-direction: column do its job.
# BUT wait! If I just change it to flex-direction: column, left-col will stack above right-col.
# Left col has: Education, Skills, Certificates, Hackathons
# Right col has: Professional Experience, Frontend Projects, Languages.
# That order (Education -> Skills -> Certificates -> Hackathons -> Experience) is TERRIBLE for ATS.
# ATS needs Experience at the top.

# I will extract the blocks using regex and reassemble them.
import re

def get_block(pattern, text):
    match = re.search(pattern, text, re.DOTALL)
    return match.group(0) if match else ""

# Regexes for sections (assuming they start with <section> and end with </section>)
sections = re.findall(r'<section>.*?</section>', html, re.DOTALL)

# Let's identify each section
sec_edu = ""
sec_skills = ""
sec_certs = ""
sec_hacks = ""
sec_exp = ""
sec_front = ""
sec_lang = ""

for sec in sections:
    if "<h2>EDUCATION</h2>" in sec: sec_edu = sec
    elif "<h2>SKILLS</h2>" in sec: sec_skills = sec
    elif "<h2>CERTIFICATES</h2>" in sec: sec_certs = sec
    elif "<h2>Hackathons & Leadership</h2>" in sec: sec_hacks = sec
    elif "<h2>Professional & Technical Experience</h2>" in sec: sec_exp = sec
    elif "Frontend & UI/UX Projects" in sec: sec_front = sec
    elif "<h3>Languages</h3>" in sec: sec_lang = sec

# Build the new content grid
new_content_grid = f'''<div class="content-grid" style="display: flex; flex-direction: column; gap: 3mm; padding-top: 2mm;">
    {sec_exp}
    {sec_hacks}
    {sec_edu}
    {sec_skills}
    {sec_certs}
</div>'''

# Replace the old content-grid
grid_pattern = r'<div class="content-grid">.*?</div>\s*</div>\s*</div>'
# Wait, parsing HTML with regex is dangerous. I will use split instead.

start_split = html.split('<div class="content-grid">')
end_split = start_split[1].split('</body>')

final_html = start_split[0] + new_content_grid + "\n\n    </div>\n</body>" + end_split[1]

# Make sure CSS handles the new 1-col layout perfectly.
final_html = final_html.replace('.item {\n            margin-bottom: 2.5mm;', '.item {\n            margin-bottom: 1mm;')
final_html = final_html.replace('gap: 8mm;', 'gap: 2mm;')
final_html = final_html.replace('.left-col,\n        .right-col {\n            display: flex;\n            flex-direction: column;\n            gap: 2mm;\n        }', '')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)
