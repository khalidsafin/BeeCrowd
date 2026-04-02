array = []
for _ in range(5):
    x = int(input())
    array.append(x)

for i in range(len(array)):
    if array[i] <= 0:
        array[i] = 1
    print(f"X[{i}] = {array[i]}")