A, B, C = map(float, input().split())
PI = 3.14159

P = 0.5 * A * C
Q = PI * (C**2)
R = 0.5 * (A + B ) * C
S = B**2
T = A * B

print(f"TRIANGULO: {P:.3f}")
print(f"CIRCULO: {Q:.3f}")
print(f"TRAPEZIO: {R:.3f}")
print(f"QUADRADO: {S:.3f}")
print(f"RETANGULO: {T:.3f}")