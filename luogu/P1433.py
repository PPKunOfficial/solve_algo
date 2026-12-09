import math
import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    coords = []
    idx = 1
    for _ in range(n):
        x = float(data[idx])
        y = float(data[idx + 1])
        idx += 2
        coords.append((x, y))

    # 预计算：d0[i] 表示从 (0, 0) 到第 i 块奶酪的距离；d[i][j] 表示第 i 到第 j 块的距离
    d0 = [math.hypot(x, y) for x, y in coords]
    d = [[0.0] * n for _ in range(n)]
    for i in range(n):
        xi, yi = coords[i]
        for j in range(n):
            if i != j:
                xj, yj = coords[j]
                d[i][j] = math.hypot(xi - xj, yi - yj)

    inf = 1e18
    states = 1 << n
    dp = [[inf] * n for _ in range(states)]

    for i in range(n):
        dp[1 << i][i] = d0[i]

    for mask in range(1, states):
        dp_mask = dp[mask]
        for i in range(n):
            cur = dp_mask[i]
            if cur >= inf:
                continue
            d_i = d[i]
            for j in range(n):
                bit_j = 1 << j
                if mask & bit_j:
                    continue
                nxt = mask | bit_j
                cand = cur + d_i[j]
                dp[nxt][j] = min(dp[nxt][j], cand)

    full = states - 1
    ans = min(dp[full])
    print(f"{ans:.2f}")


if __name__ == "__main__":
    solve()
