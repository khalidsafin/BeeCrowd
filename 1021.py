N = float(input())

Banknotes = [100, 50, 20, 10, 5, 2]
bankcoins = [1, 0.5, 0.25, 0.1, 0.05, 0.01]

print("NOTAS:")
for note in Banknotes:
    a = int(N / note)
    b = N % note
    print(f"{a} nota(s) de R$ {note}.00")
    N = b

print("MOEDAS:")
for coin in bankcoins:
    c = int(N / coin)
    d = round(N % coin, 2)
    print(f"{c} moeda(s) de R$ {coin:.2f}")
    N = d