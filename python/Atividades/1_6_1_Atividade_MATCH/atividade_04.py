#Atividade Prática Python - Match
#04 atividade_04.py
#Crie um programa para uma loja calcular o desconto para venda considerando três categorias de produtos: 
#1 - Informática: desconto de 10%, 2 - Eletrônicos: desconto de 5%, 3 - Acessórios: desconto de 2%.

try:
    categoria = int(input("Digite a categoria do produto (1 - Informática, 2 - Eletrônicos, 3 - Acessórios): "))
    preco = float(input("Digite o preço do produto: ").replace(",", "."))
    
    match categoria:
        case 1:
            desconto = preco * 0.10
            preco_final = preco - desconto
            print("Categoria: Informática\nDesconto: R$",desconto,"\nPreço final: R$",preco_final)
        case 2:
            desconto = preco * 0.05
            preco_final = preco - desconto
            print("Categoria: Eletrônicos\nDesconto: R$",desconto,"\nPreço final: R$",preco_final)
        case 3:
            desconto = preco * 0.02
            preco_final = preco - desconto
            print("Categoria: Acessórios\nDesconto: R$",desconto,"\nPreço final: R$",preco_final)
        case _:
            print("Categoria inválida. Por favor, digite um número de 1 a 3.")
except:
    print("Entrada inválida. Por favor, digite um número inteiro para a categoria e um valor numérico para o preço.")