#Atividade Prática Python - IF, ELSE e ELIF
#04 atividade_04.py 
#Crie um programa que solicite uma temperatura em graus Celsius e a classifique: 
#Abaixo de 0 °C:Congelante
#De 0 °C a 15 °C: Frio
#Acima de 15 °C a 30 °C: agradável.
#Acima de 30 °C: muito quente.

try:
    temperatura = float(input("Digite a temperatura em graus Celsius: ").replace(",", "."))
    
    if temperatura < 0:
        print("A temperatura está congelante.")
    elif 0 <= temperatura <= 15:
        print("A temperatura está fria.")
    elif 15 < temperatura <= 30:
        print("A temperatura está agradável.")
    else:
        print("A temperatura está muito quente.")
except ValueError:
    print("Erro: Por favor, digite uma temperatura válida.")
