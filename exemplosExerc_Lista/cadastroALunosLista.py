#Objetivo: Criar um prgrama de gerenciador de notas
#e mostrar o uso de len(), append, sum(), remove(), if e else

#Lista vazia para armazenar as notas
notas = []

print("=== GERENCIADOR DE NOTAS ===")
while True: #Condição sempre será verdadeira, até chegar no break
    print("\nMENU DE OPÇÕES")
    print("1 - Adiconar notas")
    print("2 - Remover notas")
    print("3 - Mostrar todas as notas")
    print("4 - Mostrar a quantidade e média das notas")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))

    #Se a opção for igual a 1, adicionar nota
    if opcao ==1:
        nota = float(input("Digite a nota: "))
        notas.append(nota)
        print("Nota adicionada com sucesso!")
    
    #remover nota
    elif opcao == 2: 
        if len(notas) == 0:
             #(Se Tamanho da lista estiver vazio)Se escolher a opção 2 de primeiro
            print("Não há notas para remover!")
        else: 
            #SE o tamanho da lista estiver preenchido
            print("Notas atuais: ",notas)
            remover = float (input("Digite a nota que deseja remover: "))
            if remover in notas: 
                #Se a nota digitada estiver em notas, irá remover
                notas.remove(remover)
                print(f"\nNota {remover} removida com sucesso!")
            else:
                print("\nEssa nota não está na lista.")
                #Se a nota digitada não estiver em notas irá printar essa condição

    #Mostrar notas    
    elif opcao == 3:
        if len(notas) == 0:
            print("\nNenhuma nota cadastrada ainda.")
        else:
            print("Notas cadastradas: ",notas)

    #Mostrar quantidade e média
    elif opcao == 4:
        if len(notas) ==0:
            print("\nNenhuma nota cadastrada ainda para calcular a média.")
        else:
            quantidade = len(notas)
            soma = sum(notas)
            media = soma/quantidade
            print(f"\nQuantidade de notas: {quantidade}")
            print(f"\nSoma das notas: {soma:.2f}")
            print(f"\nMédia da turma: {media:.2f}")

            if media >= 7:
                print("\nA turma está com bom desempenho!")
            else:
                print("\nA turma precisa melhorar.")

    #Sair
    elif opcao ==5:
        print("\nEncerrando o programa. Até mais!")
        break
    else:
        print("\nOpção inválida! Tente novamente.")