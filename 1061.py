s, s_d = input().split()
s_h, s_m, s_s = map(int, input().split(":"))

e, e_d = input().split()
e_h, e_m, e_s = map(int, input().split(":"))

s_d = int(s_d)
e_d = int(e_d)

start = s_d*86400 + s_h*3600 + s_m*60 + s_s
end = e_d*86400 + e_h*3600 + e_m*60 + e_s

final = end - start

days = final // 86400
r_days = final % 86400
hours = r_days // 3600
r_hours = r_days % 3600
mins = r_hours // 60
seconds = r_hours % 60

print(f"{days} dia(s)")
print(f"{hours} hora(s)")
print(f"{mins} minuto(s)")
print(f"{seconds} segundo(s)")