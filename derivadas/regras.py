from .simplifica import (
    numero,
    soma,
    subtracao,
    multiplicacao,
    divisao,
    potencia,
)


def derivar(parte, var):
    tipo = parte[0]

    if tipo == "num":
        return numero(0)

    if tipo == "var":
        if parte[1] == var:
            return numero(1)
        return numero(0)

    if tipo == "soma":
        return soma(derivar(parte[1], var), derivar(parte[2], var))

    if tipo == "sub":
        return subtracao(derivar(parte[1], var), derivar(parte[2], var))

    if tipo == "mult":
        # regra do produto: (u*v)' = u'*v + u*v'
        u = parte[1]
        v = parte[2]
        return soma(
            multiplicacao(derivar(u, var), v),
            multiplicacao(u, derivar(v, var)),
        )

    if tipo == "div":
        # regra do quociente: (u/v)' = (u'*v - u*v') / v^2
        u = parte[1]
        v = parte[2]
        cima = subtracao(
            multiplicacao(derivar(u, var), v),
            multiplicacao(u, derivar(v, var)),
        )
        return divisao(cima, potencia(v, numero(2)))

    if tipo == "pot":
        return derivar_potencia(parte, var)

    if tipo == "sen":
        return multiplicacao(("cos", parte[1]), derivar(parte[1], var))

    if tipo == "cos":
        return multiplicacao(
            numero(-1),
            multiplicacao(("sen", parte[1]), derivar(parte[1], var)),
        )

    if tipo == "tan":
        return divisao(
            derivar(parte[1], var),
            potencia(("cos", parte[1]), numero(2)),
        )

    if tipo == "ln":
        return divisao(derivar(parte[1], var), parte[1])

    if tipo == "exp":
        return multiplicacao(("exp", parte[1]), derivar(parte[1], var))

    if tipo == "raiz":
        return divisao(
            derivar(parte[1], var),
            multiplicacao(numero(2), ("raiz", parte[1])),
        )

    raise ValueError("Não sei derivar esse tipo: " + tipo)


def derivar_potencia(parte, var):
    base = parte[1]
    expoente = parte[2]

    if expoente[0] == "num":
        # regra do tombo: n * base^(n-1) * base'
        n = expoente[1]
        return multiplicacao(
            multiplicacao(numero(n), potencia(base, numero(n - 1))),
            derivar(base, var),
        )

    # caso geral: u^v = u^v * (v' * ln(u) + v * u'/u)
    du = derivar(base, var)
    dv = derivar(expoente, var)
    dentro = soma(
        multiplicacao(dv, ("ln", base)),
        multiplicacao(expoente, divisao(du, base)),
    )
    return multiplicacao(potencia(base, expoente), dentro)
