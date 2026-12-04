import customtkinter as ctk 
from PIL import Image
import menu

EMAIL = "wesney@senai.com.br"
SENHA = "123"

def valida_login():
    email_digitado = email.get()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        status_login.configure(text="Login efetuado com sucesso!", text_color="green", font=("Roboto", 15,"bold"))
        limpar_tela()
        menu.abrir_menu(janela)
    else:
        status_login.configure(text="Login não efetuado!", text_color="red", font=("Roboto", 15,"bold"))


# Função auxiliar para limpar tudo que está na janela atual
def limpar_tela():
    for widget in janela.winfo_children():
        widget.destroy()


#dark - light - system
ctk.set_appearance_mode("dark")
# Definindo a cor padrão dos elementos 

ctk.set_default_color_theme("blue")

janela = ctk.CTk()

janela .geometry("400x550") #400=Largura e 550=Altura

janela.title("Login do Sistema")

titulo = ctk.CTkLabel(janela, text="Bem vindo ao Sistema!", font=("Roboto", 21, "bold"))
titulo.pack(pady=40)

imagem = ctk.CTkImage(dark_image=Image.open("6_Processo_Desenvolvimento_Software/2_0_0_Custom_Tkinter/logo.png"), size=(250, 130))
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

email = ctk.CTkEntry(janela, placeholder_text="Digite seu email", width=300, height=40, font=("Roboto", 21))
email.pack(pady=10)

senha = ctk.CTkEntry(janela, placeholder_text="Digite sua senha",show ="*",width=300, height=40, font=("Roboto", 21))
senha.pack(pady=10)

botao = ctk.CTkButton(janela, text="LOGAR", font=("Roboto", 15, "bold"),width=150, height=40, command=valida_login)
botao.pack(pady=20)

status_login = ctk.CTkLabel(janela, text=" ")
status_login.pack(pady=10)

janela.mainloop()
