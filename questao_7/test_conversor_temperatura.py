from conversor_temperatura import converter_temperatura

def test_celsius_para_fahrenheit_zero():
    resultado = converter_temperatura(0, "C", "F")
    assert resultado == 32

def test_celsisus_para_fahrenheit_100():
    resultado = converter_temperatura(100, "C", "F")
    assert resultado == 212

def test_fahrenheit_para_celsius_32():
    resultado = converter_temperatura(32, "F","C")

def test_fahrenheit_para_celsius_212():
    resultado = converter_temperatura(212,"F","C")
    assert resultado == 180

def test_menos_40():
    resultado = converter_temperatura(-40,"C", "F")
    assert resultado == -40

def test_unidade_invalida():
    resultado = converter_temperatura(100,"X","B")
    assert resultado is None
    resultado = converter_temperatura(100, "B","X")
    assert resultado is None
