with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add ATS list CSS
if ".ats-list" not in html:
    html = html.replace('</style>', '    .ats-list { margin: 1mm 0 0 0; padding-left: 4.5mm; }\n    .ats-list li { margin-bottom: 0.5mm; }\n</style>')

# 2. Add full location and proper phone format
html = html.replace('<span>9714860362</span>', '<span>+91 9714860362</span>')
html = html.replace('<span>Gandhinagar</span>', '<span>Gandhinagar, Gujarat</span>')

# 3. Add explicit dates to Education
html = html.replace('B.Tech (2025-2029)', 'B.Tech (Aug 2025 - May 2029)')
html = html.replace('Higher Sec. (2023-2025)', 'Higher Sec. (May 2023 - Apr 2025)')
html = html.replace('Secondary (2021-2023)', 'Secondary (May 2021 - Apr 2023)')

# 4. Convert Projects to ATS format (<ul><li> with dates)
html = html.replace('Rupiya - Smart Agriculture Platform</a></h3>', 'Rupiya - Smart Agriculture Platform</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Jan 2026 - Present</span></h3>')
html = html.replace(
    '<p>Engineered a comprehensive AgTech web application featuring real-time weather forecasting, intelligent fertilizer recommendations, and interactive product scanning capabilities. Designed an accessible, rural-friendly dashboard to empower farmers with actionable insights, improving crop yield planning.</p>',
    '<ul class="ats-list">\n                            <li>Engineered a comprehensive AgTech web application featuring real-time weather forecasting, intelligent fertilizer recommendations, and interactive product scanning capabilities.</li>\n                            <li>Designed an accessible, rural-friendly dashboard to empower farmers with actionable insights, improving crop yield planning.</li>\n                        </ul>'
)

html = html.replace('E-Learning Path Platform</a></h3>', 'E-Learning Path Platform</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Nov 2025 - Dec 2025</span></h3>')
html = html.replace(
    '<p>Developed a comprehensive education portal that guides users through structured learning paths for modern web technologies. Engineered separate workflows for React, Python, JavaScript, CSS, and Data Structures, complete with interactive assignments and integrated progress tracking.</p>',
    '<ul class="ats-list">\n                            <li>Developed a comprehensive education portal that guides users through structured learning paths for modern web technologies.</li>\n                            <li>Engineered separate workflows for React, Python, JavaScript, CSS, and Data Structures, complete with interactive assignments and integrated progress tracking.</li>\n                        </ul>'
)

html = html.replace('VahanSetu - The OS for Indian EV Mobility</a></h3>', 'VahanSetu - The OS for Indian EV Mobility</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Sep 2025 - Oct 2025</span></h3>')
html = html.replace(
    '<p>Engineered an enterprise-grade EV fleet ecosystem, integrating real-time telemetry, OSRM-based predictive routing, and dynamic pricing models to optimize charging infrastructure. Designed a highly responsive data visualization dashboard using React and Chart.js to monitor active charging nodes.</p>',
    '<ul class="ats-list">\n                            <li>Engineered an enterprise-grade EV fleet ecosystem, integrating real-time telemetry, OSRM-based predictive routing, and dynamic pricing models to optimize charging infrastructure.</li>\n                            <li>Designed a highly responsive data visualization dashboard using React and Chart.js to monitor active charging nodes.</li>\n                        </ul>'
)

html = html.replace('GitHub Portfolio Analyzer</a></h3>', 'GitHub Portfolio Analyzer</a> <span style="float:right; font-weight:normal; font-size:8.5pt; color: #333;">Jul 2025 - Aug 2025</span></h3>')
html = html.replace(
    '<p>Created a recruiter-focused analytics platform using the GitHub API, transforming raw repository contribution patterns into actionable hiring insights and developer scorecards. Implemented robust RESTful APIs with Node.js and Express to seamlessly fetch, parse, and cache complex user data.</p>',
    '<ul class="ats-list">\n                            <li>Created a recruiter-focused analytics platform using the GitHub API, transforming raw repository contribution patterns into actionable hiring insights and developer scorecards.</li>\n                            <li>Implemented robust RESTful APIs with Node.js and Express to seamlessly fetch, parse, and cache complex user data.</li>\n                        </ul>'
)


# 5. Convert Hackathons to ATS format (<ul><li> with dates)
html = html.replace("1. Hackathon Finalist - REPO REBOOT'25</h3>", "1. Hackathon Finalist - REPO REBOOT'25 <span style=\"float:right; font-weight:normal; font-size:8.5pt; color: #333;\">Jan 2026</span></h3>")
html = html.replace(
    '<p>Team leader of 4 developers; architected a full-stack deployment pipeline during a 48-hour sprint, demonstrating advanced technical problem-solving and rapid prototyping skills.</p>',
    '<ul class="ats-list">\n                            <li>Team leader of 4 developers; architected a full-stack deployment pipeline during a 48-hour sprint, demonstrating advanced technical problem-solving and rapid prototyping skills.</li>\n                        </ul>'
)

html = html.replace("2. Hack Innovate 2026 - AI for Vision</h3>", "2. Hack Innovate 2026 - AI for Vision <span style=\"float:right; font-weight:normal; font-size:8.5pt; color: #333;\">Jan 2026</span></h3>")
html = html.replace(
    '<p>Hackatron finalist out of 200+ participants; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</p>',
    '<ul class="ats-list">\n                            <li>Hackatron finalist out of 200+ participants; contributed as a core technical member to engineer precision AI solutions and integrate real-time analytics models.</li>\n                        </ul>'
)

html = html.replace("3. InnovAItion - Shaping Future Innovators</h3>", "3. InnovAItion - Shaping Future Innovators <span style=\"float:right; font-weight:normal; font-size:8.5pt; color: #333;\">Dec 2025</span></h3>")
html = html.replace(
    '<p>Team leader of Innovators Prime at DA-IICT; directed a 4-person engineering team to build and deploy an innovative predictive modeling application.</p>',
    '<ul class="ats-list">\n                            <li>Team leader of Innovators Prime at DA-IICT; directed a 4-person engineering team to build and deploy an innovative predictive modeling application.</li>\n                        </ul>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
