'''
4) Escreva um programa que pergunte o preço de três produtos e indique 
qual o produto com menor preço
'''

produtos = []

for i in range(1, 4):
  nome = input(f"Digite o nome do {i}º produto: ").strip()
  preco = float(
      input(f"Digite o preço do {i}º produto: ").strip().replace(",", ".")
  )
  produtos.append({"nome": nome, "preco": preco})

menor_preco = min(item["preco"] for item in produtos)
produtos_mais_baratos = [
    item for item in produtos if item["preco"] == menor_preco
]

print(f"\nMenor preço encontrado: R$ {menor_preco:.2f}")

if len(produtos_mais_baratos) == 1:
  vencedor = produtos_mais_baratos[0]
  print(f"Produto com menor preço: {vencedor['nome']}")
else:
  nomes = ", ".join(item["nome"] for item in produtos_mais_baratos)
  print(f"Empate entre os produtos de menor preço: {nomes}")