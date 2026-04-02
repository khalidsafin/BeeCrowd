Area = []

O = input().title()
M = 12

for _ in range(M):
    Row = []
    for i in range(M):
        x = float(input())
        Row.append(x)
    Area.append(Row)

total = 0.0
count = 0

for i in range(M):
    for j in range(i+1 , M - 1 - i):
        total += Area[i][j]
        count += 1

if O == "S":
    print(f"{total:.1f}")
elif O == "M":
    print(f"{(total / count):.1f}")