N = int(input())

lowest = list(map(int, input().split()))

num = lowest[0]
position = 0

for i in range(N):
    if lowest[i] < num:
        num = lowest[i]
        position = i

print(f"Menor valor: {num}")
print(f"Posicao: {position}")