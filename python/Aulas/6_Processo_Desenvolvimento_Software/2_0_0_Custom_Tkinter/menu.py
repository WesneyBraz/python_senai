import customtkinter as ctk 
from PIL import Image

def abrir_menu(janela):

    janela.title("Menu do sistema")

    imagem = ctk.CTkImage(dark_image=Image.open("6_Processo_Desenvolvimento_Software/2_0_0_Custom_Tkinter/logo.png"), size=(250, 130))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    titulo = ctk.CTkLabel(janela, text="MENU PRINCIPAL", font=("Roboto", 15, "bold"),text_color="white")
    titulo.pack(pady=10)

    botao = ctk.CTkButton(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 15, "bold"),width=200, height=40, border_color="white",border_width=1)
    botao.pack(pady=20)

    botao = ctk.CTkButton(janela, text="CALCULADORA", font=("Roboto", 15, "bold"),width=200, height=40, fg_color="green", hover_color="#3E7A46", border_color="white",border_width=1)
    botao.pack(pady=20)

    botao = ctk.CTkButton(janela, text="SAIR", font=("Roboto", 15, "bold"), width=200, height=40, fg_color="red", hover_color="#933838", border_color="white",border_width=1)
    botao.pack(pady=20)

