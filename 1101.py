while True:
    M, N = map(int, input().split())

    if M <= 0 or N <= 0:
        break

    total = 0

    if M > N:
        M, N = N, M

    for i in range(M, N+1):
        total += i
        print(f"{i}", end=" ")

    print(f"sum={total}")