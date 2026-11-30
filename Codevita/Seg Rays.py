import sys, math, heapq

def rot_cost(a, b):
    if a == b:
        return 0
    if a == 0 or b == 0:
        return 1
    return 2

def point_on_seg(px, py, ax, ay, bx, by, eps=1e-9):
    cross = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
    if abs(cross) > eps * max(1.0, math.hypot(bx - ax, by - ay)):
        return False
    dot = (px - ax) * (bx - ax) + (py - ay) * (by - ay)
    if dot < -eps:
        return False
    l2 = (bx - ax) ** 2 + (by - ay) ** 2
    if dot > l2 + eps:
        return False
    return True

def segs_intersect(a1, b1, a2, b2, eps=1e-9):
    x1, y1 = a1; x2, y2 = b1
    x3, y3 = a2; x4, y4 = b2
    def ccw(p1, p2, p3):
        return (p3[1] - p1[1]) * (p2[0] - p1[0]) - (p2[1] - p1[1]) * (p3[0] - p1[0])
    d1 = ccw(a2, b2, a1)
    d2 = ccw(a2, b2, b1)
    d3 = ccw(a1, b1, a2)
    d4 = ccw(a1, b1, b2)
    if ((d1 > eps and d2 < -eps) or (d1 < -eps and d2 > eps)) and ((d3 > eps and d4 < -eps) or (d3 < -eps and d4 > eps)):
        return True
    if abs(d1) <= eps and point_on_seg(x1, y1, x3, y3, x4, y4, eps): return True
    if abs(d2) <= eps and point_on_seg(x2, y2, x3, y3, x4, y4, eps): return True
    if abs(d3) <= eps and point_on_seg(x3, y3, x1, y1, x2, y2, eps): return True
    if abs(d4) <= eps and point_on_seg(x4, y4, x1, y1, x2, y2, eps): return True
    return False

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    idx = 0
    N = int(data[idx]); idx += 1
    beacons = []
    for _ in range(N):
        x1 = int(data[idx]); y1 = int(data[idx+1]); x2 = int(data[idx+2]); y2 = int(data[idx+3]); idx += 4
        vx, vy = x2 - x1, y2 - y1
        rays = [
            ((float(x1), float(y1)), (float(x1 + vx), float(y1 + vy))),
            ((float(x1), float(y1)), (float(x1 - vy), float(y1 + vx))),
            ((float(x1), float(y1)), (float(x1 + vy), float(y1 - vx))),
        ]
        beacons.append(rays)
    sx = float(int(data[idx])); sy = float(int(data[idx+1])); idx += 2
    dx = float(int(data[idx])); dy = float(int(data[idx+1])); idx += 2
    E = int(data[idx])

    src_on = []
    dst_on = []
    for i in range(N):
        for o in range(3):
            a, b = beacons[i][o]
            if point_on_seg(sx, sy, a[0], a[1], b[0], b[1]):
                src_on.append((i, o))
            if point_on_seg(dx, dy, a[0], a[1], b[0], b[1]):
                dst_on.append((i, o))

    if not src_on or not dst_on:
        print(-1)
        return

    INF = 10**9
    dist = [[[ (INF, INF) for _ in range(3)] for _ in range(N)] for _ in range(N)]
    pq = []

    for i, o in src_on:
        rc = rot_cost(0, o)
        state_cost = (1, rc)
        if state_cost < dist[i][o][o]:
            dist[i][o][o] = state_cost
            heapq.heappush(pq, (1, rc, i, o, o))

    adj = [[[] for _ in range(3)] for _ in range(N)]
    for i in range(N):
        for o1 in range(3):
            a1, b1 = beacons[i][o1]
            for j in range(N):
                if i == j:
                    continue
                for o2 in range(3):
                    a2, b2 = beacons[j][o2]
                    if segs_intersect(a1, b1, a2, b2):
                        adj[i][o1].append((j, o2))

    ans = (INF, INF)

    while pq:
        bd, rt, b, cur_o, active_o = heapq.heappop(pq)
        if (bd, rt) > dist[b][cur_o][active_o]:
            continue
        if (bd, rt) >= ans:
            continue

        for nxt_o in range(3):
            nrc = rt + rot_cost(cur_o, nxt_o)
            if (bd, nrc) < dist[b][nxt_o][nxt_o]:
                dist[b][nxt_o][nxt_o] = (bd, nrc)
                heapq.heappush(pq, (bd, nrc, b, nxt_o, nxt_o))

        for nb, no in adj[b][active_o]:
            nbd = bd + 1
            nrt = rt + rot_cost(0, no)
            if (nbd, nrt) < dist[nb][no][no]:
                dist[nb][no][no] = (nbd, nrt)
                heapq.heappush(pq, (nbd, nrt, nb, no, no))

    for i, o in dst_on:
        for cur_o in range(3):
            bd, rt = dist[i][cur_o][cur_o]
            if bd < INF:
                tot_rt = rt + rot_cost(cur_o, o)
                cand = (bd, tot_rt)
                if cand < ans:
                    ans = cand

    if ans[0] >= INF:
        print(-1)
        return
    used = ans[0] + ans[1]
    if used > E:
        print(-1)
    else:
        print(E - used)

solve()