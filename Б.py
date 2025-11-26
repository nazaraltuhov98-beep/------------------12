def zd_b1():
    q = int(input())
    if q == 0:
        return q
    r = zd_b1()
    return q if q > r else r

def zd_b2(s=-1, t=-1):
    u = int(input())
    if u == 0:
        return t
    
    if u > s:
        return zd_b2(u, s)
    elif u > t:
        return zd_b2(s, u)
    else:
        return zd_b2(s, t)

def zd_b3(v=1):
    w = int(input())
    if w == 0:
        return
    if v % 2 == 1:
        print(w)
    zd_b3(v+1)

def zd_b4(y, z=2):
    if y < 2:
        return "NO"
    if z * z > y:
        return "YES"
    if y % z == 0:
        return "NO"
    return zd_b4(y, z+1)

print(zd_b4(17))
print(zd_b4(15))
