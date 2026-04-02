while True:
    X = int(input())
    if X == 0:
        break

    for i in range(1, X+1):
        if i % X == 0:
            print(i)
        else:
            print(i, end=" ")