# The parts of a leg that is painted by code: where its joint is, and the squares it covers.
import math

def ease(a, b, q): z = max(0, min(1, (q - a)/(b - a))); return z*z*(3 - 2*z)
def between(a, b, q): return a + (b - a)*q

def joint(top, end, upper, lower, back):     # where two bones meet, behind the leg or ahead of it; they grow if they do not reach
    dx, dy = end[0] - top[0], end[1] - top[1]; far = max(.01, math.hypot(dx, dy)); k = max(1, far/(upper + lower - .01)); s, t = upper*k, lower*k
    bend = math.acos(max(-1, min(1, (s*s + far*far - t*t)/(2*s*far)))); at = math.atan2(dy, dx) + (bend if back else -bend)
    return top[0] + s*math.cos(at), top[1] + s*math.sin(at)

def thin(a, b, wa, wb):                      # the squares of a thin bone, that is as wide all along and never breaks
    (ax, ay), (bx, by) = [(math.floor(x + .5), math.floor(y + .5)) for x, y in (a, b)]; out = set(); n = max(abs(bx - ax), abs(by - ay))
    for i in range(n + 1):
        q = i/max(1, n); x, y, w = math.floor(between(ax, bx, q) + .5), math.floor(between(ay, by, q) + .5), max(1, math.floor(between(wa, wb, q) + .5))
        for k in range(w): out.add((x - (w - 1)//2 + k, y) if abs(by - ay) >= abs(bx - ax) else (x, y - (w - 1)//2 + k))
    return out

def thick(parts):                            # the squares that round bones cover, each (from, to, half as wide there, and here)
    x0, x1 = min(min(a[0], b[0]) - max(p, q) for a, b, p, q in parts), max(max(a[0], b[0]) + max(p, q) for a, b, p, q in parts)
    y0, y1 = min(min(a[1], b[1]) - max(p, q) for a, b, p, q in parts), max(max(a[1], b[1]) + max(p, q) for a, b, p, q in parts)
    def on(px, py):
        for (ax, ay), (bx, by), ra, rb in parts:
            dx, dy = bx - ax, by - ay; q = max(0, min(1, ((px - ax)*dx + (py - ay)*dy)/max(.01, dx*dx + dy*dy)))
            if math.hypot(px - ax - q*dx, py - ay - q*dy) <= between(ra, rb, q): return True
    fine = [i/4 + .125 for i in range(4)]
    return {(x, y) for y in range(math.floor(y0), math.ceil(y1)) for x in range(math.floor(x0), math.ceil(x1)) if sum(bool(on(x + i, y + j)) for i in fine for j in fine) >= 8}
