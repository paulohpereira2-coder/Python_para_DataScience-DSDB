'''
Exercícios
10) Uma empresa deseja analisar o desempenho mensal de seus 
vendedores.Desenvolva um programa que solicite o nome de um 
vendedor, sua meta mensal e o valor total vendido.
 O programa deverá calcular o percentual de atingimento da meta e 
classificar o desempenho:
Valide se a meta é maior que zero e se as vendas não são negativas.
Percentual da meta  Situação
Abaixo de 80%  Abaixo da meta
80% a 100%  Proximo da meta
100% até menos de 120  Acima da meta
120% ou mais  Meta superada
'''

def validar_valores(meta_mensal: float, valor_vendido: float) -> str | None:
  """Valida se a meta é maior que zero e se as vendas não são negativas."""
  if meta_mensal <= 0:
    return "Erro: a meta mensal deve ser maior que zero."
  if valor_vendido < 0:
    return "Erro: o valor total vendido não pode ser negativo."
  return None


def calcular_percentual_meta(meta_mensal: float, valor_vendido: float) -> float:
  """Calcula o percentual de atingimento da meta mensal."""
  return (valor_vendido / meta_mensal) * 100


def classificar_desempenho(percentual_meta: float) -> str:
  """Classifica o desempenho conforme o percentual atingido."""
  if percentual_meta >= 120:
    return "Meta superada"
  elif percentual_meta >= 100:
    return "Meta atingida"
  elif percentual_meta >= 80:
    return "Próximo da meta"
  else:
    return "Abaixo da meta"


def main() -> None:
  nome_vendedor = input("Introduza o nome do vendedor: ")
  meta_mensal = float(
      input("Introduza a meta mensal: ")
  )
  valor_vendido = float(
      input("Introduza o valor total vendido: ")
  )

  erro = validar_valores(meta_mensal, valor_vendido)
  if erro is not None:
    print(f"\n{erro}")
    return

  percentual_meta = calcular_percentual_meta(meta_mensal, valor_vendido)
  situacao = classificar_desempenho(percentual_meta)

  print("\n--- Resumo de desempenho mensal ---")
  print(f"Vendedor: {nome_vendedor}")
  print(f"Meta mensal: {meta_mensal:.2f}")
  print(f"Valor total vendido: {valor_vendido:.2f}")
  print(f"Percentual atingido: {percentual_meta:.2f}%")
  print(f"Situação: {situacao}")


if __name__ == "__main__":
  main()