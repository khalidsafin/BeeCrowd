i = 0
x = 0

while i <= 2:
    for j in range(1, 4):
        if i == int(i):
            print(f"I={i:.0f} J={j+x:.0f}")
        else:
            print(f"I={i:.1f} J={j+x:.1f}")
    i = round(i+0.2, 1)
    x = round(x+0.2, 1)
