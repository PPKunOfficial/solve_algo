import sys

INF = 10e10


class Solution:
    def __init__(self) -> None:
        data = list(map(int, sys.stdin.buffer.read().split()))
        self.n = data[0]
        self.s = [data[i] for i in range(1, 1 + self.n * 2, 2)]
        self.b = [data[i] for i in range(2, 1 + self.n * 2, 2)]

    def solve(self):
        ans = INF

        def dfs(idx, sour, bitter, cnt):
            nonlocal ans
            if idx == self.n:
                if cnt > 0:
                    ans = min(ans, abs(sour - bitter))
                return

            # 下一个 选择/不选择
            dfs(idx + 1, sour * self.s[idx], bitter + self.b[idx], cnt + 1)
            dfs(idx + 1, sour, bitter, cnt)

        dfs(0, 1, 0, 0)
        print(ans)


if __name__ == "__main__":
    sol = Solution()
    sol.solve()
