N = int(input())

for _ in range(N):
    X = int(input())
    if X == 0:
        print("NULL")
    elif X > 0:
        if X % 2 == 0:
            print("EVEN POSITIVE")
        else:
            print("ODD POSITIVE")
    else:
        if X % 2 == 0:
            print("EVEN NEGATIVE")
        else:
            print("ODD NEGATIVE")
