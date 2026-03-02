from calculadora_imc import calcular_imc

def test_imc_padrao_1():
    resultado = calcular_imc(70,1.75)
    assert resultado == 22.86


def test_imc_padrao_2():
    resultado = calcular_imc(50, 1.80)
    assert resultado == 20.50

def test_peso_zero():
    resultado =  calcular_imc(0, 1.75)
    assert resultado is None

def test_altura_zero():
    resultado = calcular_imc(70,0)
    assert resultado is None

def test_valores_negativos():
    assert calcular_imc(-70, 1.75) is None
    assert calcular_imc(70, -1.75)is None




