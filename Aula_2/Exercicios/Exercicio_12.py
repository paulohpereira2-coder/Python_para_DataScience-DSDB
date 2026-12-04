'''
12) Um sistema monitora a temperatura e a vibração de uma máquina industrial.
Criar um programa para permitir que o usuário digite a temperatura e o sistema emita 
um alerta quando a temperatura ultrapassar 80 °C ou a vibração ultrapassar 15 mm/s.

'''
temperatura = float(input("Digite a temperatura da máquina (°C): "))
vibracao = float(input("Digite a vibração da máquina (mm/s): "))

if temperatura > 80 or vibracao > 15:
    print("Alerta: Temperatura ou vibração acima do limite seguro!")
else:
    print("Temperatura e vibração dentro dos limites seguros.")
    
