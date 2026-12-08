import base64
import pathlib
import urllib.parse

src = pathlib.Path('public/nodes.txt')
lines = [l.strip() for l in src.read_text(encoding='utf-8').splitlines() if l.strip()]
out = []
for line in lines:
    if '$' in line:
        head, uri = line.split('$', 1)
        name = head.split('#', 1)[1] if '#' in head else ''
    else:
        uri, name = line, ''
    if name:
        uri = uri.split('#', 1)[0] + '#' + urllib.parse.quote(name, safe='')
    out.append(uri)

plain = '\n'.join(out) + '\n'
pathlib.Path('public/sub_plain.txt').write_text(plain, encoding='utf-8')
pathlib.Path('public/sub.txt').write_text(
    base64.b64encode(plain.encode('utf-8')).decode('ascii') + '\n', encoding='utf-8')
print('SUB_BUILD_OK rows=%d' % len(out))
