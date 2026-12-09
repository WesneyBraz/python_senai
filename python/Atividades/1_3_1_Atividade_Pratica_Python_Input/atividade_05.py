#Atividade Prática Python - Input I/O
#05 atividade_05.py 
#Receba 2 números e retorne o resultado do cálculo de 8,8 elevado a 10 de forma personalizada.

numero1 = float(input("Digite o primeiro número: ").replace(",", "."))
numero2 = float(input("Digite o segundo número: ").replace(",", "."))
calculo = numero1 ** numero2
print("O resultado do cálculo de", numero1, "elevado a", numero2, "é:", calculo)