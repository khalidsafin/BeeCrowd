Matrix = []

C = int(input())
T = input().title()
M = 4

for _ in range(M):
    Row = []
    for i in range(M):
        x = float(input())
        Row.append(x)
    Matrix.append(Row)

Total = 0
for i in range(M):
    Total += Matrix[i][C]

if T == "S":
    print(f"{Total:.1f}")
elif T == "M":
    print(f"{(Total/ M):.1f}")