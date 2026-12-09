with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Photo 1: VahanSetu (Sep 2025 - Oct 2025 -> Apr 2026 - Present)
html = html.replace(
    'VahanSetu - The OS for Indian EV Mobility</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Sep 2025 - Oct 2025</span>',
    'VahanSetu - The OS for Indian EV Mobility</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Apr 2026 - Present</span>'
)

# Photo 2: GitHub Analyzer (Jul 2025 - Aug 2025 -> Mar 2026 - Apr 2026)
html = html.replace(
    'GitHub Portfolio Analyzer</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Jul 2025 - Aug 2025</span>',
    'GitHub Portfolio Analyzer</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Mar 2026 - Apr 2026</span>'
)

# Photo 3: Rupiya (Jan 2026 - Present -> Oct 2025)
html = html.replace(
    'Rupiya - Smart Agriculture Platform</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Jan 2026 - Present</span>',
    'Rupiya - Smart Agriculture Platform</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Oct 2025</span>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
