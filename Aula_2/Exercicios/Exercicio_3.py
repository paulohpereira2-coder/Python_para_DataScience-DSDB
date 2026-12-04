'''
3) Escreva um programa que leia valores médios de preços de um modelo 
de carro por 3 anos consecutivos e exiba o valor mais alto e mais baixo 
entre esses três anos
'''

valores_medios = []

for ano in range(1, 4):
    valor = float(input(f'Digite o valor médio do carro no ano {ano}: '))
    valores_medios.append(valor)

print(f'O valor mais alto é: {max(valores_medios)}')
print(f'O valor mais baixo é: {min(valores_medios)}')