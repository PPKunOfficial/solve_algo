import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    l, r, w = data[0:3]
    nails = [(data[i], data[i + 1]) for i in range(4, 4 + data[3] * 2, 2)]

    depth,length = 0,0

    for i in nails:



if __name__ == "__main__":
    main()
