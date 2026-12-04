'''
Exercício
Ex 7) Utilizando a lista de dicionários desenvolvida na atividade anterior, 
calcule e exiba:
● O valor total de cada venda, multiplicando a quantidade pelo preço 
unitário.
● O faturamento total da empresa.
● A quantidade total de produtos vendidos.
'''

vendas = []
quantidade_vendas = 3

for i in range(quantidade_vendas):
    venda = {
        "nome_produto": input(f"Digite o nome do produto da venda {i + 1}: "),
        "quantidade_vendida": int(input(f"Digite a quantidade vendida da venda {i + 1}: ")),
        "preco_unitario": float(input(f"Digite o preço unitário da venda {i + 1}: "))
    }
    vendas.append(venda)
    print(f"Venda {i + 1} cadastrada com sucesso!")

faturamento_total = 0.0
total_produtos_vendidos = 0

print("--- Vendas cadastradas ---")
for i, venda in enumerate(vendas, start=1):
    valor_total_venda = venda["quantidade_vendida"] * venda["preco_unitario"]
    faturamento_total += valor_total_venda
    total_produtos_vendidos += venda["quantidade_vendida"]
    
    print(
        f"Venda {i}: Produto: {venda['nome_produto']}, "
        f"Preço Unitário: R${venda['preco_unitario']:.2f}, "
        f"Quantidade: {venda['quantidade_vendida']}, "
        f"Valor Total: R${valor_total_venda:.2f}"
    )

print("\n--- Totais gerais ---")
print(f"Faturamento total da empresa: R$ {faturamento_total:.2f}")
print(f"Quantidade total de produtos vendidos: {total_produtos_vendidos}") 