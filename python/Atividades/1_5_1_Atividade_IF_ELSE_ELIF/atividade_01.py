#Atividade Prática Python - IF, ELSE e ELIF
#01 atividade_01.py 
#Desenvolva um programa que solicite a idade de uma pessoa e classifique-a conforme as regras abaixo.
#Menor que 0: idade inválida
#de 0 a 12 anos: criança 
#de 13 a 17 anos: adolescente
#18 anos ou mais: adulto
try:
    idade = int(input("Digite a idade da pessoa: "))
    
    if idade < 0:
        print("Idade inválida.")
    elif 0 <= idade <= 12:
        print("A pessoa é uma criança.")
    elif 13 <= idade <= 17:
        print("A pessoa é um adolescente.")
    else:
        print("A pessoa é um adulto.")
except ValueError:
    print("Erro: Por favor, digite uma idade válida.")
