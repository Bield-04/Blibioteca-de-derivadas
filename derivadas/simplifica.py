# Aqui eu tento deixar a expressão mais limpa.
# Sem isso a derivada sai cheia de "* 1", "+ 0" e "- 0".


def numero(valor):
    return ("num", float(valor))


def eh_numero(parte):
    return parte[0] == "num"


def simplificar(parte):
    tipo = parte[0]

    if tipo == "num" or tipo == "var":
        return parte

    if tipo == "soma":
        return soma(parte[1], parte[2])
    if tipo == "sub":
        return subtracao(parte[1], parte[2])
    if tipo == "mult":
        return multiplicacao(parte[1], parte[2])
    if tipo == "div":
        return divisao(parte[1], parte[2])
    if tipo == "pot":
        return potencia(parte[1], parte[2])

    # sen, cos, tan, ln, exp e raiz só têm um filho
    return (tipo, simplificar(parte[1]))


def separar_coeficiente(parte):
    # 5*x vira (5, x). Se não tiver número na frente, o coeficiente é 1.
    if parte[0] == "mult" and eh_numero(parte[1]):
        return parte[1][1], parte[2]
    return 1.0, parte


def soma(a, b):
    a = simplificar(a)
    b = simplificar(b)

    if eh_numero(a) and eh_numero(b):
        return numero(a[1] + b[1])
    if eh_numero(a) and a[1] == 0:
        return b
    if eh_numero(b) and b[1] == 0:
        return a
    if a == b:
        return multiplicacao(numero(2), a)

    # 2*x + 3*x vira 5*x
    coef_a, resto_a = separar_coeficiente(a)
    coef_b, resto_b = separar_coeficiente(b)
    if resto_a == resto_b:
        return multiplicacao(numero(coef_a + coef_b), resto_a)

    return ("soma", a, b)


def subtracao(a, b):
    a = simplificar(a)
    b = simplificar(b)

    if eh_numero(a) and eh_numero(b):
        return numero(a[1] - b[1])
    if eh_numero(b) and b[1] == 0:
        return a
    if eh_numero(a) and a[1] == 0:
        return multiplicacao(numero(-1), b)
    if a == b:
        return numero(0)

    # 7*x - 2*x vira 5*x
    coef_a, resto_a = separar_coeficiente(a)
    coef_b, resto_b = separar_coeficiente(b)
    if resto_a == resto_b:
        return multiplicacao(numero(coef_a - coef_b), resto_a)

    return ("sub", a, b)


def multiplicacao(a, b):
    a = simplificar(a)
    b = simplificar(b)

    if eh_numero(a) and a[1] == 0:
        return numero(0)
    if eh_numero(b) and b[1] == 0:
        return numero(0)
    if eh_numero(a) and a[1] == 1:
        return b
    if eh_numero(b) and b[1] == 1:
        return a
    if eh_numero(a) and eh_numero(b):
        return numero(a[1] * b[1])
    if a == b:
        return potencia(a, numero(2))

    # deixa o número na frente: x*3 vira 3*x
    if eh_numero(b) and not eh_numero(a):
        return multiplicacao(b, a)

    # 2*(3*x) vira 6*x
    if eh_numero(a) and b[0] == "mult" and eh_numero(b[1]):
        return multiplicacao(numero(a[1] * b[1][1]), b[2])

    # (3*u) * (2*v) vira 6*(u*v)
    if a[0] == "mult" and eh_numero(a[1]) and b[0] == "mult" and eh_numero(b[1]):
        return multiplicacao(
            numero(a[1][1] * b[1][1]),
            multiplicacao(a[2], b[2]),
        )

    # x * (1/y) vira x/y
    if b[0] == "div" and eh_numero(b[1]) and b[1][1] == 1:
        return divisao(a, b[2])
    if a[0] == "div" and eh_numero(a[1]) and a[1][1] == 1:
        return divisao(b, a[2])

    return ("mult", a, b)


def divisao(a, b):
    a = simplificar(a)
    b = simplificar(b)

    if eh_numero(a) and a[1] == 0:
        return numero(0)
    if eh_numero(b) and b[1] == 0:
        return ("div", a, b)
    if eh_numero(b) and b[1] == 1:
        return a
    if eh_numero(a) and eh_numero(b):
        return numero(a[1] / b[1])
    if a == b:
        return numero(1)

    # 4*x / 2 vira 2*x
    if eh_numero(b):
        coef, resto = separar_coeficiente(a)
        if eh_numero(resto):
            return numero(coef / b[1])
        return multiplicacao(numero(coef / b[1]), resto)

    # 1 / (2*x) fica 1/(2*x), é mais bonito que 0.5/x
    if eh_numero(a) and a[1] == 1 and b[0] == "mult" and eh_numero(b[1]):
        return ("div", a, b)

    # 2 / (2*x) vira 1/x
    if eh_numero(a) and b[0] == "mult" and eh_numero(b[1]) and b[1][1] != 0:
        return divisao(numero(a[1] / b[1][1]), b[2])

    return ("div", a, b)


def potencia(base, expoente):
    base = simplificar(base)
    expoente = simplificar(expoente)

    if eh_numero(expoente):
        if expoente[1] == 0:
            return numero(1)
        if expoente[1] == 1:
            return base

    if eh_numero(base):
        if base[1] == 0:
            return numero(0)
        if base[1] == 1:
            return numero(1)

    return ("pot", base, expoente)
