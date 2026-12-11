import customtkinter as ctk 
import calculadora
import cotacao_frete
from PIL import Image

def abrir_menu(janela):

    janela.title("Menu do sistema")

    imagem = ctk.CTkImage(dark_image=Image.open("6_Processo_Desenvolvimento_Software/2_0_0_Custom_Tkinter/logo.png"), size=(250, 130))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    titulo = ctk.CTkLabel(janela, text="MENU PRINCIPAL", font=("Roboto", 15, "bold"),text_color="white")
    titulo.pack(pady=10)

    botao = ctk.CTkButton(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 15, "bold"),width=200, height=40, fg_color="#302DE6", hover_color="#0400DF",border_color="white",border_width=1,command=abre_cotacao_frete)
    botao.pack(pady=20)

    botao = ctk.CTkButton(janela, text="CALCULADORA", font=("Roboto", 15, "bold"),width=200, height=40, fg_color="#221FA0", hover_color="#03009E", border_color="white",border_width=1,command=abre_calculadora)
    botao.pack(pady=20)

    botao = ctk.CTkButton(janela, text="SAIR", font=("Roboto", 15, "bold"), width=200, height=40, fg_color="#171672", hover_color="#020064", border_color="white",border_width=1, command=lambda:fechar_janela(janela))
    botao.pack(pady=20)

def fechar_janela(janela):
    janela.destroy()

def abre_calculadora():
    calculadora.main()

def abre_cotacao_frete():
    cotacao_frete.main()