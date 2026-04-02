N = int(input())

year = N // 365
r_year = N % 365

month = r_year // 30
r_month = r_year % 30

day = r_month

print(f"{year} ano(s)")
print(f"{month} mes(es)")
print(f"{day} dia(s)")