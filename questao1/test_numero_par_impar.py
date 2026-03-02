from validador_par import validar_par
from validador_impar import validar_impar

def test_par():
    resultado = validar_par(10)
    assert resultado == True


def test_impar():
    resultado = validar_impar(11)
    assert resultado == True
