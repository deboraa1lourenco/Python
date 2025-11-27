
#append() - Método que serve para adicionar novo elemento ao final da lista
#remove() - Método que remove um elemento da lista 

paises = ["Brasil", "Argentina"]
print(paises)

#Adicionando mais um elemento ao final
paises.append("Russia")
print(paises)

#Removendo um elemento
paises.remove("Argentina")

if "Italia" in paises:
    paises.remove("Brasil")
    print(f"Pais removido com sucesso! {paises}")
else:
    print("Pais não existe")

#len() - Método que serve para contagem de caracteres, números, letras, palavras...
#sum() - Método que serve para somar os elementos numéricos

numeros = [10, 20, 30]
print("Quantidade de números: ", len(numeros))

notas = [7.5, 8.5, 10]
print("Soma das notas é: ",sum(notas))
print(f"A média de notas é: {sum(notas)/len(notas):.2f}")

