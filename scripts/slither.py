# Makes the poses of a snake that crawls, out of its drawings with the body in waves. The wave goes back along the body
# as fast as the snake goes ahead, so it stays where it is on the ground. Columns only slide up or down, whole.
import math
from collections import Counter

WAVE, HIGH, THICK = 18, 2, 4                 # squares from a bend to the next, how far a bend is from the middle, and how thick the body is
TIP = [[1], [1, 3], [1, 3], [0, 2, 3], [0, 2, 3], [0, 2, 3]]   # the rows of the body its first columns have, for it to end in a tip
CALM = 12                                    # columns before the head where the bends get lower, for it not to shake

def straight(ps, neck):                      # the body without its waves: in each column, the colors most of the drawings have there
    strips = [[tuple(r[x] for r in g if r[x])[:THICK] for g in ps] for x in range(neck)]
    return [Counter(s for s in all if len(s) == THICK).most_common(1)[0][0] for all in strips]

def slithering(ps, neck, tongue):            # the head goes from the column neck on, and is the same in all of ps; tongue: (row, column) from its mouth
    body = straight(ps, neck); end = len(body); head = [r[neck:] for r in ps[0] if any(r[neck:])]; wide = len(head[0]) + 2
    nose = head[2][-1]
    def pose(i, out=()):                     # i squares ahead
        bend = [math.floor(HIGH*min(1, .5 + .5*(end - x)/CALM)*math.sin(2*math.pi*(x + i)/WAVE) + .5) for x in range(end)]
        bend = bend[:1] + [sorted(bend[x-1:x+2])[1] for x in range(1, end - 1)] + bend[-1:]     # a column never sticks out alone
        g = [[None]*(end + wide) for _ in range(HIGH*2 + THICK + len(head))]; top = len(head) + HIGH
        for x, strip in enumerate(body):
            rows = TIP[x] if x < len(TIP) else range(THICK); low = top + bend[x] + THICK
            for k, r in enumerate(rows): g[low - len(rows) + k][x] = strip[r]
        low = top + bend[-1] + THICK - len(head)
        for y, r in enumerate(head):
            for x, c in enumerate(r):
                if c: g[low + y][end + x] = c
        for y, x in out: g[low + y][end + x] = nose
        return g
    return [pose(i) for i in range(WAVE)] + [pose(0, tongue[:n]) for n in (2, len(tongue))]
