import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Locate the certificate grid
cert_start = html.find('<div class="listing-grid"')
cert_end = html.find('</section>', cert_start)

if cert_start != -1 and cert_end != -1:
    old_grid = html[cert_start:cert_end]
    new_grid = """<div class="listing-grid" style="grid-template-columns: 1fr; gap: 2.5mm;">
                <div class="listing-item"><i class="fas fa-trophy" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Runner-Up (out of 50+ teams)</b><br><a href="../Portfolio/Zeel kundariya Runner-up Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">Odoo x Adani Univ Hackathon '26</a></div></div>
                <div class="listing-item"><i class="fas fa-medal" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Finalist (Top 10 Teams)</b><br><a href="../Portfolio/Zeel_Kundariya_Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">InnovAItion - Shaping Future Innovators</a></div></div>
                <div class="listing-item"><i class="fas fa-award" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Hackatron Finalist</b><br><a href="../Portfolio/hackinnovate.png" target="_blank" style="color: inherit; text-decoration: none;">Hack Innovate 2026 - AI for Vision</a></div></div>
                <div class="listing-item"><i class="fas fa-star" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Top Achiever</b><br><a href="../Portfolio/Zeel kundariya Code Matrix.pdf" target="_blank" style="color: inherit; text-decoration: none;">CodeMatrix: Genesis Hackathon</a></div></div>
                <div class="listing-item"><i class="fas fa-certificate" style="color: var(--accent-color); margin-top: 0.5mm;"></i> <div><b>Certified Specialist</b><br><a href="../Portfolio/githubcopilot.png" target="_blank" style="color: inherit; text-decoration: none;">GitHub Copilot Fundamentals</a></div></div>
            </div>
"""
    html = html.replace(old_grid, new_grid)

# Ensure heading is correct
html = html.replace('<h2>AWARDS & ACHIEVEMENTS</h2>', '<h2>CERTIFICATES</h2>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
