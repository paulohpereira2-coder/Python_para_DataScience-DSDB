'''
Estruturas de repetição
Exemplo : Digitar a senha e se for correta exibe acesso 
permitido
'''

while True: 
    senha = input("Digite a senha: ")

    if senha == "1234":
        print("Acesso permitido!")
        break

    print("Senha incorreta!")

    