"""
Exercício
Ex 5) A empresa necessita armazenar informações mais detalhadas sobre 
seus produtos.
Desenvolva um programa que solicite ao usuário:
Código do produto.
Nome do produto.
Categoria.
Preço unitário.
Quantidade em estoque.
Armazene essas informações em um dicionário e, posteriormente, exiba os 
dados cadastrados.
"""

produtos = [
    {
        "Codigo": 1111,
        "Nome": "Sensor de temperatura",
        "Categoria": "Sensor",
        "Preco": 250.00,
        "Quantidade": 75
    },
    {
        "Codigo": 1112,
        "Nome": "Sensor de pressao",
        "Categoria": "Sensor",
        "Preco": 479.00,
        "Quantidade": 50
    },    
    {
        "Codigo": 1113,
        "Nome": "Bico injetor",
        "Categoria": "Solenoide",
        "Preco": 800.00,
        "Quantidade": 25
    },    
    {
        "Codigo": 1114,
        "Nome": "Bomba de combustivel",
        "Categoria": "bomba",
        "Preco": 450.00,
        "Quantidade": 75
    },    
    {
        "Codigo": 1115,
        "Nome": "Filtro de combustivel",
        "Categoria": "Filtro",
        "Preco": 45.00,
        "Quantidade": 250
    }   
]

print(produtos)
