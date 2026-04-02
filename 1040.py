N1, N2, N3, N4 = map(float, input().split())

Avarage = (N1*2 + N2*3 + N3*4 + N4*1) / 10

print(f"Media: {Avarage:.1f}")

if Avarage >= 7.0:
    print("Aluno aprovado.")

elif Avarage < 5.0:
    print("Aluno reprovado.")

else:
    print("Aluno em exame.")
    N = float(input())
    print(f"Nota do exame: {N}")

    Avarage_2 =( Avarage + N) / 2
    
    if Avarage_2 >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")

    print(f"Media final: {Avarage_2:.1f}")