import customtkinter as ctk 
from PIL import Image
def main():
    def calcula():
        valor1 = numero_01.get()
        valor2 = numero_02.get()
        oper = segemented_button_var.get()
        expressao = f"{valor1} {oper} {valor2}"

        if oper in("X", "/", "+", "-", "RAIZ"):

            if oper in("+", "-", "/"):
                resultado = eval(expressao)
            elif oper == "X":
                oper = "*"
                expressao = f"{valor1} {oper} {valor2}"
                resultado = eval(expressao)
            elif oper == "RAIZ":
                resultado = float(valor1) ** (1 / float(valor2))

            status.configure(text=round(resultado, 6), text_color="white", font=("Roboto", 60, "bold"))
        else:
            status.configure(text="Valores inválidos!", text_color="red", font=("Roboto", 20, "bold"))

        status_tit.configure(text="Resultado", text_color="white", font=("Roboto", 15, "bold"))

    ctk.set_appearance_mode("dark")

    ctk.set_default_color_theme("blue")

    janela = ctk.CTkToplevel()

    janela .geometry("400x550") 

    janela.resizable(False, False)

    janela.title("Calculadora")

    titulo = ctk.CTkLabel(janela, text="Calculadora", font=("Roboto", 21, "bold"))
    titulo.pack(pady=10)

    imagem = ctk.CTkImage(dark_image=Image.open("6_Processo_Desenvolvimento_Software/2_0_0_Custom_Tkinter/calculadora.png"), size=(130, 130))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    numero_01 = ctk.CTkEntry(janela, placeholder_text="Digite o 1º número", width=300, height=40, font=("Roboto", 21))
    numero_01.pack(pady=10)

    numero_02 = ctk.CTkEntry(janela, placeholder_text="Digite o 2º número", width=300, height=40, font=("Roboto", 21))
    numero_02.pack(pady=10)

    segemented_button_var = ctk.StringVar(value="Value 1")
    segemented_button = ctk.CTkSegmentedButton(janela, values=["X", "/", "+", "-", "RAIZ"], font=("Roboto", 30, "bold"), variable=segemented_button_var)
    segemented_button.pack()

    botao = ctk.CTkButton(janela, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=50, hover_color="#000000", command=calcula)
    botao.pack(pady=10)

    status_tit = ctk.CTkLabel(janela, text="")
    status = ctk.CTkLabel(janela, text="")
    status_tit.pack(pady=5)
    status.pack()

    janela.mainloop()
