import sys
from collections import deque


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, a, b = data[0], data[1], data[2]
    k = [0] + data[3:]

    q = deque()
    q.append(a)

    dist = [-1] * (n + 1)
    dist[a] = 0

    while len(q):
        curr = q.popleft()

        if curr == b:
            print(dist[curr])
            return

        # 构造组合，一个向上一个向下
        for next in (curr + k[curr], curr - k[curr]):
            # 假如下一个在楼层范围内且没有走过
            if 1 <= next <= n and dist[next] == -1:
                dist[next] = dist[curr] + 1
                q.append(next)
    print(-1)


if __name__ == "__main__":
    solve()
