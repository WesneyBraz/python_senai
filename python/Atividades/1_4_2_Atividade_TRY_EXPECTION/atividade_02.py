#Atividade Prática Python - Try e Except
#02 atividade_02.py 
#Desenvolva um programa que solicite dois números ao usuario e apresente a soma entre eles. caso um dos valores não seja númerico, mostre uma mensagem informando que os dados são inválidos.
try:
    num1 = float(input("Digite o primeiro número: ").replace(",", "."))
    num2 = float(input("Digite o segundo número: ").replace(",", "."))
    soma = num1 + num2
    print("A soma entre", num1, "e", num2, "é:", soma)
except ValueError:
    print("Erro: Por favor, digite valores numéricos válidos.")