total = 1
a = 2
for i in range(3, 40, 2):
    total += (i / a)
    a *= 2

print(f"{total:.2f}")