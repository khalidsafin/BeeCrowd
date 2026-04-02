N = int(input())


hour = N // 3600
r_hour = N % 3600

min = r_hour // 60
r_min = r_hour % 60

sec = r_min

print(f"{hour}:{min}:{sec}")