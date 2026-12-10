#Atividade Prática Python - While
#03 atividade_03.py
#Crie uma programa que solicite ao usuário um número inteiro e apresente sua tabuada de 1 até 10.
#Requisitos:
#Utilize INPUT para receber o número.
#Utilize WHILE para controlar a repetição.
#Multiplique o número informado pelos valores de 1 até 10. 
#Apresente os resultados na tela.
while True:
    try: 
        numero = int(input("Digite um número inteiro: "))
        contador = 1
        while contador <= 10:
            resultado = numero * contador
            print(f"{numero} x {contador} = {resultado}")
            contador += 1
        break
    except:
        print("Erro: Entrada inválida!")

