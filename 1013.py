a, b, c = map(int, input().split())

AB = (a+b+ abs(a-b)) / 2

mairoAB = (AB + c + abs(AB - c)) / 2

print(f"{int(mairoAB)} eh o maior")