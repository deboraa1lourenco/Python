numeros = () #Criação de tupla com o nome numeros que irá guardar números fornecidos pelo usuário

#Estrutura de repetição para permitir que o usuário digite várias vezes
while True: 
    n = int(input("Digite um número (ou -1 para sair): "))
    #Se o usuário digitar -1, o laço é interrompido (break)
    if n == -1:
        break 
    numeros +=(n,)
    #👆numeros = numeros + (n,)//Virgula tá informando que vai receber mais números
    #Como tuplas são imutáveis não usamos append(), em disso criamos uma nova tupla com o número adicionado

#Após sair do loop, verificamos se a tupla está vazia ou não
if len(numeros) > 0:
    print("\n=== RESULTADOS ===")
    print(f"Números digitados: {numeros}")
    print(f"Quantidade: {len(numeros)}")
    print(f"Soma: {sum(numeros)}")
    print(f"Maior número: {max(numeros)}")#Veririfica o maior número
    print(f"Menor número: {min(numeros)}")#Veririfica o menor número
    media = sum(numeros)/len(numeros)

    if media >= 50:
        print(f"Média: {media:.2f} -> Alta!")
    else:
        print(f"Média: {media:.2f} -> Baixa!")

else:
    print("Nenhum número foi adicionado!")
