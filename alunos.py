alunos = []


for i in range(5):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota1 = float(input(f"Digite a primeira nota de {nome}: "))
    nota2 = float(input(f"Digite a segunda nota de {nome}: "))
    media = (nota1 + nota2) / 2  # Calcula a média do aluno
    alunos.append([nome, nota1, nota2, media])


print("\nResultados:")
soma_medias = 0  
for aluno in alunos:
    nome, nota1, nota2, media = aluno
    print(f"Aluno: {nome}, Notas: {nota1}, {nota2}, Média: {media:.2f}")
    soma_medias += media


media_geral = soma_medias / 5
print(f"\nA média geral da turma é: {media_geral:.2f}")