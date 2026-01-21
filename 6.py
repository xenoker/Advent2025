from AOC import getlines
from functools import reduce
T = getlines(6)

def process(M):
    C = 0
    for p in M:
        if p[-1] == '*':
            C += reduce(lambda a,b:a*b, map(int,p[:-1]))
        if p[-1] == '+':
            C += reduce(lambda a,b:a+b, map(int,p[:-1]))
    return C    

def part1():
    L = [x.split() for x in T]
    P = [ [l[x] for l in L] for x in range(len(L[-1]))]
    return process(P)

def part2():
    P,p,s = [],[],''
    for x in range(len(T[0])):
        num = ''.join(l[x] for l in T[:-1])
        sr = T[-1][x]
        if sr.strip(): s = sr
        if num.strip(): p.append(num)
        else:
            P.append(p+[s])
            p = []
    P.append(p+[s])
    return process(P)

if __name__ == '__main__':
    assert part1()==4076006202939
    assert part2()==7903168391557
