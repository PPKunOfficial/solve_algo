# python 选手统一使用的随机数生成器
import sys


class RNG:
    # 所有选手使用的参数固定不变，不要修改
    a = 1664525
    c = 1013904223
    m = 1 << 32
    range = int(1e9)

    def __init__(self, s):
        self.seed = s

    def next_INT(self):
        self.seed = (RNG.a * self.seed + RNG.c) % RNG.m
        return self.seed % RNG.range


# 示例代码
def main():
    data = sys.stdin.buffer.read().split()
    n, m, seed = int(data[0]), int(data[1]), int(data[2])
    rng = RNG(seed)  # 设置随机数生成器的种子

    a = [[0] * (m + 2) for _ in range(n + 2)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            a[i][j] = rng.next_INT()

    # @cache
    # def dfs(i, j):
    #     if i == 1 and j == m:
    #         return a[i][j]
    #     best = -1
    #     if i > 1:
    #         best = max(best, dfs(i - 1, j))
    #     if j < m:
    #         best = max(best, dfs(i, j + 1))
    #     return best + a[i][j]

    def dp():
        # 从左下角开始
        x, y = 0, n - 1

        dp = [[0 for _ in range(m + 2)] for _ in range(n + 2)]
        dp[x][y] = 0

        for i in range(n, 0, -1):
            # 行内从左往右
            for j in range(1, m + 1):
                if i == n and j == 1:
                    dp[i][j] = a[i][j]
                elif i == n:
                    dp[i][j] = dp[i][j - 1] + a[i][j]
                elif j == 1:
                    dp[i][j] = dp[i + 1][j] + a[i][j]
                else:
                    up = dp[i + 1][j]  # 从下来
                    left = dp[i][j - 1]  # 从左来
                    dp[i][j] = max(left, up) + a[i][j]
        print(dp[1][m])

    dp()


if __name__ == "__main__":
    main()
