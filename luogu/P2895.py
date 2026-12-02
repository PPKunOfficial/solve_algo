import sys
from collections import deque

MAX_XY = 310
STAR_X = [1, 1, -1, -1]
STAR_Y = [1, -1, 1, -1]

# True if hit else False
FARM = [[-1 for _ in range(MAX_XY)] for _ in range(MAX_XY)]


class Solve:
    def __init__(self) -> None:
        data = list(map(int, sys.stdin.buffer.read().split()))

        m = data[0]
        # stars=[( X,Y,T )]
        self.stars = deque(
            [(data[i], data[i + 1], data[i + 2]) for i in range(1, m * 3 + 1, 3)]
        )

    def __star_hit(self, time):
        for idx, (x, y, t) in enumerate(self.stars):
            if t > time:
                return
            self.stars.popleft()
            FARM[x][y] = -2

    def solve(self):
        FARM[0][0] = 0
        q = deque()
        q.append((0, 0))

        # T maybe 0
        self.__star_hit(0)

        while len(q):
            cx, cy = q.popleft()

            # stimulate next time hit
            self.__star_hit(FARM[cx][cy] + 1)

            for i in range(4):
                nx, ny = cx + STAR_X[i], cy + STAR_Y[i]

                if nx < 0 or nx > 300 or ny < 0 or ny > 300:
                    continue
                if FARM[nx][ny] > -1:
                    continue

                FARM[nx][ny] = FARM[cx][cy] + 1
                q.append((nx, ny))

        print("ok")


if __name__ == "__main__":
    sol = Solve()
    sol.solve()
