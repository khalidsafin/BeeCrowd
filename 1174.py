Array = []

for _ in range(10):
    x = float(input())
    Array.append(x)
    
for i in range(len(Array)):

    if Array[i] <= 10:
        print(f"A[{i}] = {Array[{i}]:.1f}")