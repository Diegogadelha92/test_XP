from tabuada import gerar_tabuada

def test_taduada_2():
    resultado = gerar_tabuada(2)
    assert resultado == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

def test_tabuada_5():
    resultado = gerar_tabuada(5)
    assert resultado == [5,10,15,20,25,30,35,40,45,50]

def test_numero_zero():
    resultado = gerar_tabuada(0)
    assert resultado == None

def test_numero_11():
    resultado = gerar_tabuada(11)
    assert resultado == None

def test_numero_negativo():
    resultado = gerar_tabuada(-2)
    assert resultado == None
