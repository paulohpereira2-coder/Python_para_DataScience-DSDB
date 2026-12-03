'''
1 - Listas (List) - Exemplo 5: Análise de dados utilizando lista
'''

vendas = [150,280,350,120,500]

total = sum(vendas)
quantidade = len(vendas)
media = total / quantidade
maior = max(vendas)
menor = min(vendas)

print(f"Total: R$ {total:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Média: R$ {media:.2f}")
print(f"Mior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")