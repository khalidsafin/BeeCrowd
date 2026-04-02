Array = []

l = 100
n = float(input())
for _ in range(l):
    Array.append(n)
    n = n / 2

for i in range(l):
    print(f"N[{i}] = {Array[i]:.4f}")