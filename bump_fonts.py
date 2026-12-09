import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('padding: 8mm 10mm;', 'padding: 5mm 8mm;')

def bump_font(match):
    size = float(match.group(1))
    if size == 32:
        return 'font-size: 34pt'
    return f"font-size: {size + 1:g}pt"

html = re.sub(r'font-size:\s*(\d+(?:\.\d+)?)pt', bump_font, html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

with open('print-pdf.js', 'r', encoding='utf-8') as f:
    js = f.read()

js = js.replace("top: '10mm', right: '10mm', bottom: '10mm', left: '10mm'", "top: '5mm', right: '5mm', bottom: '5mm', left: '5mm'")

with open('print-pdf.js', 'w', encoding='utf-8') as f:
    f.write(js)
