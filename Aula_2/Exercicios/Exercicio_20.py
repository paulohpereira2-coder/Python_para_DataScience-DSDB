'''
5) solicitar a temperatura de 10 máquinas, contar quantas 
ultrapassaram 80 °C e calcular a temperatura média.
'''

quantidade_maquinas = 10
temperaturas = []

for i in range(quantidade_maquinas):
    temperatura = float(input(f"Digite a temperatura da máquina {i + 1} (°C): "))
    temperaturas.append(temperatura)

ultrapassaram_80 = sum(1 for t in temperaturas if t > 80)
media_temperatura = sum(temperaturas) / len(temperaturas)

print(f"Quantidade de máquinas que ultrapassaram 80 °C: {ultrapassaram_80}")
print(f"Temperatura média: {media_temperatura:.2f} °C")