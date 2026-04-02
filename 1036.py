import math
A, B, C = map(float, input().split())

x = B **2 - 4*A*C

if A == 0 or x < 0:
    print("Impossivel calcular")
else:
    R1 = (-B + math.sqrt(x)) / (2*A)
    R2 = (-B - math.sqrt(x)) / (2*A)
    print(f"R1 = {R1:.5f}")
    print(f"R2 = {R2:.5f}")
