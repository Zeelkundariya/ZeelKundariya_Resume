import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add Cloudinary
html = html.replace(
    'MongoDB, SQLite, Git/GitHub, REST APIs, Vercel, Render',
    'MongoDB, SQLite, Cloudinary, Git/GitHub, REST APIs, Vercel, Render'
)

# Just in case npm is somehow in the text, remove it
html = html.replace(', npm', '')
html = html.replace('npm, ', '')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
