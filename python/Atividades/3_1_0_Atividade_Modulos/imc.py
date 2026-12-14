def calcular_imc(peso, altura):
    return round(peso / (altura ** 2), 2)

def classificar_imc(imc, idade):
    if idade < 20:
        return "Menores de 20 anos devem consultar um médico para avaliação."
    elif idade <= 60:
        if imc < 18.5:
            return "Baixo peso"
        elif imc < 25:
            return "Normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidade"
    else:
        if imc < 22:
            return "Baixo peso"
        elif imc <= 27:
            return "Normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidade"
