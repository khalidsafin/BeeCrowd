A, B, C = map(float, input().split())

if (A + B) > C and (B + C) > A and (A + C) > B:
    s = A + B + C
    print(f"Perimetro = {s:.1f}")
else:
    area = 0.5 * (A + B) * C
    print(f"Area = {area:.1f}")