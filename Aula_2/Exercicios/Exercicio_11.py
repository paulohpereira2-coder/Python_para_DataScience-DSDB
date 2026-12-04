'''
Exercícios
11) Uma indústria utiliza sensores para monitorar a temperatura de suas 
máquinas. Desenvolva um programa que solicite o nome da máquina e sua 
temperatura atual em graus Celsius.Utilize estruturas condicionais para 
determinar o estado operacional:
Temperatura           Estado
Abaixo de 40°C         Operação normal
De 40°C até menos de 60°C         Atenção
De 60°C até  80°C         Alerta de aquecimento
Acima de 80°C         Temperatura crítica

Caso a temperatura seja crítica, apresente a mensagem ALERTA: verificar imediantamente a máquina!
'''

def classificar_estado_operacional(temperatura_c: float) -> str:
  """Determina o estado operacional com base na temperatura em graus Celsius."""
  if temperatura_c > 80:
    return "Temperatura crítica"
  elif temperatura_c >= 60:
    return "Alerta de aquecimento"
  elif temperatura_c >= 40:
    return "Atenção"
  else:
    return "Operação normal"


def main() -> None:
  nome_maquina = input("Introduza o nome da máquina: ")
  temperatura_c = float(
      input("Introduza a temperatura atual (°C): ")
  )

  estado = classificar_estado_operacional(temperatura_c)

  print("\n--- Monitorização de temperatura ---")
  print(f"Máquina: {nome_maquina}")
  print(f"Temperatura atual: {temperatura_c:.1f} °C")
  print(f"Estado operacional: {estado}")

  if estado == "Temperatura crítica":
    print("ALERTA: verificar imediatamente a máquina!")
    
if __name__ == "__main__":
  main()