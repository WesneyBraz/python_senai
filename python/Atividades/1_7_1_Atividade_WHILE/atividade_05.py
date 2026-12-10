#Atividade Prática Python - While
#05 atividade_05.py
#Crie um programa que solicite uma senha ao usuário. O programa deverá continuar solicitando a senha até que o usuário informe a senha correta. 
#Requisitos:
#Defina uma senha fixa correta: 12345.
#Utilize INPUT para receber a senha. 
#Utilize WHILE para repetir a solicitação. 
#Quando a senha estiver correta, apresente: "Acesso autorizado!"

while True:
    senha_correta = "12345"
    try:
        senha_digitada = input("Digite a senha: ")
        if senha_digitada == senha_correta:
            print("Acesso autorizado!")
            break
    except:
        print("Erro: Senha incorreta!")