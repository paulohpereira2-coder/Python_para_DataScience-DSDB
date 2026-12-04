'''
Exercício
Ex 9) A empresa deseja identificar qual registro de venda apresentou o 
maior valor financeiro.
Desenvolva uma função denominada identificar_maior_venda(vendas) que 
receba a lista de vendas e retorne:
● O nome do produto associado à maior venda.
● O valor total dessa venda.
'''

def identificar_maior_venda(vendas: list[dict]) -> tuple[str | None, float]:
  """Retorna (nome_produto, valor_total) do registro de maior valor."""
  if not vendas:
    return None, 0.0

  maior_produto = None
  maior_valor = -1.0

  for item in vendas:
    valor_total = item["quantidade_vendida"] * item["preco_unitario"]
    if valor_total > maior_valor:
      maior_valor = valor_total
      maior_produto = item["nome_produto"]

  return maior_produto, maior_valor


quantidade_vendas = 3
vendas = []

for i in range(quantidade_vendas):
  venda = {
      "nome_produto": input(
          f"Digite o nome do produto da venda {i + 1}: "
      ).strip(),
      "quantidade_vendida": int(
          input(f"Digite a quantidade vendida da venda {i + 1}: ")
      ),
      "preco_unitario": float(
          input(f"Digite o preço unitário da venda {i + 1}: ").replace(
              ",", "."
          )
      ),
  }
  vendas.append(venda)
  print(f"Venda {i + 1} cadastrada com sucesso!\n")

produto_maior_venda, valor_maior_venda = identificar_maior_venda(vendas)

if produto_maior_venda is not None:
  print("--- Maior venda registrada ---")
  print(f"Produto: {produto_maior_venda}")
  print(f"Valor total: R$ {valor_maior_venda:.2f}")
else:
  print("Nenhuma venda cadastrada.")