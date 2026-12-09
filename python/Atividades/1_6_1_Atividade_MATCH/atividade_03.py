#Atividade Prática Python - Match
#03 atividade_03.py
#Crie um programa que represente um menu bancário com as seguintes opções:
#1 - Consultar Saldo, 2 - Depósitar, 3 - Sacar, 4 - Sair. 

try:   
    opcao = int(input("Digite uma opção do menu bancário (1 - Consultar Saldo, 2 - Depósitar, 3 - Sacar, 4 - Sair): "))
    saldo = 1000.00
    match opcao:
        case 1:
            print("O seu saldo atual é: ", saldo)
        case 2:
            deposito = float(input("Digite o valor a ser depositado: "))
            saldo_final = saldo + deposito
            print("O seu saldo atual é: ", saldo_final)
        case 3:
            saque = float(input("Digite o valor a ser sacado: "))
            if(saque>saldo):
                print("Valor acima do permitido")
            else:
                saldo_final = saldo - saque
                print("O seu saldo atual é: ", saldo_final)
        case 4:
            print("Saindo")
        case _: 
            print("Operação invalida")
except:
    print("Erro")