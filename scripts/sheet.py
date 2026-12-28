# Puts the poses of an animal in one picture, a row for each of its movements, and writes in its animal.json how Gock
# has to cut it. A pixel is a square of the scene, and there is an empty one between two poses, and between two rows.
import json, os
from PIL import Image
def text(v, pad=''):                        # a field on each line, and short lists on one
    i = pad + '  '
    if isinstance(v, dict): return '{\n' + ',\n'.join(i + json.dumps(k) + ': ' + text(x, i) for k, x in v.items()) + '\n' + pad + '}' if v else '{}'
    if isinstance(v, list) and v and isinstance(v[0], dict): return '[\n' + ',\n'.join(i + text(x, i) for x in v) + '\n' + pad + ']'
    return json.dumps(v, ensure_ascii=False)

def even(ps):                               # all as large as the largest: in the middle, with the feet on the last row
    w, h = max(len(g[0]) for g in ps), max(len(g) for g in ps); out = []
    for g in ps:
        left = (w - len(g[0]))//2; out.append([[None]*w for _ in range(h - len(g))] + [[None]*left + r + [None]*(w - len(g[0]) - left) for r in g])
    return out

def save(folder, animal, drawn):            # drawn has the poses of each movement; two that are the same go once
    rows = {}
    for name, frames in drawn.items():
        ps = rows[name] = []
        for g in even(frames):
            if g not in ps: ps.append(g)
    im = Image.new('RGBA', (max(len(ps)*(len(ps[0][0]) + 1) - 1 for ps in rows.values()), sum(len(ps[0]) + 1 for ps in rows.values()) - 1), (0, 0, 0, 0)); top = 0
    for ps in rows.values():
        for n, g in enumerate(ps):
            for y, r in enumerate(g):
                for x, c in enumerate(r):
                    if c: im.putpixel((n*(len(r) + 1) + x, top + y), (*c, 255))
        top += len(ps[0]) + 1
    at = os.path.join(folder, animal); os.makedirs(at, exist_ok=True); im.save(os.path.join(at, animal + '.png'), optimize=True)
    file = os.path.join(at, 'animal.json'); a = json.load(open(file, encoding='utf-8')) if os.path.exists(file) else {'id': animal}
    sheet = [{'name': name, 'size': [len(ps[0][0]), len(ps[0])], 'poses': len(ps)} for name, ps in rows.items()]; out = {}
    for k, v in a.items():
        if k == 'drawings': out['sheet'] = sheet
        if k != 'sheet': out[k] = v
    out['sheet'] = sheet                     # in its place, before the drawings, or last for a new animal
    open(file, 'w', encoding='utf-8', newline='\n').write(text(out) + '\n')
    return sum(map(len, rows.values()))
