Diagonal = []

O = input().title()
M = 4

for _ in range(M):
    Row = []
    for i in range(M):
        x = float(input())
        Row.append(x)
    Diagonal.append(Row)

total = 0.0
count = 0
x = 1
for i in range(1, M):

    for j in range(x):
        total += Diagonal[i][j]
        count += 1
    x += 1

if O == "S":
    print(f"{total:.1f}")
elif O == "M":
    print(f"{(total / count):.1f}")