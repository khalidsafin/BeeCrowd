count = 0
positive = 0
while count < 6:
    x = float(input())

    if x > 0:
        positive += 1
    count += 1

print(f"{positive} valores positivos")
