while True:
    count  = 0
    total = 0.0
    while count < 2:
        n = float(input())
        if 0 <= n <= 10:
            total += n
            count += 1
        else:
            print("nota invalida")
    avarage = total / 2
    print(f"media = {avarage:.2f}")

    while True:
        print("novo calculo (1-sim 2-nao)")
        x = int(input())
        if 1 <= x <= 2:
            break
    if x == 2:
        break
