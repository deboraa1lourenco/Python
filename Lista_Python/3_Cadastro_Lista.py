#Peça nomes ao usuário e adicione em uma lista. 
#O programa deve parar quando o usuário digitar "sair". Ao final, exiba:
#• Quantos nomes foram cadastrados • A lista completa python

nomes = []

while True:
    nome = input("Digite um nome (ou 'sair' para encerrar): ").strip()
    
    if nome.lower() == "sair":
        break
    
    nomes.append(nome)

print("\n=== RESULTADO ===")
print(f"Quantidade de nomes cadastrados: {len(nomes)}")
print("Lista completa:")
print(nomes)
