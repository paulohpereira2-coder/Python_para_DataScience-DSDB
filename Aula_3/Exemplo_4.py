'''
Características dos tipos de estrutura de dados
Ex1: Ciando um lista
'''

vendas = [150.00,280.00,350.00,120.00,500.00]

print(vendas)
print(vendas[0])
print(vendas[2])
print(vendas[-1])

vendas.append(700)
print(vendas)
print(len(vendas))

vendas.pop(2)
print(f"Resultado: {vendas}")

vendas[3]=720.00
print(vendas)
