"""!
@file entrada.py
@brief Leitura de dados do teclado com validação de entrada.

Todas as leituras do programa passam pela função ler_inteiro(), que só
devolve um valor depois de o utilizador introduzir um número inteiro
dentro do intervalo pedido.
"""

from config import VALOR_MIN, VALOR_MAX


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """!
    @brief Pede um número inteiro até o utilizador introduzir um valor válido.

    Rejeita texto vazio, letras, números decimais e valores fora do
    intervalo [minimo, maximo]. Em cada erro mostra uma mensagem a explicar
    o problema e volta a fazer a mesma pergunta.

    @param mensagem Texto mostrado ao utilizador antes da leitura.
    @param minimo Menor valor aceite (None significa sem limite inferior).
    @param maximo Maior valor aceite (None significa sem limite superior).
    @return O número inteiro válido introduzido pelo utilizador.
    """
    while True:
        texto = input(mensagem).strip()

        # int() lança ValueError se o texto não for um número inteiro
        try:
            valor = int(texto)
        except ValueError:
            print("  Erro: tem de introduzir um número inteiro.")
            continue

        if minimo is not None and valor < minimo:
            print(f"  Erro: o valor tem de ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"  Erro: o valor tem de ser menor ou igual a {maximo}.")
        else:
            return valor


def ler_vetor(n, nome="vetor"):
    """!
    @brief Lê n valores inteiros entre VALOR_MIN e VALOR_MAX.

    @param n Número de valores a ler.
    @param nome Nome do vetor, usado na mensagem inicial.
    @return Lista com os n valores introduzidos, pela ordem de leitura.
    """
    print(f"Introduza {n} números inteiros entre {VALOR_MIN} e {VALOR_MAX} "
          f"para o {nome}.")
    vetor = []
    for i in range(n):
        # i + 1 para o utilizador ver "Valor 1" em vez de "Valor 0"
        valor = ler_inteiro(f"  Valor {i + 1}/{n}: ", VALOR_MIN, VALOR_MAX)
        vetor.append(valor)
    return vetor
