from maior_tres import maior_de_tres

def test_maior_padrao():
    resultado = maior_de_tres(5, 4 ,8)
    assert resultado == 8

def test_empate_dois_valores():
    resultado = maior_de_tres(10,8,5)

def test_todos_negativos():
    resultado = maior_de_tres(-1,-4,-3)
    assert resultado == -1

def test_todos_iguais():
    resultado = maior_de_tres(7,7,7)
    assert resultado == 7

def test_numeros_decimais():
    resultado = maior_de_tres(2.5,3.1,2,4.8)
    assert resultado == 3.1
