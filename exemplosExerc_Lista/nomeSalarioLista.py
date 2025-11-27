nomes = []
salarios = []

while True:
    nome = input("Digite o nome do funcionario (ou sair para encerrar): ")

    if nome == "sair":
        input("Programa finalizado!")
        break

    nomes.append(nome)

    salario = float(input("Digite o salário do funcionário: "))

    salarios.append(salario)

print(f"O total de funcionários cadastrados é: {len(nomes)}.")
print(f"A média salarial dos funcionários é: {sum(salarios)/len(salarios)}.")
print(f"O maior salário é: {max(salarios)}.")
print(f"O menor salário é: {min(salarios)}.")