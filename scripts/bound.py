# The hops of a kangaroo, out of one drawing. Its hind legs have joints, and are painted in each pose; the rest is the
# drawing, that leans and has its tail go the other way. On the ground the toes stay where they are; then all of it flies.
import math
from limb import between, ease, joint, thick
from walk import rgb
SIDE = 10                                    # the empty columns on each side

def bounding(body, spec):              # the poses of a hop, and how many squares it goes in each
    n = spec.get('poses', 16); H, W = len(body), len(body[0]); hx, hy = spec['hip']; L = H - 1 - hy; go, high, foot = spec.get('go', 3), spec.get('high', 9), spec.get('foot', 11)
    down = round(.38*n); reach = go*(down - 1)/2; thigh, shin = .62*L, .7*L; a, b, c = spec.get('round', (5, 3.4, 1.7)); sole = spec.get('sole', (1.5, 1))
    ink = {k: rgb(v) for k, v in spec['inks'].items()}; tones = {k: [rgb(c) for c in v] for k, v in spec.get('shades', {}).items()}; root, rise, land = spec['tail'], spec.get('rise', 0), spec.get('land', 0); body = [r[:] for r in body]; T = H + high + 3 + max(rise, land)
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    def stands(q):                           # the toes stay, and the heel goes up: from the hip to the heel, and how much the foot is turned
        turn = math.radians(68)*max(0, (q - .35)/.65)**1.3; toe = reach + foot*spec.get('ahead', .75) - 2*reach*q
        return toe - foot*math.cos(turn), L - foot*math.sin(turn), turn
    def pose(i):
        p = [[None]*(W + 2*SIDE) for _ in range(T)]; q = i/(down - 1) if i < down else (i - down + 1)/(n - down + 1)
        if i < down: up, lean = land*(1 - ease(0, .5, q)) - 2.4*math.sin(math.pi*q) + rise*ease(.45, 1, q), between(-1.5, 3, ease(.2, 1, q)); x, y, turn = stands(q); y += up
        else:                                # the legs go back, fold, and come ahead to land
            up, lean = between(rise, land, q) + 4*high*q*(1 - q), between(3, -1.5, ease(.1, .95, q)); (x0, y0, t0), (x1, y1, _) = stands(1), stands(0); y0 += rise; y1 += land
            x, y = [(1 - q)**2*u + 2*q*(1 - q)*v + q*q*w for u, v, w in ((x0, -.45*L, x1), (y0, .5*L, y1))]; turn = between(t0, math.radians(80), ease(0, .3, q)) if q < .3 else math.radians(80)*(1 - ease(.35, .95, q))
        up = math.floor(up + .5); top = T - H - up
        def put(x, y, c):
            if c and 0 <= y < T and 0 <= x + SIDE < W + 2*SIDE: p[y][x + SIDE] = c
        own = set()                          # over that row the body keeps its own marks, and the near leg only fills what is empty
        def leg(dx, far):
            hip, heel = (hx + dx, top + hy), (hx + dx + x, top + hy + y); knee = joint(hip, heel, thigh, shin, back=False); tip = heel[0] + foot*math.cos(turn), heel[1] + foot*math.sin(turn)
            limb, under = thick([(hip, knee, a, b), (knee, heel, b, c)]), thick([(heel, tip, *sole)]); rows = {}
            under = {(u, min(v, T - 1)) for u, v in under}
            for u, v in limb: rows.setdefault(v, []).append(u)
            for v, us in rows.items():
                across = tones.get('far' if far else 'near')
                for u in us:
                    if (u, v) in own: continue
                    put(u, v, across[int((u - min(us) + .5)*len(across)/(max(us) - min(us) + 1))] if across else ink['far'] if far else ink['edge'] if u <= min(us) + (len(us) > 5) else ink['light'] if u == max(us) - 1 and len(us) > 6 else ink['fur'])
            for u, v in under: put(u, v, ink['far'] if far else ink['foot'] if (u, v - 1) in under or turn > .1 else ink.get('foot top', ink['foot']))
        leg(2, True); slides = []
        for x_ in range(W):                  # each column goes up or down whole: the head with the lean, and the tail against it
            k = (x_ - hx)/max(1, W - hx) if x_ >= hx else -(hx - x_)/max(1, hx); slides.append(math.floor(lean*k + (-1.2*lean*((root - x_)/max(1, root)) if x_ < root else 0) + .5))
        for y_, r in enumerate(body):
            for x_, c_ in enumerate(r):
                put(x_, top + y_ - slides[x_], c_)
                if c_ and y_ < spec.get('over', 0): own.add((x_, top + y_ - slides[x_]))
        leg(0, False); return p
    return [pose(i) for i in range(n)], go
