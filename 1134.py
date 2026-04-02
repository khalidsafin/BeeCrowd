Alcool = 0
Gasolina = 0
Diesel = 0

while True:
    x = int(input())

    if x == 4:
        break

    if x == 1:
        Alcool += 1
    elif x == 2:
        Gasolina += 1
    elif x == 3:
        Diesel += 1

print("MUITO OBRIGADO")
print(f"Alcool: {Alcool}")
print(f"Gasolina: {Gasolina}")
print(f"Diesel: {Diesel}")

    
