N = int(input())

inn = 0
out = 0

for _ in range(N):
    X = int(input())
    if 10 <= X <= 20:
        inn += 1
    else:
        out += 1
print(f"{inn} in")
print(f"{out} out")