#Atividade Prática Python - While
#06 atividade_06.py
#Desenvolva um programa que permita ao usuário informar as notas de um alubo até que seja digitado o número -1. 
#Ao finalizar, o programa deverá calcular e apresentar a média das notas informadas. 
#Requisitos: 
#Utilize WHILE para receber as notas.
#O número -1 deverá encerrar a repetição
#Utilize uma variavel para acumular as notas.
#Conte quantas notas foram informadas.
#Calcule a média aritmética. 

while True:
    try:
        soma = 0
        contador = 0
        while True:
            nota = float(input("Digite a nota do aluno (ou -1 para encerrar): ").replace(",", "."))
            if nota == -1:
                break
            soma += nota
            contador += 1
        if contador > 0:
            media = soma / contador
            print(f"A média das notas informadas é: {media:.2f}")
        else:
            print("Nenhuma nota foi informada.")
        break
    except:
        print("Erro: Entrada inválida! Por favor, digite um número válido.")