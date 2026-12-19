import os
from heapq import heappop, heappush


def solve(data):
    a = list(map(int, data.split()))
    if not a:
        return ""
    t = a[0]
    i = 1
    out = []
    for _ in range(t):
        n = a[i]; m = a[i + 1]; s = a[i + 2]; i += 3
        hubs = a[i:i + s]; i += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            adj[a[i]].append((a[i + 1], a[i + 2]))
            i += 3
        INF = 1 << 62
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        cnt = 0
        total = 0
        for d in dist:
            if d != INF:
                cnt += 1
                total += d
        out.append(f"{cnt} {total}")
    return "\n".join(out) + ("\n" if out else "")


def main():
    inp = os.listdir("/input")[0]
    with open("/input/" + inp, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + inp.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(ans)


if __name__ == "__main__":
    main()
