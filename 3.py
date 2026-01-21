from AOC import getlines
L = getlines(3)

def seq(S, L):
    SL, a, seq = len(S), 0, []
    for r in range(L, 0, -1):
        b = 1 + SL - r
        h = max(S[a:b])
        a = S.index(h, a, b) + 1
        seq.append(h)
    return int(''.join(seq))

def part1():
    return sum(seq(x,2) for x in L)

def part2():
    return sum(seq(x,12) for x in L)

if __name__ == '__main__':
    assert part1()==17244
    assert part2()==171435596092638
