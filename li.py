N = 16
VALOR_MIN = 1
VALOR_MAX = 28


def ler_inteiro(mensagem, minimo, maximo):
    """Pede um inteiro até o utilizador introduzir um valor válido."""
    while True:
        texto = input(mensagem)
        try:
            valor = int(texto)
        except ValueError:
            print("  Erro: tem de introduzir um número inteiro.")
            continue

        if valor < minimo or valor > maximo:
            print(f"  Erro: o valor tem de estar entre {minimo} e {maximo}.")
        else:
            return valor


def ler_vetor(n):
    """Lê n valores entre VALOR_MIN e VALOR_MAX e devolve-os numa lista."""
    print(f"Introduza {n} números inteiros entre {VALOR_MIN} e {VALOR_MAX}.")
    vetor = []
    for i in range(n):
        valor = ler_inteiro(f"  Valor {i + 1}: ", VALOR_MIN, VALOR_MAX)
        vetor.append(valor)
    return vetor


def subtrair_metades(vetor):
    """1 - Primeira metade menos a segunda metade, elemento a elemento."""
    metade = len(vetor) // 2
    resultado = []
    for i in range(metade):
        resultado.append(vetor[i] - vetor[metade + i])
    return resultado


def mostrar_subtracao(vetor):
    """Mostra o resultado da opção 1 no ecrã."""
    resultado = subtrair_metades(vetor)
    print("Vetor resultado subtraindo os da 1.ª metade com os da 2.ª metade:", resultado)


def calcular_mediana(vetor):
    """2 - Mediana: valor do meio do vetor ordenado.
    Se o número de elementos for par, é a média dos dois valores do meio."""
    ordenado = sorted(vetor)
    n = len(ordenado)
    meio = n // 2
    if n % 2 == 1:
        return ordenado[meio]
    return (ordenado[meio - 1] + ordenado[meio]) / 2


def mostrar_mediana(vetor):
    """Mostra o resultado da opção 2 no ecrã."""
    print("Vetor ordenado:", sorted(vetor))
    print("Mediana dos elementos do vetor:", calcular_mediana(vetor))


def maximo_e_posicoes(vetor):
    """3 - Devolve o valor máximo e a lista de posições (a começar em 1) onde ocorre."""
    maximo = vetor[0]
    for valor in vetor:
        if valor > maximo:
            maximo = valor

    posicoes = []
    for i in range(len(vetor)):
        if vetor[i] == maximo:
            posicoes.append(i + 1)
    return maximo, posicoes


def mostrar_maximo(vetor):
    """Mostra o resultado da opção 3 no ecrã."""
    maximo, posicoes = maximo_e_posicoes(vetor)
    print("Valor máximo do vetor:", maximo)
    print("Aparece na(s) posição(ões):", posicoes)


def rodar_direita(vetor, r):
    """4 - Devolve uma cópia do vetor rodada r posições para a direita.
    r pode ser maior do que N ou negativo (negativo = rodar para a esquerda)."""
    n = len(vetor)
    r_efetivo = r % n
    # os últimos r_efetivo elementos passam para o início
    return vetor[n - r_efetivo:] + vetor[:n - r_efetivo]


def mostrar_rotacao(vetor):
    """Pede r ao utilizador e mostra o resultado da opção 4."""
    r = ler_inteiro("Quantas posições quer rodar para a direita (r)? ", -1000000, 1000000)
    print("Vetor original:", vetor)
    print(f"Vetor rodado {r} posições para a direita:", rodar_direita(vetor, r))


def valores_multiplos(vetor, p):
    """5 - Devolve as posições múltiplas de p (a começar em 1) e os valores nessas posições."""
    posicoes = []
    valores = []
    for posicao in range(p, len(vetor) + 1, p):
        posicoes.append(posicao)
        valores.append(vetor[posicao - 1])
    return posicoes, valores


def mostrar_multiplos(vetor):
    """Pede p ao utilizador e mostra o resultado da opção 5."""
    p = ler_inteiro("Valor de p (inteiro positivo): ", 1, 1000000)
    posicoes, valores = valores_multiplos(vetor, p)
    if len(posicoes) == 0:
        print(f"Não existem posições múltiplas de {p} (o vetor só tem {len(vetor)} posições).")
    else:
        print(f"Posições múltiplas de {p}:", posicoes)
        print("Valores nessas posições:", valores)


def construir_matriz(vetor1, vetor2):
    """6 - Matriz em que o elemento da linha i e coluna j é vetor1[i] * vetor2[j]."""
    matriz = []
    for a in vetor1:
        linha = []
        for b in vetor2:
            linha.append(a * b)
        matriz.append(linha)
    return matriz


def mostrar_matriz(vetor):
    """Lê um segundo vetor e mostra a matriz da opção 6."""
    print("\nSegundo vetor:")
    segundo = ler_vetor(len(vetor))
    matriz = construir_matriz(vetor, segundo)
    print(f"\nMatriz {len(vetor)}x{len(vetor)} (linha i, coluna j = vetor[i] x segundo[j]):")
    for linha in matriz:
        texto = ""
        for valor in linha:
            texto += f"{valor:5}"
        print(texto)


def mostrar_menu():
    print()
    print("1 - Subtração da segunda metade à primeira metade")
    print("2 - Mediana dos elementos do vetor")
    print("3 - Máximo do vetor e posições onde ocorre")
    print("4 - Rotação do vetor r posições para a direita")
    print("5 - Valores nas posições múltiplas de p")
    print("6 - Matriz 16x16 com um segundo vetor")
    print("0 - Sair")


def main():
    vetor = ler_vetor(N)
    print("Vetor:", vetor)

    mostrar_menu()

    while True:
        opcao = ler_inteiro("\nEscolha uma opção (0 para sair, 9 para ver o menu): ", 0, 9)

        if opcao == 0:
            print("O arthur espera q voltes :)")
            break
        elif opcao == 9:
            mostrar_menu()
        elif opcao == 1:
            mostrar_subtracao(vetor)
        elif opcao == 2:
            mostrar_mediana(vetor)
        elif opcao == 3:
            mostrar_maximo(vetor)
        elif opcao == 4:
            mostrar_rotacao(vetor)
        elif opcao == 5:
            mostrar_multiplos(vetor)
        elif opcao == 6:
            mostrar_matriz(vetor)
        else:
            print("Opção inválida. Escolha 0 a 6, ou 9 para ver o menu.")


main()
