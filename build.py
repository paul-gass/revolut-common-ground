"""Build the portable HTML submission using only the Python standard library."""
from pathlib import Path
import base64
import json
import zipfile

root = Path(__file__).resolve().parent
assets = {name: 'data:image/jpeg;base64,' + base64.b64encode((root / 'assets' / (name + '.jpg')).read_bytes()).decode() for name in ['friends', 'pizza', 'tapas', 'walk']}
html = (root / 'src/template.html').read_text()
html = html.replace('__STYLES__', (root / 'src/styles.css').read_text())
html = html.replace('__ASSETS__', json.dumps(assets, separators=(',', ':')))
html = html.replace('__SCRIPT__', (root / 'src/app.js').read_text())
assert all(token not in html for token in ['__STYLES__', '__ASSETS__', '__SCRIPT__'])
(root / 'index.html').write_text(html)
with zipfile.ZipFile(root / 'Common-Ground-MVP.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
    for name in ['index.html', 'README.md']:
        archive.write(root / name, 'Revolut-Common-Ground/' + name)
print(f'Built index.html ({len(html.encode()):,} bytes) and Common-Ground-MVP.zip')
