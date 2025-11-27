#nomes = ("ana" , "brendo" , "carlos" , "daniela" , "enzo") TUPLA COM NOMES JÁ DEFINIDOS
#segundo ex. tem estrutura de repetição

nomes = () #Tupla vazia

print("=== LISTA DE NOMES ===")
#print(nomes) APAGAR JÁ QUE O SEGUNDO EX. NÃO FOI FEITO MANUALMENTE// Mostra a tupla com nomes

#Estrutura de repetição que vai rodar 5 vezes pedindo nomes
for i in range(5):
    #i in range = contador. que no caso i=0 e o (5) vai percorrer 5 vezes
    nome = input(f"Digite o {i+1}º nome: ")
    nomes +=(nome, )
    #Tem que ter a virgula para separar uma da outra//Adiciona nomes informados pelo usuário à tupla

print(f"Nomes cadastrados: {nomes}")
print(f"Primeiro nome: {nomes[0]}")
print(f"Ultimo nome: {nomes[-1]}")
print(f"A quantidade total de nomes é: {len(nomes)}")