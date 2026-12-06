"""!
@file operacoes.py
@brief Cálculos das seis funcionalidades do programa.

As funções deste ficheiro não leem do teclado nem escrevem no ecrã:
recebem os dados como parâmetros e devolvem o resultado. Isto permite
testá-las de forma automática (ver testes.py) e reutilizá-las com vetores
de qualquer tamanho.

Convenção: as posições devolvidas ao utilizador começam em 1.
"""


def subtrair_metades(vetor):
    """!
    @brief Funcionalidade 1: subtrai, elemento a elemento, a segunda metade à primeira.

    "Subtrair B a A" significa A - B, por isso o resultado é
    primeira_metade[i] - segunda_metade[i]. Se o tamanho for ímpar,
    o elemento central fica de fora.

    @param vetor Lista de números inteiros.
    @return Lista com metade do tamanho do vetor (arredondado para baixo).
    """
    n = len(vetor)
    metade = n // 2
    # para n ímpar a segunda metade começa uma posição mais à frente,
    # o que deixa o elemento central de fora
    inicio_segunda = n - metade
    resultado = []
    for i in range(metade):
        resultado.append(vetor[i] - vetor[inicio_segunda + i])
    return resultado


def calcular_mediana(vetor):
    """!
    @brief Funcionalidade 2: calcula a mediana dos elementos do vetor.

    A mediana é o valor central do vetor ordenado. Se o número de elementos
    for par, é a média dos dois valores centrais.

    @param vetor Lista de números inteiros (não vazia).
    @return A mediana: inteiro se não tiver parte decimal, real caso contrário.
    """
    ordenado = sorted(vetor)   # cópia ordenada; o vetor original não muda
    n = len(ordenado)
    meio = n // 2
    if n % 2 == 1:
        return ordenado[meio]
    soma = ordenado[meio - 1] + ordenado[meio]
    if soma % 2 == 0:
        return soma // 2       # mostra 14 em vez de 14.0
    return soma / 2            # mostra 14.5


def maximo_e_posicoes(vetor):
    """!
    @brief Funcionalidade 3: encontra o máximo e todas as posições onde ocorre.

    @param vetor Lista de números inteiros (não vazia).
    @return Par (maximo, posicoes), em que posicoes é a lista de posições,
            a começar em 1, onde o máximo aparece.
    """
    # 1.ª passagem: encontrar o maior valor
    maximo = vetor[0]
    for valor in vetor:
        if valor > maximo:
            maximo = valor

    # 2.ª passagem: guardar todas as posições onde ele aparece
    posicoes = []
    for i in range(len(vetor)):
        if vetor[i] == maximo:
            posicoes.append(i + 1)
    return maximo, posicoes


def rodar_direita(vetor, r):
    """!
    @brief Funcionalidade 4: roda o vetor r posições para a direita.

    O vetor recebido não é alterado. O valor r pode ser maior do que o
    tamanho do vetor ou negativo: r % n fica sempre entre 0 e n - 1
    (por exemplo, -3 % 16 = 13, e rodar 13 posições para a direita é o
    mesmo que rodar 3 para a esquerda).

    @param vetor Lista de números inteiros (não vazia).
    @param r Número de posições a rodar (qualquer inteiro).
    @return Nova lista com o vetor rodado.
    """
    n = len(vetor)
    r_efetivo = r % n
    # os últimos r_efetivo elementos passam para o início
    return vetor[n - r_efetivo:] + vetor[:n - r_efetivo]


def valores_multiplos(vetor, p):
    """!
    @brief Funcionalidade 5: obtém os valores nas posições múltiplas de p.

    Com as posições a começar em 1, as posições múltiplas de p são
    p, 2p, 3p, ... até ao tamanho do vetor.

    @param vetor Lista de números inteiros.
    @param p Inteiro maior ou igual a 1.
    @return Par (posicoes, valores); ambas as listas ficam vazias se p for
            maior do que o tamanho do vetor.
    """
    posicoes = []
    valores = []
    for posicao in range(p, len(vetor) + 1, p):
        posicoes.append(posicao)
        valores.append(vetor[posicao - 1])   # posição 1 está no índice 0
    return posicoes, valores


def construir_matriz(vetor1, vetor2):
    """!
    @brief Funcionalidade 6: constrói a matriz de produtos de dois vetores.

    O elemento na linha i e coluna j é vetor1[i] * vetor2[j].

    @param vetor1 Vetor inicial (define as linhas).
    @param vetor2 Segundo vetor (define as colunas).
    @return Lista de listas, em que cada lista interior é uma linha da matriz.
    """
    matriz = []
    for a in vetor1:
        linha = []
        for b in vetor2:
            linha.append(a * b)
        matriz.append(linha)
    return matriz
