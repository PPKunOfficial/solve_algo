import sys


def main():
    a, b = map(int, sys.stdin.buffer.read().split())
    c = a + b
    t = 0
    while c:
        t += c % 10
        c //= 10
    print(t)


main()
