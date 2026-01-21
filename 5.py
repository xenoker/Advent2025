from AOC import get
T = get(5)
RT,IT = T.split('\n\n')
R = []
for l in RT.split('\n'):
    a,b = l.split('-')
    R.append((int(a),int(b)))
I = list(map(int,IT.split('\n')))

def part1():
    C = 0
    for i in I:
        for a,b in R:
            if a<=i<=b:
                C+=1
                break
    return C

def part2():
    h, a = 0, 0
    for s, e in sorted(R):
        if s > h: a += e - s + 1
        elif e > h: a += e - h
        h = max(h,e)
    return a

if __name__ == '__main__':
    assert part1()==513
    assert part2()==339668510830757
