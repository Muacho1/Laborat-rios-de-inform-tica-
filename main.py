"""!
@file main.py
@brief Ponto de entrada do programa: lê o vetor e executa o ciclo do menu.

Para executar: python main.py
"""

from config import N, OPCAO_SAIR
from entrada import ler_inteiro, ler_vetor
from interface import (mostrar_menu, mostrar_subtracao, mostrar_mediana,
                       mostrar_maximo, mostrar_rotacao, mostrar_multiplos,
                       mostrar_matriz)

## Associa cada número de opção à função que a executa.
FUNCIONALIDADES = {
    1: mostrar_subtracao,
    2: mostrar_mediana,
    3: mostrar_maximo,
    4: mostrar_rotacao,
    5: mostrar_multiplos,
    6: mostrar_matriz,
}


def main():
    """!
    @brief Lê o vetor inicial e repete o menu até o utilizador escolher sair.
    """
    vetor = ler_vetor(N)
    print("Vetor:", vetor)

    while True:
        # O enunciado pede que o menu volte a aparecer após cada operação.
        mostrar_menu()
        opcao = ler_inteiro(f"\nEscolha uma opção ({OPCAO_SAIR} para sair): ")

        if opcao == OPCAO_SAIR:
            print("Programa terminado. Até à próxima!")
            break
        elif opcao in FUNCIONALIDADES:
            FUNCIONALIDADES[opcao](vetor)
        else:
            print(f"Opção inválida. Escolha 1 a {len(FUNCIONALIDADES)} "
                  f"ou {OPCAO_SAIR} para sair.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou fim da entrada: termina sem mostrar um erro do Python
        print("\nPrograma terminado.")
