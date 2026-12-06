"""!
@file testes.py
@brief Testes automáticos às funcionalidades e à validação de entrada.

Para executar todos os testes: python -m unittest testes -v
"""

import io
import unittest
from unittest.mock import patch

from entrada import ler_inteiro
from operacoes import (subtrair_metades, calcular_mediana, maximo_e_posicoes,
                       rodar_direita, valores_multiplos, construir_matriz)

## Vetor de teste com 16 valores e o máximo (28) repetido nas posições 5 e 9.
V = [3, 7, 2, 5, 28, 1, 14, 9, 28, 12, 4, 20, 6, 11, 15, 8]


class TestesFuncionalidades(unittest.TestCase):
    """!
    @brief Testes às funções de cálculo de operacoes.py.
    """

    ## @brief T1: subtração com N = 16.
    def test_subtracao_vetor_par(self):
        self.assertEqual(subtrair_metades(V), [-25, -5, -2, -15, 22, -10, -1, 1])

    ## @brief T2: com N ímpar o elemento central (99) fica de fora.
    def test_subtracao_vetor_impar(self):
        self.assertEqual(subtrair_metades([1, 2, 3, 99, 4, 5, 6]), [-3, -3, -3])

    ## @brief T3: mediana com N par e resultado decimal.
    def test_mediana_par(self):
        self.assertEqual(calcular_mediana(V), 8.5)

    ## @brief T4: mediana com N par e resultado inteiro.
    def test_mediana_par_inteira(self):
        self.assertEqual(calcular_mediana([3, 7, 2, 5]), 4)

    ## @brief T5: mediana com N ímpar.
    def test_mediana_impar(self):
        self.assertEqual(calcular_mediana([1, 3, 2]), 2)

    ## @brief T6: calcular a mediana não muda a ordem do vetor.
    def test_mediana_nao_altera_vetor(self):
        copia = list(V)
        calcular_mediana(copia)
        self.assertEqual(copia, V)

    ## @brief T7: máximo que aparece em duas posições.
    def test_maximo_repetido(self):
        self.assertEqual(maximo_e_posicoes(V), (28, [5, 9]))

    ## @brief T8: máximo na última posição.
    def test_maximo_na_ultima_posicao(self):
        self.assertEqual(maximo_e_posicoes(list(range(1, 17))), (16, [16]))

    ## @brief T9: rotação de 3 posições para a direita.
    def test_rotacao_positiva(self):
        self.assertEqual(rodar_direita(V, 3),
                         [11, 15, 8, 3, 7, 2, 5, 28, 1, 14, 9, 28, 12, 4, 20, 6])

    ## @brief T10: r negativo roda para a esquerda.
    def test_rotacao_negativa(self):
        self.assertEqual(rodar_direita(V, -3),
                         [5, 28, 1, 14, 9, 28, 12, 4, 20, 6, 11, 15, 8, 3, 7, 2])

    ## @brief T11: r = 20 dá o mesmo que r = 4.
    def test_rotacao_maior_que_n(self):
        self.assertEqual(rodar_direita(V, 20), rodar_direita(V, 4))

    ## @brief T12: r = 0 e r = 16 deixam o vetor igual.
    def test_rotacao_multiplo_de_n(self):
        self.assertEqual(rodar_direita(V, 0), V)
        self.assertEqual(rodar_direita(V, 16), V)

    ## @brief T13: rodar não altera o vetor original.
    def test_rotacao_nao_altera_vetor(self):
        copia = list(V)
        rodar_direita(copia, 5)
        self.assertEqual(copia, V)

    ## @brief T14: posições múltiplas de 5.
    def test_multiplos_de_5(self):
        self.assertEqual(valores_multiplos(V, 5), ([5, 10, 15], [28, 12, 15]))

    ## @brief T15: p = 1 devolve todas as posições.
    def test_multiplos_de_1(self):
        posicoes, valores = valores_multiplos(V, 1)
        self.assertEqual(posicoes, list(range(1, 17)))
        self.assertEqual(valores, V)

    ## @brief T16: p maior do que N não devolve nenhuma posição.
    def test_multiplos_p_maior_que_n(self):
        self.assertEqual(valores_multiplos(V, 17), ([], []))

    ## @brief T17: exemplo do enunciado com vetores de 4 valores.
    def test_matriz_exemplo_enunciado(self):
        esperado = [[12, 3, 18, 6],
                    [28, 7, 42, 14],
                    [8, 2, 12, 4],
                    [20, 5, 30, 10]]
        self.assertEqual(construir_matriz([3, 7, 2, 5], [4, 1, 6, 2]), esperado)

    ## @brief T18: a matriz de dois vetores de 16 valores é 16x16.
    def test_matriz_dimensao(self):
        matriz = construir_matriz(V, V)
        self.assertEqual(len(matriz), 16)
        for linha in matriz:
            self.assertEqual(len(linha), 16)


class TestesValidacao(unittest.TestCase):
    """!
    @brief Testes à validação de entrada (input() é simulado).
    """

    def ler_com_respostas(self, respostas, minimo=None, maximo=None):
        """!
        @brief Chama ler_inteiro() simulando as respostas do utilizador.

        @param respostas Lista de textos que o utilizador "escreve", por ordem.
        @param minimo Menor valor aceite.
        @param maximo Maior valor aceite.
        @return Par (valor devolvido, texto mostrado no ecrã).
        """
        ecra = io.StringIO()
        with patch("builtins.input", side_effect=respostas), \
             patch("sys.stdout", ecra):
            valor = ler_inteiro("> ", minimo, maximo)
        return valor, ecra.getvalue()

    ## @brief T19: rejeita "abc", texto vazio e "2.5" e aceita o 3 seguinte.
    def test_rejeita_texto_vazio_e_decimal(self):
        valor, ecra = self.ler_com_respostas(["abc", "", "2.5", "3"], 1, 28)
        self.assertEqual(valor, 3)
        self.assertEqual(ecra.count("tem de introduzir um número inteiro"), 3)

    ## @brief T20: rejeita 0 e 29 quando o intervalo é de 1 a 28.
    def test_rejeita_fora_do_intervalo(self):
        valor, ecra = self.ler_com_respostas(["0", "29", "28"], 1, 28)
        self.assertEqual(valor, 28)
        self.assertIn("maior ou igual a 1", ecra)
        self.assertIn("menor ou igual a 28", ecra)

    ## @brief T21: os limites 1 e 28 são aceites.
    def test_aceita_limites(self):
        self.assertEqual(self.ler_com_respostas(["1"], 1, 28)[0], 1)
        self.assertEqual(self.ler_com_respostas(["28"], 1, 28)[0], 28)

    ## @brief T22: sem limites (como para r) aceita valores negativos.
    def test_sem_limites_aceita_negativos(self):
        self.assertEqual(self.ler_com_respostas(["-3"])[0], -3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
