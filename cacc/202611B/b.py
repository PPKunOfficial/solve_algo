import sys


def solve():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    x = [val for val in data[1 : n + 1]]

    # dp[1] = d[1], dp[2] = d[1] + d[2]
    prev2 = x[1] - x[0]
    prev1 = prev2 + (x[2] - x[1])

    for i in range(3, n):
        d = x[i] - x[i - 1]
        cur = min(prev2, prev1) + d
        prev2 = prev1
        prev1 = cur

    print(prev1)


if __name__ == "__main__":
    solve()
