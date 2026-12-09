#Atividade Prática Python - Input I/O
#02 atividade_02.py 
#Receba 2 números e retorne o resultado do cálculo de 600 + 700 de forma personalizada.

numero1 = float(input("Digite o primeiro número: ").replace(",", "."))
numero2 = float(input("Digite o segundo número: ").replace(",", "."))
calculo = numero1 + numero2
print("O resultado do cálculo de", numero1, "+", numero2, "é:", calculo)