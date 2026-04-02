Array = []

T = int(input())

for _ in range(1000):

    for i in range(0, T):
        if len(Array) >= 1000:
            break

        Array.append(i)

for i in range(len(Array)):
    print(f"N[{i}] = {Array[i]}")