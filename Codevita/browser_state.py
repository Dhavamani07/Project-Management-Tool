import sys

def main():
    data = sys.stdin.read().split('\n')
    n = int(data[0].strip())

    tabs = {}          # id -> [history list, current index]
    closed = []        # stack of (id, history, index) for RESTORE
    active = None
    new_count = 0

    tabs[1] = [["HOME"], 0]
    active = 1

    for i in range(1, n + 1):
        parts = data[i].split()
        if not parts:
            continue
        op = parts[0]

        if op == "VISIT":
            if active is not None:
                hist, idx = tabs[active]
                del hist[idx + 1:]          # discard forward history
                hist.append(parts[1])
                tabs[active][1] = len(hist) - 1

        elif op == "BACK":
            if active is not None:
                k = int(parts[1])
                tabs[active][1] = max(0, tabs[active][1] - k)

        elif op == "FORWARD":
            if active is not None:
                k = int(parts[1])
                hist, idx = tabs[active]
                tabs[active][1] = min(len(hist) - 1, idx + k)

        elif op == "NEW":
            new_count += 1
            tid = 1 + new_count
            tabs[tid] = [[parts[1]], 0]
            active = tid

        elif op == "SWITCH":
            t = int(parts[1])
            if t in tabs:                   # ignore if tab not open
                active = t

        elif op == "CLOSE":
            if active is not None:
                hist, idx = tabs.pop(active)
                closed.append((active, hist, idx))
                active = max(tabs) if tabs else None   # largest remaining ID

        elif op == "RESTORE":
            if closed:
                tid, hist, idx = closed.pop()
                tabs[tid] = [hist, idx]
                active = tid

    if not tabs:
        print("EMPTY")
    else:
        print(len(tabs), active)
        print(" ".join(map(str, sorted(tabs))))

main()