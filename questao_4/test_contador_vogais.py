from contador_vogais import contar_vogais

def test_python():
    resultado = contar_vogais("python")
    assert resultado == 1

def test_maiusculas():
    resultado = contar_vogais("AEIOU")
    assert resultado == 5

def test_sem_vogais():
    resultado =  contar_vogais("bcdfgzqplmn")
    assert resultado == 0


def test_string_vazia():
    resultado = contar_vogais("")
    assert resultado == 0
