#Atividade Prática Python - IF, ELSE e ELIF
#03 atividade_03.py 
#Crie um programa que onde uma loja ofereça descontos conforme o valor da compra.
#Valor negativo: compra inválida
#Até R$ 100,00: sem desconto.
#Acima de R$ 100,00 até R$ 500,00: 10% de desconto.
#Acima de R$ 500,00: 15% de desconto.
try:
    valor_compra = float(input("Digite o valor da compra: R$ ").replace(",", "."))
    
    if valor_compra < 0:
        print("Compra inválida.")
    elif valor_compra <= 100:
        print("Sem desconto. Valor final: R$ {:.2f}".format(valor_compra))
    elif 100 < valor_compra <= 500:
        desconto = valor_compra * 0.10
        valor_final = valor_compra - desconto
        print("Desconto de 10%. Valor final: R$ {:.2f}".format(valor_final))
    else:
        desconto = valor_compra * 0.15
        valor_final = valor_compra - desconto
        print("Desconto de 15%. Valor final: R$ {:.2f}".format(valor_final))
except ValueError:
    print("Erro: Por favor, digite um valor válido para a compra.")