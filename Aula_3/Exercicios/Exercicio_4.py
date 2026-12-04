"""
Exercício
Ex 4) A empresa possui cinco categorias fixas de produtos:
● Sensores.
● Motores elétricos.
● Controladores industriais.
● Inversores de frequência.
● Equipamentos de automação.
Ex 4) Desenvolva um programa que permita:
● Armazenar as categorias em uma tupla.
● Exibir todas as categorias disponíveis.
● Solicitar ao usuário o índice de uma categoria.
● Verificar se o índice informado é válido.
● Exibir a categoria selecionada.
"""
# ● Armazenar as categorias em uma tupla.
categorias = ("Sensores", 
              "Motores elétricos", 
              "Controladores industriais", 
              "Inversores de frequência", 
              "Equipamentos de automação")

# ● Exibir todas as categorias disponíveis.
print(categorias)

# ● Solicitar ao usuário o índice de uma categoria.
indice = int(input("Informe o índice da categoria (0 a 4): "))

# ● Verificar se o índice informado é válido.
# ● Exibir a categoria selecionada.
if 0 <= indice < len(categorias):
    print(f"Categoria selecionada: {categorias[indice]}")
else:
    print("Índice inválido. Por favor, informe um índice entre 0 e 4.") 
