# Reads the drawings, and has the tools the recipes in convert.py are made of. A pose is a grid: a list
# of rows with a color for each square of the drawing, or None where it is magenta.
import glob, os
from PIL import Image
HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DRAWINGS = [os.path.join(HOME, 'drawings', '*')]   # where the drawings are, the first folder that has one winning
# The side of a square of each drawing, in pixels.
SIZE = {
    'loon-diving': 24,
    'bee-resting': 32,
    'deer-resting': 16,
    'raccoon-resting': 20,
    'owl-perched': 20,
    'crow-perched': 32, 'owl': 20, 'beaver': 24, 'heron': 16, 'hummingbird': 32, 'bat': 32, 'bee': 32, 'crow': 32, 'goose': 20, 'loon': 24, 'swan': 16,
    'rabbit': 20, 'rat': 12, 'squirrel': 32, 'ducks': 24, 'rare-ducks': 24, 'fish-silver-and-koi': 28, 'fish-trout-and-perch': 28,
    'bottle-and-boat': 32, 'ufo-and-birds': 32, 'gock': 18,
    'butterfly': 20, 'dragonfly': 32, 'otter': 16, 'kingfisher': 16, 'nessie': 11, 'woodpecker': 16, 'fox': 16,
    'fox-standing': 16, 'fox-walking': 16, 'frog': 16, 'turtle': 16, 'firefly': 24,
    'amazon-parrot-flying': 16, 'amazon-parrot-perched': 20, 'amazon-parrot-walking': 20,
    'blue-and-yellow-macaw-flying': 16, 'blue-and-yellow-macaw-perched': 16, 'blue-and-yellow-macaw-preening': 16,
    'hyacinth-macaw-flying': 16, 'hyacinth-macaw-perched': 16, 'hyacinth-macaw-preening': 16, 'hyacinth-macaw-calling': 16,
    'scarlet-macaw-flying': 16, 'scarlet-macaw-perched': 16, 'scarlet-macaw-tail-sway': 16,
    'toco-toucan-flying': 16, 'toco-toucan-perched': 20, 'toco-toucan-feeding': 20,
    'capybara-walking': 24, 'capybara-resting': 24, 'capybara-swimming': 24, 'capybara-diving': 24,
    'giant-anteater': 16,
    'jaguar': 11, 'maned-wolf': 11,
    'golden-lion-tamarin': 12,
    'sloth-climbing': 24, 'sloth-sleeping': 24, 'anaconda-swimming': 16, 'anaconda-diving': 16, 'caiman-swimming': 16, 'caiman-diving': 16, 'caiman-basking': 16,
    'pink-river-dolphin-surfacing': 16, 'pink-river-dolphin-diving': 16, 'pink-river-dolphin-jumping': 16,
    'blue-morpho-flying': 32, 'blue-morpho-resting': 32,
    'snowshoe-hare': 16, 'cardinal': 32, 'cardinal-perched': 32, 'snowy-owl': 16, 'snowy-owl-perched': 16, 'ermine': 32, 'moose': 16,
    'wolf': 12, 'bear': 12, 'polar-bear': 12, 'dog': 16, 'cat': 24, 'salmon': 24, 'penguin': 16, 'penguin-sliding': 16,
    'horse': 8, 'cow': 8, 'sheep': 16, 'pig': 16, 'hen': 24, 'rooster-and-chicks': 20, 'wild-boar': 16,
    'tiger': 8, 'lion': 8, 'lioness': 8, 'elephant': 8, 'rhinoceros': 8, 'hippopotamus': 8, 'giraffe': 8, 'zebra': 8, 'ostrich': 8, 'flamingo': 12,
    'capuchin-monkey': 16, 'chimpanzee': 8, 'gorilla': 8, 'orangutan': 8, 'meerkat': 20, 'kangaroo': 8, 'koala': 20, 'panda': 12,
    'goat': 12, 'billy-goat': 12, 'donkey': 8, 'camel': 8, 'dromedary': 8, 'leopard': 8, 'cheetah': 8,
}
lum = lambda c: (.3*c[0] + .59*c[1] + .11*c[2]) / 255
def read(name):
    at = next((p for d in DRAWINGS for p in glob.glob(os.path.join(d, name + '.png'))), None)
    if at is None: raise SystemExit(f'there is no {name}.png in drawings')
    im = Image.open(at).convert('RGB'); s = SIZE[name]; px = im.load(); mixed = 0; grid = []
    best = None
    for ox in range(s):           # where the grid starts: the columns and rows where colors change
        n = sum(px[x, y] != px[x-1, y] for x in range(ox or s, im.width, s) for y in range(s//2, im.height, 7))
        if best is None or n > best[0]: best = (n, ox)
    ox = best[1]; best = None
    for oy in range(s):
        n = sum(px[x, y] != px[x, y-1] for y in range(oy or s, im.height, s) for x in range(s//2, im.width, 7))
        if best is None or n > best[0]: best = (n, oy)
    oy = best[1]
    for y in range(oy, im.height - s//2, s):
        row = []
        for x in range(ox, im.width - s//2, s):
            c = px[min(im.width-1, x + s//2), min(im.height-1, y + s//2)]
            mixed += any(px[min(im.width-1, x+a), min(im.height-1, y+b)] != c for a in (1, s-2) for b in (1, s-2))
            row.append(None if c == (255, 0, 255) else c)
        grid.append(row)
    return grid, (ox, oy), mixed
def poses(name, cols, rows, box=None, fixed=False):      # the poses of a drawing, a cell for each square; box: the rows to look at, in squares
    g, _, _ = read(name); s = SIZE[name]; h0, h1 = box or (0, len(g)); out = []
    if fixed:  # Sheets drawn on equal cells with a common origin for the animation.
        w, h = (1536 // s) // cols, (1024 // s) // rows
        return [[line[c*w:(c+1)*w] for line in g[r*h:(r+1)*h]]
                for r in range(rows) for c in range(cols)]
    for r in range(rows):
        for c in range(cols):
            cells = [(y, x) for y in range(h0, h1) for x in range(len(g[0])) if g[y][x]
                     and int((x+.5)*s*cols/1536) == c and int((y-h0+.5)*rows/(h1-h0)) == r]
            y0, y1 = min(y for y, _ in cells), max(y for y, _ in cells); x0, x1 = min(x for _, x in cells), max(x for _, x in cells)
            keep = set(cells); out.append([[g[y][x] if (y, x) in keep else None for x in range(x0, x1+1)] for y in range(y0, y1+1)])
    return out
def at(g, y, x): return g[y][x] if 0 <= y < len(g) and 0 <= x < len(g[0]) else None
def together(a, others, dys=(0,)):          # all on one canvas, feet on the last row, moved to where most squares agree
    moved = [(a, 0, 0)]
    for b in others:
        def score(dx, dy): return sum((at(a, y, x) == at(b, y - (len(a)-len(b)) + dy, x + dx)) * (1 if at(a, y, x) else .0) for y in range(len(a)) for x in range(len(a[0])))
        moved.append((b,) + max(((dx, dy) for dx in range(-7, 8) for dy in dys), key=lambda d: score(*d)))
    left = min(-dx for _, dx, _ in moved); right = max(len(b[0]) - dx for b, dx, _ in moved); h = max(len(b) + max(0, dy) for b, _, dy in moved)
    return [[[at(b, y - (h - len(b)) + dy, x + left + dx) for x in range(right - left)] for y in range(h)] for b, dx, dy in moved]
def joined(still, walk, like):               # one canvas for both, feet on the last row; the walk goes, all of it by the same, to where most agrees with the pose like
    h = max(len(still[0]), len(walk[0])); grow = lambda ps: [[[None]*len(g[0])]*(h-len(g)) + g for g in ps]; still, walk = grow(still), grow(walk); a = still[like]
    dx = max(range(-12, 13), key=lambda d: sum(at(a, y, x+d) == c for g in walk for y, r in enumerate(g) for x, c in enumerate(r) if c))
    w = max(len(a[0]) + max(0, -dx), len(walk[0][0]) + max(0, dx)); return [pad(g, w + max(0, -dx), h, max(0, -dx)) for g in still], [pad(g, w + max(0, -dx), h, max(0, dx)) for g in walk]
def trim(g):
    ys = [y for y, r in enumerate(g) if any(r)]; xs = [x for r in g for x, c in enumerate(r) if c]
    return [r[min(xs):max(xs)+1] for r in g[ys[0]:ys[-1]+1]]
def shrink(g, w, h, thin=1):                        # each new square takes the color that covers most of it; dark small things as the eye weigh more
    H, W = len(g), len(g[0]); out = []
    for j in range(h):
        row = []
        for i in range(w):
            t = {}
            for y in range(int(j*H/h), min(H, int(-(-(j+1)*H//h)))):
                for x in range(int(i*W/w), min(W, int(-(-(i+1)*W//w)))):
                    a = max(0, min((j+1)*H/h, y+1) - max(j*H/h, y)) * max(0, min((i+1)*W/w, x+1) - max(i*W/w, x))
                    c = g[y][x]; t[c] = t.get(c, 0) + a * (1.6 if c and sum(c) < 130 else thin if c else 1)
            if thin > 1 and sum(v for c, v in t.items() if c) >= t.get(None, 0): t.pop(None, None)   # thin parts of several colors
            row.append(max(t, key=t.get))
        out.append(row)
    return out
def pad(g, w, h, dx=0, dy=0):
    out = [[None]*w for _ in range(h)]
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c and 0 <= y+dy < h and 0 <= x+dx < w: out[y+dy][x+dx] = c
    return out
def lined(ps, by=None, r=16):               # all on one canvas, moved to where most squares agree with the first, or by so much each
    a, moved = ps[0], [(ps[0], 0, 0)]
    if by: moved += [(b, *d) for b, d in zip(ps[1:], by)]
    for b in ps[1:] if not by else ():
        cells = [(y, x, c) for y, row in enumerate(b) for x, c in enumerate(row) if c]
        best = max(((dx, dy) for dx in range(-r, r+1) for dy in range(-r, r+1)), key=lambda d: sum(at(a, y+d[1], x+d[0]) == c for y, x, c in cells))
        moved.append((b, *best))
    x0, y0 = min(m[1] for m in moved), min(m[2] for m in moved)
    w = max(len(b[0]) + dx for b, dx, _ in moved) - x0; h = max(len(b) + dy for b, _, dy in moved) - y0
    return [pad(b, w, h, dx-x0, dy-y0) for b, dx, dy in moved]
def fewer(ps, k):                           # k by k squares in one; the grid starts where the drawing loses less
    H, W = len(ps[0]), len(ps[0][0]); best = None
    for oy in range(k):
        for ox in range(k):
            qs = [pad(g, (W+ox+k-1)//k*k, (H+oy+k-1)//k*k, ox, oy) for g in ps]
            out = [shrink(q, len(q[0])//k, len(q)//k, 1.1) for q in qs]
            miss = sum(out[i][y//k][x//k] != c for i, q in enumerate(qs) for y, r in enumerate(q) for x, c in enumerate(r))
            if best is None or miss < best[0]: best = (miss, out)
    return best[1]
def half(ps): return fewer(ps, 2)
def scaled(ps, k): return [shrink(g, round(len(g[0])*k), round(len(g)*k), 1.1) for g in ps]   # a part of its size, as 0.75
def finer(g, k, worth):                     # k squares in one, that may not be whole; worth is how much more some colors count
    W, H = round(len(g[0])/k), round(len(g)/k); kx, ky = len(g[0])/W, len(g)/H; out = []
    for j in range(H):
        row = []
        for i in range(W):
            t = {}
            for y in range(int(j*ky), min(len(g), int(-(-(j+1)*ky//1)))):
                for x in range(int(i*kx), min(len(g[0]), int(-(-(i+1)*kx//1)))):
                    a = max(0, min((j+1)*ky, y+1) - max(j*ky, y)) * max(0, min((i+1)*kx, x+1) - max(i*kx, x)); c = g[y][x]
                    t[c] = t.get(c, 0) + a * worth.get(c, 1)
            row.append(max(t, key=t.get))
        out.append(row)
    return out
def tight(ps):                              # the same canvas, without what none of them uses
    ys = [y for y in range(len(ps[0])) if any(any(g[y]) for g in ps)]; xs = [x for x in range(len(ps[0][0])) if any(r[x] for g in ps for r in g)]
    return [[r[xs[0]:xs[-1]+1] for r in g[ys[0]:ys[-1]+1]] for g in ps]
def feet(ps): return together(ps[0], ps[1:])

