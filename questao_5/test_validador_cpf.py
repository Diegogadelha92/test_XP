from validador_cpf import validar_cpf

def test_cpf_valido_11_digitos():
    resultado = validar_cpf("12345678909")
    assert resultado == True

def test_cpf_10_digitos():
    resultado = validar_cpf("1234567890")
    assert resultado == False

def test_cpf_com_caractere_especiais():
    resultado = validar_cpf("123-123-123-09")
    assert resultado == False

def test_com_cpf_com_letras():
    resultado = validar_cpf("abcdefghijk")
    assert resultado == False

def test_cpf_todos_iguais():
    resultado = validar_cpf("33333333333")
    assert resultado == True

def test_cpf_vazio():
    resultado = validar_cpf("")
    assert resultado == False
