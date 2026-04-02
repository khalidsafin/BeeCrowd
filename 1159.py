while True:
    x = int(input())
    if x == 0:
        break
    if x % 2 != 0:
        x += 1
    Even = 0
    for _ in range(5):
        Even += x
        x += 2
    print(Even)