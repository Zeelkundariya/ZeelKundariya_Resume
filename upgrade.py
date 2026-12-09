import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add Accent Color
html = html.replace('--text-light: #444444;', '--text-light: #444444;\n            --accent-color: #1a365d;')
html = html.replace('color: #000;\n            border-bottom: 1.5px solid #000;', 'color: var(--accent-color);\n            border-bottom: 1.5px solid var(--accent-color);')
html = html.replace('.tech-line {\n            font-weight: 700;\n            font-size: 8pt;\n            margin: 0.5mm 0;\n        }', '.tech-line {\n            font-weight: 700;\n            font-size: 8pt;\n            margin: 0.5mm 0;\n            color: var(--accent-color);\n        }')

# 2. Reorder Education
edu_start = html.find('<section>\n                    <h2>EDUCATION</h2>')
edu_end = html.find('</section>', edu_start) + 10
if edu_start != -1:
    edu_block = html[edu_start:edu_end]
    html = html.replace(edu_block + '\n\n', '')
    
    # Insert before SKILLS
    skills_start = html.find('<section>\n                    <h2>SKILLS</h2>')
    html = html[:skills_start] + edu_block + '\n\n                ' + html[skills_start:]

# 3. Upgrade Project Bullet Points
html = html.replace(
    '<p>AI-powered logistics routing solution for global supply chain optimization. Uses intelligent algorithms to optimize delivery routes, reduce transportation costs, and improve last-mile delivery efficiency.</p>',
    '<p>Architected an AI-powered logistics routing engine, integrating ML algorithms with Google Maps API to optimize delivery routes and reduce simulated global supply chain costs.</p>'
)

html = html.replace(
    '<p>Full-stack web app automating expense reimbursement with role-based access control, multi-level approvals, and OCR-based receipt data extraction. Supports multi-currency expenses with secure processing and efficient organizational tracking.</p>',
    '<p>Developed a full-stack expense web app, automating reimbursement workflows, enforcing Role-Based Access Control (RBAC), and utilizing OCR for automated multi-currency receipt extraction.</p>'
)

html = html.replace(
    '<p>AI-powered platform that personalizes curriculum paths based on students\' knowledge gaps, learning styles, and real-time performance. Uses emotion-sensing technology to monitor engagement and dynamically adapt lessons, quizzes, and practice tasks.</p>',
    '<p>Built an AI-driven educational platform, dynamically personalizing curriculum paths based on real-time engagement tracking and emotion-sensing performance metrics.</p>'
)

html = html.replace(
    '<p>Enterprise-grade EV charging and fleet intelligence ecosystem bridging infrastructure and intelligence. Engineered with real-time telemetry, predictive neural analytics, OSRM-based routing, and dynamic pricing for Indian mobility.</p>',
    '<p>Engineered an enterprise-grade EV fleet ecosystem, integrating real-time telemetry, OSRM-based predictive routing, and dynamic pricing models to optimize charging infrastructure.</p>'
)

html = html.replace(
    '<p>Recruiter-friendly profile analytics platform transforming complex developer data into actionable hiring insights. Analyzes GitHub profiles, contribution patterns, and tech stacks to generate comprehensive developer scorecards.</p>',
    '<p>Created a recruiter-focused analytics platform using the GitHub API, transforming raw repository contribution patterns into actionable hiring insights and developer scorecards.</p>'
)

# 4. Clean up Mini-Projects
mini_projects_old = '''<b>Mini-Projects:</b> Pokemon Cards, CodingGita, BookMyShow Clone, YouTube Clone, Redbus Clone, MultiDay Tours, Instagram Clone, Amazon Clone, Flipkart Clone, Netflix Clone'''
mini_projects_new = '''<b>Frontend Architecture:</b> Developed 10+ frontend architectures (including Netflix, YouTube, and BookMyShow clones) to master responsive design and complex UI/UX implementation.'''
html = html.replace(mini_projects_old, mini_projects_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
