import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add React Native to Languages & Frameworks
html = html.replace(
    'JavaScript (ES6+), C++, React.js, HTML, CSS, Tailwind',
    'JavaScript (ES6+), C++, React.js, React Native, HTML, CSS, Tailwind'
)

# Remove npm from Tools & Platforms
html = html.replace(
    'Git, GitHub, Postman, npm, Vercel',
    'Git, GitHub, Postman, Vercel'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
