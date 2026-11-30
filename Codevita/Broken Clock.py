import sys

def solve():
    lines = sys.stdin.read().splitlines()
    if not lines:
        return
    hh, mm = map(int, lines[0].strip().split(':'))
    T = int(lines[1].strip())
    broken = set(lines[2].split()) if len(lines) > 2 and lines[2].strip() != '-' else set()

    segs = {
        0: {'a','b','c','d','e','f'},
        1: {'b','c'},
        2: {'a','b','g','e','d'},
        3: {'a','b','g','c','d'},
        4: {'f','g','b','c'},
        5: {'a','f','g','c','d'},
        6: {'f','g','e','c','d'},
        7: {'a','b','c'},
        8: {'a','b','c','d','e','f','g'},
        9: {'a','b','c','f','g'}
    }
    faulty = {d: bool(segs[d] & broken) for d in range(10)}

    maps = {
        0: [0, 1, 2, 9, 4, 5, 6, 7, 3, 0],
        1: [8, 7, 3, 5, 6, 9, 4, 1, 0, 7],
        2: [6, 1, 5, 3, 0, 8, 2, 9, 4, 2]
    }
    adj = [{2: 3}, {7: 1}, {4: 6}, {9: 0}]

    baseline = 0
    pending_rec = False
    prev_disp = None
    total_subs = 0
    last_disp = None

    for k in range(1, T + 1):
        mm += 1
        if mm == 60:
            mm = 0
            hh = (hh + 1) % 24

        if k % 10 == 0:
            baseline ^= 1

        use_rec = (k % 30 == 0) or pending_rec
        pending_rec = False

        digits = [hh // 10, hh % 10, mm // 10, mm % 10]
        disp = []
        prev_sub = False

        for pos in range(4):
            if use_rec:
                mode = 2
            elif pos == 0:
                mode = baseline
            else:
                mode = (baseline ^ 1) if prev_sub else baseline

            d = digits[pos]
            subs = 0
            if faulty[d]:
                seen = {d}
                while True:
                    d = maps[mode][d]
                    subs += 1
                    if not faulty[d] or d in seen:
                        break
                    seen.add(d)

            total_subs += subs
            prev_sub = (subs >= 1)
            if d in adj[pos]:
                d = adj[pos][d]
            disp.append(d)

        last_disp = tuple(disp)
        if k >= 2 and last_disp == prev_disp:
            pending_rec = True
        prev_disp = last_disp

    print(total_subs)
    print(f"{last_disp[0]}{last_disp[1]}:{last_disp[2]}{last_disp[3]}")

solve()