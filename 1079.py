N = int(input())

for _ in range(N):
    X, Y, Z = map(float, input().split())
    avarage = (X*2 + Y*3 + Z*5) / 10
    print(f"{avarage:.1f}")