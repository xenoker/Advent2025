from AOC import getlines
L = getlines(1)

def part1():
    P,C = 50,0
    for l in L:        
        P = (P+int(l[1:])*{"L":-1,"R":1}[l[0]])%100
        if not P: C+=1
    return C

class Dial:
    def __init__(self):
        self.pos = 50
        self.passes = 0
    def rotate(self,n):
        if n < 0:
            if -n<self.pos:
                self.pos += n
            elif (n+self.pos)==0:
                self.pos = 0
                self.passes+=1
            else:
                n += self.pos
                p,r = divmod(abs(n),100)
                self.passes+=bool(self.pos)+p
                self.pos = (-r)%100                
        else:
            if self.pos+n<=99:
                self.pos += n
            elif (n+self.pos)==100:
                self.pos = 0
                self.passes+=1
            else:
                n -= 100-self.pos
                p,r = divmod(n,100)
                self.passes+=1+p
                self.pos = r                

def part2():
    D = Dial()
    for l in L:
        A = int(l[1:])*{"L":-1,"R":1}[l[0]]
        D.rotate(A)
    return D.passes

if __name__ == '__main__':
    assert part1()==1150
    assert part2()==6738
