import sys


def solve():
    data = sys.stdin.read().split()
    n = int(data[0])
    words = data[1 : 1 + n]
    used = [False] * (n + 1)

    tot = 0

    def dfs(curr, usen):
        nonlocal tot
        if usen == n:
            tot = max(usen, tot)
            return

        currw = words[curr]


solve()
