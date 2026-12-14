# Builds the installable app version (pwa/index.html) from the game file (index.html).
# Run after every game change: python3 build_pwa.py
import re, time, pathlib
root = pathlib.Path(__file__).parent
src = (root / 'index.html').read_text()
head = '''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#21c3d4">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Cog Clicker">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="favicon-64.png">
<style>@media (display-mode:standalone),(display-mode:fullscreen){html,body{overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}textarea,input{-webkit-user-select:text;user-select:text}}</style>
'''
reg = '''<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>
'''
# Clear the old build-switch setting so nobody is sent to the removed dev page.
early = "<script>try{localStorage.removeItem('cog-build')}catch(e){}</script>\n"
T = '<title>Cog Clicker</title>\n'
assert src.count(T) == 1 and src.rstrip().endswith('</html>')
a, b = src.rsplit('</body>', 1)
out = (a + reg + '</body>' + b).replace(T, T + early + head, 1)
(root / 'pwa' / 'index.html').write_text(out)
# bump the offline cache version so installed apps pick up the new game
sw = root / 'pwa' / 'sw.js'
sw.write_text(re.sub(r"const V='[^']*'", "const V='cog-%d'" % int(time.time()), sw.read_text()))
print('built pwa/index.html')
