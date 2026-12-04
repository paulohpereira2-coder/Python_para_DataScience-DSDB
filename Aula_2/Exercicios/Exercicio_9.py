'''
Exercícios
9) Uma empresa deseja identificar o nível de consumo energético de 
suas máquinas.
Solicite o nome da máquina, sua potência em kW e a quantidade de horas 
de funcionamento. 
Calcule o consumo:
Classifique o resultado conforme faixas didáticas:
● Menos de 100 kWh: Baixo consumo.
● De 100 até menos de 300 kWh: Consumo moderado.
● 300 kWh ou mais: Alto consumo.
'''

def calcular_consumo_kwh(potencia_kw: float, horas_funcionamento: float) -> float:
  """Calcula o consumo energético em kWh (potência em kW * horas)."""
  return potencia_kw * horas_funcionamento


def classificar_consumo(consumo_kwh: float) -> str:
  """Classifica o consumo energético conforme as faixas didáticas."""
  if consumo_kwh >= 300:
    return "Alto consumo."
  elif consumo_kwh >= 100:
    return "Consumo moderado."
  else:
    return "Baixo consumo."


def main() -> None:
  nome_maquina = input("Digite o nome da máquina: ")
  potencia_kw = float(
      input("Digite a potência da máquina em kW: ")
  )
  horas_funcionamento = float(
      input("Digite a quantidade de horas de funcionamento: ")
  )

  if potencia_kw < 0 or horas_funcionamento < 0:
    print(
        "\nValores inválidos! A potência e as horas de funcionamento devem ser"
        " maiores ou iguais a zero."
    )
    return

  consumo_kwh = calcular_consumo_kwh(potencia_kw, horas_funcionamento)
  classificacao = classificar_consumo(consumo_kwh)

  print("\n--- Resumo de consumo energético ---")
  print(f"Máquina: {nome_maquina}")
  print(f"Potência: {potencia_kw:.2f} kW")
  print(f"Horas de funcionamento: {horas_funcionamento:.2f} h")
  print(f"Consumo total: {consumo_kwh:.2f} kWh")
  print(f"Classificação: {classificacao}")


if __name__ == "__main__":
  main()