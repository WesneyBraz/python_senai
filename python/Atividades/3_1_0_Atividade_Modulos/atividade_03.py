#Atividade Prática Python - Módulos
#03 calculadora.py

#Crie uma calculadora com as 4 operações matemáticas (Multiplicação, Soma, Subtração e Divisão).
#Observação: Considere perguntar ao usuário se deseja finalizar o programa ou realizar um novo cálculo.

#Atividade Prática Python - Módulos
#03 calculadora.py

import input_dados
import operacoes

start = 1

while start:
    print("\n--- Calculadora ---")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    
    opcao = input_dados.recebe_inteiro("Escolha a operação (1 a 4): ")
    
    if opcao not in(1, 2, 3, 4):
        print("Opção inválida! Escolha entre 1 e 4.")
        continue

    num1 = input_dados.recebe_flutuante("Digite o primeiro número: ")
    num2 = input_dados.recebe_flutuante("Digite o segundo número: ")

    if opcao == 1:
        resultado = operacoes.somar(num1, num2)
        print(f"Resultado: {num1} + {num2} = {resultado}")
    elif opcao == 2:
        resultado = operacoes.subtrair(num1, num2)
        print(f"Resultado: {num1} - {num2} = {resultado}")
    elif opcao == 3:
        resultado = operacoes.multiplicar(num1, num2)
        print(f"Resultado: {num1} * {num2} = {resultado}")
    elif opcao == 4:
        resultado = operacoes.dividir(num1, num2)
        if resultado is None:
            print("Erro: Não é possível dividir por zero!")
        else:
            print(f"Resultado: {num1} / {num2} = {round(resultado, 2)}")

    continuar = input_dados.recebe_encerramento("\nDeseja encerrar o programa? (s/n): ").lower()
    if continuar == "s":
        start = 0
