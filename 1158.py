N = int(input())

for _ in range(N):
    x, y = map(int, input().split())
    total = 0
    for i in range(y):
        if x % 2 == 0:
            x += 1
        total += x
        x += 2
    print(total)