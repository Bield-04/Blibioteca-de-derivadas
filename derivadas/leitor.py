import ast


class ErroDeSintaxe(Exception):
    pass


# nome que o usuario digita -> nome que o resto do codigo entende
FUNCOES = {
    "sen": "sen",
    "sin": "sen",
    "cos": "cos",
    "tan": "tan",
    "tg": "tan",
    "ln": "ln",
    "log": "ln",
    "exp": "exp",
    "raiz": "raiz",
    "sqrt": "raiz",
}


def ler_funcao(texto):
    # aceita ^ igual a gente escreve no caderno
    texto = texto.replace("^", "**")

    try:
        arvore = ast.parse(texto, mode="eval")
    except SyntaxError:
        raise ErroDeSintaxe("Não entendi a função. Confere os parênteses.")

    return converter(arvore.body)


def converter(no):
    if isinstance(no, ast.Constant):
        if isinstance(no.value, (int, float)):
            return ("num", float(no.value))
        raise ErroDeSintaxe("Só pode usar números.")

    if isinstance(no, ast.Name):
        return ("var", no.id)

    if isinstance(no, ast.BinOp):
        esquerda = converter(no.left)
        direita = converter(no.right)

        if isinstance(no.op, ast.Add):
            return ("soma", esquerda, direita)
        if isinstance(no.op, ast.Sub):
            return ("sub", esquerda, direita)
        if isinstance(no.op, ast.Mult):
            return ("mult", esquerda, direita)
        if isinstance(no.op, ast.Div):
            if isinstance(no.right, ast.Constant) and no.right.value == 0:
                raise ErroDeSintaxe("Não dá pra dividir por zero.")
            return ("div", esquerda, direita)
        if isinstance(no.op, ast.Pow):
            return ("pot", esquerda, direita)

        raise ErroDeSintaxe("Essa operação não dá pra usar.")

    if isinstance(no, ast.UnaryOp):
        if isinstance(no.op, ast.USub):
            return ("mult", ("num", -1.0), converter(no.operand))
        if isinstance(no.op, ast.UAdd):
            return converter(no.operand)

    if isinstance(no, ast.Call):
        if len(no.args) != 1 or no.keywords:
            raise ErroDeSintaxe("As funções só recebem um valor dentro dos parênteses.")
        if not isinstance(no.func, ast.Name):
            raise ErroDeSintaxe("Tem uma função estranha aí no meio.")

        nome = FUNCOES.get(no.func.id)
        if nome is None:
            raise ErroDeSintaxe(f"Não conheço a função '{no.func.id}'.")

        return (nome, converter(no.args[0]))

    raise ErroDeSintaxe("Não consegui ler essa parte da função.")
