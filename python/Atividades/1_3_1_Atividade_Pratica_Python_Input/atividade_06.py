#Atividade Prática Python - Input I/O
#06 atividade_06.py 
#Receba 2 números e retorne o resultado do cálculo da raiz quadrada de 256 de forma personalizada.

numero1 = float(input("Digite o primeiro número: ").replace(",", "."))
calculo = numero1 ** (1/2)
print("O resultado do cálculo da raiz quadrada de", numero1, "é:", calculo)