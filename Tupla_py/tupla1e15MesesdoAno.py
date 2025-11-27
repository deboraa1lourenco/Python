meses = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "agosto", "setembro", "outubro",
         "novembro", "dezembro")

print("--- MESES DO ANO ---")

while True:
    numero = int(input("Digite um número entre 1 e 12 para saber o mês correspondente: (informe -1 para sair)"))

    if numero == -1:
        print("Encerrando o sistema!")
        break

    if numero >= 1 and numero <= 12:
        print(f"O mês correspondente é: {meses[numero -1]}")
#o "-1" serve para pegar o número digitado pelo usuário e subtrair -1 para pegar o valor certo, pois nossa tupla começa com 0
    else:
        print("Número inválido! Digite novamente...")