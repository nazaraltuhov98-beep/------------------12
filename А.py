def zd_a1(c, d):
    def stepen(e, f):
        if f == 0:
            return 1
        return e * stepen(e, f-1)
    
    def faktorial(g):
        if g == 0:
            return 1
        return g * faktorial(g-1)
    
    return stepen(c, d) / faktorial(d)

print(zd_a1(2, 3))

def zd_a2(h, i):
    if h < i:
        return h
    return zd_a2(h - i, i)

print(zd_a2(10, 3))

def zd_a3(j):
    if j < 10:
        return str(j)
    return str(j % 10) + zd_a3(j // 10)

print(zd_a3(12345))

def zd_a4(k):
    if k < 10:
        return k
    return k % 10 + zd_a4(k // 10)

print(zd_a4(12345))

def zd_a5(l):
    if l < 10:
        print(l)
        return
    print(l % 10, end=" ")
    zd_a5(l // 10)

zd_a5(12345)

def zd_a6(m, n=2):
    if m < 2:
        return "NO"
    if n * n > m:
        return "YES"
    if m % n == 0:
        return "NO"
    return zd_a6(m, n+1)

print(zd_a6(17))
print(zd_a6(15))

def zd_a7(o, p):
    if o == p:
        print(o)
        return
    if o < p:
        print(o, end=" ")
        zd_a7(o+1, p)
    else:
        print(o, end=" ")
        zd_a7(o-1, p)

zd_a7(1, 5)
zd_a7(5, 1)
