"""!
@file interface.py
@brief Apresentação do menu e dos resultados no ecrã.

Cada função mostrar_*() trata de uma opção do menu: pede os dados extra
que forem necessários (r, p ou o segundo vetor), chama a função de cálculo
correspondente em operacoes.py e mostra o resultado.
"""

from config import N, OPCAO_SAIR
from entrada import ler_inteiro, ler_vetor
from operacoes import (subtrair_metades, calcular_mediana, maximo_e_posicoes,
                       rodar_direita, valores_multiplos, construir_matriz)


def formatar_lista(lista):
    """!
    @brief Converte uma lista de números em texto separado por vírgulas.

    @param lista Lista de números.
    @return Texto como "5, 9" (sem parênteses retos).
    """
    return ", ".join(str(x) for x in lista)


def mostrar_menu():
    """!
    @brief Mostra a lista de opções do menu.
    """
    print()
    print("1 - Subtração da segunda metade à primeira metade")
    print("2 - Mediana dos elementos do vetor")
    print("3 - Máximo do vetor e posições onde ocorre")
    print("4 - Rotação do vetor r posições para a direita")
    print("5 - Valores nas posições múltiplas de p")
    print(f"6 - Matriz {N}x{N} com um segundo vetor")
    print(f"{OPCAO_SAIR} - Sair")


def mostrar_subtracao(vetor):
    """!
    @brief Mostra o resultado da funcionalidade 1.

    @param vetor Vetor inicial.
    """
    resultado = subtrair_metades(vetor)
    print("Vetor resultado subtraindo os da 1.ª metade com os da 2.ª metade:",
          resultado)


def mostrar_mediana(vetor):
    """!
    @brief Mostra o vetor ordenado e a mediana (funcionalidade 2).

    @param vetor Vetor inicial.
    """
    print("Vetor ordenado:", sorted(vetor))
    print("Mediana dos elementos do vetor:", calcular_mediana(vetor))


def mostrar_maximo(vetor):
    """!
    @brief Mostra o máximo e as posições onde ocorre (funcionalidade 3).

    @param vetor Vetor inicial.
    """
    maximo, posicoes = maximo_e_posicoes(vetor)
    print("Valor máximo do vetor:", maximo)
    print("Aparece na(s) posição(ões):", formatar_lista(posicoes))


def mostrar_rotacao(vetor):
    """!
    @brief Pede r e mostra o vetor rodado (funcionalidade 4).

    O vetor guardado não é alterado.

    @param vetor Vetor inicial.
    """
    r = ler_inteiro("Quantas posições quer rodar para a direita (r)? ")
    print("Vetor original:", vetor)
    print(f"Vetor rodado {r} posições para a direita:", rodar_direita(vetor, r))


def mostrar_multiplos(vetor):
    """!
    @brief Pede p e mostra os valores nas posições múltiplas de p (funcionalidade 5).

    @param vetor Vetor inicial.
    """
    p = ler_inteiro("Valor de p (inteiro positivo): ", 1)
    posicoes, valores = valores_multiplos(vetor, p)
    if len(posicoes) == 0:
        print(f"Não existem posições múltiplas de {p} "
              f"(o vetor só tem {len(vetor)} posições).")
    else:
        print(f"Posições múltiplas de {p}:", formatar_lista(posicoes))
        print("Valores nessas posições:", formatar_lista(valores))


def mostrar_matriz(vetor):
    """!
    @brief Lê um segundo vetor e mostra a matriz de produtos (funcionalidade 6).

    @param vetor Vetor inicial.
    """
    print()
    segundo = ler_vetor(len(vetor), "segundo vetor")
    matriz = construir_matriz(vetor, segundo)

    # largura de cada coluna = n.º de algarismos do maior produto + 2 espaços
    maior = max(max(linha) for linha in matriz)
    largura = len(str(maior)) + 2

    print(f"\nMatriz {len(vetor)}x{len(vetor)} "
          f"(linha i, coluna j = vetor[i] x segundo[j]):")
    for linha in matriz:
        texto = ""
        for valor in linha:
            texto += f"{valor:{largura}}"
        print(texto)
