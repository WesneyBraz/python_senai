#Atividade Prática Python - While
#08 atividade_08.py
#Desenvolva um jogo no qual o usuário deverá descobrir um número secreto definido pelo programador. Considere o número secreto igual a 25.
#Requisitos:
#Utilize INPUT para receber os palpites.
#Utilize WHILE para repetir as tentativas.
#Se o número informado for maior que 25, exiba: "O número secreto é menor!" 
#Se o número informado for menor que 25, exiba: "O número secreto é maior!"
#Quando acertar, exiba: "Parabéns! Você acertou!".
#Informe quantas tentativas foram necessárias.
while True:
    numero_secreto = 25
    tentativas = 0
    try:
        while True:
            palpite = int(input("Digite seu palpite (número inteiro): "))
            tentativas += 1
            if palpite < numero_secreto:
                print("O número secreto é maior!")
            elif palpite > numero_secreto:
                print("O número secreto é menor!")
            else:
                print(f"Parabéns! Você acertou! Número de tentativas: {tentativas}")
                break
        break
    except:
        print("Erro: Entrada inválida! Por favor, digite um número inteiro.")