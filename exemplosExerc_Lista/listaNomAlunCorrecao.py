nomes =[]

while True:
    n = input("Digite o nome que deseja (digite 'sair' para encerrar): ")
    if n == "sair":
        print("Encerrando o programa!")
        break
    nomes.append(n)#Adicionar depois da condição feita para não adiconar a palavra 'sair'

print(f"A quantidade de nomes informados {len(nomes)}.")
print(f"A lista completa de nomes é: {nomes}")