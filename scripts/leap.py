# Makes the poses of a leap out of a drawing that is in the air. The body leans: its columns only slide up or down, whole, so nothing is blurred.
import math

def leaning(g, n, head):                     # as it goes up, its head is n rows up, or as it comes down, for -n, its tail is; the head, from that column on, goes whole
    xs = [x for x in range(len(g[0])) if any(r[x] for r in g)]; x0 = xs[0]; H = len(g) + abs(n); out = [[None]*len(g[0]) for _ in range(H)]
    for x in xs:
        up = math.floor(n*min(1, (x - x0)/(head - x0)) + .5) if n > 0 else math.floor(-n*max(0, (head - x)/(head - x0)) + .5)
        for y, r in enumerate(g):
            if r[x]: out[y + abs(n) - up][x] = r[x]
    return out
