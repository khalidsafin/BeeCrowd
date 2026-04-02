Integers = list(map(int, input().split()))

A = Integers[0]
N = 0
for i in range(1, len(Integers)):
    if Integers[i] > N:
        N = Integers[i]
total = 0
for _ in range(N):
    total += A
    A += 1

print(total)