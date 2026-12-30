# Makes the poses of a leap out of a drawing that is in the air. The body leans: its columns only slide up or down, whole, so nothing is blurred.
import math

def leaning(g, n, head):                     # as it goes up, its head is n rows up, or as it comes down, for -n, its tail is; the head, from that column on, goes whole
    xs = [x for x in range(len(g[0])) if any(r[x] for r in g)]; x0 = xs[0]; H = len(g) + abs(n); out = [[None]*len(g[0]) for _ in range(H)]
    for x in xs:
        up = math.floor(n*min(1, (x - x0)/(head - x0)) + .5) if n > 0 else math.floor(-n*max(0, (head - x)/(head - x0)) + .5)
        for y, r in enumerate(g):
            if r[x]: out[y + abs(n) - up][x] = r[x]
    return out

FINE = 4                                     # how many samples a square takes each way
def arching(g, axis, eye, n, high, long, room, kick=2):   # the poses of a whole leap, out of a level drawing: the body bends along the way it goes, and dives where its beak does
    # axis: the row its body turns on; high: how far over the water its middle goes; long: from where it leaves the water to where it is back; room: rows of a pose under its middle, and over it
    H, W = len(g), len(g[0]); under, over = room; tall = under + over; reach = long/2*math.sqrt((tall + high - under)/high); half = W/2; dark = g[eye[0]][eye[1]]; g = [r[:] for r in g]; g[eye[0]][eye[1]] = g[eye[0]][eye[1] - 1]
    def pose(k):
        mid = reach*(2*k - 1); y = lambda x: high*(1 - (2*x/long)**2); line = []; swing = kick*math.sin(2*math.pi*(1.5*k + .1))
        for way in (1, -1):                  # its spine, from the middle to the beak and to the tail
            x, s = mid, 0
            while s < half + 2:
                slope = -8*high*x/long**2; d = math.hypot(1, slope); off = swing*max(0, (s - half/3)/half)**2 if way < 0 else 0
                line.append((way*s, x - mid - off*slope/d, y(x) - y(mid) + off/d, 1/d, slope/d)); x += way*.25/d; s += .25
        def color(px, py):
            s, x, h, c, z = min(line, key=lambda p: (p[1] - px)**2 + (p[2] - py)**2); a = s + (px - x)*c + (py - h)*z; b = (py - h)*c - (px - x)*z; i, j = math.floor(half + a), math.floor(axis - b); return g[j][i] if 0 <= i < W and 0 <= j < H else None
        out = [[None]*(W + 2) for _ in range(tall)]
        for r in range(tall):
            for i in range(W + 2):
                seen = {}
                for q in range(FINE*FINE): v = color(i - half - 1 + (q % FINE + .5)/FINE, over - r - (q//FINE + .5)/FINE); seen[v] = seen.get(v, 0) + 1
                if seen.pop(None, 0) < FINE*FINE*.5: out[r][i] = max(seen, key=seen.get)
        s, x, h, c, z = min(line, key=lambda p: abs(p[0] - (eye[1] + .5 - half))); b = axis - eye[0] - .5; out[math.floor(over - h - b*c)][math.floor(x - b*z + half + 1)] = dark
        return out
    return [pose((i + .5)/n) for i in range(n)], round(2*reach, 1), round((high - under)/tall, 3)
