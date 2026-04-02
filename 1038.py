dic = {
    1: 4.00,
    2: 4.50,
    3: 5.00,
    4: 2.00,
    5: 1.50,
}

X, Y = map(int, input().split())

Total = dic[X] * Y

print(f"Total: R$ {Total:.2f}")