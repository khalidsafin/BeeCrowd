x = float(input())

if 0 <= x <= 400.00:
    salary_increase = 0.15

elif 400.01 <= x <= 800.00:
    salary_increase = 0.12

elif 800.01 <= x <= 1200.00:
    salary_increase = 0.10

elif 1200.01 <= x <= 2000.00:
    salary_increase = 0.07

elif x < 2000:
    salary_increase = 0.04

increase = salary_increase * x
total = x + increase

print(f"Novo salario: {total:.2f}")
print(f"Reajuste ganho: {increase:.2f}")
print(f"Em percentual: {int(salary_increase*100)} %")