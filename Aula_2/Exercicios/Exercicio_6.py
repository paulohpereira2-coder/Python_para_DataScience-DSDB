'''
Exercícios
6) Em uma empresa de venda de imóveis você precisa criar um código que analise os
dados de vendas anuais para ajudar a diretoria na tomada de decisão. O código precisa
coletar os dados de quantidade de venda durante os anos de 2022 e 2023 e fazer um
cálculo de variação percentual. A partir do valor da variação, deve ser enviada às
seguintes sugestões:
● Para variação acima de 20%: bonificação para o time de vendas.
● Para variação entre 2% e 20%: pequena bonificação para time de vendas.
● Para variação entre 2% e -10%: planejamento de políticas de incentivo às vendas.
● Para bonificações abaixo de -10%: corte de gastos.
'''

vendas_2022 = float(
    input("Digite a quantidade de vendas em 2022: ").strip().replace(",", ".")
)
vendas_2023 = float(
    input("Digite a quantidade de vendas em 2023: ").strip().replace(",", ".")
)

if vendas_2022 <= 0:
  print(
      "Não é possível calcular a variação percentual com vendas de 2022 iguais a"
      " zero ou negativas."
  )
else:
  variacao_percentual = ((vendas_2023 - vendas_2022) / vendas_2022) * 100

  if variacao_percentual > 20:
    sugestao = "Bonificação para o time de vendas."
  elif variacao_percentual >= 2:
    sugestao = "Pequena bonificação para time de vendas."
  elif variacao_percentual >= -10:
    sugestao = "Planejamento de políticas de incentivo às vendas."
  else:
    sugestao = "Corte de gastos."

  print(f"\nVariação percentual (2022 -> 2023): {variacao_percentual:.2f}%")
  print(f"Sugestão para a diretoria: {sugestao}")