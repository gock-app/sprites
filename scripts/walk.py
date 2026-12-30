# Makes the poses of a walk out of one drawing and a few points on it, that are in walks.json. Squares are only
# moved, never turned: each row of a leg slides to where the leg is at that height, so nothing is blurred.
import json, math, os
WALKS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'walks.json'), encoding='utf-8'))
GAITS = {   # when each foot lands, in parts of a cycle; for how much of it a foot is down; how high it goes and how far back, for the leg
    'walk': dict(land={'hind near': 0, 'front near': .25, 'hind far': .5, 'front far': .75}, down=.62, lift=.2, far=1.0),
    'trot': dict(land={'hind near': 0, 'front far': .06, 'hind far': .5, 'front near': .56}, down=.5, lift=.3, far=1.1),
    'pace': dict(land={'hind near': 0, 'front near': .1, 'hind far': .5, 'front far': .6}, down=.62, lift=.2, far=1.0),   # both legs of a side go almost together, as in a giraffe or a camel
}
POSES, SIDE = 12, 6                          # of a cycle; and the empty columns it adds on each side, for the feet and the tail
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def along(ws):                               # how wide a leg is at least, from its top (0) to over its foot (1)
    def at(q): i = min(len(ws) - 2, int(q*(len(ws) - 1))); k = q*(len(ws) - 1) - i; return ws[i]*(1 - k) + ws[i+1]*k
    return at
def thicker(g, spec):                        # the legs of a pose that is not of the walk, no thinner than those of the walk
    if 'wide' not in spec: return g
    n = math.floor(min(w[-1] for w in spec['wide'].values()) + .5); out = [r[:] for r in g]; W = len(g[0])
    for y in range(min(b[0] for b in spec['clear']) + 1, len(g)):
        x = 0
        while x < W:
            if g[y][x] is None: x += 1; continue
            e = x
            while e < W and g[y][e]: e += 1
            for k in range(1, n - (e - x) + 1):   # behind it, and then ahead, where there is a gap left
                at, c = (x - (k + 1)//2, g[y][x]) if k % 2 else (e - 1 + k//2, g[y][e-1])
                beyond = at + (-1 if k % 2 else 1)
                if 0 <= beyond < W and g[y][beyond] and k == 1: at, c, beyond = e, g[y][e-1], e + 1   # it would touch the leg behind it
                if 0 <= at < W and out[y][at] is None: out[y][at] = c
            x = e
    return out
def middle(*v): return sorted(v)[len(v)//2]
def smooth(rows):                            # [from, colors] of each row of a leg: a row alone never sticks out of the two around it, nor is short of them
    out = [rows[0]]
    for (a, up), (b, r), (c, under) in zip(rows, rows[1:], rows[2:]):
        x0, x1 = middle(a, b, c), middle(a + len(up), b + len(r), c + len(under))
        out.append((x0, [r[max(0, min(len(r) - 1, x - b))] for x in range(x0, x1)]) if x1 > x0 else (b, r))
    return out + rows[1:][-1:]
def bend(g, spec, wave):                     # how many rows each column of the tail goes up: one alone never sticks out of the two around it, unless it does in the drawing
    n, ends = spec['root'], []
    for x in range(n + 1):
        ys = [y for y in range(spec['from'], len(g)) if g[y][x]]; ends.append((min(ys), -max(ys)) if ys else None)
    up = [round((n - x)/n*wave) for x in range(n)] + [0]
    out = lambda x, k, by: ends[x][k] - by[x]*(1 if k == 0 else -1)
    for x in range(n - 1, 0, -1):
        if not (ends[x-1] and ends[x] and ends[x+1]): continue
        for k in (0, 1):
            if out(x, k, up) < min(out(x-1, k, up), out(x+1, k, up)) and not ends[x][k] < min(ends[x-1][k], ends[x+1][k]): up[x] = up[x+1]
    return up
def filled(p, top):                          # a hole of one or two squares, where two legs cross, gets the darkest color around it
    H, W = len(p), len(p[0]); seen = set()
    for y in range(top, H):
        for x in range(W):
            if p[y][x] or (x, y) in seen: continue
            todo, gap, edge = [(x, y)], {(x, y)}, set()
            while todo:
                a, b = todo.pop()
                for q in ((a-1, b), (a+1, b), (a, b-1), (a, b+1)):
                    if q in gap: continue
                    if not (0 <= q[0] < W and 0 <= q[1] < H): edge.add(None); continue
                    c = p[q[1]][q[0]]
                    if c: edge.add(c)
                    else: gap.add(q); todo.append(q)
            seen |= gap
            if len(gap) <= 2 and None not in edge:
                for a, b in gap: p[b][a] = min(edge, key=sum)
    return p
def wider(row, n): n = max(len(row), math.floor(n + .5)); return [row[int((i + .5)*len(row)/n)] for i in range(n)]

class Darker(dict):                          # any color, with that part of its light, or of its red, green and blue
    def __init__(self, part): super().__init__(); self.part = part if isinstance(part, list) else [part]*3
    def get(self, c, other=None): return c and tuple(round(v*k) for v, k in zip(c, self.part))
def toned(spec): return {k: {rgb(a): rgb(b) for a, b in v.items()} if isinstance(v, dict) else Darker(v) for k, v in spec.get('tones', {}).items()}

class Walk:
    def __init__(self, body, spec):
        self.H, self.W, self.spec, self.body, self.legs = len(body), len(body[0]), spec, [r[:] for r in body], {}
        self.gait = GAITS[spec['gait']]; self.size = spec.get('size', 1)
        for name, s in spec['legs'].items(): self.legs[name] = dict(self.legs[s['like']]) if 'like' in s else self.cut(body, s['cut'])
        for y0, x0, x1 in spec['clear']:                          # what is under the body goes, from that row down
            for y in range(y0, self.H): self.body[y][x0:x1] = [None]*(min(x1, self.W) - x0)
        for name, s in spec['legs'].items():
            l = self.legs[name]; l['hip'] = s.get('hip', l['hip']); l['joint'] = s.get('joint', 1.5*self.size); l['lean'] = s.get('lean', 0)
            l['wide'] = along(spec['wide'][name.split()[0]]) if 'wide' in spec else None
        self.tone = toned(spec)   # one color for another, or how much of its light each one keeps
        self.long = max(self.H - l['top'] + l['joint'] for l in self.legs.values())
        self.cycle = round(self.long * self.gait['far'] * spec.get('reach', 1) / self.gait['down'])                                     # squares it goes in one
    def cut(self, g, boxes):                 # [row, from, to]: from that row down, until the next one
        rows = []
        for y in range(boxes[0][0], len(g)):
            _, x0, x1 = [b for b in boxes if b[0] <= y][-1]; r = g[y][x0:x1]; on = [i for i, c in enumerate(r) if c]
            if on: rows.append((x0 + on[0] + (on[-1] - on[0])/2, r[on[0]:on[-1]+1]))
        a, b, n = rows[0][0], rows[-2][0], len(rows) - 1          # how far each row is from a straight leg: that is the bend of the drawing
        return dict(top=boxes[0][0], hip=a, rows=[(c - (a + (b - a)*i/max(1, n - 1)), r) for i, (c, r) in enumerate(rows)])
    def poses(self): n = self.spec.get('poses', POSES); return [self.pose(i/n) for i in range(n)]
    def pose(self, t):
        G, H, W = self.gait, self.H, self.W + 2*SIDE; step = self.cycle; p = [[None]*W for _ in range(H)]
        low = round(.5 + .5*math.cos(4*math.pi*(t - .03)))        # it is lowest as its legs are apart
        def put(x, y, c):
            if c and 0 <= y < H and 0 <= x + SIDE < W: p[y][x + SIDE] = c
        def leg(name):
            end, near = name.split(); l = self.legs[name]; tex, tone, k = l['rows'], self.tone.get(near, {}), (t - G['land'][name]) % 1
            reach = step*G['down']/2; up = fold = 0; toes = True
            if k < G['down']: fx = reach - step*k                 # on the ground it goes back as much as the body goes ahead
            else:
                s = (k - G['down'])/(1 - G['down']); fx = -reach + 2*reach*(s*s*(3 - 2*s)); toes = s > .25
                folds = self.spec.get('folds', 1); up = max(1, G['lift']*self.long*folds)*math.sin(math.pi*s); fold = folds*math.sin(math.pi*min(1, s*1.1))
            foot, hip, first = H - 1 - round(up), l['top'] - l['joint'] + low, l['top'] + low; rows = foot - first + 1; last = None; size = self.long/8.5; line, drawn = [], []
            for j in range(rows):
                q = (first + j - hip)/(foot - hip); down = max(0, (q - .4)/.6)
                # The hock of a hind leg folds back; the wrist of a front one goes ahead, with the foot behind it.
                bent = size*((-1.6 if end == 'hind' else 1.4)*math.sin(math.pi*down) - (0 if end == 'hind' else 1.6*down))
                off, src = tex[min(len(tex) - 1, j) if j < rows/2 else max(0, len(tex) - rows + j)]
                line.append((l['hip'] + (fx + l['lean'])*q + fold*bent + off, src))
            for j, (mid, src) in enumerate(line):
                if 'wide' in self.spec:          # a leaning leg looks thinner than an upright one, for its rows only slide: it gets a little wider
                    a, b = line[max(0, j - 1)][0], line[min(rows - 1, j + 1)][0]; w = l['wide'](min(1, j/max(1, rows - 2)))
                    src = wider(src, w + self.spec.get('foot', 1) if j == rows - 1 else w*(1 + .2*min(1, abs(b - a)/2)))
                if j == rows - 1 and not toes: src = [None] + src[1:]
                at = math.floor(mid - (len(src) - 1)/2 + .5)
                if last is not None and abs(len(src) - last[1]) < 3: at = max(last[0] - 1, min(last[0] + 1, at))   # a row never lets go of the one over it
                last = at, len(src); drawn.append((at, src))
            for j, (at, src) in enumerate(smooth(drawn)):
                for m, c in enumerate(src): put(at + m, first + j, tone.get(c, c))
        for name in self.legs:
            if name.endswith('far'): leg(name)
        T = self.spec.get('tail'); wave = T.get('up', 0) + T['sway']*math.sin((2 if T.get('slow') else 4)*math.pi*t - 1.2) if T else 0; up = bend(self.body, T, wave) if T else []
        for y, r in enumerate(self.body):
            for x, c in enumerate(r): put(x, y + low - (up[x] if T and x < T['root'] and y >= T['from'] else 0), c)
        for name in self.legs:
            if name.endswith('near'): leg(name)
        return filled(p, min(l['top'] for l in self.legs.values()))

def smaller(spec, k):                        # the same points, for the drawing at a part of its size
    s = json.loads(json.dumps(spec)); r = lambda v: math.floor(v*k + .5); s['size'] = k
    for l in s['legs'].values():
        if 'cut' in l: l['cut'] = [[r(v) for v in b] for b in l['cut']]
        for f in ('hip', 'joint', 'lean', 'side'):
            if f in l: l[f] = l[f]*k
        if 'joints' in l: l['joints'] = [[v*k for v in j] for j in l['joints']]
        if 'hold' in l: l['hold'] = r(l['hold'])
    if 'wide' in s: s['wide'] = {n: [v*k for v in w] for n, w in s['wide'].items()}
    s['clear'] = [[r(v) for v in b] for b in s['clear']]
    if 'slide' in s:
        go = s['slide']; go.update({n: [r(v) for v in go[n]] for n in ('hind', 'front')}, rump=r(go['rump']), most={n: [v*k for v in m] for n, m in go['most'].items()})
        s['paw'], s['far'] = r(s['paw']), s['far']*k; s['ahead'] = {n: v*k for n, v in s.get('ahead', {}).items()}
        if 'cycle' in s: s['cycle'] = 2*r(s['cycle']/2)
    if 'tail' in s:
        for f in ('root', 'from'): s['tail'][f] = r(s['tail'][f])
        for f in ('up', 'sway'):
            if f in s['tail']: s['tail'][f] *= k
    return s
def nod(g, neck, tip, down):                 # the head goes down from the neck: each column a little more than the one before it
    H, W = len(g), len(g[0]); out = [[None]*W for _ in range(H)]
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            v = y + (round(down*min(1, (x - neck)/(tip - neck))) if x > neck else 0)
            if c and 0 <= v < H: out[v][x] = c
    return out
def turned(g, top, chest, angle, eye):       # all that is ahead of the line from the top of the neck to the chest, as (column, row), turns down around the top; eye: (row, column) of its first square, to stay two by two
    (tx, ty), (px, py) = top, chest; H, W = len(g), len(g[0]); co, si = math.cos(math.radians(angle)), math.sin(math.radians(angle)); N = 6
    def ahead(x, y): return y < py and (px - tx)*(y - ty) - (py - ty)*(x - tx) < 0
    y, x = eye; black, skin = g[y][x], g[y][x-1]; g = [r[:] for r in g]
    for j in (0, 1): g[y+j][x:x+2] = [skin]*2   # it goes without its eye, that is put back after
    out = [[None if c is None or ahead(x + .5, y + .5) else c for x, c in enumerate(r)] for y, r in enumerate(g)]
    for y in range(H):
        for x in range(W):
            seen = {}                        # each square takes the color that covers most of it
            for i in range(N):
                for j in range(N):
                    dx, dy = x + (i + .5)/N - tx, y + (j + .5)/N - ty; u, v = tx + dx*co + dy*si, ty - dx*si + dy*co; c = g[int(v)][int(u)] if 0 <= v < H and 0 <= u < W and ahead(u, v) else None
                    seen[c] = seen.get(c, 0) + 1
            if seen.pop(None, 0) < N*N*.55: out[y][x] = max(seen, key=seen.get)
    dx, dy = eye[1] + 1 - tx, eye[0] + 1 - ty; x, y = round(tx + dx*co - dy*si - 1), round(ty + dx*si + dy*co - 1)
    for j in (0, 1): out[y+j][x:x+2] = [black]*2
    return out
