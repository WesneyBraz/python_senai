#Atividade Prática Python - Match
#05 atividade_05.py
#Crie um programa que apresente um menu para identificar o problema relatado por um cliente: 
#1 - Computador não liga, 2 - Computador lento, 3 - Problema de internet, 4 - Problema de impressão. 

try:
    problema = int(input("Digite o número correspondente ao problema relatado pelo cliente (1 - Computador não liga, 2 - Computador lento, 3 - Problema de internet, 4 - Problema de impressão): "))
    
    match problema:
        case 1:
            print("Problema identificado: Computador não liga. Verifique a fonte de alimentação e os cabos.")
        case 2:
            print("Problema identificado: Computador lento. Considere verificar o uso de memória e programas em segundo plano.")
        case 3:
            print("Problema identificado: Problema de internet. Verifique a conexão e reinicie o roteador.")
        case 4:
            print("Problema identificado: Problema de impressão. Verifique a impressora e os drivers instalados.")
        case _:
            print("Opção inválida. Por favor, digite um número de 1 a 4.")
except:
    print("Entrada inválida. Por favor, digite um número inteiro para o problema.")