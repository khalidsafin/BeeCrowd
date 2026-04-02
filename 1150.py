X = int(input())

while True:
    Z = int(input())
    if Z > X:
        break

count = 0
sum = 0

while sum <= Z:
    sum += X
    count += 1
    X += 1

print(count)
    