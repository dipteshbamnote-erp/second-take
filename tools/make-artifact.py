"""Build the claude.ai artifact version of Second Take from the website files in this repo.
Usage: python3 tools/make-artifact.py OUT_DIR
The website (Vercel) uses real page URLs; the artifact uses # links, relative files,
and no analytics. Publish OUT_DIR/index.html with styles.css, data.js and app.js,
declaring capabilities {sample, db, user}.
"""
import re, sys, shutil, os
A = sys.argv[1]; os.makedirs(A, exist_ok=True)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(root, 'index.html'), encoding='utf8').read()
s = s[s.index('<title>'):]
s = re.sub(r'<meta name="st-pathmode"[^>]*>\n', '', s)
s = re.sub(r'<link rel="canonical"[^>]*>\n', '', s)
s = re.sub(r'<meta (property="og:|name="twitter:|name="theme-color")[^>]*>\n', '', s)
s = re.sub(r'<script>window\.va=.*?</script>\n<script defer src="/_vercel/insights/script\.js"></script>\n', '', s)
s = s.replace('</head>\n<body>\n', '', 1)
s = re.sub(r'\s*</body>\s*</html>\s*$', '\n', s)
for f in ('styles.css', 'data.js', 'app.js'):
    s = s.replace('"/' + f, '"' + f)
for v in "practice bank prep progress promise pricing faq founder notes login".split():
    s = s.replace('href="/' + v + '"', 'href="#' + v + '"')
s = s.replace('href="/"', 'href="#home"')
s = re.sub(r'<title>.*?</title>', '<title>Second Take</title>', s, count=1)
t = s.index('</title>') + 8
s = s[:t] + '\n<meta name="claude:viewport-fit-sides" content="cover">' + s[t:]
assert 'st-pathmode' not in s and not re.search(r'(href|src)="/[a-z_]', s)
open(os.path.join(A, 'index.html'), 'w', encoding='utf8').write(s)
for f in ('styles.css', 'data.js', 'app.js'):
    shutil.copy(os.path.join(root, f), os.path.join(A, f))
print('artifact files written to', A)
