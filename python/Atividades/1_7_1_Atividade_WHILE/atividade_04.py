#Atividade Prática Python - While
#04 atividade_04.py
#Desenvolva um programa que solicite ao usuário 5 números inteiros e, ao final, apresente a soma total dos números informados.
#Requisitos:
#Utilize WHILE para controlar as 5 repetições.
#Utilize INPUT para receber os números.
#Armazene a soma em uma variável.
#Apresente o resultado final. 

while True:
    try:
        soma = 0
        contador = 1
        while contador <= 5:
            numero = int(input(f"Digite o {contador}º número inteiro: "))
            soma += numero
            contador += 1
        print(f"A soma total dos números informados é: {soma}")
        break
    except:
        print("Erro: Entrada inválida! Por favor, digite um número inteiro.")