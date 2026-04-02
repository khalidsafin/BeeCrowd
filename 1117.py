count = 0
total = 0

while count < 2:
    x = float(input())

    if 0 <= x <= 10:
        total += x
        count += 1
    else:
        print("nota invalida")
avarage = total / 2

print(f"media = {avarage:.2f}")