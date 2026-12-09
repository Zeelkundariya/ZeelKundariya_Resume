import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

cert_start = html.find('<div class="listing-grid"')
cert_end = html.find('</section>', cert_start)

if cert_start != -1 and cert_end != -1:
    old_grid = html[cert_start:cert_end]
    new_grid = """<div class="listing-grid" style="grid-template-columns: 1fr 1fr; gap: 0.8mm 2mm; font-size: 8.5pt; line-height: 1.2;">
                <div class="listing-item"><span class="listing-num">1.</span> <a href="../Portfolio/Zeel kundariya Runner-up Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">Odoo x Adani Univ '26</a></div>
                <div class="listing-item"><span class="listing-num">9.</span> <a href="../Portfolio/techexpo.png" target="_blank" style="color: inherit; text-decoration: none;">Tech Expo Hackathon</a></div>
                <div class="listing-item"><span class="listing-num">2.</span> <a href="../Portfolio/Zeel_Kundariya_Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">InnovAItion - Finalist</a></div>
                <div class="listing-item"><span class="listing-num">10.</span> <a href="#" style="color: inherit; text-decoration: none;">FinAgent Hackathon</a></div>
                <div class="listing-item"><span class="listing-num">3.</span> <a href="../Portfolio/reporeboot.jpg" target="_blank" style="color: inherit; text-decoration: none;">Repo Reboot'25</a></div>
                <div class="listing-item"><span class="listing-num">11.</span> <a href="#" style="color: inherit; text-decoration: none;">Neural Nexus 2.0</a></div>
                <div class="listing-item"><span class="listing-num">4.</span> <a href="../Portfolio/Zeel kundariya Code Matrix.pdf" target="_blank" style="color: inherit; text-decoration: none;">CodeMatrix: Genesis</a></div>
                <div class="listing-item"><span class="listing-num">12.</span> <a href="#" style="color: inherit; text-decoration: none;">Rethink</a></div>
                <div class="listing-item"><span class="listing-num">5.</span> <a href="#" style="color: inherit; text-decoration: none;">K Hacks 3.0</a></div>
                <div class="listing-item"><span class="listing-num">13.</span> <a href="#" style="color: inherit; text-decoration: none;">Code Clash</a></div>
                <div class="listing-item"><span class="listing-num">6.</span> <a href="../Portfolio/githubcopilot.png" target="_blank" style="color: inherit; text-decoration: none;">GitHub Copilot</a></div>
                <div class="listing-item"><span class="listing-num">14.</span> <a href="#" style="color: inherit; text-decoration: none;">Dev Heat Hackathon</a></div>
                <div class="listing-item"><span class="listing-num">7.</span> <a href="../Portfolio/Zeel kundariya GitHub_Portfolio_Analyzer.png" target="_blank" style="color: inherit; text-decoration: none;">Portfolio Analyzer</a></div>
                <div class="listing-item"><span class="listing-num">15.</span> <a href="../Portfolio/Zeel Kundariya Emotion-Aware_Encryption_Hackathon.png" target="_blank" style="color: inherit; text-decoration: none;">Emotion Encryption</a></div>
                <div class="listing-item"><span class="listing-num">8.</span> <a href="#" style="color: inherit; text-decoration: none;">Hack.X - HTS'26</a></div>
                <div class="listing-item"><span class="listing-num">16.</span> <a href="#" style="color: inherit; text-decoration: none;">Xpecto'26 Hackathon</a></div>
            </div>
"""
    html = html.replace(old_grid, new_grid)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
