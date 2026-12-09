with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_hackathon = '''<h3>2. Hack Innovate 2026 - AI for Vision <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Jan 2026</span></h3>
                        <ul class="ats-list">
                            <li>Hackatron finalist out of 200+ participants; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</li>
                        </ul>
                        <div class="links-line">
                            <a href="../Portfolio/hackinnovate.png" target="_blank">Certificate</a> | <a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a> | <a href="https://zeel-kundariya-portfolio.vercel.app/" target="_blank">Portfolio</a>
                        </div>'''

new_hackathon = '''<h3>2. GitHub Portfolio Analyzer (GEC Gandhinagar) <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Mar 2026</span></h3>
                        <ul class="ats-list">
                            <li>Engineered a multi-stage technical auditing engine to calculate deterministic "Engineering Authority" scores and simulate AI-led CTO technical deep-dives.</li>
                            <li>Developed high-fidelity modules including Architectural X-Rays, Security Audits, and a Repository Revival Engine to bridge raw code with employability.</li>
                        </ul>
                        <div class="links-line">
                            <a href="https://github-portfolio-analyzer-50c5.onrender.com" target="_blank">Live Demo</a> | <a href="https://github.com/Zeelkundariya/Hackathon-projects-all.git" target="_blank">Github</a> | <a href="https://zeel-kundariya-portfolio.vercel.app/" target="_blank">Portfolio</a>
                        </div>'''

if "Hack Innovate 2026 - AI for Vision" in html:
    html = html.replace(old_hackathon, new_hackathon)
else:
    print("Could not find the target string to replace.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
