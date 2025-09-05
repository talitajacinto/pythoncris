numero = int(input("Digite um número entre 1 e 10 para ver sua tabuada: "))

if 1 <= numero <= 10:
    print(f"\nTabuada do {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
else:
    print("Número fora do intervalo permitido! Por favor, insira um número entre 1 e 10.")