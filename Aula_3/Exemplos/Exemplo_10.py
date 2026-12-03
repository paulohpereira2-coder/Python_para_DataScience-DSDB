"""
2 - Tuplas -Tuple - Ex 4: Lista de tuplas
Ex 4: Lista de tuplas com produtos e seus valores
Cria a lista chamada vendas, onde cada elemento é uma tupla 
contendo o nome de produto e seu valor
"""
vendas = [
    ("Notebook",3500),
    ("Mouse",150),
    ("Monitor",1200),
    ("Teclado",250)
]

#laço de repetição para percorrer a lista de tuplas e exibir o nome do produto
# e seu valor formatado com duas casas decimais

for produto, valor in vendas:
    print(f"{produto}: R$ {valor:.2f}")