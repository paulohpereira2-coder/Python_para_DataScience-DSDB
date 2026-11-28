"""
Exercício
Ex 2) Utilizando a lista de vendas desenvolvida na atividade anterior, 
implemente um programa que apresente os seguintes indicadores:
● Valor total das vendas.
● Valor médio das vendas.
● Maior valor de venda.
● Menor valor de venda.
Exemplo de dados:
vendas = [150, 350, 280, 500, 720]
"""

vendas = [500,450,600,796,436]

total = sum(vendas)
quantidade = len(vendas)
media = total / quantidade
maior = max(vendas)
menor = min(vendas)

print(f"Total: R$ {total:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Média: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")