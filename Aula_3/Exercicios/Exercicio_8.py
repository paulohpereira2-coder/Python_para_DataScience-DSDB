"""
Exercício
Ex 8) Para melhorar a organização e permitir a reutilização do código, 
implemente as seguintes funções:
● calcular_faturamento(vendas): retorna o faturamento total.
● calcular_quantidade(vendas): retorna a quantidade total de 
produtos vendidos.
● calcular_ticket_medio(vendas): retorna o valor médio por 
registro de venda.
As funções deverão receber a lista de vendas como parâmetro e retornar os 
resultados utilizando o comando return.
"""

def calcular_faturamento(vendas: list[dict]) -> float:
  """Retorna o faturamento total somando quantidade * preço unitário."""
  total = 0.0
  for item in vendas:
    total += item["quantidade_vendida"] * item["preco_unitario"]
  return total


def calcular_quantidade(vendas: list[dict]) -> int:
  """Retorna a quantidade total de produtos vendidos."""
  total_quantidade = 0
  for item in vendas:
    total_quantidade += item["quantidade_vendida"]
  return total_quantidade


def calcular_ticket_medio(vendas: list[dict]) -> float:
  """Retorna o valor médio por registro de venda."""
  if not vendas:
    return 0.0
  return calcular_faturamento(vendas) / len(vendas)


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

faturamento_total = calcular_faturamento(vendas)
quantidade_total = calcular_quantidade(vendas)
ticket_medio = calcular_ticket_medio(vendas)

print("--- Resumo por venda ---")
for indice, item in enumerate(vendas, start=1):
  valor_venda = item["quantidade_vendida"] * item["preco_unitario"]
  print(
      f"Venda {indice} ({item['nome_produto']}): "
      f"R$ {valor_venda:.2f} "
      f"({item['quantidade_vendida']} x R$ {item['preco_unitario']:.2f})"
  )

print("\n--- Indicadores gerais ---")
print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Quantidade total de produtos vendidos: {quantidade_total}")
print(f"Ticket médio por venda: R$ {ticket_medio:.2f}")