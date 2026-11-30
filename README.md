# biblioteca-derivadas

Uma biblioteca em Python pra calcular derivadas simbólicas sem usar `sympy`.
As regras de derivação fui eu que fiz; o `ast` só serve pra ler a função que a
pessoa digita (assim não precisa usar `eval`, que é perigoso).

## Como usar

```python
from derivadas import ler_funcao, derivar, simplificar, para_texto

funcao = ler_funcao("3*x^2 + sen(x)")
derivada = simplificar(derivar(funcao, "x"))

print(para_texto(derivada))  # 6*x + cos(x)
```

## Pelo terminal

```bash
python3 main.py
```

Depois é só digitar a função:

```
Função: x^3 - 4*x
Derivar em relação a qual letra? [x]:
Derivada: 3*x^2 - 4
```

## O que já funciona

- soma, subtração, multiplicação e divisão
- potência com `^` ou `**`, inclusive expoente com `x`
- `sen`, `cos`, `tan`, `ln`, `exp` e `raiz`
- regra do produto, do quociente e da cadeia
- simplificação básica: tira `*1` e `+0`, junta termos iguais e corta número
  dividindo número

## Arquivos

- `derivadas/leitor.py` – transforma o texto digitado em árvore
- `derivadas/regras.py` – as regras de derivação
- `derivadas/simplifica.py` – deixa a resposta mais limpa
- `derivadas/texto.py` – transforma a árvore de volta em texto
- `main.py` – a calculadora no terminal
- `testes.py` – alguns testes pra ver se nada quebrou

## Testes

```bash
python3 testes.py
```
