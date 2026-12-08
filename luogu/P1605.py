import sys

# 上 下 左 右
MX = [0, 0, -1, 1]
MY = [-1, 1, 0, 0]


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, t = data[0], data[1], data[2]
    sx, sy, fx, fy = data[3 : 3 + 4]
    pset = {(data[i], data[i + 1]) for i in range(7, 7 + t * 2, 2)}
    visited = [[0] * (m + 1) for _ in range(n + 1)]

    tot = 0

    def dfs(cx: int, cy: int):
        nonlocal tot
        if cx == fx and cy == fy:
            tot += 1
            return

        for i in range(4):
            # 上 下 左 右
            nx, ny = cx + MX[i], cy + MY[i]
            next_pos = (nx, ny)
            if (
                nx < 1
                or nx > n
                or ny < 1
                or ny > m
                or next_pos in pset
                or visited[nx][ny]
            ):
                continue

            visited[nx][ny] = 1
            dfs(nx, ny)
            visited[nx][ny] = 0

    visited[sx][sy] = 1
    dfs(sx, sy)
    print(tot)


solve()
