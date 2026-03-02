def maior_de_tres(a:float,b:float, c:float) ->float:
    maior = a

    if b > maior:
        maior = b
    if c > maior:
        maior = c

    return maior
