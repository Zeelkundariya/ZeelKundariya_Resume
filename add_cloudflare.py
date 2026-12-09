import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add Cloudflare to Tools & Platforms
html = html.replace(
    'Git, GitHub, Postman, Vercel, Netlify, Render, Figma, Hostinger',
    'Git, GitHub, Postman, Vercel, Netlify, Render, Hostinger, Cloudflare, Figma'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
