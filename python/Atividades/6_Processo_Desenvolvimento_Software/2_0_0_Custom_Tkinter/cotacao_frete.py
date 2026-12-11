import customtkinter as ctk
from PIL import Image

def main():
    janela = ctk.CTkToplevel()
    janela.geometry("850x830")
    janela.resizable(False, False)
    janela.title("COTAFRETE - Cotação de Frete")
    #janela.grab_set()

    # Tabela de Aeroportos x Distância (Origem: Viracopos)
    DISTANCIAS = {
        1: ("Congonhas-SP", 102),
        2: ("Guarulhos-SP", 112),
        3: ("Campo de Marte-SP", 98),
        4: ("Pinto Martins-CE", 2922),
        5: ("Eduardo Gomes-AM", 6294)
    }

    def atualizar_unidade():
        if embalagem_var.get() == "papelao":
            txt_largura.configure(text="Digite a largura em MTS")
            txt_altura.configure(text="Digite a altura em MTS")
            txt_prof.configure(text="Digite a profundidade em MTS")
        else:
            txt_largura.configure(text="Digite a largura em CM")
            txt_altura.configure(text="Digite a altura em CM")
            txt_prof.configure(text="Digite a profundidade em CM")

    def calcular_frete():
        try:
            destino_id = radio_var.get()
            if destino_id not in DISTANCIAS:
                txt_result.configure(text="Selecione um aeroporto de destino!", text_color="red")
                return

            nome_destino, distancia = DISTANCIAS[destino_id]

            y = float(altura.get().replace(",", "."))
            x = float(largura.get().replace(",", "."))
            z = float(prof.get().replace(",", "."))
            w = float(peso.get().replace(",", "."))
            itens = int(total_itens.get())

            if y <= 0 or x <= 0 or z <= 0 or w <= 0 or itens <= 0:
                txt_result.configure(text="Todos os valores devem ser maiores que zero!", text_color="red")
                return

            if embalagem_var.get() == "papelao":
                fator = 0.26
                tipo_emb = "Caixa Papelão"
            else:
                fator = 0.37
                tipo_emb = "Container"

            # FÓRMULA = ((Y * X * Z * W) * (1 + F)) * (1 + (D * 9.8))
            custo_unitario = ((y * x * z * w) * (1 + fator)) * (1 + (distancia * 9.8))
            custo_total = custo_unitario * itens

            txt_info.configure(text=f"Origem: Viracopos-SP  |  Destino: {nome_destino} ({distancia} KM)  |  Embalagem: {tipo_emb}")
            txt_result.configure(
                text=f"Unitário: R$ {custo_unitario:,.2f}   |   Total ({itens} itens): R$ {custo_total:,.2f}",
                text_color="#00FF7F"
            )
        except ValueError:
            txt_result.configure(text="Preencha todos os campos com números válidos!", text_color="red")

    titulo = ctk.CTkLabel(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 30, "bold"))
    titulo.pack(pady=10)

    imagem = ctk.CTkImage(dark_image=Image.open("6_Processo_Desenvolvimento_Software/2_0_0_Custom_Tkinter/mercado.png"), size=(100, 100))
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=5)

    frame = ctk.CTkFrame(janela)
    frame.pack(padx=20, pady=10, fill="x")

    # 1. DESTINO
    frame_radio_lb = ctk.CTkFrame(frame)
    frame_radio_lb.pack(padx=5, pady=5, fill="x")
    ctk.CTkLabel(frame_radio_lb, text="SELECIONE UM DESTINO (Origem: Viracopos-SP)", font=("Roboto", 16, "bold")).pack(pady=8)

    frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
    frame_radio.pack(padx=5, pady=5, fill="x")

    radio_var = ctk.IntVar(value=0)

    for cod, (nome, dist) in DISTANCIAS.items():
        campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
        campo_frame.pack(side="left", expand=True, padx=5)
        opc = ctk.CTkRadioButton(campo_frame, text=f"{nome}\n({dist} KM)", variable=radio_var, value=cod, font=("Arial", 12, "bold"))
        opc.pack(padx=5)

    # 2. EMBALAGEM
    frame_emb_lb = ctk.CTkFrame(frame)
    frame_emb_lb.pack(padx=5, pady=(15, 5), fill="x")
    ctk.CTkLabel(frame_emb_lb, text="SELECIONE A EMBALAGEM", font=("Roboto", 16, "bold")).pack(pady=8)

    frame_emb = ctk.CTkFrame(frame, fg_color="transparent")
    frame_emb.pack(padx=5, pady=5, fill="x")

    embalagem_var = ctk.StringVar(value="papelao")

    opc_papelao = ctk.CTkRadioButton(frame_emb, text="Caixa Papelão (Medidas em Metros | Fator 0.26)", variable=embalagem_var, value="papelao", font=("Arial", 13, "bold"), command=atualizar_unidade)
    opc_papelao.pack(side="left", expand=True, padx=10)

    opc_container = ctk.CTkRadioButton(frame_emb, text="Container (Medidas em Centímetros | Fator 0.37)", variable=embalagem_var, value="container", font=("Arial", 13, "bold"), command=atualizar_unidade)
    opc_container.pack(side="left", expand=True, padx=10)

    # 3. DIMENSÕES
    frame_label_2 = ctk.CTkFrame(frame)
    frame_label_2.pack(padx=5, pady=(15, 5), fill="x")
    ctk.CTkLabel(frame_label_2, text="ESCOLHA AS DIMENSÕES", font=("Roboto", 16, "bold")).pack(pady=8)

    inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
    inputs_frame.pack(padx=5, pady=5, fill="x")

    campo_larg = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_larg.pack(side="left", expand=True, padx=5)
    txt_largura = ctk.CTkLabel(campo_larg, text="Digite a largura em MTS", font=("Arial", 13, "bold"))
    txt_largura.pack(anchor="w", pady=5, padx=5)
    largura = ctk.CTkEntry(campo_larg, placeholder_text="0.00", width=240, height=35)
    largura.pack(padx=5)

    campo_alt = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_alt.pack(side="left", expand=True, padx=5)
    txt_altura = ctk.CTkLabel(campo_alt, text="Digite a altura em MTS", font=("Arial", 13, "bold"))
    txt_altura.pack(anchor="w", pady=5, padx=5)
    altura = ctk.CTkEntry(campo_alt, placeholder_text="0.00", width=240, height=35)
    altura.pack(padx=5)

    campo_prof = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_prof.pack(side="left", expand=True, padx=5)
    txt_prof = ctk.CTkLabel(campo_prof, text="Digite a profundidade em MTS", font=("Arial", 13, "bold"))
    txt_prof.pack(anchor="w", pady=5, padx=5)
    prof = ctk.CTkEntry(campo_prof, placeholder_text="0.00", width=240, height=35)
    prof.pack(padx=5)

    # 4. PESO E TOTAL DE ITENS
    frame_peso = ctk.CTkFrame(frame)
    frame_peso.pack(padx=5, pady=15, fill="x")

    campo_peso = ctk.CTkFrame(frame_peso, fg_color="transparent")
    campo_peso.pack(side="left", expand=True, padx=5, pady=5)
    txt_peso = ctk.CTkLabel(campo_peso, text="Digite o Peso em KG", font=("Arial", 13, "bold"))
    txt_peso.pack(pady=2)
    peso = ctk.CTkEntry(campo_peso, placeholder_text="0.00", justify="center", width=360, height=45, font=("Arial", 24, "bold"))
    peso.pack(padx=5)

    campo_itens = ctk.CTkFrame(frame_peso, fg_color="transparent")
    campo_itens.pack(side="left", expand=True, padx=5, pady=5)
    txt_itens = ctk.CTkLabel(campo_itens, text="Total de Itens", font=("Arial", 13, "bold"))
    txt_itens.pack(pady=2)
    total_itens = ctk.CTkEntry(campo_itens, placeholder_text="1", justify="center", width=360, height=45, font=("Arial", 24, "bold"))
    total_itens.pack(padx=5)

    # BOTÕES
    frame_botoes = ctk.CTkFrame(frame, fg_color="transparent")
    frame_botoes.pack(pady=10)

    btn_calcular = ctk.CTkButton(frame_botoes, text="CALCULAR FRETE", font=("Roboto", 15, "bold"), width=250, height=45, command=calcular_frete)
    btn_calcular.pack(side="left", padx=10)

    # RESULTADOS
    frame_result = ctk.CTkFrame(frame)
    frame_result.pack(padx=5, pady=5, fill="x")
    txt_result = ctk.CTkLabel(frame_result, text="Resultado: R$ 0,00", font=("Arial", 16, "bold"))
    txt_result.pack(pady=10)

    frame_info = ctk.CTkFrame(frame)
    frame_info.pack(padx=5, pady=5, fill="x")
    txt_info = ctk.CTkLabel(frame_info, text="Origem: Viracopos-SP", font=("Arial", 13, "bold"))
    txt_info.pack(pady=8)
