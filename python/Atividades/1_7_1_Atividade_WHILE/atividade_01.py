#Atividade Prática Python - While
#01 atividade_01.py
#Crie um programa em python que utilize WHILE para mostrar os números de até 10 na tela.
#Requisitos:
#Crie uma variável iniciando com o valor 1.
#Utilize WHILE para controlar a repetição. 
#Mostre cada número na tela.
#Incremente a variável a cada repetição.

try:
    numero = 1
    while numero <= 10:
        print(numero)
        numero = numero + 1
except ValueError:
    print("Erro")