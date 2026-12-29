# Turns the drawings of the animals, in ../drawings, into their sprite sheets, in ../animals.
#   python convert.py [animal...]          all of them, or only those
#   python convert.py --new [animal...]    those with a drawing in ../new, into ../new/preview
#   python convert.py --to FOLDER [animal...]
import inspect, os, re, shutil, sys
from sheet import save
from tools import *
from leap import leaning
from monster import monster
from prowl import POSES as PACES, SIDE, prowling
from slither import slithering
from wing import flapping
from walk import WALKS, POSES, Walk, nod, rgb, sides, smaller, thicker

def white(c, lo, hi, a, b, warm=(1, .985, .95)):   # the same shade, in white
    k = a + (b - a) * min(1, max(0, (lum(c) - lo) / (hi - lo))); return tuple(round(255*k*w) for w in warm)
def small(f, w, h): return [shrink(g, w, h) for g in f]

STRIDES = {}                                # of each walk, for the stride of animal.json
def walking(animal, stands, *others, legs=None, k=1, seated=()):   # the poses of its walk, from the drawing where it stands, and the others on the same canvas; the seated have their legs as they are drawn. legs is another drawing, to take only them from
    if k != 1: stands, *others = scaled([stands, *others], k); legs = legs and scaled([legs], k)[0]
    spec = smaller(WALKS[animal], k); w = Walk(stands, spec, legs); STRIDES[f'{animal} at {k}' if k != 1 else animal] = round(2*w.cycle/POSES, 2)
    f = w.poses() + [sides(thicker(g, spec)) for g in (stands, *others)] + [sides(g) for g in seated]; H = max(map(len, f))
    f = tight([[[None]*len(g[0])]*(H - len(g)) + g for g in f]); return f[:POSES], *([g] for g in f[POSES:])

# Each recipe gives {name: [poses]}. A picture is <animal>/<name>-<number>.png, and poses that are the same are one.

def rabbit():
    p = poses('rabbit', 2, 2); go, stay = p[:2], together(p[2], [p[3]])
    pink = lambda c: c[0] - c[1] > 60 and c[2] > 90 and c[2] > .85 * c[1]
    snow = lambda g: [[c if c is None or lum(c) < .13 or lum(c) > .985 or pink(c) else white(c, .25, .85, .7, 1) for c in r] for r in g]
    far_go, far_stay = [shrink(g, w, 9) for g, w in zip(go, (16, 15))], small(stay, 13, 15)
    all = {}
    for n, f in (('', lambda g: g), ('white-', snow)):
        for name, frames in (('near-going', go), ('near-staying', stay), ('far-going', far_go), ('far-staying', far_stay)): all[n + name] = [f(g) for g in frames]
    return all

def squirrel():
    p = poses('squirrel', 2, 2); return {'near-going': p[:2], 'near-staying': together(p[2], [p[3]])}

def ducks():
    p = poses('ducks', 2, 2); q = poses('rare-ducks', 2, 2); go, young = together(p[0], [p[1]]), together(p[2], [p[3]])
    def plumes(g):                          # the duck in white: only the eye and the bill keep their colors
        W = len(g[0])
        return [[c if c is None or lum(c) > .985 or x >= W-5 and y < 8 and c[0]-c[2] > 60 or y < 6 and W-9 <= x < W-4 and lum(c) < .2
                 else white(c, .12, .85, .7, 1) for x, c in enumerate(r)] for y, r in enumerate(g)]
    all = {'near-young': young, 'middle-young': small(young, 9, 7)}
    for n, f, h in (('', go, 12), ('white-', [plumes(g) for g in go], 12), ('sailor-', together(q[0], [q[1]]), 15), ('black-', together(q[2], [q[3]]), 13)):
        all[n + 'near-going'], all[n + 'middle-going'] = f, small(f, 20, h)
    return all

def fish():
    a, b = poses('fish-silver-and-koi', 3, 2), poses('fish-trout-and-perch', 3, 2)
    return {'near-going': a[:3], 'koi-near-going': a[3:], 'trout-near-going': b[:3], 'perch-near-going': b[3:], 'salmon-near-going': poses('salmon', 3, 1)}

def adrift():
    p = poses('bottle-and-boat', 2, 2); return {'near-going': together(p[0], [p[1]]), 'boat-near-going': together(p[2], [p[3]])}

def ufo():                                  # its lights go on in turn, and the dome shines a little less
    u = poses('ufo-and-birds', 1, 1, (0, 16))[0]; R, Y, G = (255, 90, 74), (255, 215, 90), (109, 255, 154)
    row = max(range(3, len(u)), key=lambda y: sum(1 for x in range(1, len(u[0])) if u[y][x] and lum(u[y][x]) < .3 and u[y][x-1] and lum(u[y][x-1]) >= .3)); runs = []
    for x, c in enumerate(u[row]):
        if c and lum(c) < .3: (runs[-1].append(x) if runs and runs[-1][-1] == x-1 else runs.append([x]))
    dome = {c: tuple(round(v*.72) for v in c) for r in u[:row-1] for c in r if c and c[1] - c[0] > 25 and c[2] - c[0] > 25}
    u = [[dome.get(c, c) for c in r] for r in u]; frames = []
    for lit in ({0: R, 4: R}, {1: Y, 3: Y}, {2: G}):
        g = [r[:] for r in u]
        for k, c in lit.items():
            for x in runs[k]: g[row][x] = c
        frames.append(g)
    return {'far-going': frames}

def birds():                                # the body stays at the same height
    b = poses('ufo-and-birds', 4, 1, (16, 32)); W = max(len(g[0]) for g in b); frames = []
    for g, top in zip(b, (0, 1, 2, 1)): frames.append(pad(g, W, 5, (W - len(g[0]))//2, top))
    return {'far-going': frames}

def gock():                                 # all of them as wide, for it not to shake
    def blink(g):                           # the same pose, with a line where each eye was
        g = [r[:] for r in g]; W = len(g[0]); dark = min((c for r in g for c in r if c), key=lum); half = len(g)//2 + 1
        eye = [(y, x) for y in range(half) for x in range(W) if g[y][x] == dark]; mid = sum(x for _, x in eye)/len(eye)
        for side in (-1, 1):
            e = [(y, x) for y, x in eye if (x - mid)*side > 2]; y0, y1 = min(y for y, _ in e), max(y for y, _ in e); x0, x1 = min(x for _, x in e), max(x for _, x in e)
            skin = g[y1][x0-1] if side < 0 else g[y1][x1+1]
            for y in range(y0, y1+1):
                for x in range(x0-1, x1+2):
                    if g[y][x] == dark or lum(g[y][x]) > .9: g[y][x] = skin
            for x in range(x0, x1+1): g[(y0+y1+1)//2][x] = dark
        return g
    def low(*f):                            # without the empty rows over their heads
        n = min(next(i for i, r in enumerate(g) if any(r)) for g in f); return [g[n:] for g in f]
    p = poses('gock', 3, 2); walk = together(p[0], [p[1]]); wave = together(p[3], [p[4]]); sit, w1, w2, g1, g2 = together(p[2], [*wave, *walk])
    walk, still = low(g1, g2), low(sit, w1, w2)
    return {'near-going': walk, 'near-staying': still[:1], 'near-blink': [blink(still[0])], 'near-wave': still[1:]}

def butterfly():                            # the feelers and the spots of its wings are thin, and count more
    worth = {(253, 230, 175): 4, (61, 9, 3): 2.5, (249, 87, 0): 1.3, (252, 131, 1): 1.3, (253, 152, 1): 1.3}
    return {'near': tight([finer(g, 2.25, worth) for g in tight(lined(poses('butterfly', 2, 2)))])}
def dragonfly(): return {'near': tight(lined(poses('dragonfly', 2, 2)))}
def otter(): return {'near': tight(lined(poses('otter', 2, 2)))}
def nessie(): return monster(poses('nessie', 2, 2))
def woodpecker():                           # the second pose is the strike: its head is a little back, for only the bill to go into the bark
    p = tight(scaled(lined(poses('woodpecker', 2, 2)), .75)); g = p[1]
    for y, n in enumerate((5, 5, 5, 5, 3, 1)): g[y] = g[y][n:] + [None]*n
    return {'near': p}

def firefly():                              # the eye is not to shine as the tail, which is the same in all: the light of the small fireflies
    v = tight(lined(poses('firefly', 2, 2))); glow = {c for g in v for r in g for c in r if c and c[0] > 200 and c[2] < c[0]-20 and c[1] > 130}
    v = tight(half([[[(214, 220, 196) if c in glow and x > len(r)//2 else c for x, c in enumerate(r)] for r in g] for g in v]))
    for g in v:
        for y in (5, 6): g[y][1:3] = [(250, 255, 176)]*2
    return {'near': v}

def frog():                                 # the eye is drawn again after it is reduced, for it to have its gold, its light and its dark
    gold, light, dark = (249, 170, 9), (254, 248, 206), (57, 37, 6)
    def small(g):
        out = finer(g, 1.5, {}); eye = [(y, x) for y, r in enumerate(g) for x, c in enumerate(r) if c == dark]
        y, x = round(min(y for y, _ in eye)/1.5), round(min(x for _, x in eye)/1.5)
        for r, row in enumerate(((dark, gold, light, dark), (None, gold, dark, dark))):
            for c, q in enumerate(row):
                if q: out[y+r][x+c-1 if x+c-1 >= 0 else 0] = q
        return out
    p = poses('frog', 2, 2); return {'near-staying': tight([small(g) for g in tight(together(p[0], [p[1], p[3]]))]), 'near-leaping': tight([small(tight([p[2]])[0])])}

def turtle():                               # without its legs, which are under the water; the shell comes up little by little after the head
    p = poses('turtle', 2, 2); q = tight(scaled(lined(p[:3]), .75)); foot = max(y for y, r in enumerate(q[2]) if sum(c is not None for c in r) > .45*len(r)) + 1
    swim = tight([g[:foot] for g in q]); body = swim[2]; W, H = len(body[0]), len(body)
    head = tight(scaled([p[3]], .75))[0]; right = max(x for r in body for x, c in enumerate(r) if c)
    return {'near-going': swim, 'near-rising': [pad(head, W, H, right + 1 - len(head[0]), H - len(head)), *(pad(body[:H-k], W, H, 0, k) for k in (6, 4, 2))]}

def kingfisher():                           # the last pose is the second one, with the fish of the fourth in its bill
    p = poses('kingfisher', 2, 2); tip = len(p[1][0]) - 1; row = next(y for y, r in enumerate(p[1]) if r[tip]); cut = 27
    prey = [(y, x, c) for y, r in enumerate(p[3]) for x, c in enumerate(r) if c and x >= cut]; y0 = min((x, y) for y, x, _ in prey)[1]
    w2 = pad(p[1], len(p[1][0]) + 8, len(p[1]) + 8)
    for y, x, c in prey: w2[row + y - y0][tip - 1 + x - cut] = c
    return {'near': tight(half(lined([*p, w2])))}

def fox():                                  # the far one has smaller squares, to be shown at 0.67
    p = [*poses('fox', 2, 2), *poses('fox-standing', 2, 1)]; still, (body,) = joined(together(p[4], [p[5], p[3]]), tight(grounded(cells('fox-walking')))[2:3], 0); low = 14
    stand = [r[:] for r in body[:low]] + still[0][low:]    # the body and the tail of one drawing, on the legs of the other
    for y in range(low, len(stand)): stand[y][:11] = [None]*11
    blink = [r[:26] + still[1][y][26:] if y < 9 else r for y, r in enumerate(stand)]; all = {}
    for n, k in (('', 1), ('far-', .77)):
        walk, a, b, c = walking('fox', stand, blink, still[2], k=k); all.update({n + 'walking': walk, n + 'standing': a + b, n + 'sniffing': c})
    return all

def flaps(name, n=8, like=None, rows=2):   # by code, from the wings up to the wings down: the first and the last pose of the drawing. rows is 1 for a drawing with only those two
    return flapping(tight(poses(name, 2, rows, fixed=True)), n, like and tight(poses(like, 2, rows, fixed=True)))
def owl():
    return {'near': flaps('owl'),
            'perched': tight(poses('owl-perched', 2, 2, fixed=True))}
def raccoon():
    f = tight(poses('raccoon-resting', 2, 2, fixed=True)); legs, fur = [r[:] for r in f[0][10:]], (143, 123, 125)
    for g in f:
        if g[10:] == legs:                    # the near legs have the color of the body down to the knee
            for y in range(10, 13): g[y] = [fur if c and x in (8, 9, 10, 20, 21) else c for x, c in enumerate(g[y])]
        g[-1][22] = None                      # its front feet are two
    walk, *stay = walking('raccoon', *f); return {'walking': walk, 'resting': sum(stay, [])}
def deer():
    walk, *stay = walking('deer', *tight(poses('deer-resting', 2, 2, fixed=True))); return {'walking': walk, 'resting': sum(stay, [])}
def beaver(): return {'near': tight(poses('beaver', 2, 2, fixed=True))}
def heron(): return {'near': flaps('heron')}
def hummingbird(): return {'near': flaps('hummingbird', 6)}
def bat(): return {'near': flaps('bat', 6)}
def bee():
    frames = tight(poses('bee', 2, 2, fixed=True) + poses('bee-resting', 2, 2, fixed=True))
    return {'near': frames[:4], 'resting': frames[4:]}
def crow(): return {'near': flaps('crow', 6), 'perched': tight(poses('crow-perched', 2, 2, fixed=True))}
def goose(): return {'near': tight(poses('goose', 2, 2, fixed=True))}
def loon():                                 # all of them end on the last row, where the water is
    def low(g): n = next(i for i, r in enumerate(g[::-1]) if any(r)); return [[None]*len(g[0])]*n + g[:len(g)-n]
    frames = tight([low(g) for g in poses('loon', 2, 2, fixed=True) + poses('loon-diving', 2, 2, fixed=True)])
    return {'near': frames[:4], 'diving': frames[4:]}
def swan(): return {'near': tight(poses('swan', 2, 2, fixed=True))}

# Those of Brazil have a drawing for each thing they do. All of its poses are on equal cells, and what is done in one place shares a canvas.
def cells(name): return poses(name, 2, 2, fixed=True)
def grounded(ps):                           # all of them end on the last row, where the ground or the water is
    out = []
    for g in ps: n = next(i for i, r in enumerate(g[::-1]) if any(r)); out.append([[None]*len(g[0])]*n + g[:len(g)-n])
    return out
def shared(**names):                        # {name: drawing} on one canvas, four poses each
    frames = tight([g for s in names.values() for g in cells(s)]); return {n: frames[i*4:i*4+4] for i, n in enumerate(names)}

def amazon_parrot(): return {'flying': flaps('amazon-parrot-flying'), **shared(perched='amazon-parrot-perched', walking='amazon-parrot-walking')}
def blue_and_yellow_macaw():
    return {'flying': flaps('blue-and-yellow-macaw-flying'),
            **shared(perched='blue-and-yellow-macaw-perched', preening='blue-and-yellow-macaw-preening')}
def hyacinth_macaw():
    return {'flying': flaps('hyacinth-macaw-flying'),
            **shared(perched='hyacinth-macaw-perched', preening='hyacinth-macaw-preening', calling='hyacinth-macaw-calling')}
def scarlet_macaw():                        # its wing is as red as its body: the one of the blue and yellow macaw, that has the same shape, tells where it is
    return {'flying': flaps('scarlet-macaw-flying', like='blue-and-yellow-macaw-flying'), **shared(perched='scarlet-macaw-perched', swaying='scarlet-macaw-tail-sway')}
def toco_toucan(): return {'flying': flaps('toco-toucan-flying'), **shared(perched='toco-toucan-perched', feeding='toco-toucan-feeding')}
def capybara():
    f, w = tight(cells('capybara-walking')[:1] + cells('capybara-resting')), tight(grounded(cells('capybara-swimming') + cells('capybara-diving')))
    walk, _, *rest = walking('capybara', *f); return {'walking': walk, 'resting': sum(rest, []), 'swimming': w[:4], 'diving': w[4:]}
def giant_anteater():                       # it has one drawing: its head goes down to look for ants, and its tongue comes out
    stand = tight(poses('giant-anteater', 1, 1))[0]; pink = (232, 150, 150); down = [nod(stand, 34, 47, n) for n in (3, 5, 6)]; licks = []
    y, x = max((y, x) for y, r in enumerate(down[2]) for x, c in enumerate(r) if c and x > 44)
    for n in (1, 3):
        g = [r[:] + [None]*3 for r in down[2]]
        for i in range(n): g[min(len(g) - 1, y + (i + 1)//2)][x + 1 + i] = pink
        licks.append(g)
    wide = lambda g: [r + [None]*(len(stand[0]) + 3 - len(r)) for r in g]
    walk, stand, *f = walking('giant_anteater', *map(wide, (stand, *down, *licks))); return {'walking': walk, 'standing': stand, 'foraging': sum(f[:3], []), 'licking': sum(f[3:], [])}
def standing(name):                         # the third pose of the drawing, the same with the tip of its tail up, and the fourth, that has its head down
    f = tight(grounded(cells(name))); stand, tip = f[2], 6
    return stand, [[(stand[y+1][x] if y+1 < len(stand) else None) if x < tip else c for x, c in enumerate(r)] for y, r in enumerate(stand)], f[3]
def near_and_far(animal, name, head_down):
    all = {}
    for n, k in (('', 1), ('far-', .7)):
        walk, a, b, c = walking(animal, *standing(name), k=k); all.update({n + 'walking': walk, n + 'standing': a + b, n + head_down: c})
    return all
def jaguar(): return near_and_far('jaguar', 'jaguar', 'drinking')
def maned_wolf(): return near_and_far('maned_wolf', 'maned-wolf', 'sniffing')
def golden_lion_tamarin():                  # it walks by code, and leans as it leaps; as it sits, it blinks and has its head a row down or up
    a, b, walk, sits = poses('golden-lion-tamarin', 2, 2); sits = [[None]*len(sits[0])] + sits; low, back, lid = 14, 25, (121, 31, 22)
    blink = [[lid if c and y < low and x > 36 and lum(c) > .8 else c for x, c in enumerate(r)] for y, r in enumerate(sits)]
    def head(n):                             # with its mane, whole
        out = [r[:back] + ([None]*(len(r) - back) if y < low - (n < 0) else r[back:]) for y, r in enumerate(sits)]
        for y in range(1, low):
            for x in range(back, len(sits[0])):
                if sits[y][x]: out[y+n][x] = sits[y][x]
        return out
    still, air = [sits, blink, head(1), head(-1)], [leaning(a, 2, 32), a, b, leaning(b, -2, 33)]; H = max(len(g) for g in air + still)
    nose = lambda g: max(x for r in g[:12] for x, c in enumerate(r) if c)   # where it is the same in all
    f = tight([pad(g, 60, H, 52 - nose(g), H - len(g)) for g in still + air])
    return {'watching': f[:4], 'jumping': f[4:], 'walking': walking('golden_lion_tamarin', walk)[0]}
def sloth(): return shared(climbing='sloth-climbing', sleeping='sloth-sleeping')   # it hangs: its hands are on the first row
def anaconda():                             # the water covers it from the row where the first pose of diving ends
    dive = cells('anaconda-diving'); line = max(y for y, r in enumerate(dive[0]) if any(r)) + 1
    f = tight([g[:line] for g in cells('anaconda-swimming') + dive]); return {'swimming': f[:4], 'diving': f[4:],
        **crawling(tight(slithering(tight(cells('anaconda-swimming')), 33, [(3, 6), (3, 7), (2, 8), (4, 8)])))}   # ashore, by code
def crawling(f): return {'slithering': f[:-2], 'tasting': [f[0]] + f[-2:]}
def caiman(): return {**shared(swimming='caiman-swimming', diving='caiman-diving'), **shared(basking='caiman-basking')}
def pink_river_dolphin():
    f = shared(surfacing='pink-river-dolphin-surfacing', diving='pink-river-dolphin-diving'); return {**f, **shared(jumping='pink-river-dolphin-jumping')}
def blue_morpho(): return shared(flying='blue-morpho-flying', resting='blue-morpho-resting')

# Those of the winter.
def runner(name):                           # it runs in the first two poses of its drawing, and stays in the others
    return {'near-going': poses(name, 2, 2)[:2], 'near-staying': tight(cells(name)[2:])}
def snowshoe_hare(): return runner('snowshoe-hare')
def ermine(): return runner('ermine')
def cardinal(): return {'near': flaps('cardinal', 6, rows=1), 'perched': tight(cells('cardinal-perched'))}
def snowy_owl(): return {'near': flaps('snowy-owl', rows=1), 'perched': tight(cells('snowy-owl-perched'))}
def moose():                                # it has one drawing: it blinks, and its head goes down to smell the snow
    stand = tight(poses('moose', 1, 1))[0]; blink = [r[:] for r in stand]; blink[16][50:52] = [stand[16][49]]*2; blink[17][50:52] = [stand[21][36]]*2
    def lower(n): return [r[:43] + d[43:] if y > 28 else d for y, (r, d) in enumerate(zip(stand, nod(stand, 31, 45, n)))]   # not its legs
    walk, *stay = walking('moose', stand, blink, *map(lower, (1, 2, 3))); f = sum(stay, [])
    return {'walking': walk, 'standing': f[:2], 'smelling': f[2:]}

# Those that walk by code, and then sit, sleep or fish.
def placed(stand, dx, *ps): return [pad(g, len(stand[0]), len(g), dx) for g in ps]   # as wide as the one that stands, for the front feet to stay where they are
def lids(g, shut):                          # the same pose, with other colors on some squares: {(row, column): color}
    out = [r[:] for r in g]
    for (y, x), c in shut.items(): out[y][x] = c
    return out
def breath(g):                              # one that sleeps: the top of its back gets a square wider on each side
    x = [i for i, c in enumerate(g[0]) if c]; return lids(g, {(0, x[0]-1): g[0][x[0]], (0, x[-1]+1): g[0][x[-1]]})
def wolf():
    p = poses('wolf', 2, 2); shut = lids(p[0], {(6, 46): p[0][6][47], (7, 45): p[0][7][46]})
    walk, a, b, *f = walking('wolf', p[0], shut, seated=placed(p[0], 18, p[1], p[3], p[2]))
    return {'walking': walk, 'standing': a + b, 'sitting': f[0], 'howling': f[1] + f[2]}
def painted(g, *boxes):                    # the same drawing, with (row, to, column, to, color) of each box
    g = [r[:] for r in g]
    for y0, y1, x0, x1, c in boxes:
        for y in range(y0, y1): g[y][x0:x1] = [rgb(c) if isinstance(c, str) else c]*(x1 - x0)
    return g
def with_others(walk, *others):             # on the canvas of a walk with joints
    f = walk + [[[None]*SIDE + r + [None]*SIDE for r in g] for g in others]; H = max(map(len, f)); f = tight([[[None]*len(g[0])]*(H - len(g)) + g for g in f]); return f[:PACES], *f[PACES:]
def bear():                                 # the body goes without its legs, and with fur where they were
    p = [[r + [None]*(58 - len(r)) for r in g] for g in poses('bear', 2, 2)]; shut = lids(p[0], {(9, 47): p[0][9][46], (9, 48): p[0][9][46]})
    fur, edge, dark = '#6b4326', '#54321d', '#452a18'
    body = painted(p[0], (15, 23, 13, 14, fur), (17, 23, 15, 16, fur), (17, 23, 24, 25, fur), (18, 23, 25, 30, fur), (23, 36, 0, 58, None),
        (23, 24, 5, 40, fur), (24, 25, 6, 38, dark), (24, 25, 6, 7, edge), (25, 26, 8, 36, dark), (26, 27, 14, 31, dark), (23, 24, 5, 6, edge))
    walk, a, b, *f = with_others(prowling(body, (10.5, 33), (21, 37), dict(fur=fur, edge=edge, light='#80502c', foot='#331f13', far=dark) | {'far foot': '#331f13'}), p[0], shut, *p[1:])
    return {'walking': walk, 'standing': [a, b], 'fishing': f}
def polar_bear():                           # as the bear
    p = poses('polar-bear', 2, 2); fur = p[0][9][48]; shut = lids(p[0], {(10, 50): fur, (10, 51): fur})
    fur, pale, edge = '#f6ead2', '#ecdfbf', '#d2bd9c'; W = len(p[0][0])
    body = painted(p[0], (15, 19, 12, 14, fur), (19, 23, 12, 13, fur), (19, 23, 13, 14, pale), (12, 20, 25, 34, fur), (20, 21, 25, 34, pale),
        (21, 23, 25, 28, pale), (21, 22, 28, 39, fur), (22, 23, 28, 39, pale), (21, 23, 41, W, None), (23, 36, 0, W, None),
        (23, 24, 4, 41, pale), (23, 24, 4, 6, edge), (23, 24, 38, 41, edge), (24, 25, 5, 40, edge), (25, 26, 7, 38, edge), (26, 27, 10, 34, edge))
    ink = dict(fur=fur, edge=edge, light='#fff3df', foot=edge, far='#8a7763') | {'far foot': '#695949', 'front shin': fur, 'hind shin': pale}
    walk, a, b, *f = with_others(prowling(body, (10.5, 34), (21, 40), ink), p[0], shut, *placed(p[0], 0, p[1]), *placed(p[0], 12, *p[2:]))
    return {'walking': walk, 'standing': [a, b], 'sniffing': f[:1], 'sitting': f[1:]}
def dog():                                  # the far front leg goes up to under its chest
    p = poses('dog', 2, 2); legs = lids(p[0], {(15, x): p[0][17][28] for x in range(27, 31)})
    walk, a, b, *f = walking('dog', p[0], lids(p[0], {(4, 28): p[0][4][27], (4, 29): p[0][4][27]}),
        seated=placed(p[0], 9, p[1], lids(p[1], {(4, 16): p[1][4][15], (4, 17): p[1][4][15]}), p[2]) + placed(p[0], 1, p[3], breath(p[3])), legs=legs)
    return {'walking': walk, 'standing': a + b, 'sitting': sum(f[:3], []), 'sleeping': sum(f[3:], [])}
def cat():                                  # the orange one is the gray one in other colors
    p = poses('cat', 2, 2); walk, a, *f = walking('cat', p[0], seated=placed(p[0], 7, *p[1:3]) + placed(p[0], 3, p[3], breath(p[3])))
    all = {'walking': walk, 'standing': a, 'sitting': f[0] + f[1], 'sleeping': f[2] + f[3]}
    dyed = {rgb(k): rgb(v) for k, v in {'#7f858f': '#e8923a', '#454a55': '#b5601f', '#a9afb8': '#f7b765', '#3a3e48': '#93451e', '#f4ece0': '#fbe9d0', '#c4bcb0': '#dcba90'}.items()}
    return {**all, **{'orange-' + n: [[[dyed.get(c, c) for c in r] for r in g] for g in ps] for n, ps in all.items()}}

def penguin():                              # it has two legs: the bodies of its drawing go over feet made by code, that stay where they are on the ground
    stand, near, far, call = cells('penguin'); H, W = 32, 48; wide, dark, light = 12, (24, 28, 37), (58, 63, 78); f = []
    top = min(y for y, r in enumerate(stand) if any(r)); hip = min(x for x, c in enumerate(stand[top]) if c) + 1   # of the head, which is at the same place in the three
    at = lambda g: min(x for x, c in enumerate(g[top]) if c) + 1
    for n in range(wide):                   # a foot is on the ground for 7 of the 12, and goes back a square in each
        g, up = [[None]*W for _ in range(H)], int(n % 6 in (3, 4)); body = (near, stand, far, stand)[(n + 1) % wide//3]
        def foot(k, c, x):
            down = k < 7; go = 3 - k if down else (-3, -1, 1, 3, 4)[k - 7]; y = top + 25 - (not down); ankle = hip + x + go
            for i in range(-1, 4): g[y][ankle + i] = c if i < 3 or down else None
            for j in range(top + 22, y): g[j][round(hip + x + go*(j - top - 21)/4)] = g[j][round(hip + x + go*(j - top - 21)/4) + 1] = c
        foot((n + 6) % wide, dark, 2); foot(n, light, 0)
        for y in range(top, top + 23):
            lean = int(y < top + 9 and n % 6 < 2)   # its head goes ahead as a foot lands
            for x, c in enumerate(body[y]):
                if c and 0 <= x + hip - at(body) + lean < W: g[y - up][x + hip - at(body) + lean] = c
        f.append(g)
    eye = [(y, x) for y in range(top, top + 6) for x, c in enumerate(stand[y]) if c == (12, 14, 20)]; y0, x1 = min(eye)
    shut = lids(stand, {(y0, x1 - 1): stand[y0][x1 - 2], (y0, x1): stand[y0][x1 - 2], (y0 + 1, x1 - 1): dark, (y0 + 1, x1): dark})
    call = pad(call, W, H, hip - min(x for x, c in enumerate(call[top]) if c) - 1); f = tight(f + [stand, shut, call]); walk, stay = f[:wide], f[wide:]
    flop, *lies = cells('penguin-sliding'); feet = lambda g: max(y for y, r in enumerate(g) if any(r))
    flop, *lies = [pad(g, W, H, 0, H - 1 - feet(g)) for g in (flop, *lies)]; lies = tight(lies)
    return {'walking': walk, 'standing': stay[:2], 'calling': stay[2:], 'flopping': [trim(flop), trim(lies[0])], 'sliding': lies[1:]}

RECIPES = [birds, fish, ducks, squirrel, rabbit, ufo, adrift, gock, butterfly, dragonfly, firefly, frog, otter, turtle, kingfisher, woodpecker, fox, nessie,
           owl, raccoon, deer, beaver, heron, hummingbird, bat, bee, crow, goose, loon, swan,
           amazon_parrot, blue_and_yellow_macaw, hyacinth_macaw, scarlet_macaw, toco_toucan, capybara, giant_anteater, jaguar, maned_wolf,
           golden_lion_tamarin, sloth, anaconda, caiman, pink_river_dolphin, blue_morpho,
           snowshoe_hare, ermine, cardinal, snowy_owl, moose, wolf, bear, polar_bear, dog, cat, penguin]

def write(folder, animal, drawn):
    n = save(folder, animal, drawn); print(animal, n, 'poses' + ''.join(f'; stride {v}{k[len(animal):]}' for k, v in STRIDES.items() if k.split(' at ')[0] == animal))

def drawings(recipe): return set(re.findall(r"'([^']+)'", inspect.getsource(recipe))) & SIZE.keys()

if __name__ == '__main__':
    asked = sys.argv[1:]; folder = os.path.join(HOME, 'animals'); new = os.path.join(HOME, 'new'); names = [f.__name__ for f in RECIPES]
    fresh = '--new' in asked; asked = [a for a in asked if a != '--new']
    if fresh: folder = os.path.join(new, 'preview')
    if '--to' in asked: i = asked.index('--to'); folder = asked[i+1]; asked = asked[:i] + asked[i+2:]
    elif fresh: shutil.rmtree(folder, ignore_errors=True)
    for a in asked:
        if a not in names: sys.exit(f'there is no recipe for "{a}", but for {", ".join(names)}')
    if fresh:                               # only the animals that have a drawing there, the others being ready
        os.makedirs(new, exist_ok=True)     # git does not bring it
        waiting = {n[:-4] for n in os.listdir(new) if n.endswith('.png')}; DRAWINGS.insert(0, new)
        for n in sorted(waiting - set().union(*map(drawings, RECIPES))): print(f'new/{n}.png has no recipe yet')
        asked = [f.__name__ for f in RECIPES if drawings(f) & waiting and (not asked or f.__name__ in asked)]
        if not asked: sys.exit('nothing to convert in new')
    for f in RECIPES:
        if not asked or f.__name__ in asked: write(folder, f.__name__, f())

