#IF DENTRO DE IF

#Pedindo nome
nome = input("Informe o nome do aluno: ")
#Pedindo nota
nota = float(input("Digite a nota do aluno: "))
#Pedindo comportamento
comportamento = input("Digite o comportamento do aluno (bom, regular ou ruim): ")

if nota >=7:
    if comportamento == "bom":
        print(f"{nome}, aprovado com mérito!")
    elif comportamento == "regular":
        print(f"{nome}, aprovado!")
    elif comportamento == "ruim":
        print(f"{nome}, aprovado mas com observações!")
    else:
        print("Comportamento inválido! Digite: bom, regular ou ruim.")
else:
    if comportamento =="bom" and nota ==6:
        print(f"{nome}, recuperação mas com chances de melhoria.")
    elif comportamento =="ruim":
        print(f"{nome}, reprovado por nota e comportamento.")
    else:
        print(f"{nome}, reprovado!")
              

