# Inicializar variável a partir do 0 par armazenamento
 
quantidade = int(input('Quantas máquinas deseja analisar? '))
soma = 0
alertas = 0
 
# loop de máquinas digitadas pelo usuário:
 
for i in range(quantidade):
    temperatura = float(
        input(f'Temperatura da máquina {i + 1}: ')
    )

# Adiciona a temperatura digitada a variável
 
    soma += temperatura
    print(soma)
 
if temperatura > 80:
    alertas +=1
    print('ALERTA: Temperatura elevada!')
else:
    print('Temperatura Normal.')
 
if quantidade > 0:
    media = soma / quantidade
    print(f'Temperatura média: {media:.2f} ºC')
else:
    print('Nenhuma máquina analisada.')