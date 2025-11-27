pessoa = {}#Criando um dicionário vazio chamado pessoa 

pessoa["nome"] = input("Digite o nome: ") #Nome é chave que o usuário digitar será valor associado
pessoa["idade"] = int(input("Digite sua idade: ")) #Idade é chave que o usuário digitar será valor associado, usamos int pois será um numero int
pessoa["cidade"] = input("Digite sua cidade: ")#Cidade é chave que o usuário digitar será valor associado

print("\n=== DADOS CADASTRADOS ===")
#Percorrendo o dicionário usando itens(), chave = nome - valor = conteúdo guardado
for chave, valor in pessoa.items():
    print(f"{chave}:{valor}") #Exibindo chave e valor formatados 