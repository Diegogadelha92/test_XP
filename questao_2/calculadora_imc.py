def calcular_imc(peso: float, altura: float)-> float:
    if peso<= 0:
        return None
    if altura <= 0:
        return None

    imc = peso /(altura ** 2)
    return round(imc, 2)

