T = int(input())

for _ in range(T):
    PA, PB, G1, G2 = input().split()
    PA, PB = int(PA), int(PB)
    G1, G2 = float(G1), float(G2)
    years = 0

    while PA <= PB and years <= 100:
        PA = int(PA + ((PA * G1) / 100))
        PB = int(PB + ((PB * G2) / 100))
        years += 1
    if years > 100:
        print("Mais de 1 seculo.")
    else:
        print(f"{years} anos.")