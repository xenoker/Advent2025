from AOC import getlines
DATA = dict()
for l in getlines(11):
    k,t = l.split(': ')
    DATA[k] = tuple(t.split())
DATA['out'] = []

def ndpaths(s, e):
    D = dict()
    def f(x):
        if x == e: return 1
        if x in D: return D[x]
        C = sum(f(v) for v in DATA.get(x, []))
        D[x] = C
        return C
    return f(s)

def part1():
    return ndpaths('you','out')

def part2():
    sd = ndpaths('svr','dac')
    df = ndpaths('dac','fft')
    fo = ndpaths('fft','out')
    do = ndpaths('dac','out')
    fd = ndpaths('fft','dac')
    sf = ndpaths('svr','fft')
    return do*fd*sf + sd*df*fo

if __name__ == '__main__':
    assert part1()==733
    assert part2()==290219757077250
