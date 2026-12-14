#Atividade Prática Python - Módulos
#01 receber_nome.py
#Crie um programa em python onde o usuário irá digitar seu nome completo, idade e peso e ao final deverá mostrar todos os dados de forma personalizada.
#Observação: Considere perguntar ao usuário se deseja finalizar o programa ou realizar um novo cadastro.
import input_dados


while True:
    input_dados.receber_dados_01()
    continuar = input("\nDeseja realizar um novo cadastro? (s/n): ").lower()
    if continuar != 's':
        print("Programa finalizado.")
        break