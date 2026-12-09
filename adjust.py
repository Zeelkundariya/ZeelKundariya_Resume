import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Expand Hackathon Descriptions
html = html.replace(
    '<p>Team leader of Royal Rebooters; demonstrated strong problem-solving skills.</p>',
    '<p>Team leader of Royal Rebooters; architected a full-stack deployment pipeline under strict time constraints, demonstrating advanced technical problem-solving and rapid prototyping skills.</p>'
)

html = html.replace(
    '<p>Hackatron finalist; contributed as a core team member.</p>',
    '<p>Hackatron finalist; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</p>'
)

html = html.replace(
    '<p>Team leader of Innovators Prime at DA-IICT.</p>',
    '<p>Team leader of Innovators Prime at DA-IICT; directed a team to build and deploy an innovative predictive modeling application.</p>'
)

# 2. Move Language to Right Column
# Extract Language Section
lang_match = re.search(r'\s*<section>\s*<h2>LANGUAGE</h2>.*?</section>', html, re.DOTALL)
if lang_match:
    lang_block = lang_match.group(0)
    html = html.replace(lang_block, '')
    
    # Adjust the lang block slightly for the right column header
    lang_block_adjusted = lang_block.replace('<h2>LANGUAGE</h2>', '<h3>Languages</h3>')
    
    # Find Frontend section end and append Lang block
    frontend_str = '</p>\n                </section>'
    if frontend_str in html:
        html = html.replace(frontend_str, frontend_str + '\n' + lang_block_adjusted)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
