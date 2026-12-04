'''
2) Solicitar um número e apresentar sua tabuada de 1 a 10 
utilizando for. 
'''

numero = int(input("Digite um número para ver sua tabuada: "))
print(f"Tabuada do {numero}:")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")