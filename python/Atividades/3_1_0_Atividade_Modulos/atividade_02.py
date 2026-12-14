#Atividade Prática Python - Módulos
#02 calculo_circunferencia.py

#Uma equipe de engenheiros, devido à grande demanda no dia-a-dia para homologas as obras, notou muitos erros com o cálculo das tabulações. Pois era um procedimento feito manualmente (com calculadoras diferentes e até papéis). Para melhorar este processo foi proposto criar um software (programa) padrão para todos os funcionários realizarem tais cálculos de forma mais eficiente e assertiva. Caberá a você criar um programa em python que calcule o raio de uma circunferência. 

#Fórmula da Circunferência: C = 2 * Pi * R

#Observação: considere perguntar ao usuário se deseja finalizar o programa ou realizar um novo cálculo.
import input_dados
import math
start = 1
while start:
    print("Calculo de Circunferência")
    try:
        raio = input_dados.recebe_inteiro("Digite o valor do raio: ")
        if (raio>0):
            circunferencia = round((2* math.pi * raio),2)
            print(f"O valor da circunferência é {circunferencia}")
            continuar = input_dados.recebe_encerramento("\nDeseja encerrar o programa? (s/n): ").lower()
            if continuar == "s":
                start = 0
        else:
            circunferencia = 0
            print(f"O valor da circunferência é 0")
            continuar = input_dados.recebe_encerramento("\nDeseja encerrar o programa? (s/n): ").lower()
            if continuar == "s":
                start = 0
    except:
        print("Entrada inválida!")

