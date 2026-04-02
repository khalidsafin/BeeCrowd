N = int(input())

C = 0
R = 0
S = 0
TOTAL = 0

for _ in range(N):
    a, b = input().split()
    a = int(a)
    if b == "C":
        C += a
    elif b == "R":
        R += a
    if b == "S":
        S += a
    TOTAL += a

P_C = (C / TOTAL) * 100
P_R = (R / TOTAL) * 100
P_S = (S / TOTAL) * 100

print(f"Total: {TOTAL} cobaias")
print(f"Total de coelhos: {C}")
print(f"Total de ratos: {R}")
print(f"Total de sapos: {S}")
print(f"Percentual de coelhos: {P_C:.2f} %")
print(f"Percentual de ratos: {P_R:.2f} %")
print(f"Percentual de sapos: {P_S:.2f} %")