import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace(
    '<p>Architected an AI-powered logistics routing engine, integrating ML algorithms with Google Maps API to optimize delivery routes and reduce simulated global supply chain costs.</p>',
    '<p>Architected an AI-powered logistics routing engine, integrating ML algorithms with Google Maps API to optimize delivery routes and reduce simulated global supply chain costs. Developed a real-time dashboard for fleet tracking, significantly improving last-mile delivery efficiency.</p>'
)

html = html.replace(
    '<p>Developed a full-stack expense web app, automating reimbursement workflows, enforcing Role-Based Access Control (RBAC), and utilizing OCR for automated multi-currency receipt extraction.</p>',
    '<p>Developed a full-stack expense web app, automating reimbursement workflows, enforcing Role-Based Access Control (RBAC), and utilizing OCR for automated multi-currency receipt extraction. Engineered a secure multi-level approval system that streamlined organizational tracking and reduced manual processing time.</p>'
)

html = html.replace(
    '<p>Built an AI-driven educational platform, dynamically personalizing curriculum paths based on real-time engagement tracking and emotion-sensing performance metrics.</p>',
    '<p>Built an AI-driven educational platform, dynamically personalizing curriculum paths based on real-time engagement tracking and emotion-sensing performance metrics. Optimized MongoDB aggregations to rapidly process and analyze continuous streams of student data with zero downtime.</p>'
)

html = html.replace(
    '<p>Engineered an enterprise-grade EV fleet ecosystem, integrating real-time telemetry, OSRM-based predictive routing, and dynamic pricing models to optimize charging infrastructure.</p>',
    '<p>Engineered an enterprise-grade EV fleet ecosystem, integrating real-time telemetry, OSRM-based predictive routing, and dynamic pricing models to optimize charging infrastructure. Designed a highly responsive data visualization dashboard using React and Chart.js to monitor active charging nodes.</p>'
)

html = html.replace(
    '<p>Created a recruiter-focused analytics platform using the GitHub API, transforming raw repository contribution patterns into actionable hiring insights and developer scorecards.</p>',
    '<p>Created a recruiter-focused analytics platform using the GitHub API, transforming raw repository contribution patterns into actionable hiring insights and developer scorecards. Implemented robust RESTful APIs with Node.js and Express to seamlessly fetch, parse, and cache complex user data.</p>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
