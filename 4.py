from AOC import grid, D8
G = grid(4, filt='@')

def part1():
    C = 0
    for x,y in list(G.keys()):
        e = 0
        for dx,dy in D8:
            if not G[(x+dx,y+dy)]: e += 1
            if e >= 5:
                C += 1
                break
    return C

def part2():
    C, LC = 0, -1
    while C != LC:
        LC = C
        for x,y in list(G.keys()):
            if not G[(x,y)]: continue
            e = 0
            for dx,dy in D8:
                if not G[(x+dx,y+dy)]: e += 1
                if e >= 5:
                    C += 1
                    G[(x,y)] = ''
                    break
    return C        

if __name__ == '__main__':
    assert part1()==1549
    assert part2()==8887
