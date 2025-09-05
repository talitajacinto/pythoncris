numeros = []


for i in range(10):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)


numeros.sort()

print("\nNúmeros em ordem crescente:")
for num in numeros:
    print(num)