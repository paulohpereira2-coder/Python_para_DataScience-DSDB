'''
3) solicitar 10 números e calcular a soma total. 
'''

soma = 0
for i in range(10):
    numero = float(input(f"Digite o {i + 1}º número: "))
    soma += numero

print(f"A soma total dos números é: {soma}")