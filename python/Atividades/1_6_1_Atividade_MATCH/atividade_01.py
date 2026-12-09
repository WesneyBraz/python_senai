#Atividade Prática Python - Match
#01 atividade_01.py
#Crie uma calculadora que solicite dois números e uma operação matemática. 
#O usuário deverá escolher umas das seguintes operações: soma +, subtração -, multiplicação * ou divisão /.
try:
    num1 = float(input("Digite o primeiro número: ").replace(",", "."))
except:
    print("Entrada inválida. Por favor, digite um número válido.")
try:
    num2 = float(input("Digite o segundo número: ").replace(",", "."))    
except:
    print("Entrada inválida. Por favor, digite um número válido.")  
try:   
    operacao = input("Digite a operação desejada (+, -, *, /): ")   
except:
    print("Entrada inválida. Por favor, digite uma operação válida.")
match operacao:
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        if num2 != 0:
            resultado = num1 / num2
        else:
            print("Erro: Divisão por zero não é permitida.")
            resultado = None
    case _:
        print("Operação inválida.")
        resultado = None

if resultado is not None:
    print(f"O resultado da operação é: {resultado}")        

