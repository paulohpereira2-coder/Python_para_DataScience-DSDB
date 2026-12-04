'''
Exercício
Ex 6) A empresa precisa registrar diferentes vendas realizadas durante o dia.
Desenvolva um programa que permita cadastrar três vendas, contendo as 
seguintes informações:
● Nome do produto.
● Quantidade vendida.
● Preço unitário.
Cada venda deverá ser representada por um dicionário e armazenada em uma 
lista.
Ao final, exiba todas as vendas cadastradas.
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

print("--- Vendas cadastradas ---")
for i, venda in enumerate(vendas, start=1):
    print(f"Venda {i}:")
    print(f"  Nome do produto: {venda['nome_produto']}")
    print(f"  Quantidade vendida: {venda['quantidade_vendida']}")
    print(f"  Preço unitário: {venda['preco_unitario']}")