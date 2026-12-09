import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Project Links (Embed GitHub, remove the links-line)
projects = [
    ("AIDTM Hackathon - AI Logistics Routing", "https://github.com/Zeelkundariya/Hackathon-projects-all.git"),
    ("Smart Expense Management System", "https://github.com/Zeelkundariya/Hackathon-projects-all.git"),
    ("Adaptive Learning Platform", "https://github.com/Zeelkundariya/Hackathon-projects-all.git"),
    ("VahanSetu - The OS for Indian EV Mobility", "https://github.com/Zeelkundariya/vahansetu.git"),
    ("GitHub Portfolio Analyzer", "https://github.com/Zeelkundariya/Hackathon-projects-all.git")
]

for title, link in projects:
    new_title = f'<a href="{link}" style="color: inherit; text-decoration: none;"><i class="fab fa-github" style="margin-right: 1.5mm;"></i>{title}</a>'
    html = html.replace(f'<h3>{title}</h3>', f'<h3>{new_title}</h3>')

html = re.sub(r'<div class="links-line">\s*Links:.*?</div>', '', html, flags=re.DOTALL)

# 2. Trim Certificates to Top 5 + Metrics
cert_start = html.find('<div class="listing-grid">')
cert_end = html.find('</section>', cert_start)

if cert_start != -1 and cert_end != -1:
    old_grid = html[cert_start:cert_end]
    new_grid = """<div class="listing-grid" style="grid-template-columns: 1fr; gap: 2.5mm;">
                        <div class="listing-item"><i class="fas fa-trophy" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Runner-Up (out of 50+ teams)</b><br><a href="../Portfolio/Zeel kundariya Runner-up Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">Odoo x Adani Univ Hackathon '26</a></div></div>
                        <div class="listing-item"><i class="fas fa-medal" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Top Achiever</b><br><a href="../Portfolio/Zeel kundariya Code Matrix.pdf" target="_blank" style="color: inherit; text-decoration: none;">CodeMatrix: Genesis Hackathon</a></div></div>
                        <div class="listing-item"><i class="fas fa-certificate" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Certified Specialist</b><br><a href="../Portfolio/githubcopilot.png" target="_blank" style="color: inherit; text-decoration: none;">GitHub Copilot Fundamentals</a></div></div>
                        <div class="listing-item"><i class="fas fa-award" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Hackathon Winner</b><br><a href="../Portfolio/Zeel kundariya GitHub_Portfolio_Analyzer.png" target="_blank" style="color: inherit; text-decoration: none;">Github Portfolio Analyzer</a></div></div>
                        <div class="listing-item"><i class="fas fa-award" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Hackathon Winner</b><br><a href="../Portfolio/Zeel Kundariya Emotion-Aware_Encryption_Hackathon.png" target="_blank" style="color: inherit; text-decoration: none;">Emotion Aware Encryption</a></div></div>
                    </div>
"""
    html = html.replace(old_grid, new_grid)

# 3. Add Hard Metrics to Hackathons
html = html.replace(
    '<p>Team leader of Royal Rebooters; architected a full-stack deployment pipeline under strict time constraints, demonstrating advanced technical problem-solving and rapid prototyping skills.</p>',
    '<p>Team leader of 4 developers; architected a full-stack deployment pipeline during a 48-hour sprint, demonstrating advanced technical problem-solving and rapid prototyping skills.</p>'
)
html = html.replace(
    '<p>Hackatron finalist; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</p>',
    '<p>Hackatron finalist out of 200+ participants; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</p>'
)
html = html.replace(
    '<p>Team leader of Innovators Prime at DA-IICT; directed a team to build and deploy an innovative predictive modeling application.</p>',
    '<p>Team leader of Innovators Prime at DA-IICT; directed a 4-person engineering team to build and deploy an innovative predictive modeling application.</p>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
