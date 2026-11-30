import sys, math

def area(p):
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1] - p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))) / 2.0

def cross(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def min_rect(pts):
    pts = sorted(set(pts))
    if len(pts) < 3: return 0.0
    h = []
    for p in pts:
        while len(h) >= 2 and cross(h[-2], h[-1], p) <= 1e-9: h.pop()
        h.append(p)
    t = len(h)
    for p in reversed(pts[:-1]):
        while len(h) > t and cross(h[-2], h[-1], p) <= 1e-9: h.pop()
        h.append(p)
    h.pop()
    best = 1e18
    for i in range(len(h)):
        dx, dy = h[(i+1)%len(h)][0]-h[i][0], h[(i+1)%len(h)][1]-h[i][1]
        l = math.hypot(dx, dy)
        if l < 1e-9: continue
        ux, uy = dx/l, dy/l
        us = [x*ux + y*uy for x, y in h]
        ps = [-x*uy + y*ux for x, y in h]
        best = min(best, (max(us)-min(us)) * (max(ps)-min(ps)))
    return best

def on_seg(p, a, b):
    return abs(cross(a, b, p)) < 1e-8 and min(a[0],b[0])-1e-8 <= p[0] <= max(a[0],b[0])+1e-8 and min(a[1],b[1])-1e-8 <= p[1] <= max(a[1],b[1])+1e-8

def pip(pt, poly):
    for i in range(len(poly)):
        if on_seg(pt, poly[i], poly[(i+1)%len(poly)]): return 0
    ins = False
    for i in range(len(poly)):
        a, b = poly[i], poly[(i+1)%len(poly)]
        if ((a[1] > pt[1]) != (b[1] > pt[1])) and (pt[0] < (b[0]-a[0])*(pt[1]-a[1])/(b[1]-a[1]) + a[0]):
            ins = not ins
    return 1 if ins else -1

def valid(p1, p2):
    touch = False
    for i in range(len(p1)):
        a, b = p1[i], p1[(i+1)%len(p1)]
        if pip(a, p2) == 1 or pip(((a[0]+b[0])/2, (a[1]+b[1])/2), p2) == 1: return False
        if pip(a, p2) == 0: touch = True
        for j in range(len(p2)):
            c, d = p2[j], p2[(j+1)%len(p2)]
            c1, c2, c3, c4 = cross(a,b,c), cross(a,b,d), cross(c,d,a), cross(c,d,b)
            if ((c1>1e-8 and c2<-1e-8) or (c1<-1e-8 and c2>1e-8)) and ((c3>1e-8 and c4<-1e-8) or (c3<-1e-8 and c4>1e-8)):
                return False
            if not touch and (on_seg(a,c,d) or on_seg(c,a,b)): touch = True
    for pt in p2:
        if pip(pt, p1) == 1: return False
        if pip(pt, p1) == 0: touch = True
    for j in range(len(p2)):
        c, d = p2[j], p2[(j+1)%len(p2)]
        if pip(((c[0]+d[0])/2, (c[1]+d[1])/2), p1) == 1: return False
    return True, touch

def solve():
    d = sys.stdin.read().split()
    if not d: return
    n, idx = int(d[0]), 1
    shreds = []
    for _ in range(n):
        k = int(d[idx]); idx += 1
        shreds.append([(float(d[idx+2*i]), float(d[idx+2*i+1])) for i in range(k)])
        idx += 2*k
    areas = [area(s) for s in shreds]
    masks = sorted([(sum(areas[i] for i in range(n) if (m>>i)&1), m) for m in range(1, 1<<n)], reverse=True)

    for tot, m in masks:
        sub = [shreds[i] for i in range(n) if (m>>i)&1]
        placed = [sub[0]]
        def dfs(pos):
            if pos == len(sub):
                return abs(min_rect([pt for p in placed for pt in p]) - tot) < 1e-4
            cands = {(int(round(px-cx)), int(round(py-cy))) for p in placed for px,py in p for cx,cy in sub[pos]}
            for dx, dy in cands:
                sh = [(x+dx, y+dy) for x, y in sub[pos]]
                ok, t_any = True, False
                for p in placed:
                    res = valid(sh, p)
                    if res is False: ok = False; break
                    if res[1]: t_any = True
                if ok and t_any:
                    placed.append(sh)
                    if dfs(pos + 1): return True
                    placed.pop()
            return False
        if dfs(1):
            print(int(round(tot)))
            return
    print(0)

solve()