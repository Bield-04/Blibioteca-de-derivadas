def para_texto(parte):
    return montar(parte, 0)


def formatar_numero(valor):
    if abs(valor - round(valor)) < 0.000000001:
        return str(int(round(valor)))

    texto = f"{valor:.6f}".rstrip("0").rstrip(".")
    return texto


def montar(parte, minimo):
    tipo = parte[0]

    if tipo == "num":
        return formatar_numero(parte[1])

    if tipo == "var":
        return parte[1]

    if tipo in ("sen", "cos", "tan", "ln", "exp", "raiz"):
        return tipo + "(" + montar(parte[1], 0) + ")"

    # -1 * alguma coisa vira só "-alguma coisa"
    if tipo == "mult" and parte[1][0] == "num" and parte[1][1] == -1:
        return "-" + montar(parte[2], 3)

    if tipo == "soma":
        texto = montar(parte[1], 1) + " + " + montar(parte[2], 1)
        prioridade = 1
    elif tipo == "sub":
        texto = montar(parte[1], 1) + " - " + montar(parte[2], 2)
        prioridade = 1
    elif tipo == "mult":
        texto = montar(parte[1], 2) + "*" + montar(parte[2], 2)
        prioridade = 2
    elif tipo == "div":
        texto = montar(parte[1], 2) + "/" + montar(parte[2], 3)
        prioridade = 2
    elif tipo == "pot":
        texto = montar(parte[1], 4) + "^" + montar(parte[2], 3)
        prioridade = 3
    else:
        texto = "?"
        prioridade = 0

    if prioridade < minimo:
        return "(" + texto + ")"
    return texto
