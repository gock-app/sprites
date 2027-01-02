# Turns the drawings of the animals, in ../drawings, into their sprite sheets, in ../animals.
#   python convert.py [animal...]          all of them, or only those
#   python convert.py --new [animal...]    those with a drawing in ../new, into ../new/preview
#   python convert.py --to FOLDER [animal...]
import inspect, math, os, re, shutil, sys
import balloon, boat, bound, hoof, puppet, stride, strut
from sheet import save
from tools import *
from leap import arching, leaning
from monster import monster
from slither import slithering
from wing import flapping
from walk import SIDE, WALKS, POSES, Walk, nod, rgb, smaller, thicker, turned

def white(c, lo, hi, a, b, warm=(1, .985, .95)):   # the same shade, in white
    k = a + (b - a) * min(1, max(0, (lum(c) - lo) / (hi - lo))); return tuple(round(255*k*w) for w in warm)
def dyed(ps, colors):                       # the same poses in other colors, {from: to}; those that are not there stay
    to = {rgb(a): rgb(b) for a, b in colors.items()}; return [[[to.get(c, c) for c in r] for r in g] for g in ps]
def small(f, w, h): return [shrink(g, w, h) for g in f]

STRIDES = {}                                # of each walk, for the stride of animal.json
def walking(animal, stands, *others, k=1, seated=()):   # the poses of its walk, from the drawing where it stands, and the others on the same canvas; the seated have their legs as they are drawn
    slides = 'slide' in WALKS[animal]
    if not slides and WALKS[animal]['gait'] in ('strut', 'bound', 'hoof'): return jointed(animal, stands, *others, *seated)
    if k != 1: stands, *others = scaled([stands, *others], k)
    spec = smaller(WALKS[animal], k); still = [thicker(g, spec) for g in (stands, *others)] + list(seated)
    if slides: walk, side, go = stride.striding(still[0], spec), stride.SIDE, 2   # its coat stays as it is drawn
    else: w = Walk(stands, spec); walk, side, go = w.poses(), SIDE, round(2*w.cycle/POSES, 2)
    STRIDES[f'{animal} at {k}' if k != 1 else animal] = go; n = len(walk); f = walk + [[[None]*side + r + [None]*side for r in g] for g in still]; H = max(map(len, f))
    f = tight([[[None]*len(g[0])]*(H - len(g)) + g for g in f]); return f[:n], *([g] for g in f[n:])
def jointed(animal, stands, *others):       # as walking, for those whose legs are painted: a bird that struts, a kangaroo that bounds, and a horse or others with hooves
    spec = WALKS[animal]; gait = spec['gait']; side, go = {'strut': (strut.SIDE, strut.strutting), 'bound': (bound.SIDE, bound.bounding), 'hoof': (hoof.SIDE, hoof.stepping)}[gait]
    f, go = go(stands, spec); n = len(f); STRIDES[animal] = (n - 1)*go if gait == 'bound' else 2*go   # a hop is whole, and its first pose is that of the pauses, which its animal.json has
    f += [[[None]*side + r + [None]*side for r in g] for g in (stands, *others)]; H = max(map(len, f))
    f = tight([[[None]*len(g[0])]*(H - len(g)) + g for g in f]); return f[:n], *([g] for g in f[n:])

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

def rat():                                  # rodent.py draws the sheet; all on the same canvas
    p = [[r[3:29] for r in g[2:16]] for g in poses('rat', 4, 5, fixed=True)]; return {'running': p[:8], 'sniffing': p[8:12], 'rearing': p[12:15], 'washing': p[16:]}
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

def fish():                                 # each one leaps out of its second pose, that is level: the row it bends on, and its eye; they share a place, so all go as high and as far
    a, b, c = poses('fish-silver-and-koi', 3, 2), poses('fish-trout-and-perch', 3, 2), poses('salmon', 3, 1); all = {}
    for n, g, axis, (y, x) in (('', a[1], 3.3, (2, 9)), ('koi-', a[4], 4, (4, 11)), ('trout-', b[1], 3, (2, 13)), ('perch-', b[4], 4.5, (4, 10)), ('salmon-', c[1], 4, (3, 14))):
        g = [r[:] for r in g]
        if g[y][x+1] == g[y][x]: g[y][x+1] = g[y][x-1]   # an eye of one square
        all[n + 'near-going'], way, hop = arching(g, axis, (y, x), 24, 15, 32, (10, 12), 1.5)
    print('their leap: hop', hop, 'and speed', round(way*22/24, 1), 'with a beat of 22'); return all

def adrift():
    p = poses('bottle-and-boat', 2, 2); return {'near-going': together(p[0], [p[1]]), 'boat-near-going': together(p[2], [p[3]])}

def canoe(): return {'rowing': tight(boat.rowing(24))}   # drawn by code, in boat.py
def balloons(): return balloon.all_()                     # and these, in balloon.py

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
    worth.update({c: 2 for g in poses('butterfly', 2, 2) for r in g for c in r if c and c[0] > 205 and c not in worth})   # the other shades of its orange
    return {'near': tight([finer(g, 2.25, worth) for g in tight(lined(poses('butterfly', 2, 2), [(-3, 3), (-1, 5), (1, 3)]))])}
def dragonfly(): return {'near': tight(lined(poses('dragonfly', 2, 2)))}
def otter(): return {'near': tight(lined(poses('otter', 2, 2), [(2, -4), (5, -2), (11, -2)]))}
def nessie(): return monster(poses('nessie', 2, 2))
def woodpecker():                           # the second pose is the strike: its head is a little back, for only the bill to go into the bark
    p = tight(scaled(lined(poses('woodpecker', 2, 2)), .75)); g = p[1]
    for y, n in enumerate((5, 5, 5, 5, 3, 1)): g[y] = g[y][n:] + [None]*n
    return {'near': p}

def firefly():                              # the eye is not to shine as the tail, which is the same in all: the light of the small fireflies
    v = tight(lined(poses('firefly', 2, 2), [(-2, 2), (-1, 2), (-1, 1)])); glow = {c for g in v for r in g for c in r if c and c[0] > 200 and c[2] < c[0]-20 and c[1] > 130}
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
    return {'near': tight(half(lined([*p, w2], [(-2, 11), (-4, 4), (1, 0), (-2, 11)])))}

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
    f = tight(poses('raccoon-resting', 2, 2, fixed=True))
    for g in f: g[-1][22] = None              # its front feet are two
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
    walk, f = afoot('giant_anteater', stand, list(map(wide, (stand, *down, *licks)))); return {'walking': walk, 'standing': f[:1], 'foraging': f[1:4], 'licking': f[4:]}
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
def pink_river_dolphin():                   # its leap is out of the third pose of its drawing, that is level
    f, way, hop = arching(tight([cells('pink-river-dolphin-jumping')[2]])[0], 8, (6, 28), 30, 15, 60, (14, 18)); print('its leap: hop', hop, 'and speed', round(way*20/len(f), 1), 'with a beat of 20')
    return {**shared(surfacing='pink-river-dolphin-surfacing', diving='pink-river-dolphin-diving'), 'jumping': f}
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
def bear():
    p = [[r + [None]*(58 - len(r)) for r in g] for g in poses('bear', 2, 2)]; shut = lids(p[0], {(9, 47): p[0][9][46], (9, 48): p[0][9][46]})
    walk, f = afoot('bear', p[0], [p[0], shut, *p[1:]]); return {'walking': walk, 'standing': f[:2], 'fishing': f[2:]}
def polar_bear():
    p = poses('polar-bear', 2, 2); fur = p[0][9][48]; shut = lids(p[0], {(10, 50): fur, (10, 51): fur})
    walk, f = afoot('polar_bear', p[0], [p[0], shut, *placed(p[0], 0, p[1]), *placed(p[0], 12, *p[2:])]); return {'walking': walk, 'standing': f[:2], 'sniffing': f[2:3], 'sitting': f[3:]}
def dog():
    p = poses('dog', 2, 2)
    walk, a, b, *f = walking('dog', p[0], lids(p[0], {(4, 28): p[0][4][27], (4, 29): p[0][4][27]}),
        seated=placed(p[0], 9, p[1], lids(p[1], {(4, 16): p[1][4][15], (4, 17): p[1][4][15]}), p[2]) + placed(p[0], 1, p[3], breath(p[3])))
    return {'walking': walk, 'standing': a + b, 'sitting': sum(f[:3], []), 'sleeping': sum(f[3:], [])}
def ginger(c):                              # a gray of its fur in orange, as light as it was; its eyes, and its nose stay
    if c[0] > c[2] + 8 and c[0] - c[1] < 24 and lum(c) > .5: return c[0], round(c[1]*.98), round(c[2]*.93)   # its white is a little warmer
    if c[0] > c[2] + 8 or c[1] > c[0] + 40 or lum(c) < .1: return c
    ramp = ((.17, '#7a3717'), (.24, '#93451e'), (.30, '#b5601f'), (.52, '#e8923a'), (.69, '#f7b765'), (.85, '#fcd9a0')); k = min(ramp[-1][0], max(ramp[0][0], lum(c)))
    (a, p), (b, q) = next((u, v) for u, v in zip(ramp, ramp[1:]) if k <= v[0]); return tuple(round(m + (n - m)*(k - a)/(b - a)) for m, n in zip(rgb(p), rgb(q)))
def cat():                                  # the orange one is the gray one in other colors
    p = poses('cat', 2, 2); walk, a, *f = walking('cat', p[0], seated=placed(p[0], 7, *p[1:3]) + placed(p[0], 3, p[3], breath(p[3])))
    all = {'walking': walk, 'standing': a, 'sitting': f[0] + f[1], 'sleeping': f[2] + f[3]}
    return {**all, **{'orange-' + n: [[[c and ginger(c) for c in r] for r in g] for g in ps] for n, ps in all.items()}}

# Those of the farm. Their walk and their other poses are over the same feet.
def left(g): return next(x for x in range(len(g[0])) if any(r[x] for r in g))
def afoot(name, stand, still):              # the walk by code of the one that stands, and its other poses, all from the same cells
    spec, g = WALKS[name], tight([stand])[0]; gait = spec['gait']; side = {'strut': strut.SIDE, 'bound': bound.SIDE}.get(gait, SIDE)
    if 'slide' in spec: walk, side = stride.striding(g, spec), stride.SIDE; STRIDES[name] = 2   # its coat stays as it is drawn
    elif 'cycle' in spec: walk, side = puppet.walking(g, spec), puppet.SIDE; STRIDES[name] = 2*spec.get('go', 1)   # its legs have joints
    elif gait in ('walk', 'trot', 'pace'): w = Walk(g, spec); walk = w.poses(); STRIDES[name] = round(2*w.cycle/len(walk), 2)
    else: walk, go = {'strut': strut.strutting, 'bound': bound.bounding, 'hoof': hoof.stepping}[gait](g, spec); STRIDES[name] = (len(walk) - 1)*go if gait == 'bound' else 2*go
    return over(walk, side, stand, still)
def over(walk, side, stand, still):         # the poses of a walk, that has so many empty columns on each side, and the others, on one canvas
    n, H, dx = len(walk), len(stand), side - left(stand); right = lambda g: max(x for r in g for x, c in enumerate(r) if c) + 1
    more = max(0, *(-dx - left(g) for g in still)); W = max(len(walk[0][0]), *(right(g) + dx for g in still)) + more
    f = tight([pad(g, W, H, more, H - len(g)) for g in walk] + [pad(g, W, H, dx + more) for g in still]); return f[:n], f[n:]
def farm(sheet, line, front, neck=None):   # line: the color of a shut eye; front: the first column ahead of its legs; neck: (top, chest, angles) of how it turns on its way to the ground
    p = grounded(cells(sheet)); x0, up = left(p[0]), len(p[0]) - len(tight(p[:1])[0]); y, x = next((y, x) for y, r in enumerate(p[0]) for x, c in enumerate(r) if c == rgb('#141012')); skin = p[0][y][x-1]
    still = [p[0], lids(p[0], {(y, x): skin, (y, x+1): skin, (y+1, x): rgb(line), (y+1, x+1): rgb(line)})]; at = lambda c: (c[0] + x0, c[1] + up)
    if neck: still += [turned(p[0], at(neck[0]), at(neck[1]), a, (y, x)) for a in neck[2]]
    walk, f = afoot(sheet.replace('-', '_'), p[0], still + [p[1], nod(p[1], front + x0 - 1, front + x0, -1), p[2], p[3]]); return walk, f[:2], f[2:-2], f[-2:]
def horse():                                # the black one and the white one are the brown one in other colors
    walk, stand, graze, (swish, rest) = farm('horse', '#5a3420', 48, ((34, 14), (47, 27), (18, 32))); all = {'walking': walk, 'standing': stand + [swish], 'grazing': graze, 'resting': [rest]}
    brown = '#41251a #5a3420 #7a4a2b #94613a #a2744e #af8662 #321c13 #452818 #553a29 #1f1513 #2b1d18 #3f2a22 #48332a #503c32 #604d42 #37241e #4c3226 #5c4436 #6d5647 #aca3ad #cec4c2 #efe6d8 #f3ead9 #38302c #544c45'.split()
    black = '#1b181e #26222a #34303a #45414d #54505d #666270 #121015 #1c191f #28242c #0d0b0f #131116 #1c1920 #242029 #2c2832 #393440 #17141a #221e26 #2e2a33 #3c3742 #aca3ad #cec4c2 #efe6d8 #f3ead9 #37343b #524f58'.split()
    white = '#8f8794 #b2aab2 #d3ccca #e8e3da #f1ede3 #f9f6ee #7b7482 #988f98 #b3aaae #7d736f #978b84 #b3a79c #c2b7aa #cfc5b7 #ddd4c6 #6d5e62 #8a797a #a39190 #b8a6a2 #d3ccca #e8e3da #f1ede3 #f9f6ee #4a4446 #6b6466'.split()
    return {**all, **{f'{kind}-{n}': dyed(ps, dict(zip(brown, colors))) for kind, colors in (('black', black), ('white', white)) for n, ps in all.items()}}
def cow():
    walk, stand, graze, (call, rest) = farm('cow', '#2a262b', 46, ((37, 10), (46, 24), (14, 26))); return {'walking': walk, 'standing': stand, 'grazing': graze, 'calling': [call], 'resting': [rest]}
def sheep():
    walk, stand, graze, (call, rest) = farm('sheep', '#251f27', 29); return {'walking': walk, 'standing': stand, 'grazing': graze, 'calling': [call], 'resting': [rest]}
def pig():                                  # it roots about with its snout on the ground
    walk, stand, root, (sit, sleep) = farm('pig', '#7a3f40', 32); return {'walking': walk, 'standing': stand, 'rooting': root, 'sitting': [sit], 'sleeping': [sleep]}
def wild_boar():
    walk, stand, root, (alert, rest) = farm('wild-boar', '#251c22', 29); return {'walking': walk, 'standing': stand + [alert], 'rooting': root, 'resting': [rest]}
def chickens():                             # a hen, a rooster and a chick; the hen and the chick peck at the ground
    hen, others = grounded(cells('hen')), grounded(cells('rooster-and-chicks')); y, x = next((y, x) for y, r in enumerate(hen[0]) for x, c in enumerate(r) if c == rgb('#141012')); x0 = left(hen[0]) + 16
    walk, f = afoot('hen', hen[0], [hen[0], lids(hen[0], {(y, x): hen[0][y][x-1]}), hen[1], nod(hen[1], x0 - 1, x0, -1), hen[2], hen[3]])
    struts, g = afoot('rooster', others[0], others[:2]); runs, h = afoot('chick', others[2], others[2:]); STRIDES['chickens'] = STRIDES['hen']
    return {'walking': walk, 'standing': f[:2], 'pecking': f[2:4], 'ruffling': [f[4]], 'brooding': [f[5]], 'rooster-walking': struts, 'rooster-standing': [g[0]], 'rooster-crowing': [g[1]],
            'chick-walking': runs, 'chick-standing': [h[0]], 'chick-pecking': [h[1]]}

# Those of the savanna, of the woods and of the outback. The rows and columns are those of each pose without its empty edges.
def corner(g): return next(y for y, r in enumerate(g) if any(r)), left(g)
def shut(g, lids_):                         # the same pose, with its eye shut: {(row, column): color}
    y0, x0 = corner(g); return lids(g, {(y + y0, x + x0): rgb(c) for (y, x), c in lids_.items()})
def dips(g, row, col=99, n=1):              # what is over a row, and before a column, goes down a little: it chews, or scratches
    (y0, x0), out = corner(g), [r[:] for r in g]
    for y in range(y0, y0 + row):
        for x in range(min(len(g[0]), x0 + col)): out[y][x] = g[y - n][x]
    return out
def bent(g, top, chest, angles, eye, col=0, row=0):   # its neck on the way to the ground, as in turned; what is before a column does not turn, from a row down
    (y0, x0), H = corner(g), len(g); g = pad(g, len(g[0]) + 30, H, 0); hind = [[c if x < col + x0 and y >= row + y0 else None for x, c in enumerate(r)] for y, r in enumerate(g)]; out = []
    for a in angles:
        t = turned([[None if h else c for h, c in zip(*q)] for q in zip(hind, g)], (top[0] + x0, top[1] + y0), (chest[0] + x0, chest[1] + y0), a, (eye[0] + y0, eye[1] + x0)); t = [[c or h for h, c in zip(*q)] for q in zip(hind, t)]
        for y in range(1, H - 1):              # no hole stays where it bends
            for x in range(1, len(t[0]) - 1):
                if not t[y][x] and sum(map(bool, (t[y][x-1], t[y][x+1], t[y-1][x], t[y+1][x]))) > 2: t[y][x] = t[y][x-1] or t[y][x+1]
        out.append(t)
    return out
def wild(sheet, eye, still=lambda p: p[1:], cols=2, rows=2):   # the walk, where it stands and its blink, and its other poses
    p = grounded(poses(sheet, cols, rows, fixed=True)); walk, f = afoot(sheet.replace('-', '_'), p[0], [p[0], shut(p[0], eye), *still(p)]); return walk, f[:2], f[2:]
def tiger():                                # the white one is the orange one in other colors, with blue eyes
    walk, stand, (*sniff, sit, rest) = wild('tiger', {(5, 61): '#e07b26', (5, 62): '#e07b26', (5, 63): '#e07b26', (6, 61): '#241a1c', (6, 62): '#241a1c', (6, 63): '#241a1c'}, lambda p: [*bent(p[0], (47, 14), (56, 28), (12,), (6, 62)), *p[1:]])
    all = {'walking': walk, 'standing': stand, 'sniffing': sniff, 'sitting': [sit], 'resting': [rest]}
    snow = {'#5a2912': '#5d5553', '#7d3a16': '#7b7270', '#823d16': '#807674', '#8a4d2a': '#8f8582', '#b5561b': '#b5aba6', '#ca6820': '#cdc4bd', '#e07b26': '#e3dbd2', '#f39a3c': '#f3ede4', '#f6b469': '#fbf7f0', '#e8b23c': '#7fbfe6',
            '#d8c8b0': '#dcd6cd', '#e6dac6': '#ebe6de', '#f5ecdc': '#fbf8f2', '#241a1c': '#26212a', '#1a1216': '#1b171e'}
    return {**all, **{'white-' + n: dyed(ps, snow) for n, ps in all.items()}}
def lion():
    walk, stand, (roar, sit, rest) = wild('lion', {(7, 55): '#d09a4e', (7, 56): '#d09a4e', (7, 57): '#d09a4e', (8, 55): '#57301a', (8, 56): '#57301a', (8, 57): '#57301a'})
    return {'walking': walk, 'standing': stand, 'roaring': [roar], 'sitting': [sit], 'resting': [rest]}
def lioness():
    walk, stand, (stalk, sit, rest) = wild('lioness', {(4, 56): '#d09a4e', (4, 57): '#d09a4e', (4, 58): '#d09a4e', (5, 56): '#593c1d', (5, 57): '#593c1d', (5, 58): '#593c1d'})
    return {'walking': walk, 'standing': stand, 'stalking': [stalk], 'sitting': [sit], 'resting': [rest]}
def elephant():
    walk, stand, (trumpet, eat, flap) = wild('elephant', {(12, 67): '#8b8387', (12, 68): '#8b8387', (13, 68): '#343340'}); return {'walking': walk, 'standing': stand, 'trumpeting': [trumpet], 'eating': [eat], 'flapping': [flap]}
def rhinoceros():
    walk, stand, (*graze, alert, rest) = wild('rhinoceros', {(13, 62): '#8f877b', (14, 62): '#2e2a2f', (14, 63): '#2e2a2f'}, lambda p: [*bent(p[0], (56, 11), (60, 32), (8, 16), (14, 62)), *p[1:]]); return {'walking': walk, 'standing': stand + [alert], 'grazing': graze, 'resting': [rest]}
def hippopotamus():                         # in the water it goes up and down, and sinks behind the line where its drawing ends
    walk, stand, (*graze, yawn, wet) = wild('hippopotamus', {(7, 58): '#855f6c', (7, 59): '#855f6c', (8, 58): '#46303f', (8, 59): '#46303f'}, lambda p: [*bent(p[0], (46, 8), (50, 30), (8, 16), (8, 58)), p[2], p[1], p[3]]); wet = tight([wet])[0]; W, H = len(wet[0]), len(wet)
    return {'walking': walk, 'standing': stand, 'yawning': [yawn], 'grazing': graze, 'swimming': [wet, pad(wet, W, H, 0, 1)], 'diving': [pad(wet, W, H, 0, n) for n in range(2, H, 1)]}
def giraffe():
    walk, stand, (*drink, browse) = wild('giraffe', {(8, 43): '#ecd9a8', (8, 44): '#ecd9a8', (8, 45): '#ecd9a8', (9, 43): '#4b2617'}, lambda p: [*bent(p[0], (20, 43), (38, 50), (22, 48), (9, 44)), p[2], p[1]], cols=3, rows=1)
    return {'walking': walk, 'standing': stand, 'browsing': [browse], 'drinking': drink}
def zebra():
    walk, stand, (*graze, alert, rest) = wild('zebra', {(8, 49): '#aea6a4', (8, 50): '#aea6a4'}, lambda p: [*bent(p[0], (32, 12), (43, 22), (18, 34), (8, 50)), p[1], nod(p[1], left(p[1]) + 48, left(p[1]) + 49, -1), *p[2:]])
    return {'walking': walk, 'standing': stand + [alert], 'grazing': graze, 'resting': [rest]}
def ostrich():                              # it pecks, and its neck goes up by a square
    walk, stand, (*peck, wings, sit) = wild('ostrich', {(2, 34): '#dcbcac', (2, 35): '#dcbcac'}, lambda p: [*bent(p[0], (30.5, 22), (38, 22.5), (35, 75), (2, 35), 30), p[1], nod(p[1], left(p[1]) + 31, left(p[1]) + 32, -1), *p[2:]])
    return {'walking': walk, 'standing': stand, 'pecking': peck, 'spreading': [wings], 'sitting': [sit]}
def flamingo():
    walk, stand, (leg, *feed, sleep) = wild('flamingo', {(2, 28): '#f08a9b', (3, 28): '#ab4059'}, lambda p: [p[1], *bent(p[0], (24, 13), (32, 14), (30, 60), (3, 28), 23, 10), p[2], nod(p[2], left(p[2]) + 27, left(p[2]) + 28, -1), p[3]])
    return {'walking': walk, 'standing': stand + [leg], 'feeding': feed, 'sleeping': [sleep]}
def capuchin_monkey():                      # it leaps too, as the golden lion tamarin
    walk, stand, (eat, chew, scratch, again) = wild('capuchin-monkey', {(9, 29): '#7a5534'}, lambda p: [p[1], dips(p[1], 7, 23), p[2], dips(p[2], 9)])
    leap = tight(cells('capuchin-monkey')[3:]); return {'walking': walk, 'standing': stand, 'eating': [eat, chew], 'scratching': [scratch, again], 'leaping': leap}
def chimpanzee():
    walk, stand, (eat, chew, scratch, again, call) = wild('chimpanzee', {(5, 35): '#5b4440'}, lambda p: [p[1], dips(p[1], 13, 25), p[2], dips(p[2], 14), p[3]])
    return {'walking': walk, 'standing': stand, 'eating': [eat, chew], 'scratching': [scratch, again], 'calling': [call]}
def gorilla():                              # it beats its chest with one hand and then the other
    walk, stand, (eat, chew, one, other) = wild('gorilla', {(7, 47): '#232024'}, lambda p: [p[1], dips(p[1], 15, 28), *p[2:]]); return {'walking': walk, 'standing': stand, 'eating': [eat, chew], 'beating': [one, other]}
def orangutan():                            # it hangs from the first row, for a scene with a branch
    walk, stand, (eat, chew, think) = wild('orangutan', {(5, 39): '#87605a', (5, 40): '#87605a', (6, 39): '#4a322e'}, lambda p: [p[1], dips(p[1], 11), p[2]])
    return {'walking': walk, 'standing': stand, 'eating': [eat, chew], 'thinking': [think], 'hanging': tight(cells('orangutan')[3:])}
def meerkat():
    walk, stand, (watch, turn, dig, down) = wild('meerkat', {(1, 21): '#6f5230'}, lambda p: [p[1], p[2], p[3], nod(p[3], left(p[3]) + 15, left(p[3]) + 16, -1)]); return {'walking': walk, 'standing': stand, 'watching': [watch, turn], 'digging': [dig, down]}
def kangaroo():                             # it hops from its first pose, and stays in the second
    hop, _, (stand, blink, graze, up, joey) = wild('kangaroo', {}, lambda p: [p[1], shut(p[1], {(9, 37): '#cd965f', (9, 38): '#cd965f', (10, 38): '#583822'}), p[2], nod(p[2], left(p[2]) + 53, left(p[2]) + 54, -1), p[3]])
    return {'hopping': hop, 'standing': [stand, blink], 'grazing': [graze, up], 'joey': [joey]}
def koala():
    walk, stand, (eat, chew, *sleep, hug) = wild('koala', {(4, 20): '#575253'}, lambda p: [p[1], dips(p[1], 8), p[2], breath_of(p[2]), p[3]]); return {'walking': walk, 'standing': stand, 'eating': [eat, chew], 'sleeping': sleep, 'hugging': [hug]}
def breath_of(g):                           # as breath, for one that has empty rows over it
    y, _ = corner(g); return g[:y] + breath(g[y:])
def panda():
    p = grounded(cells('panda')); walk, (stand, sniff, eat, chew, rest) = afoot('panda', p[0], [p[0], p[1], p[2], dips(p[2], 12, 25), p[3]])
    return {'walking': walk, 'standing': [stand], 'sniffing': [sniff], 'eating': [eat, chew], 'resting': [rest]}

def penguin():                              # it has two legs: the bodies of its drawing go over feet made by code, that stay where they are on the ground
    stand, near, far, call = cells('penguin'); H, W = 32, 48; wide, dark, light = 16, (24, 28, 37), (58, 63, 78); f = []
    top = min(y for y, r in enumerate(stand) if any(r)); hip = min(x for x, c in enumerate(stand[top]) if c) + 1   # of the head, which is at the same place in the three
    at = lambda g: min(x for x, c in enumerate(g[top]) if c) + 1
    # The rows of a foot from its sole up, each from where to where of its ankle: flat, on its toes, in the air, and as it lands.
    flat, toes, air, heel = ((-1, 4), (0, 3)), ((2, 4), (0, 4), (-1, 2)), ((), (-1, 3), (0, 3)), ((-1, 2), (-1, 4), (0, 3))
    def foot(g, c, go, y, shape):           # the leg goes from the body, which hides its top, down to the foot, near the tail as in every penguin
        for j in range(y - 4, y - (not shape[0])): g[j][(a := round(hip - 3 + go*(j - y + 5)/5)):a + 3] = [c]*3
        for j, r in enumerate(shape):
            if r: g[y - j][hip - 3 + go + r[0]:hip - 3 + go + r[1]] = [c]*(r[1] - r[0])
    def shod(g):                            # the same feet under one that stands
        low = max(y for y, r in enumerate(g) if any(r)); p = [[None]*len(r) for r in g]; foot(p, dark, 3, low, flat); foot(p, light, -1, low, flat)
        return [[c or q for c, q in zip(r, b)] if y < low - 1 else b for y, (r, b) in enumerate(zip(g, p))]
    for n in range(wide):                   # it waddles: short steps under the body, which leans over the foot on the ground and rises there
        g, up = [[None]*W for _ in range(H)], int(n % 8 in (3, 4, 5)); lean = -2*math.cos(math.pi*(n - 4)/8)
        body = far if n in (11, 12, 13) else near if n in (9, 10, 14, 15) else stand   # its wing opens as it leans away from it
        # A foot in the air is never beside the one on the ground: it would look like a single leg.
        for k, c in ((n + 8) % wide, dark), (n, light):   # the same step for both, or it limps
            foot(g, c, 2 - k//2 if k < 9 else (-2, -2, -2, 2, 2, 3, 3)[k - 9], top + 25, flat if k < 9 else (toes, air, air, air, air, air, heel)[k - 9])
        rows = [{x + hip - at(body) + round(lean*(23 - j)/23): c for x, c in enumerate(body[top + j]) if c} for j in range(23)]
        for j, r in enumerate(rows):
            for x, c in r.items():           # without the squares that the lean leaves sticking out by themselves
                if j < 9 or j == 22 or x in rows[j - 1] or x in rows[j + 1]: g[top + j - up][x] = c
        f.append(g)
    eye = [(y, x) for y in range(top, top + 6) for x, c in enumerate(stand[y]) if c == (12, 14, 20)]; y0, x1 = min(eye)
    shut = lids(stand, {(y0, x1 - 1): stand[y0][x1 - 2], (y0, x1): stand[y0][x1 - 2], (y0 + 1, x1 - 1): dark, (y0 + 1, x1): dark})
    call = pad(call, W, H, hip - min(x for x, c in enumerate(call[top]) if c) - 1); f = tight(f + [shod(g) for g in (stand, shut, call)]); walk, stay = f[:wide], f[wide:]
    flop, *lies = cells('penguin-sliding'); feet = lambda g: max(y for y, r in enumerate(g) if any(r))
    flop, *lies = [pad(g, W, H, 0, H - 1 - feet(g)) for g in (flop, *lies)]; lies = tight(lies)
    return {'walking': walk, 'standing': stay[:2], 'calling': stay[2:], 'flopping': [trim(flop), trim(lies[0])], 'sliding': lies[1:]}

def plain(sheet, lid, *names):              # the walk by code of the first pose, its blink, and the four poses as they are in the sheet; lid: {color: the squares it takes as the eye shuts}
    p = grounded(cells(sheet)); walk, f = afoot(sheet.replace('-', '_'), p[0], [p[0], shut(p[0], {at: c for c, squares in lid.items() for at in squares}), *p[1:]])
    return {'walking': walk, 'standing': f[:2], **{n: [g] for n, g in zip(names, f[2:])}}
def goat(): return plain('goat', {'#dccbb0': [(5, 34), (6, 32)], '#8a5a35': [(6, 33), (6, 34)]}, 'grazing', 'calling', 'resting')
def billy_goat(): return plain('billy-goat', {'#cdbb9d': [(7, 39)], '#6e5a48': [(8, 39), (8, 40)]}, 'grazing', 'butting', 'resting')
def donkey():
    return plain('donkey', {'#a39a94': [(13, 47), (13, 48), (13, 49)], '#8a817c': [(14, x) for x in range(46, 51)] + [(15, 46), (15, 50), (16, 47), (16, 48), (16, 49)], '#3a3230': [(15, 47), (15, 48), (15, 49)]}, 'grazing', 'calling', 'resting')
def camel(): return plain('camel', {'#c9955a': [(7, 66), (7, 67), (7, 68)], '#5a3a20': [(8, 66), (8, 67), (8, 68)]}, 'grazing', 'calling', 'resting')
def dromedary(): return plain('dromedary', {'#cba46e': [(7, 62), (7, 63), (7, 64)], '#7a5a34': [(8, 62), (8, 63), (8, 64)]}, 'grazing', 'calling', 'resting')
def leopard(): return plain('leopard', {'#e0a950': [(4, 57), (4, 58), (4, 59)], '#2a1a11': [(5, 58), (5, 59), (5, 60)]}, 'stalking', 'sitting', 'resting')
def cheetah(): return plain('cheetah', {'#e8bd6c': [(3, 58), (3, 59), (3, 60)], '#d2a152': [(4, 59), (4, 60)], '#2e1e14': [(5, 58), (5, 59), (5, 60)]}, 'stalking', 'sitting', 'resting')

RECIPES = [birds, fish, ducks, squirrel, rabbit, rat, ufo, adrift, canoe, balloons, gock, butterfly, dragonfly, firefly, frog, otter, turtle, kingfisher, woodpecker, fox, nessie,
           owl, raccoon, deer, beaver, heron, hummingbird, bat, bee, crow, goose, loon, swan,
           amazon_parrot, blue_and_yellow_macaw, hyacinth_macaw, scarlet_macaw, toco_toucan, capybara, giant_anteater, jaguar, maned_wolf,
           golden_lion_tamarin, sloth, anaconda, caiman, pink_river_dolphin, blue_morpho,
           snowshoe_hare, ermine, cardinal, snowy_owl, moose, wolf, bear, polar_bear, dog, cat, penguin,
           horse, cow, sheep, pig, wild_boar, chickens,
           tiger, lion, lioness, elephant, rhinoceros, hippopotamus, giraffe, zebra, ostrich, flamingo,
           capuchin_monkey, chimpanzee, gorilla, orangutan, meerkat, kangaroo, koala, panda,
           goat, billy_goat, donkey, camel, dromedary, leopard, cheetah]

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

