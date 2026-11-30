from derivadas import ler_funcao, derivar, simplificar, para_texto


def calcular(func, var="x"):
    funcao = ler_funcao(func)
    return para_texto(simplificar(derivar(funcao, var)))


casos = [
    ("x^2", "2*x"),
    ("3*x^2 + 2*x + 1", "6*x + 2"),
    ("x^3 - 4*x", "3*x^2 - 4"),
    ("sen(x)", "cos(x)"),
    ("cos(x)", "-sen(x)"),
    ("ln(x)", "1/x"),
    ("exp(x)", "exp(x)"),
    ("raiz(x)", "1/(2*raiz(x))"),
    ("sen(2*x)", "2*cos(2*x)"),
    ("x*sen(x)", "sen(x) + x*cos(x)"),
    ("sen(x)/x", "(cos(x)*x - sen(x))/x^2"),
    ("(x^2 + 1)^3", "6*(x^2 + 1)^2*x"),
    ("x^x", "x^x*(ln(x) + 1)"),
    ("x/x", "0"),
]

acertos = 0
erros = 0

for func, esperado in casos:
    resultado = calcular(func)

    if resultado == esperado:
        print("OK  ", func, "->", resultado)
        acertos += 1
    else:
        print("ERRO", func, "->", resultado, "(esperava", esperado + ")")
        erros += 1

print()
print(f"{acertos} acertos e {erros} erros")
