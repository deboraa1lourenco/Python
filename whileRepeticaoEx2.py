#Inicia um loop que vai se repetir enquanto a condição for verdadeira
while True: #True é uma condição booleana que sempre é verdadeira, logo, esse looping será infinito. enquanto não colocar a break
    nome = input("Usuário: ")
    senha =input("Senha: ")

    #Condição que faz uma comparação para verificar se ambas condições são vedadeiras
    if nome == "admin" and senha == "1234":
        print("Login realizado com sucesso!")
        break #Comando que interrompe imediatamente o loop 
    else:
        print("Usuário e(ou) senha incorretas! Tente novamente...")