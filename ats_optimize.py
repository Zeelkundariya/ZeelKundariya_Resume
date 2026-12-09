with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Inject ATS-optimized Professional Summary
summary_html = """
        <div style="font-size: 9.5pt; line-height: 1.5; margin-bottom: 3mm; padding-bottom: 2.5mm; border-bottom: 1.5px solid var(--divider);">
            <b>Professional Summary:</b> Innovative Full-Stack Developer with deep expertise in JavaScript (React.js, Node.js) and Python. Proven track record of architecting scalable web applications, optimizing cloud databases, and engineering award-winning AI and EdTech solutions at elite hackathons. Passionate about leveraging modern tech stacks to build secure, high-performance, and user-centric software ecosystems.
        </div>
        <div class="content-grid">"""

if "<b>Professional Summary:</b>" not in html:
    html = html.replace('<div class="content-grid">', summary_html)

# 2. Rename headers for ATS parsers
html = html.replace('<h2>Projects </h2>', '<h2>Technical Experience</h2>')
html = html.replace('<h2>HACKATHON</h2>', '<h2>Hackathons & Leadership</h2>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
