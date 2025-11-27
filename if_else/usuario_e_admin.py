#IF DENTRO DE IF
#Cadastro de usuário 

print("=== CADASTRO DE USUÁRIO ===")
usuario_cadastrado = input("Crie um nome de usuário: ")
senha_cadastrada = input("Crie uma senha de usuário: ")

#pedir usuário e senha

print("Usuário cadastrado com seucesso! \nAgora faça login para acessar o sistema.")
print("\n=== LOGIN ===")
usuario = input("Digite o nome do usuário: ")
senha = input("Digite a senha: ")

#"f" serve pra mostrar o valor da variável dentro das aspas (texto)

#Verificação(Se usuário e senha estiverem corretos)
if usuario == usuario_cadastrado and senha == senha_cadastrada:
    print("Login realizado com seucesso!")

 #perguntando o nível de acesso
    nivel = int(input("Digite o seu nível de acesso(1- Administrador ou 2- Comum)"))

    if nivel == 1: 
        print(f"Bem vindo(a), administrador {usuario}!")
    elif nivel == 2:
        print(f"Bem vindo(a), usuário {usuario}!")
    else:
        print("Nível de acesso inválido!")

#Caso contrário 
else:
    print("Usuário ou senha incorretos!")