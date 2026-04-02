Matrix = []

L = int(input())
T = input().title()
R = 12

for _ in range(R):
    Row = []
    for i in range(R):
        x = float(input())
        Row.append(x)

    Matrix.append(Row)

total = sum(Matrix[L])

if T == "S":
    print(f"{total:.1f}")
elif T == "M":
    print(f"{(total / R):.1f}")


