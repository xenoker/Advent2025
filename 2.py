from AOC import get
L = []
for l in get(2).split(','):
    a,b = l.split('-')
    L.append((int(a),int(b)))

def part1():
    C = 0
    for a,b in L:
        for x in range(a,b+1):
            s = str(x)
            l = len(s)
            if not l%2 and s[0:l//2] == s[-l//2:]: C+=x
    return C

def part2():
    C = 0
    for a,b in L:
        for x in range(a,b+1):
            s = str(x)
            l = len(s)
            for d in range(l//2,0,-1):
                if l%d: continue
                if all(s[i::d]==s[i]*(l//d) for i in range(d)):
                    C+=x
                    break            
    return C

if __name__ == '__main__':
    assert part1()==53420042388
    assert part2()==69553832684
