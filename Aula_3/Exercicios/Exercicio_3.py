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

meta = 500.00

vendas = [540.90,755.66,893.45,344.75,451.63,607.70,156.46,257.00]

atingiram_meta = []
nao_atingiram_meta = []

for valor in vendas:
    if valor >= meta:
        atingiram_meta.append(valor)
        print(f"Vendas acima da meta: R${valor:.2f}")
    else:
        nao_atingiram_meta.append(valor)
        print(f"Venda abaixo da meta: R${valor:.2f}")

print("Vendas cadastrada:",vendas)
print(f"Vendas que atingiram a meta (>= R${meta:.2f}): {atingiram_meta}")
print(f"Vendas que não atingiram a meta (< R${meta:.2f}): {nao_atingiram_meta}")

qtd_atingiram = len(atingiram_meta)
percentual_atingiram = (qtd_atingiram / len(vendas)) * 100 if vendas else 0.0

print(f"Quantidade de vendas que atingiram a meta: {qtd_atingiram}")
print(f"Percentual de vendas que atingiram a meta: {percentual_atingiram:.2f}%")