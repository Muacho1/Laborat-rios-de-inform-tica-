@page interpretacoes Interpretações do Enunciado

O enunciado pede que se indique a forma como foram resolvidas as
funcionalidades que admitem mais do que uma interpretação. As decisões
tomadas foram as seguintes.

@section int_posicoes Numeração das posições

As posições mostradas ao utilizador começam em 1, tal como a ordem em que os
valores são pedidos ("Valor 1/16", "Valor 2/16", ...). Esta decisão afeta as
funcionalidades 3 e 5.

@section int_f1 Funcionalidade 1 -- Subtração das metades

- "Subtrair B a A" significa A - B, logo o resultado é
  *primeira metade - segunda metade*.
- O elemento i da primeira metade é emparelhado com o elemento i da segunda.
- Se N for ímpar, o elemento central fica de fora.

@section int_f2 Funcionalidade 2 -- Mediana

Com N par, a mediana é a média dos dois valores centrais do vetor ordenado e
pode ter parte decimal (por exemplo, 8.5). A ordenação é feita numa cópia.

@section int_f4 Funcionalidade 4 -- Rotação

- `r` pode ser qualquer inteiro; usa-se `r % N`, pelo que um `r` negativo
  roda para a esquerda.
- A rotação **não altera** o vetor guardado, porque a funcionalidade 6 usa o
  "vetor inicial".

@section int_f5 Funcionalidade 5 -- Posições múltiplas de p

`p` tem de ser maior ou igual a 1. Se `p` for maior do que N, o programa
informa que não existem posições múltiplas de `p`.

@section int_f6 Funcionalidade 6 -- Matriz

O segundo vetor é validado com as mesmas regras do vetor inicial (inteiros
entre 1 e 28) e é pedido sempre que a opção 6 é escolhida.
