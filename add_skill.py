import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find the frameworks line and add React Native
html = html.replace(
    'React.js, Node.js, Express.js, Tailwind CSS',
    'React.js, React Native, Node.js, Express.js, Tailwind CSS'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
