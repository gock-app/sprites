# The hops of a kangaroo, out of one drawing. Its hind legs have joints, and are painted in each pose; the rest is the
# drawing, that leans and has its tail go the other way. On the ground the toes stay where they are; then all of it flies.
import math
from limb import between, ease, joint
from walk import rgb
SIDE = 10                                    # the empty columns on each side

def round_bones(bones, room):                # {(x, y): (which bone, how far across it, from -1 at its back to 1 at its front, and how far along)}; each is (from, to, half as wide there, and here)
    fine = [i/4 + .125 for i in range(4)]; out = {}
    def on(px, py):
        best = None
        for i, ((ax, ay), (bx, by), ra, rb) in enumerate(bones):
            dx, dy = bx - ax, by - ay; long = max(.01, math.hypot(dx, dy)); q = max(0, min(1, ((px - ax)*dx + (py - ay)*dy)/long**2)); r = between(ra, rb, q); d = math.hypot(px - ax - q*dx, py - ay - q*dy)
            if d <= r and (best is None or d/r < best[0]): best = d/r, i, ((px - ax)*dy - (py - ay)*dx)/long/r, q
        return best and best[1:]
    x0, x1, y0, y1 = room
    for y in range(y0, y1):
        for x in range(x0, x1):
            seen = [s for s in (on(x + i, y + j) for i in fine for j in fine) if s]
            if len(seen) >= 8: out[x, y] = max(seen, key=lambda s: sum(s[0] == t[0] for t in seen))[0], sum(s[1] for s in seen)/len(seen), sum(s[2] for s in seen)/len(seen)
    return out

def bounding(body, spec):              # the poses of a hop, and how many squares it goes in each
    n = spec.get('poses', 16); H, W = len(body), len(body[0]); hx, hy = spec['hip']; L = H - 1 - hy; go, high, foot = spec.get('go', 3), spec.get('high', 9), spec.get('foot', 11)
    down = round(.38*n); reach = go*(down - 1)/2; thigh, shin = .62*L, .7*L; a, b, c = spec.get('round', (5, 3.4, 1.7)); sole = spec.get('sole', (1.5, 1.3, 1)); toes = .36*foot; arch = foot - toes
    tones = {k: [rgb(c) for c in v] for k, v in spec['shades'].items()}; claw = rgb(spec['claw']); root, rise, land = spec['tail'], spec.get('rise', 0), spec.get('land', 0); body = [r[:] for r in body]; T = H + high + 3 + max(rise, land)
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    def stands(q):                           # the toes stay flat, and the heel goes up over them: from the hip to the heel, and how much the foot is turned
        turn = math.radians(68)*max(0, (q - .3)/.7)**1.3; ball = reach + foot*spec.get('ahead', .75) - 2*reach*q - toes
        return ball - arch*math.cos(turn), L - arch*math.sin(turn), turn
    def pose(i):
        p = [[None]*(W + 2*SIDE) for _ in range(T)]; q = i/(down - 1) if i < down else (i - down + 1)/(n - down + 1)
        if i < down: up, lean = land*(1 - ease(0, .5, q)) - 2.4*math.sin(math.pi*q) + rise*ease(.45, 1, q), between(-1.5, 3, ease(.2, 1, q)); x, y, turn = stands(q); y += up; tip = 0
        else:                                # the legs trail behind with the toes hanging, fold under it, and come ahead to land
            up, lean = between(rise, land, q) + 4*high*q*(1 - q), between(3, -1.5, ease(.1, .95, q)); (x0, y0, t0), (x1, y1, _) = stands(1), stands(0); y0 += rise; y1 += land; far, late = spec.get('trail', (105, .22))
            bx, by = spec.get('fold', (-.5, .4)); x, y = [(1 - q)**2*u + 2*q*(1 - q)*v + q*q*w for u, v, w in ((x0, bx*L, x1), (y0, by*L, y1))]
            turn = between(t0, math.radians(far), ease(0, late, q)) if q < late else math.radians(far)*(1 - ease(late, .97, q)); tip = ease(0, late, q)*(turn + math.radians(24)*(1 - ease(.45, .95, q)))
        up = math.floor(up + .5); top = T - H - up
        if i >= down: y = min(y, L + up - 2.5*math.sin(math.pi*q) - arch*math.sin(turn) - toes*math.sin(tip))   # the toes do not go into the ground
        def put(x, y, c):
            if c and 0 <= y < T and 0 <= x + SIDE < W + 2*SIDE: p[y][x + SIDE] = c
        own = set()                          # over that row the body keeps its own marks, and the near leg only fills what is empty
        def leg(dx, far):
            hip, heel = (hx + dx, top + hy), (hx + dx + x, top + hy + y); knee = joint(hip, heel, thigh, shin, back=False); ball = heel[0] + arch*math.cos(turn), heel[1] + arch*math.sin(turn); end = ball[0] + toes*math.cos(tip), ball[1] + toes*math.sin(tip)
            room = (-SIDE, W + SIDE, 0, T); s = 'far' if far else 'near'; shade = lambda c, k: c[max(0, min(len(c) - 1, int((k + 1)/2*len(c))))]
            for (u, v), (_, k, _) in round_bones([(hip, knee, a, b), (knee, heel, b, c)], room).items():
                if (u, v) not in own: put(u, v, shade(tones[s], k))
            for (u, v), (bone, k, q) in round_bones([(heel, ball, *sole[:2]), (ball, end, *sole[1:])], room).items(): put(u, v, claw if bone and q > .72 else shade(tones[s + ' foot'], k))
        leg(2, True); slides = []
        for x_ in range(W):                  # each column goes up or down whole: the head with the lean, and the tail against it
            k = (x_ - hx)/max(1, W - hx) if x_ >= hx else -(hx - x_)/max(1, hx); slides.append(math.floor(lean*k + (-1.2*lean*((root - x_)/max(1, root)) if x_ < root else 0) + .5))
        for y_, r in enumerate(body):
            for x_, c_ in enumerate(r):
                put(x_, top + y_ - slides[x_], c_)
                if c_ and y_ < spec.get('over', 0): own.add((x_, top + y_ - slides[x_]))
        leg(0, False); return p
    return [pose(i) for i in range(n)], go
