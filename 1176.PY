Array = []

a, b = 0, 1

while len(Array) <= 60:
    Array.append(a)
    a, b = b, (a+b)

T = int(input())

for _ in range(T):
    n = int(input())

    print(f"Fib({n}) = {Array[n]}")