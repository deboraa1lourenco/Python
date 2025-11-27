#Criação de programa que permita que o usuário consulte o preço de um produto digitando o nome 

#Duas tuplas paralelas: uma com os nomes dos produtos e a outra com os preços
produtos = ("arroz","feijão","macarrão","leite","pão","ovo")
precos = (5.50, 7.90, 4.20, 6.30, 3.00, 19.96)

#Exibe  lista completa de produtos com seus preços
print("\n=== LISTA DE PRODUTOS ===")
for i in range(len(produtos)):
    #Percorre as posições (0 até 5) e exibe o produto e o preço correspondente
    print(f"{produtos[i]}")

#Inicia um loop para permitir várias consultas do usuário
while True:
    nome = input("\nDigite o nome do produto para ver o preço (ou 'sair'): ").lower()
    #Método .lower()Transforma o texto um minúsculas para evitar erro de comparação
    
    #Se o usuário digitar 'sair', o programa termina
    if nome == "sair":
        print(f"Programa encerrado.")
        break

    #Verifica se o produto existe dentro da tupla 'produtos'
    elif nome in produtos:
        indice = produtos.index(nome)
        #Se o produto existe, encontramos usa posição em index()
        # index() serve para retornara a posição (indice) onde o nome foi encontrado dentro da tupla
        print(f"O preço de {nome} é R$: {precos[indice]}")
    else:
        print("Produto não encontrado.")