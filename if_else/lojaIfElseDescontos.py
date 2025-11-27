valor = float(input ("Digite o valor da compra: R$: "))
formadpg = float(input("Formas de pgamento (Dinheiro/ Debito/ Crédito/ Pix): "))
total = float

if formadpg == "Dinheiro":
    total = valor*0.90
    print("Pagamento à vista em dinheiro. Descoonto de 10% aplicado!")
elif formadpg == "Pix": 
    if valor >= 1000:
        total = valor*0.85
        print("Pagamento via pix: DEsconto aplicado é de 15%!")
    elif valor >= 500 and valor > 1000:
        total = valor*90
        print("Pagamento via pix: DEsconto aplicado é de 10%!")
    else: 
        total = valor*0.95
        print("Pagamento via pix: DEsconto aplicado é de 5%!")
elif formadpg == "Débito" :
    total = valor
    print("Pagamento à vista no debito!")
elif formadpg == "Crédito" :
    parcelas = int(input("Em quantas vezes deseja parcelar?"))
    if parcelas <= 3:
        total = valor
        print("Parcelamento em até 3x sem juros!")
    elif  4<= parcelas <= 6:
        total = valor*1.1
        print("Parcelamento de 4 a 6x com 10% de juros!")
    else: 
        total = valor*1.20
        print("Parcelamento acima de 6x com 20% de juros!")
else:
    print("Forma de pagameto invalida! Tente novamente usando outra opção.")

    print(f"Valor final a pagar: R$ {total:.2f}")