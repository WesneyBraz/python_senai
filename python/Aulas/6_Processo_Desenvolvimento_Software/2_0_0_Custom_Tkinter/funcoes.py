# Função auxiliar para limpar tudo que está na janela atual
def limpar_tela():
    for widget in janela.winfo_children():
        widget.destroy()