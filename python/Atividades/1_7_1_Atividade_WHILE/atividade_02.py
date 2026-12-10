#Atividade Prática Python - While
#02 atividade_02.py
#Desenvolva um programa que realize uma contagem regressiva de 10 até 0.
#Requisitos:
#Inicie a variável com o valor 10. 
#Utilize WHILE para realizar a contagem.
#Mostre cada número na tela. 
#Ao finalizar, exiba a mensagem: "Fim!"

try:
    numero = 10
    while numero >= 0:
        print(numero)
        numero = numero - 1
    print("Fim!")
except ValueError:
    print("Erro")