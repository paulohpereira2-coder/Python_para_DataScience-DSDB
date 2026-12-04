'''
Exercícios
8) Uma loja oferece descontos de acordo com o valor total da compra. 
Solicite o nome do cliente e o valor da compra. 

Valor da compra     Desconto
Abaixo de R$ 100,00     0%
De R$ 100,00 a R$ 500,00     5%
De R$ 500,00 a R$ 1000,00     10%
Acima de R$ 1000,00     15%   
'''

nome_cliente = input("Digite o nome do cliente: ")
valor_compra = float(
    input("Digite o valor total da compra: ")
)

if valor_compra < 0:
  print("\nValor de compra inválido! Informe um valor maior ou igual a zero.")
else:
  if valor_compra >= 1000:
    percentual_desconto = 0.15
  elif valor_compra >= 500:
    percentual_desconto = 0.10
  elif valor_compra >= 100:
    percentual_desconto = 0.05
  else:
    percentual_desconto = 0.0

  valor_desconto = valor_compra * percentual_desconto
  valor_final = valor_compra - valor_desconto

  print("\n--- Resumo da compra ---")
  print(f"Cliente: {nome_cliente}")
  print(f"Valor original: R$ {valor_compra:.2f}")
  print(
      f"Desconto aplicado: {percentual_desconto * 100:.0f}%"
      f" (R$ {valor_desconto:.2f})"
  )
  print(f"Valor final a pagar: R$ {valor_final:.2f}")