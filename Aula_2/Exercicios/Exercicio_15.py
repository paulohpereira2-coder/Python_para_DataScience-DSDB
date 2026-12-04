'''
15)Solicite a temperatura e a umidade de um ambiente industrial. Exiba um alerta 
quando a temperatura ultrapassar 35 °C e a umidade estiver abaixo de 30%.
'''
temperatura = float(input("Digite a temperatura (°C): "))
umidade = float(input("Digite a umidade (%): "))

if temperatura > 35 and umidade < 30:
    print("Alerta: Ambiente industrial em condições adversas!")
else:
    print("Condições normais no ambiente industrial.") 

