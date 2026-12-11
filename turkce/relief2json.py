"""Relief SingleLine SVG font -> whiteboard engine JSON {meta, glyphs:{char:{w, s:[[x,y,...],...]}}}
(y up, 1/1000 em). Curves are sampled into polylines (~8 units per point)."""
import re, json, sys, html, math
from svgpathtools import parse_path

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf8').read()
dflt = float(re.search(r'<font\b[^>]*horiz-adv-x="([\d.]+)"', t, re.S).group(1))
out = {}
for m in re.finditer(r'<glyph\b([^>]*?)/?>', t, re.S):
    a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
    if 'unicode' not in a:
        continue
    ch = html.unescape(a['unicode'])
    if len(ch) != 1:
        continue
    strokes = []
    d = a.get('d', '').strip()
    if d:
        p = parse_path(d)
        for sub in p.continuous_subpaths():
            pts = []
            for seg in sub:
                n = max(1, math.ceil(seg.length() / 8))
                for i in range(0 if not pts else 1, n + 1):
                    z = seg.point(i / n)
                    pts += [round(z.real, 1), round(z.imag, 1)]
            if len(pts) >= 4:
                strokes.append(pts)
    out[ch] = {'w': float(a.get('horiz-adv-x', dflt)), 's': strokes}
meta = 'Relief SingleLine (SIL OFL 1.1), isdat-type/Relief-SingleLine'
json.dump({'meta': meta, 'glyphs': out}, open(dst, 'w'), ensure_ascii=False, separators=(',', ':'))
print(dst, len(out))
