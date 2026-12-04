'''
5) Um estabelecimento está vendendo combustíveis com descontos variados. Para o etanol, se a
quantidade comprada for maior ou igual 15 litros, o desconto será de 4% por litro. Caso contrário, será
de 3% por litro. Para o diesel, se a quantidade comprada for maior ou igual a 15 litros, o desconto
será de 5% por litro. Caso contrário, será de 3% por litro. O preço do litro de diesel é R$ 2,00, o preço
do litro de etanol é R$ 1,70, o preço da gasolina é R$ 4,50. Para gasolina maior ou igual a 20 L 3 %
de desconto. Se não, sem desconto. Escreva um programa que leia a quantidade de litros vendidos e
o tipo de combustível (E para etanol, D para diesel, G - Gasolina) e calcule o valor a ser pago pelo
cliente. Tenha em mente algumas dicas:
● O do valor do desconto será a multiplicação entre preço do litro, quantidade de litros e o valor
do desconto.
● O valor a ser pago por um cliente será o resultado da multiplicação do preço do litro pela
quantidade de litros menos o valor de desconto resultante do cálculo.
'''

litros = float(
    input("Digite a quantidade de litros vendidos: ").strip().replace(",", ".")
)
tipo_combustivel = (
    input("Digite o tipo de combustível (E - Etanol, D - Diesel, G - Gasolina): ")
    .strip()
    .upper()
)

if tipo_combustivel == "E":
  preco_litro = 1.70
  percentual_desconto = 0.04 if litros >= 15 else 0.03
elif tipo_combustivel == "D":
  preco_litro = 2.00
  percentual_desconto = 0.05 if litros >= 15 else 0.03
elif tipo_combustivel == "G":
  preco_litro = 4.50
  percentual_desconto = 0.03 if litros >= 20 else 0.0
else:
  preco_litro = None
  percentual_desconto = None

if preco_litro is None:
  print("Tipo de combustível inválido! Use E, D ou G.")
elif litros <= 0:
  print("Quantidade de litros inválida! Informe um valor maior que zero.")
else:
  valor_bruto = preco_litro * litros
  valor_desconto = valor_bruto * percentual_desconto
  valor_a_pagar = valor_bruto - valor_desconto

  print("\n--- Resumo do abastecimento ---")
  print(f"Combustível: {tipo_combustivel}")
  print(f"Quantidade: {litros:.2f} L")
  print(f"Preço por litro: R$ {preco_litro:.2f}")
  print(f"Percentual de desconto: {percentual_desconto * 100:.0f}%")
  print(f"Valor do desconto: R$ {valor_desconto:.2f}")
  print(f"Valor total a pagar: R$ {valor_a_pagar:.2f}")