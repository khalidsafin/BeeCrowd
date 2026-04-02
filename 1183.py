Matrix = []

O = input().title()
M = 12

for _ in range(M):
    Row = []
    for i in range(M):
        x = float(input())
        Row.append(x)
    Matrix.append(Row)

total = 0.0
count = 0
x = 1
for i in range(M):

    for j in range(x, M):
        total += Matrix[i][j]
        count += 1
    x += 1

if O == "S":
    print(f"{total:.1f}")
elif O == "M":
    print(f"{(total/count):.1f}")