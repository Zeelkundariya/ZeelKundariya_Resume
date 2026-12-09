import re

with open('print-pdf.js', 'r', encoding='utf-8') as f:
    js = f.read()

if "pageRanges: '1'" not in js:
    js = js.replace("printBackground: true,", "printBackground: true,\n        pageRanges: '1',")

with open('print-pdf.js', 'w', encoding='utf-8') as f:
    f.write(js)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add overflow:hidden to ensure the container itself doesn't cause a page break
html = html.replace('.resume { width: 210mm; height: 297mm;', '.resume { width: 210mm; height: 297mm; overflow: hidden;')
# Slightly tighten margins to guarantee all text fits well within the boundary
html = html.replace('.item { margin-bottom: 3.5mm; }', '.item { margin-bottom: 2.5mm; }')
html = html.replace('margin-top: 4.5mm; margin-bottom: 3mm;', 'margin-top: 3.5mm; margin-bottom: 2mm;')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
