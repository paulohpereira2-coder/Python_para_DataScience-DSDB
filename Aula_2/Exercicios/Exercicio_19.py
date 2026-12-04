'''
4) solicitar as notas de 5 alunos e calcular a média da turma. 
'''

nota = 0
for i in range(5):
    nota += float(input(f"Digite a nota do {i + 1}º aluno: "))
media = nota / 5
print(f"A média da turma é: {media}")
