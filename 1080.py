max_num = 0
pos = 0

for i in range(1,11):
    x = int(input())
    if x > max_num:
        max_num = x
        pos = i

print(max_num)
print(pos)