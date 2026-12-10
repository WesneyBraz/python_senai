#Atividade Prática Python - While
#07 atividade_07.py
#Desenvolva um programa que simule um caixa eletrônico com as seguintes opções:
#1 Consultar saldo
#2 Depositar dinheiro
#3 Sacar dinheiro
#4 Sair
#Requisitos:
#Inicie o saldo com R$ 1000,00.
#Utilize WHILE para manter o menu em funcionamento. 
#Utilize INPUT para receber a opção desejada.
#Atualize o saldo conforme os depósitos e saques.
#Não permita saques superiores ao saldo disponível.
#Encerre o programa quando o usuário escolher a opção 4

saldo = 1000.00
while True:
    print("\nCaixa Eletrônico")
    print("1. Consultar saldo")
    print("2. Depositar dinheiro")
    print("3. Sacar dinheiro")
    print("4. Sair")
    
    try:
        opcao = int(input("Escolha uma opção: "))
        match opcao:
            case 1:
                print(f"\nSaldo atual: R$ {saldo:.2f}")
            case 2:
                deposito = float(input("Digite o valor a ser depositado: R$ "))
                saldo += deposito
                print(f"Depósito realizado com sucesso! Novo saldo: R$ {saldo:.2f}")
            case 3:
                saque = float(input("Digite o valor a ser sacado: R$ "))
                if saque <= saldo:
                    saldo -= saque
                    print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")
                else:
                    print("Saldo insuficiente para realizar o saque.")
            case 4:
                print("\nSaindo do programa. Obrigado!")
                break
            case _:
                print("\nOpção inválida. Tente novamente.")
    except:
        print("Erro: Entrada inválida! Por favor, digite um número válido.")