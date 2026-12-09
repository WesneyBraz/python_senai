#Atividade Prática Python - IF, ELSE e ELIF
#02 atividade_02.py 
#Crie um programa que solicite a nota de um aluno, de 0 a 10, e apresente sua classificação. 
#Nota menor que 0 ou maior que 10: nota inválida. 
#Nota de 0 até 4,9: reprovado. 
#Nota de 5 até 6,9: recuperação.
#Nota de 7 até 10: aprovado.
try:
    nota = float(input("Digite a nota do aluno (0 a 10): ").replace(",", "."))
    
    if nota < 0 or nota > 10:
        print("Nota inválida.")
    elif 0 <= nota <= 4.9:
        print("O aluno está reprovado.")
    elif 5 <= nota <= 6.9:
        print("O aluno está em recuperação.")
    else:
        print("O aluno está aprovado.")
except ValueError:
    print("Erro: Por favor, digite uma nota válida.")