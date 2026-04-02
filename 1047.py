A, B, C, D = map(int, input().split())

s_time = (A * 60) + B
e_time = (C * 60) + D

if s_time >= e_time:
    e_time += 1440
    total = e_time - s_time
else:
    total = e_time - s_time

hour = total // 60
min = total % 60

print(f"O JOGO DUROU {hour} HORA(S) E {min} MINUTO(S)")
