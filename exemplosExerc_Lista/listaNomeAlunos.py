
alunos =[]
print("=== ESCOLHA ===")
while True:
   #variavel = input("Digite o nome que deseja (digit e'sair' para encerrar): ")
   print("1 - Cadastrar aluno")
   print("2 - Sair")

   opcao = int(input("Escolha uma opção: "))
   #if variavel == "sair"
   if opcao == 1:
      nome = input("Digite o nome do aluno(a): ")
      alunos.append(nome)
      print(f"Aluno(a) {nome} Cadastrado com sucesso!\n")

   elif opcao == 2:
      print("Encerrando programa!")
      quantidade = len(alunos)
      print(f"\nQuantidade de alunos: {quantidade}")
      print("ALunos cadastrados: ",alunos,"\n")
   
      break
   else: 
      print("Opção inválida. Tente novamente.\n")
