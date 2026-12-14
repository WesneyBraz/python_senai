# Atividade Prática Python - Módulos
# 04 calculo_imc.py

import input_dados
import imc

start = 1

while start:
    print("\n--- Cálculo de IMC (Padrão Unimed) ---")
    
    nome = input_dados.recebe_texto("Digite o nome completo do cliente: ")
    idade = input_dados.recebe_inteiro("Digite a idade: ")
    peso = input_dados.recebe_flutuante("Digite o peso (kg): ")
    altura = input_dados.recebe_flutuante("Digite a altura (m): ")

    if altura <= 0 or peso <= 0 or idade < 0:
        print("Valores inválidos! Idade, peso e altura devem ser maiores que zero.")
    else:
        valor_imc = imc.calcular_imc(peso, altura)
        classificacao = imc.classificar_imc(valor_imc, idade)

        print("\n--- Resultado ---")
        print(f"Cliente: {nome}")
        print(f"Idade: {idade} anos")
        print(f"Peso: {peso} kg")
        print(f"IMC: {valor_imc}")
        print(f"Classificação: {classificacao}")

    continuar = input_dados.recebe_encerramento("\nDeseja encerrar o programa? (s/n): ").lower()
    if continuar == "s":
        start = 0
