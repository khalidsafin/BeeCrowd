DDD = {
    61:"Brasilia",
    71:"Salvador",
    11:"Soa Paulo",
    21:"Rio de Janeiro",
    32:"Juiz de Fora",
    19:"Campinas",
    27:"Vitoria",
    31:"Belo Horizonte",
}

x = int(input())

if x in DDD:
    print(DDD[x])
else:
    print("DDD not found")