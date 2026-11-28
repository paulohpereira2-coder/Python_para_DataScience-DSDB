"""
Exercício
Ex 3) A empresa deseja identificar quais vendas atingiram a 
meta comercial estabelecida de R$ 500,00 por venda.
Utilizando uma lista e estruturas de repetição e condicionais, 
desenvolva um programa que permita:
● Exibir as vendas que atingiram a meta.
● Exibir as vendas que não atingiram a meta.
● Contabilizar quantas vendas atingiram a meta.
● Calcular o percentual de vendas que atingiram a meta.
"""

vendas = [54.90,75.66,89.45,34.75,45.63,60.70,15.46,25.00]

print("Vendas cadastrada:",vendas)

for valor in vendas:
    if valor >= 60.00:
        print(f"Vendas acima da meta: R${valor:.2f}")
    else:
        print(f"Venda abaixo da meta: R${valor:.2f}")

