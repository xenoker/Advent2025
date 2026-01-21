from AOC import getlines
from collections import defaultdict
from itertools import combinations
from scipy.optimize import linprog

L = [x.split() for x in getlines(10)]
P = [[int(y=='#') for y in x[0][1:-1]] for x in L]
B = [[list(map(int,y[1:-1].split(','))) for y in x[1:-1]]  for x in L ]
J = [list(map(int,x[-1][1:-1].split(','))) for x in L]

def part1():
    def result(com, goal):
        for c in com:
            D = defaultdict(int)
            for b in c:
                for a in b:
                    D[a] = (D[a] + 1)%2
            if all(D[i]==x for i,x in enumerate(goal)): return True
        return False
    C = 0
    for p,b,j in zip(P,B,J):
        for c in range(1,len(b)+1):
            comb = combinations(b,c)
            if result(comb,p):
                C += c
                break
    return C

def part2():
    def opt(b, j):
        ea = [[int(x in bi) for bi in b] for x in range(len(j))]
        res =  linprog(c=[1 for _ in b], A_eq=ea, b_eq=j, integrality=1, bounds=[(0,None) for _ in b])
        return int(res.fun)    
    return sum(opt(b,j) for b,j in zip(B,J))

if __name__ == '__main__':
    assert part1()==535
    assert part2()==21021
