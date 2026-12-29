# Looks at a sheet before it is approved, and says what is wrong with it.
#   python check.py SHEET SIDE COLUMNSxROWS [WIDTHxHEIGHT [OLDER_SHEET]]
# SIDE is that of a square, in pixels; WIDTH and HEIGHT are the most squares a pose may have.
# With an older sheet of the same animal, the two must have the same outline, and only the shades may differ.
import os, sys
from PIL import Image
import tools

def check(file, side, cols, rows, most=None, older=None):
    im = Image.open(file); wrong = []; name = os.path.splitext(os.path.basename(file))[0]
    if im.size != (1536, 1024): return [f'it is {im.width}x{im.height}, and not 1536x1024']
    if im.convert('RGBA').getextrema()[3][0] < 255: wrong.append('it has transparency')
    tools.SIZE[name] = side; tools.DRAWINGS[:] = [os.path.dirname(os.path.abspath(file))]; g, _, mixed = tools.read(name)
    colors = {c for r in g for c in r if c}; pink = [c for c in colors if c[0] > 200 and c[2] > 200 and c[1] < 90]; whole = 0
    if mixed: wrong.append(f'{mixed} squares have more than one color: they are not {side}x{side}, or are off the grid')
    if pink: wrong.append(f'the background is not plain #FF00FF: {len(pink)} other shades of magenta')
    if len(colors) > 48: wrong.append(f'it has {len(colors)} colors, and the most is 48')
    seen, parts = set(), []                  # what is joined, to find the crumbs and what goes over the edge of its part of the sheet
    H, W = len(g), len(g[0])
    for y in range(H):
        for x in range(W):
            if not g[y][x] or (x, y) in seen: continue
            todo = [(x, y)]; seen.add((x, y)); part = []
            while todo:
                a, b = todo.pop(); part.append((a, b))
                for q in [(a + i, b + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:
                    if 0 <= q[0] < W and 0 <= q[1] < H and g[q[1]][q[0]] and q not in seen: seen.add(q); todo.append(q)
            parts.append(part)
    crumbs = [p for p in parts if len(p) < 3]
    if crumbs: wrong.append(f'{len(crumbs)} loose squares, as at column {crumbs[0][0][0] + 1}, row {crumbs[0][0][1] + 1}')
    cell = lambda x, y: (int((x + .5)*side*cols/1536), int((y + .5)*side*rows/1024)); found = {}
    for p in parts:
        at = {cell(x, y) for x, y in p}
        if len(at) > 1: wrong.append('a pose goes into the part of another, or two of them touch')
        for x, y in p: found.setdefault(cell(x, y), []).append((x, y))
        whole += any(x in (0, W - 1) or y in (0, H - 1) for x, y in p)
    if whole: wrong.append('a pose touches the edge of the image')
    for r in range(rows):
        for c in range(cols):
            on = found.get((c, r))
            if not on: wrong.append(f'there is nothing in column {c + 1}, row {r + 1}'); continue
            w, h = max(x for x, _ in on) - min(x for x, _ in on) + 1, max(y for _, y in on) - min(y for _, y in on) + 1
            foot = max(y for _, y in on) - 2; at = {x for x, y in on if y == foot}; print(f'column {c + 1}, row {r + 1}: {w}x{h} squares, {sum(x - 1 not in at for x in at)} legs apart over its feet')
            if most and (w > most[0] or h > most[1]): wrong.append(f'the pose in column {c + 1}, row {r + 1} is {w}x{h}, and the most is {most[0]}x{most[1]}')
    if older:
        old = os.path.splitext(os.path.basename(older))[0]; tools.SIZE[old] = side; tools.DRAWINGS[:] = [os.path.dirname(os.path.abspath(older))]; o = tools.read(old)[0]; off = {}
        for y in range(max(H, len(o))):
            for x in range(max(W, len(o[0]))):
                a, b = (bool(v[y][x]) if y < len(v) and x < len(v[0]) else False for v in (g, o))
                if a != b: off.setdefault(cell(min(x, W - 1), min(y, H - 1)), []).append((x, y))
        for (c, r), at in sorted(off.items(), key=lambda v: v[0][::-1]): wrong.append(f'the outline of column {c + 1}, row {r + 1} is not that of the older sheet: {len(at)} squares, as at column {at[0][0] + 1}, row {at[0][1] + 1}')
    print(f'{len(colors)} colors: ' + ' '.join('#%02x%02x%02x' % c for c in sorted(colors, key=sum))); return wrong

if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit('usage: python check.py SHEET SIDE COLUMNSxROWS [WIDTHxHEIGHT [OLDER_SHEET]]')
    pair = lambda v: tuple(map(int, v.lower().split('x'))); bad = check(sys.argv[1], int(sys.argv[2]), *pair(sys.argv[3]), pair(sys.argv[4]) if len(sys.argv) > 4 else None, sys.argv[5] if len(sys.argv) > 5 else None)
    for b in dict.fromkeys(bad): print('WRONG:', b)
    sys.exit(1 if bad else print('OK'))
