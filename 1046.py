A, B = map(int, input().split())

if A >= B:
    B += 24
    C = B - A
else:
    C = B - A

print(f"O JOGO DUROU {C} HORA(S)")