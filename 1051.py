x = float(input())

if 0.0 <= x <= 2000:
    print("Isento")
    
elif 2000.01 <= x <= 3000:
    tax = (x - 2000) * 0.08
    print(f"R$ {tax:.2f}")

elif 3000.01 <= x <= 4500:
    tax = 1000 * 0.08 + (x - 3000) * 0.18
    print(f"R$ {tax:.2f}")

else:
    tax = 1000 * 0.08 + 1500 * 0.18 + (x - 4500) * 0.28
    print(f"R$ {tax:.2f}")