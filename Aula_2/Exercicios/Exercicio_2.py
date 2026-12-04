
'''
2) Escreva um programa que solicite o percentual de crescimento de 
produção de uma empresa e informe se houve um crescimento 
(porcentagem positiva) ou um decrescimento (porcentagem negativa)
'''
percentual = float(
    input('Digite o percentual de crescimento da produção: '))

if percentual > 0:
    print(f'Houve um crescimento de {percentual}% na produção da empresa')
elif percentual < 0:
    print(f'Houve um decrescimento de {percentual}% na produção da empresa')
else:
    print('A produção manteve-se estável (0.00% de variação)')
