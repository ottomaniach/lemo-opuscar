"""Draw lines of text from an engine-format font JSON as marker strokes on a white board (PNG)."""
import json, sys, math, random
import cairocffi as cairo

font = json.load(open(sys.argv[1]))['glyphs']
out = sys.argv[2]
lines = sys.argv[3:]
W, H = 1920, 1080
s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W, H)
g.add_color_stop_rgb(0, 0.99, 0.985, 0.97); g.add_color_stop_rgb(1, 0.95, 0.945, 0.93)
c.set_source(g); c.paint()
cols = [(0.137, 0.149, 0.173), (0.165, 0.361, 0.702), (0.851, 0.467, 0.341)]
size = [150, 95, 95, 95]
y = 230
random.seed(3)
for li, text in enumerate(lines):
    sc = size[min(li, 3)] / 680  # cap height -> px
    x = 120
    c.set_source_rgba(*cols[li % 3], 0.94)
    c.set_line_width(max(6, 0.13 * size[min(li, 3)]))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ch in text:
        gl = font.get(ch)
        if gl is None:
            gl = font.get('?'); c.set_source_rgba(1, 0, 0, 1)
        rot = random.uniform(-0.03, 0.03); dy = random.uniform(-3, 3)
        for st in gl['s']:
            for i in range(0, len(st), 2):
                px, py = st[i] * sc, -st[i + 1] * sc
                rx = px * math.cos(rot) - py * math.sin(rot); ry = px * math.sin(rot) + py * math.cos(rot)
                (c.move_to if i == 0 else c.line_to)(x + rx, y + dy + ry)
            c.stroke()
        c.set_source_rgba(*cols[li % 3], 0.94)
        x += gl['w'] * sc
    y += size[min(li, 3)] * 1.9 + (60 if li == 0 else 0)
s.write_to_png(out)
print(out)
