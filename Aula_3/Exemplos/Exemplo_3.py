

quantidade = int(input("Quantas máquinas deseja analisar? "))
soma = 0
alertas = 0

for i in range(quantidade):
    temperatura = float(
        input(f"Temperatura da máquina {i + 1}: ")
    )

    soma += temperatura

print

if temperatura > 80:
    alertas += 1
    print("ALERTA: temperatura elevada!")
else:
    print("Temperatura normal.")

if quantidade > 0:
    media = soma / quantidade

    print(f"Temperatura média: {media:.2f} ºC")

    print(f"Quantidade de alertas: {alertas}")

else:
    print("Nenhuma máquina analisada.")
