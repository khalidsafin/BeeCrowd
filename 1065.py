count = 0
even = 0
while True:
    if count > 4:
        break
    x = int(input())
    if x % 2 == 0:
        even += 1
    count += 1

print(f"{even} valores pares")