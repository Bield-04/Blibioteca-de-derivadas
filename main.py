from derivadas import ler_funcao, derivar, simplificar, para_texto, ErroDeSintaxe

print("=" * 40)
print("Calculadora de derivadas")
print("=" * 40)
print("Escreve a função usando x, por exemplo:")
print("  3*x^2 + 2*x")
print("  sen(x) * ln(x)")
print("Pra sair digita 'sair'.")
print()

while True:
    texto = input("Função: ").strip()

    if texto.lower() in ("sair", "exit", "q"):
        print("Falou!")
        break

    if texto == "":
        continue

    variavel = input("Derivar em relação a qual letra? [x]: ").strip()
    if variavel == "":
        variavel = "x"

    try:
        funcao = ler_funcao(texto)
        resultado = derivar(funcao, variavel)
        resultado = simplificar(resultado)
        print("Derivada:", para_texto(resultado))
    except ErroDeSintaxe as erro:
        print("Erro:", erro)
    except ZeroDivisionError:
        print("Erro: deu divisão por zero no meio da conta.")

    print()
