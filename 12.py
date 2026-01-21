from AOC import getlines
L = getlines(12)
S = [i for i,x in enumerate(L) if 'x' in x][0]
P = [L[i+1:i+4] for i in range(0,S,4)]
N = [''.join(x).count('#') for x in P]
D = []
for l in L[S:]:
    a,b = l.split(': ')
    x,y = map(int,a.split('x'))
    D.append((x,y,tuple(map(int,b.split()))))

def part1():
    return sum(a*b > sum(N[i]*d for i,d in enumerate(c)) for a,b,c in D)

if __name__ == '__main__':
    assert part1()==440

    #validation that every case with enough room for just the presents,
    #also has enough room for all non-presents without overlap/packing
    for a,b,c in D:
        area = a*b
        pres = sum(N[i]*d for i,d in enumerate(c))
        pres9 = sum(9*d for d in c)
        if area >= pres:
            assert area >= pres9



