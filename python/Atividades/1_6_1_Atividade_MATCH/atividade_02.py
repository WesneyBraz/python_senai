#Atividade Prática Python - Match
#02 atividade_02.py
#Desenvolva um programa que solicite um número de 1 a 7 e informe o dia da semana correspondente. 
#1 - Domingo, 2 - Segunda-feira, 3 - Terça-feira, 4 - Quarta-feira, 5 - Quinta-feira, 6 - Sexta-feira, 7 - Sábado.
try:
    dia = int(input("Digite um número de 1 a 7 para saber o dia da semana correspondente: "))
    match dia:
        case 1:
            print("Domingo")
        case 2:
            print("Segunda-feira")
        case 3:
            print("Terça-feira")
        case 4:
            print("Quarta-feira")
        case 5:
            print("Quinta-feira")
        case 6:
            print("Sexta-feira")
        case 7:
            print("Sábado")
        case _:
            print("Número inválido. Por favor, digite um número de 1 a 7.")
except:
    print("Entrada inválida. Por favor, digite um número inteiro de 1 a 7.")