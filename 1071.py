X = int(input())
Y = int(input())
total = 0
for i in range(Y+1, X):
    if i % 2 == 1:
        total += i

print(total)
