from AOC import getlines
from collections import defaultdict
L = getlines(7)

def part1_2():
    S, B = 0, defaultdict(int)
    B[L[0].index("S")] = 1          
    for l in L[::2]:                 
        for i in tuple(a for a,b in B.items() if b):
            if l[i] == "^":
                S += 1
                B[i-1] += B[i]
                B[i+1] += B[i]
                B[i] = 0
    return S, sum(B.values())

if __name__ == '__main__':
    part1, part2 = part1_2()
    assert part1==1656
    assert part2==76624086587804
