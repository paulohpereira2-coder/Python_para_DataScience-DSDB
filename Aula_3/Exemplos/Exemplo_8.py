"""
2 - Tuplas -Tuple - Ex2: Desempacotando tuplas
Ex 2: Desempacotando uma tupla
"""

produto = (101, "Notebook", 3500.00)

codigo, nome, preco = produto

print(f"Codigo: {codigo}")
print(f"Produto: {nome}")
print(f"Preço: R$ {preco:.2f}")