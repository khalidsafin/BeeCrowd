par = []
impar = []

for _ in range(15):
    x = int(input())
    if len(par) == 5:
        for i in range(len(par)):
            print(f"par[{i}] = {par[i]}")
        par.clear()
    if len(impar) == 5:
        for i in range(len(impar)):
            print(f"impar[{i}] = {impar[i]}")
        impar.clear()

    if x % 2 == 0:
        par.append(x)
    else:
        impar.append(x)
for i in range(len(impar)):
    print(f"impar[{i}] = {impar[i]}")

for i in range(len(par)):
    print(f"par[{i}] = {par[i]}")

