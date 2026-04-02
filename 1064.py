count = 0
positive = 0
total = 0.0

while count < 6:
    x = float(input())
    if x > 0:
        positive += 1
        total += x
    count += 1

avarage = (total / positive)

print(f"{positive} valores positivos")
print(f"{avarage:.1f}")