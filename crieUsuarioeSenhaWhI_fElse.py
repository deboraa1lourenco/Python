#len conta o tamanho de caracter que tenho dentro da senha
print("\nCADASTRO DE USUARIO\n")
usuario_cadastrado = input("Crie seu nome de usuário: ").strip().lower

while True:
    senha_cadastrada = input("Crie uma senha de usuário (máx. 8 caracteres): ").strip()

    if len(senha_cadastrada) <=8:
         print("\nUsuário cadastrado com sucesso!\n") 
         break
    else: 
         print("Senha muito longa! Digite uma senha com até 8 caracteres.\n")

print("---LOGIN---")

#Inicia um loop que vai se repetir enquanto a condição for verdadeira
while True: #True é uma condição booleana que sempre é verdadeira, logo o loop será infinito, até o break
    nome = input("Usuário: ").strip().lower
    senha = input("Senha: ").strip()

#Condição que faz uma comparação para verificar se ambas são verdadeiras
    if nome == usuario_cadastrado and senha == senha_cadastrada:
        print(f"Login realizado com sucesso!\nSeja bem vindo(a) {nome}")
        break #Comando que interrompe imediatamente o loop
    else:
        print("Usuário e(ou) senha incorretas! tente novamente...")