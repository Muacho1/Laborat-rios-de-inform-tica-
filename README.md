# Trabalho Prático: Operações sobre um Vetor de Inteiros

Trabalho prático da unidade curricular de **Laboratórios de Informática**
(Licenciatura em Inteligência Artificial e Ciência de Dados, Universidade da
Beira Interior, 2026/2027).

**Grupo B55C924:** Ricardo Oliveira (58692), Arthur Lopes (57890), Gonçalo
Muacho (58277) e Mateus Santos (58164).

O programa, escrito em Python, pede ao utilizador 16 números inteiros entre
1 e 28 (com validação de entrada), guarda-os num vetor e apresenta um menu
com seis funcionalidades:

1. Subtração, elemento a elemento, da segunda metade do vetor à primeira;
2. Mediana dos elementos do vetor;
3. Máximo do vetor e todas as posições onde ocorre;
4. Rotação do vetor `r` posições para a direita (`r` pode ser negativo ou maior do que 16);
5. Valores nas posições múltiplas de `p`;
6. Matriz 16x16 em que o elemento (i, j) é o produto do i-ésimo valor do vetor
   inicial pelo j-ésimo valor de um segundo vetor.

## Como executar

É necessário **Python 3.6 ou superior**. O programa não usa bibliotecas externas.

```bash
python main.py
```

O menu volta a aparecer depois de cada resultado. Escolha uma das opções `1` a
`6` para executar uma funcionalidade ou `0` para terminar o programa.

## Testes

O ficheiro `testes.py` contém 22 testes automáticos às seis funcionalidades e
à validação de entrada:

```bash
python -m unittest testes -v
```

## Documentação

A documentação HTML está em `docs/gerada/html/index.html`. Para a regenerar a
partir dos comentários do código com o [Doxygen](https://www.doxygen.nl/):

```bash
doxygen Doxyfile
```

O resultado fica em `docs/gerada/html/index.html`. Inclua a pasta
`docs/gerada/html` na entrega.

## Organização dos ficheiros

```
.
├── main.py          # ponto de entrada e ciclo do menu
├── config.py        # constantes do enunciado (N, intervalo de valores, opções)
├── entrada.py       # leitura de dados com validação de entrada
├── operacoes.py     # cálculos das seis funcionalidades
├── interface.py     # menu e apresentação dos resultados
├── testes.py        # testes automáticos
├── Doxyfile         # configuração do Doxygen
└── docs/            # páginas markdown da documentação e logótipo
```

Para mudar o número de valores ou o intervalo aceite basta alterar as
constantes em `config.py`.
