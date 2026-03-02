def converter_temperatura(valor: float, origem: str, destino: str) -> float | None:

    if origem not in ("C", "F") or destino not in ("C", "F"):
        return None

    if origem == destino:
        return valor

    if origem == "C" and destino == "F":
        return (valor * 9/5) + 32

    if origem == "F" and destino == "C":
        return (valor - 32) * 5/9