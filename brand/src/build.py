"""Builds brand/agapi-brand-guidelines.html from the template and the logo SVGs."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def load(name):
    s = (root / 'logo' / name).read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = re.search(r'</title>(.*)</svg>', s, re.S).group(1)
    return vb, body
t = (root / 'src' / 'guidelines.template.html').read_text()
for key, f in [('MARK', 'agapi-mark.svg'), ('WORD', 'agapi-wordmark.svg'), ('STACK', 'agapi-lockup-stacked.svg')]:
    vb, body = load(f)
    x, y, w, h = vb.split()
    t = t.replace('{{%s_VB}}' % key, f'0 0 {w} {h}').replace('{{%s}}' % key, f'<g transform="translate(-{x} -{y})">{body}</g>')
assert '{{' not in t
(root / 'agapi-brand-guidelines.html').write_text(t)
# Horizontal lockup, built from the mark and wordmark (proportions follow the v1 secondary logo)
mvb, mb = load('agapi-mark.svg'); wvb, wb = load('agapi-wordmark.svg')
(root / 'logo' / 'agapi-lockup-horizontal.svg').write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 392 100" fill="currentColor" role="img" aria-label="Agapi"><title>Agapi</title>'
    f'<svg viewBox="{mvb}" width="135.1" height="100">{mb}</svg>'
    f'<svg viewBox="{wvb}" x="161" y="19" width="230.6" height="62">{wb}</svg></svg>\n')
print('ok', len(t))
