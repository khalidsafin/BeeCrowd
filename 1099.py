N = int((input()))

for _ in range(N):
    X, Y = map(int, input().split())
    odd_sum = 0

    if X > Y:
        X, Y = Y, X
    for i in range(X + 1, Y):
        if i % 2 == 1:
            odd_sum += i
    print(odd_sum)