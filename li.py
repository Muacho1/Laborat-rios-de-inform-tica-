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
        else:
            print("Calma, uma coisa de cada vez :).")


main()
