#Atividade Prática Python - Try e Except
#03 atividade_03.py 
#Uma loja deseja calcular o preço final de um produto após a aplicação de um desconto percentual. 
#Solicite o preço do produto e o percentual de desconto. Se os valores forem inválidos, apresente uma mensagem de erro. 

try:
    preco = float(input("Digite o preço do produto: ").replace(",", "."))
    desconto = float(input("Digite o percentual de desconto (em %): ").replace(",", "."))
    
    if preco < 0 or desconto < 0:
        raise ValueError("Valores negativos não são permitidos.")
    
    preco_final = preco - (preco * (desconto / 100))
    print(f"O preço final do produto após {desconto}% de desconto é: R${preco_final:.2f}")
except:
    print("Entrada invalida")