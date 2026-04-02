N = int(input())

banknotes = [100, 50, 20, 10, 5, 2, 1]
print(N)
for note in banknotes:
    x = N // note
    y = N%note
    print(f"{x} nota(s) de R$ {note},00")
    N = y