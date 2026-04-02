x = int(input())

count = 0

while count < 6:
    if x % 2 == 0:
        x += 1
        print(x)
    else:
        print(x)
    count += 1
    x += 1