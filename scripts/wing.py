# Makes the poses of a flap out of two drawings of a bird from the side: the first of a drawing, with its wings up, and
# the last, with them down. The body stays still, and a wing only gets shorter or longer from the shoulder on, as one
# that turns about the body does. Its squares are never mixed nor stretched: some of the middle ones are left out.
import math
THIN = 3                                     # how many rows a wing has at least

def body(ps):                                # what stays in the poses: nothing where one of them has nothing, else what most of them have
    return [[None if None in cs else max(cs, key=cs.count) for cs in zip(*rows)] for rows in zip(*ps)]
def wing(p, still):                          # what is not the body in a pose, without the squares that are on their own
    on = {(x, y) for y, r in enumerate(p) for x, c in enumerate(r) if c and c != still[y][x]}; left, all = set(on), set()
    while left:
        todo = [left.pop()]; piece = set(todo)
        while todo:
            x, y = todo.pop()
            for q in ((x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                if q in left: left.remove(q); piece.add(q); todo.append(q)
        if len(piece) > .15*len(on): all |= piece
    return {q: p[q[1]][q[0]] for q in all}
def runs(ys):                                # the pieces of a column: the far wing may be over the near one, with a gap between
    out = []
    for y in sorted(ys):
        if out and y == out[-1][-1] + 1: out[-1].append(y)
        else: out.append([y])
    return out

def turned(w, tall, shoulder):               # the wing at that part of its height, over the shoulder or under it. All of its columns leave the same rows out, for a stripe to stay a stripe
    out = {}
    for x in {x for x, _ in w}:
        for ys in runs(y for q, y in w if q == x):
            top, end = (shoulder + math.floor((y - shoulder)*tall + .5) for y in (ys[0], ys[-1])); n = min(len(ys), max(THIN, end - top + 1))
            if ys[-1] <= shoulder: top = end - n + 1
            for y in range(top, top + n): out[x, y] = w[x, min(ys[-1], max(ys[0], shoulder + round((y - shoulder)/tall)))]
    return out

# n is how many poses to make, an even number, for none of them to have the wing right from the side. like has the same
# poses in other colors, where the wing is told better from the body.
def flapping(ps, n, like=None):
    by = like or ps
    still, bare = body(ps), body(by); up, down = ({(x, y): p[y][x] for x, y in wing(b, bare)} for p, b in ((ps[0], by[0]), (ps[-1], by[-1])))
    low, high = max(y for _, y in up), min(y for _, y in down); root = [x for x, y in up if y >= low - 1]; out = []
    for i in range(n):
        tall = math.cos(math.pi*i/(n - 1)); g = [r[:] for r in still]
        for (x, y), c in (turned(up, tall, low) if tall > 0 else turned(down, -tall, high)).items():
            if tall < 0 or x <= max(root) or not still[y][x]: g[y][x] = c   # the far wing, that is ahead of the shoulder, goes up behind the head
        out.append(g)
    return out
