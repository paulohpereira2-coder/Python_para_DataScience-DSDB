'''
Exercícios
7) Desenvolva um programa que solicite dois números e uma operação 
matemática (+, -, 
* ou /). Utilize estruturas condicionais para identificar 
a operação e apresentar o resultado. Caso o usuário escolha uma 
divisão por zero, exiba uma mensagem de erro. 
'''

numero_1 = float(
    input("Digite o primeiro número: ")
)
numero_2 = float(
    input("Digite o segundo número: ")
)
operacao = input("Digite a operação (+, -, * ou /): ")

if operacao == "+":
  resultado = numero_1 + numero_2
  print(f"\nResultado: {numero_1} + {numero_2} = {resultado}")
elif operacao == "-":
  resultado = numero_1 - numero_2
  print(f"\nResultado: {numero_1} - {numero_2} = {resultado}")
elif operacao == "*":
  resultado = numero_1 * numero_2
  print(f"\nResultado: {numero_1} * {numero_2} = {resultado}")
elif operacao == "/":
  if numero_2 == 0:
    print("\nErro: não é possível realizar divisão por zero.")
  else:
    resultado = numero_1 / numero_2
    print(f"\nResultado: {numero_1} / {numero_2} = {resultado}")
else:
  print("\nOperação inválida! Escolha entre +, -, * ou /.")