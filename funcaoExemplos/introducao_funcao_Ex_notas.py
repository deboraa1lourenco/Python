#Serve para organizar o código em formato de blocos
#Reutiliza-se mais de uma vez no mesmo código

#Usa toda vez que for usar a função, em seguida o nome para usar depois
def pegar_notas_():
    n1 = float(input("Digite sua nota 1: "))
    n2 = float(input("Digite sua nota 2: "))
    n3 = float(input("Digite sua nota 3: "))
    return n1, n2, n3
#return retorna o valor/resultado que está dentro da variável (mostra as 3 notas).

#Diz o valor entre os parênteses para informar o que quer calcular
def calcular_media(n1, n2, n3):
     return (n1+n2+n3)/3

def verificar_situacao(media):
     if media >=7:
          return "Aprovado!"
     
     elif media >=5 and media <7:
          return "Recuperação..."
     
     else:
          return "Reprovado!"

nome = input("Nome do aluno: ")
notas = pegar_notas_()
media = calcular_media(*notas) # O * pega a função dos 3 elementos.Só se usa quando tem mais de um elemento em uma função. 
situacao = verificar_situacao(media)

print(f"\nAluno: {nome}.")
print(f"Média: {media:.2f} - Situação: {situacao}.")