"""
Exercício
Ex 1) A empresa precisa armazenar os valores das vendas realizadas durante o dia.
Desenvolva um programa em Python que permita:
● Solicitar ao usuário o valor de cinco vendas.
● Armazenar os valores em uma lista.
● Exibir todas as vendas cadastradas.
● Exibir a quantidade de vendas realizadas.
"""

vendas = []

for i in range(5):
    valor = float(input(f"Digit o valor da venda"))
    vendas.append(valor)

quantidade = len(vendas)

print("Vendas cadastrada:", vendas)
print(f"Quantidade: {quantidade}")