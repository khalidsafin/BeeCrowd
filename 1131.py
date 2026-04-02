count = 0
inter = 0
gremio = 0
empate = 0

while True:
    x, y = map(int, input().split())
    if x > y:
        inter += 1
    elif y > x:
        gremio += 1
    else:
        empate += 1
    count += 1
    while True:
        print("Novo grenal (1-sim 2-nao)")
        n = int(input())
        if 1 <= n <= 2:
            break
    if n == 2:
        break

print(f"{count} grenais")
print(f"Inter:{inter}")
print(f"Gremio:{gremio}")
print(f"Empates:{empate}")

if inter > gremio:
    print("Inter venceu mais")
elif gremio > inter:
    print("Gremio venceu mais")
else:
    print("Não houve vencedor")