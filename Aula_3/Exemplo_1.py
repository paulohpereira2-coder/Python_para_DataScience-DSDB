'''
Estruturas de repetição
Exemplo : Digitar 5 valores de temperatura para calcular a 
média
'''

soma = 0 

for i in range(5):
    temperatura = float(input(f"Temperatura {i+1}: "))
    soma += temperatura

media = soma / 5


print(f"Temperatura média: {media:.2f} ºC")