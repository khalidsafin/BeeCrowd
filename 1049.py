A = input()
B = input()
C = input()

if C == "onivoro":
    if B == "ave":
        print("pomba")
    elif B == "mamifero":
        print("homem")
    else:
        print("minhoca")

elif C == "herbivoro":
    if B == "mamifero":
        print("vaca")
    else:
        print("lagarta")

elif C == "hematofago":
    if B == "inseto":
        print("pulga")
    else:
        print("sanguessuga")
else:
    print("aguia")