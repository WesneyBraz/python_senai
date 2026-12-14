def receber_dados_01():
    while True:
        try:    
            nome = str(input("Digite seu nome completo: "))
            idade = int(input("Digite sua idade: "))
            peso = float(input("Digite seu peso: ").replace(",", "."))
            print(f"\nOlá, {nome}! Você tem {idade} anos e pesa {peso} kg.")
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira os dados corretamente.")

def recebe_texto(mensagem):
    while True:
        try:
            texto = str(input(mensagem))
            break
        except:
            print("Entrada inválida!")
    return texto

def recebe_inteiro(mensagem):
    while True:
        try:
            inteiro = int(input(mensagem))
            break
        except:
            print("Entrada inválida!")
    return inteiro

def recebe_flutuante(mensagem):
    while True:
        try:
            flutuante = float(input(mensagem).replace(",","."))
            break
        except:
            print("Entrada inválida!")
    return flutuante

def recebe_encerramento(mensagem):
    while True:
        decisao = input(mensagem).strip().lower()
        if decisao == "s":
            print("Programa finalizado.")
            return decisao
        elif decisao == "n":
            print("Programa reiniciado.")
            return decisao
        else:
            print("Entrada inválida! Digite 's' ou 'n'.")

