'''
Exercício
Ex 10) Utilizando as funções desenvolvidas nas atividades anteriores, 
implemente um relatório gerencial contendo:
● Quantidade de vendas realizadas.
● Quantidade total de produtos vendidos.
● Faturamento total.
● Ticket médio por registro de venda.
● Produto associado à maior venda.
● Valor da maior venda.
'''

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


def gerar_relatorio_gerencial(vendas: list[dict]) -> None:
  """Exibe o relatório gerencial consolidado com base na lista de vendas."""
  quantidade_vendas = len(vendas)
  quantidade_produtos = calcular_quantidade(vendas)
  faturamento_total = calcular_faturamento(vendas)
  ticket_medio = calcular_ticket_medio(vendas)
  produto_maior_venda, valor_maior_venda = identificar_maior_venda(vendas)

  print("\n========================================")
  print("          RELATÓRIO GERENCIAL           ")
  print("========================================")
  print(f"Quantidade de vendas realizadas: {quantidade_vendas}")
  print(f"Quantidade total de produtos vendidos: {quantidade_produtos}")
  print(f"Faturamento total: R$ {faturamento_total:.2f}")
  print(f"Ticket médio por registro de venda: R$ {ticket_medio:.2f}")

  if produto_maior_venda is not None:
    print(f"Produto associado à maior venda: {produto_maior_venda}")
    print(f"Valor da maior venda: R$ {valor_maior_venda:.2f}")
  else:
    print("Produto associado à maior venda: Nenhum")
    print("Valor da maior venda: R$ 0.00")

  print("========================================")


def main() -> None:
  total_registros = 3
  vendas = []

  for i in range(total_registros):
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

  gerar_relatorio_gerencial(vendas)


if __name__ == "__main__":
  main()