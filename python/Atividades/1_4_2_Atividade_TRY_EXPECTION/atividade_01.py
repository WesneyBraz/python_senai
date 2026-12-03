#Atividade Prática Python - Try e Except
#01 atividade_01.py 
#Crie um programa que solicite o nome de um aluno e sua idade. Caso o usuário digite um valor inválido para a idade, o programa
#deverá exibigir uma mensagem de erro, sem encerrar inesperadamente.

try:
    nome = input("Digite o nome do aluno: ")
    idade = int(input("Digite a idade do aluno: "))
    print("O aluno", nome, "tem", idade, "anos.")
except ValueError:
    print("Erro: Por favor, digite um valor válido para a idade.")