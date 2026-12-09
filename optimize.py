import os

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. CSS adjustments
html = html.replace('padding: 10mm 12mm;', 'padding: 8mm 10mm;')
html = html.replace('gap: 6mm;', 'gap: 4mm;')
html = html.replace('margin-bottom: 3mm;', 'margin-bottom: 1.5mm;')
html = html.replace('margin-bottom: 2mm;', 'margin-bottom: 1mm;')
html = html.replace('gap: 2mm;', 'gap: 1mm;')

# 2. Certificates reduction
certificates_start = html.find('<div class="listing-grid">')
certificates_end = html.find('</section>', certificates_start)
if certificates_start != -1 and certificates_end != -1:
    old_certs = html[certificates_start:certificates_end]
    new_certs = """<div class="listing-grid">
                        <div class="listing-item"><span class="listing-num">1.</span> <a href="../Portfolio/Zeel kundariya Runner-up Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">Odoo x Adani Univ Hackathon '26</a></div>
                        <div class="listing-item"><span class="listing-num">2.</span> <a href="../Portfolio/Zeel_Kundariya_Certificate.pdf" target="_blank" style="color: inherit; text-decoration: none;">InnovAItion Finalist</a></div>
                        <div class="listing-item"><span class="listing-num">3.</span> <a href="../Portfolio/reporeboot.jpg" target="_blank" style="color: inherit; text-decoration: none;">Repo Reboot Finalist</a></div>
                        <div class="listing-item"><span class="listing-num">4.</span> <a href="../Portfolio/Zeel kundariya Code Matrix.pdf" target="_blank" style="color: inherit; text-decoration: none;">CodeMatrix Genesis</a></div>
                        <div class="listing-item"><span class="listing-num">5.</span> <a href="../Portfolio/githubcopilot.png" target="_blank" style="color: inherit; text-decoration: none;">GitHub Copilot Cert</a></div>
                        <div class="listing-item"><span class="listing-num">6.</span> <a href="../Portfolio/Zeel kundariya GitHub_Portfolio_Analyzer.png" target="_blank" style="color: inherit; text-decoration: none;">Portfolio Analyzer</a></div>
                    </div>
                """
    html = html.replace(old_certs, new_certs)

# 3. Frontend projects flatten
frontend_start = html.find('<div class="project-icons-grid">')
frontend_end = html.find('</section>', frontend_start)
if frontend_start != -1 and frontend_end != -1:
    old_frontend = html[frontend_start:frontend_end]
    new_frontend = """<p style="font-size: 8.5pt; line-height: 1.4; margin-top: 1mm;">
                        <b>Mini-Projects:</b> Pokemon Cards, CodingGita, BookMyShow Clone, Youtube Clone, Redbus Clone, MultiDay Tours, Instagram Clone, Amazon Clone, Flipkart Clone, Netflix Clone
                    </p>
                """
    html = html.replace(old_frontend, new_frontend)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html")
