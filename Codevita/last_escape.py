import sys
sys.setrecursionlimit(200000)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    idx = 0
    N = int(input_data[idx]); idx += 1
    M = int(input_data[idx]); idx += 1
    
    C = [0] * (N + 1)
    for i in range(1, N + 1):
        C[i] = int(input_data[idx]); idx += 1
        
    adj = [[] for _ in range(N + 1)]
    for i in range(M):
        u = int(input_data[idx]); idx += 1
        v = int(input_data[idx]); idx += 1
        adj[u].append((v, i))
        adj[v].append((u, i))
        
    tin = [-1] * (N + 1)
    low = [-1] * (N + 1)
    is_bridge = [False] * M
    timer = 0
    
    def dfs_bridges(u, pe):
        nonlocal timer
        tin[u] = low[u] = timer
        timer += 1
        for v, edge_id in adj[u]:
            if edge_id == pe:
                continue
            if tin[v] != -1:
                low[u] = min(low[u], tin[v])
            else:
                dfs_bridges(v, edge_id)
                low[u] = min(low[u], low[v])
                if low[v] > tin[u]:
                    is_bridge[edge_id] = True

    for i in range(1, N + 1):
        if tin[i] == -1:
            dfs_bridges(i, -1)
            
    comp = [-1] * (N + 1)
    comp_min_cost = []
    comp_cnt = 0
    
    for i in range(1, N + 1):
        if comp[i] == -1:
            min_c = C[i]
            stack = [i]
            comp[i] = comp_cnt
            while stack:
                u = stack.pop()
                if C[u] < min_c:
                    min_c = C[u]
                for v, edge_id in adj[u]:
                    if not is_bridge[edge_id] and comp[v] == -1:
                        comp[v] = comp_cnt
                        stack.append(v)
            comp_min_cost.append(min_c)
            comp_cnt += 1
            
    if comp_cnt == 1:
        print(0)
        return
        
    deg = [0] * comp_cnt
    tree_adj = [[] for _ in range(comp_cnt)]
    
    for u in range(1, N + 1):
        for v, edge_id in adj[u]:
            if is_bridge[edge_id] and u < v:
                cu, cv = comp[u], comp[v]
                deg[cu] += 1
                deg[cv] += 1
                tree_adj[cu].append(cv)
                tree_adj[cv].append(cu)
                
    num_trees = 0
    vis_tree = [False] * comp_cnt
    for i in range(comp_cnt):
        if not vis_tree[i]:
            num_trees += 1
            stack = [i]
            vis_tree[i] = True
            while stack:
                curr = stack.pop()
                for nxt in tree_adj[curr]:
                    if not vis_tree[nxt]:
                        vis_tree[nxt] = True
                        stack.append(nxt)
                        
    total_cost = 0
    leaves = 0
    global_min = min(comp_min_cost)
    
    for i in range(comp_cnt):
        if deg[i] == 0:
            total_cost += 2 * comp_min_cost[i]
        elif deg[i] == 1:
            total_cost += comp_min_cost[i]
            leaves += 1
            
    if num_trees == 1 and leaves % 2 == 1:
        total_cost += global_min
        
    print(total_cost)

if __name__ == '__main__':
    solve()