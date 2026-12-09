#Atividade Prática Python - Input I/O
#07 atividade_07.py 
#Receba o nome do cliente, idade e o peso e retorne de forma personalizada.

nome = input("Digite o nome do cliente: ")
idade = int(input("Digite a idade do cliente: "))
peso = float(input("Digite o peso do cliente: ").replace(",", "."))

print("O cliente", nome, "tem", idade, "anos e pesa", peso, "kg.")