import sys


def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    words = data[1 : 1 + n]
    dra = data[-1]

    # 每个单词最多使用 2 次
    used = [0] * n
    tot = 0

    def get_overlap(w1, w2):
        # 贪心原则：重叠部分越短，接出来的总长度越长
        # 范围 1 到 min(len(w1), len(w2)) - 1，天然排除了包含关系
        limit = min(len(w1), len(w2))
        for k in range(1, limit):
            if w1[-k:] == w2[:k]:
                return k
        return 0

    def dfs(curr, curr_len):
        nonlocal tot
        # 每次进入都更新最大长度
        tot = max(tot, curr_len)

        currw = words[curr]
        for idx in range(n):
            if used[idx] < 2:
                overlap = get_overlap(currw, words[idx])
                if overlap > 0:
                    used[idx] += 1
                    dfs(idx, curr_len + len(words[idx]) - overlap)
                    used[idx] -= 1

    for idx, val in enumerate(words):
        if val[0] == dra:
            used[idx] += 1
            dfs(idx, len(val))
            used[idx] -= 1

    print(tot)


solve()
