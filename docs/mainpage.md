@mainpage Trabalho Prático: Operações sobre um Vetor de Inteiros

@tableofcontents

@section intro Descrição

Programa em Python desenvolvido no âmbito da unidade curricular de
Laboratórios de Informática (Licenciatura em Inteligência Artificial e Ciência
de Dados, Universidade da Beira Interior).

O programa pede ao utilizador 16 números inteiros entre 1 e 28, guarda-os
num vetor e apresenta um menu com seis funcionalidades:

1. subtração, elemento a elemento, da segunda metade do vetor à primeira;
2. cálculo da mediana dos elementos do vetor;
3. identificação do máximo e de todas as posições onde ocorre;
4. rotação do vetor `r` posições para a direita;
5. apresentação dos valores nas posições múltiplas de `p`;
6. construção de uma matriz 16x16 a partir de um segundo vetor.

@section grupo Grupo

- Ricardo Oliveira -- 58692
- Arthur Lopes -- 57890
- Gonçalo Muacho -- 58277
- Mateus Santos -- 58164

@section execucao Como executar

É necessário Python 3.6 ou superior. Não é preciso instalar bibliotecas.

    python main.py

Para correr os testes automáticos:

    python -m unittest testes -v

@section estrutura Organização dos ficheiros

| Ficheiro        | Conteúdo                                                    |
|-----------------|-------------------------------------------------------------|
| `config.py`     | Constantes do enunciado (N, intervalo de valores, opções)   |
| `entrada.py`    | Leitura de dados com validação de entrada                   |
| `operacoes.py`  | Cálculos das seis funcionalidades                           |
| `interface.py`  | Menu e apresentação dos resultados                          |
| `main.py`       | Ponto de entrada e ciclo do menu                            |
| `testes.py`     | Testes automáticos                                          |

@section paginas Outras páginas

- @subpage interpretacoes
