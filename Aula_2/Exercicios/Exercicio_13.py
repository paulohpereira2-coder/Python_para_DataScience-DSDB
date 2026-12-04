'''
13) Solicite o nome de usuário e a senha. Permita o acesso apenas quando o usuário 
for "admin" e a senha for "1234".
'''

usuario = input("Digite o nome de usuário: ")
senha = input("Digite a senha: ")

if usuario == "admin" and senha == "1234":
    print("Acesso permitido.")
else:
    print("Acesso negado.")