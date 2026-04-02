while True:
    N = int(input())
    if N < 46:
        break
    else:
        continue

a = 0
b = 1
count = 0

for _ in range(N):
    if count < N:
        print(a, end=" ")
    else:
        print(a)
    a, b = b, (a + b)
    count += 1