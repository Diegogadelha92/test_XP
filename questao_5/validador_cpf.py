def validar_cpf(cpf: str) -> bool:
    if len(cpf) != 11:
        return False

    if not cpf.isdigit():
        return False

    return True

