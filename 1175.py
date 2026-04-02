Array = []

for _ in range(20):
    x = int(input())
    Array.append(x)
j = 19
for i in range(0, 20):
    print(f"N[{i}] = {Array[j]}")
    j -= 1