# Moves Nessie by code, from four drawings: swimming with the neck low, with the neck up, the same looking back, and the
# arch of the back with the tail, as it dives. All of them end at the water, so what goes down goes under it.
from math import cos, pi

LOOP = 30                                   # poses of the humps as they roll, for a beat of 12: two seconds and a half
RAISING, AHEAD, TURNING, BACK, AGAIN, LOWERING = 24, 14, 4, 18, 8, 22   # of the look around, three loops in all
RISING, DIVING = 30, 40                     # Gock shows twelve of them a second

ease = lambda k: k*k*(3 - 2*k)              # slow at both ends
part = lambda k, a, b: min(1, max(0, (k - a)/(b - a)))   # how far k is on the way from a to b

def under(g, n):                            # n rows down, into the water
    n = round(n); w = len(g[0]); return [[None]*w for _ in range(n)] + g[:len(g) - n] if n < len(g) else [[None]*w for _ in g]
def over(*gs):                              # one on another, the last in front
    out = [[None]*len(gs[0][0]) for _ in gs[0]]
    for g in gs:
        for y, r in enumerate(g):
            for x, c in enumerate(r):
                if c: out[y][x] = c
    return out
def slices(g):                              # its parts, from the left: what no empty column goes through
    parts, inside = [], False
    for x in range(len(g[0])):
        some = any(r[x] for r in g)
        if some and not inside: parts.append([x, x])
        if some: parts[-1][1] = x
        inside = some
    return [[[c if a <= x <= b else None for x, c in enumerate(r)] for r in g] for a, b in parts]
def squeezed(g, rows, axis, k):             # the head, above that row, as it turns: k of its width, about the axis
    out = [list(r) for r in g]
    for y in range(rows):
        out[y] = [None]*len(g[y])
        for x in range(len(g[y])):
            at = round(axis + (x - axis)/k)
            if 0 <= at < len(g[y]): out[y][x] = g[y][at]
    return out

def monster(ps, head=9, axis=50, nape=49):  # head is how many rows it has with the neck up, axis the column where it turns, and nape where it starts with the neck low
    w, h = max(len(g[0]) for g in ps), max(map(len, ps))
    low, up, back, dive = [[[None]*w for _ in range(h - len(g))] + [r + [None]*(w - len(r)) for r in g] for g in ps]
    *humps, low = slices(low); up, back = slices(up)[-1], slices(back)[-1]; tail, arch = slices(dive)
    sinks = (2, 3, 3)                       # how deep each hump goes as it rolls, the smallest first
    def body(n): return [under(g, d*(1 - cos(2*pi*n/LOOP - (2 - i)*1.3))/2) for i, (g, d) in enumerate(zip(humps, sinks))]
    def pose(n, neck, down=0): return over(*body(n), under(neck, down + (1 - cos(2*pi*n/LOOP))/2))
    swimming = [pose(n, low) for n in range(LOOP)]

    deep = h - len([r for r in low if any(r)])   # with the neck that far down, the head is where it was with the neck low
    turn = [squeezed(g, head, axis, k) for g, k in ((up, .75), (up, .5), (back, .5), (back, .75))]
    necks = [(up, deep*(1 - ease((i + 1)/RAISING))) for i in range(RAISING)] + [(up, 0)]*AHEAD + [(g, 0) for g in turn] + [(back, 0)]*BACK
    necks += [(g, 0) for g in turn[::-1]] + [(up, 0)]*(AGAIN - TURNING) + [(up, deep*ease((i + 1)/(LOWERING + 1))) for i in range(LOWERING)]
    lies = [r[:nape] + [None]*(w - nape) for r in low]   # the neck that was low, which goes under as the other comes up
    looking = [over(under(lies, 10*ease(min(1, (n + 1)/9, (len(necks) - n)/9))), pose(n, g, d)) for n, (g, d) in enumerate(necks)]

    first = [d*(1 - cos(-(2 - i)*1.3))/2 for i, d in enumerate(sinks)]   # where the humps are in the first pose of all
    size = [len([r for r in g if any(r)]) for g in humps]
    def coming(k):                          # up: the head first, and the humps after it, one by one
        return over(*(under(g, first[i] + (size[i] - first[i])*(1 - ease(part(k, .55 - .2*i, .95 - .2*i)))) for i, g in enumerate(humps)),
                    under(low, 10*(1 - ease(part(k, 0, .45)))))
    rising = [coming((i + 1)/(RISING + 1)) for i in range(RISING)]
    tall, long = (len([r for r in g if any(r)]) for g in (arch, tail))
    def going(k):                           # down: the head, the back that rolls after it, and the tail
        roll = tall*(1 - ease(part(k, .1, .42))) if k < .45 else tall*ease(part(k, .48, .8))
        lift = long*(1 - ease(part(k, .38, .66))) if k < .7 else long*ease(part(k, .74, 1))
        return over(*(under(g, first[i] + size[i]*ease(part(k, .02 + .06*(2 - i), .28 + .06*(2 - i)))) for i, g in enumerate(humps)),
                    under(low, 10*ease(part(k, 0, .22))), under(tail, lift), under(arch, roll))
    diving = [going((i + 1)/(DIVING + 1)) for i in range(DIVING)]
    seen = lambda ps: [g for g in ps if any(map(any, g))]   # Gock takes no empty pose
    return {'swimming': swimming, 'looking': looking, 'rising': seen(rising), 'diving': seen(diving)}
