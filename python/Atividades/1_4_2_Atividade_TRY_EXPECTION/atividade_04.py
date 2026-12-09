#Atividade Prática Python - Try e Except
#04 atividade_04.py 
#Desenvolva um programa que solicite três notas de um aluno, calcule a média e informe se ele foi aprovado ou reprovado. Caso o usuário informe #valores inválidos, o programa deverá apresenta uma mensagem de erro.

try:
    nota1 = float(input("Digite a primeira nota: ").replace(",", "."))
    nota2 = float(input("Digite a segunda nota: ").replace(",", "."))
    nota3 = float(input("Digite a terceira nota: ").replace(",", "."))
    
    if nota1 < 0 or nota2 < 0 or nota3 < 0:
        raise ValueError("Notas negativas não são permitidas.")
    
    media = (nota1 + nota2 + nota3) / 3
    
    if media >= 6:
        print(f"Aluno aprovado com média: {media:.2f}")
    else:
        print(f"Aluno reprovado com média: {media:.2f}")
except ValueError as e:
    print("Entrada invalida")   