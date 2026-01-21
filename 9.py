from AOC import getlines
from itertools import combinations, islice
from collections import deque
L = getlines(9)

def window(I, n):
    I = iter(I)
    w = deque(islice(I, n - 1), maxlen=n)
    for x in I:
        w.append(x)
        yield tuple(w)

def intersects(c1, c2, segments):
    rx1, ry1 = c1
    rx2, ry2 = c2
    minx, maxx = min(rx1, rx2), max(rx1, rx2)
    miny, maxy = min(ry1, ry2), max(ry1, ry2)
    for seg in segments:
        (sx1, sy1), (sx2, sy2) = seg
        if sx1 == sx2:
            y_min_seg, y_max_seg = min(sy1, sy2), max(sy1, sy2)
            if minx < sx1 < maxx and max(y_min_seg, miny) < min(y_max_seg, maxy):
                return True
        elif sy1 == sy2:
            x_min_seg, x_max_seg = min(sx1, sx2), max(sx1, sx2)
            if miny < sy1 < maxy and max(x_min_seg, minx) < min(x_max_seg, maxx):
                return True
    return False

def sq_size(a, b):
    return (1 + abs(a[0] - b[0])) * (1 + abs(a[1] - b[1]))


tiles = []
for line in L:
    a, b = [int(x) for x in line.split(",")]
    tiles.append((a, b))

def part1():
    return max([sq_size(a, b) for (a, b) in combinations(tiles, 2)])

def part2():
    C = []
    for sq in combinations(tiles, 2):
        if not intersects(sq[0], sq[1], window(tiles, 2)): C.append(sq)
    return max([sq_size(a, b) for (a, b) in C])

if __name__ == '__main__':
    assert part1()==4740155680
    assert part2()==1543501936
