'''
1 - Listas (List) - Exemplo 6: Listas com estruturas de repetição
Ex. 6: Cadastrando vendas e verificando se atingiram a meta
'''

vendas = [] #Cria a lista chamada vendas

for i in range(5): #solicita ao usuário que digite o valor da venda e adiociona a lista
    valor = float(input("Digite o valor da venda")) #lê o valor da venda do usuário
    vendas.append(valor)

print("Vendas cadastradas:", vendas)

for valor in vendas:
    if valor >= 300:
        print(f"Venda acima da meta: R${valor:.2f}")
    else:
        print(f"Venda abaixo da meta: R${valor:.2f}")

