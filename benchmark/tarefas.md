# Tarefas do benchmark

Enunciados sem referência a linguagem, para que possam ser resolvidos em qualquer uma das
linguagens comparadas. São os mesmos do Quadro 4 da Metodologia.

Cada tarefa é resolvida com a mesma entrada e a mesma saída esperada em todas as
linguagens. As entradas usadas na medição vão em `planilha/entradas.md`.

| # | Enunciado | Conceitos | Níveis |
|---|---|---|---|
| T1 | Ler dois números inteiros e exibir a soma, a diferença, o produto e o resto da divisão inteira entre eles. | entrada e saída, variáveis, operadores aritméticos | 1, 2, 3 |
| T2 | Ler três notas, calcular a média e exibir **aprovado** se a média for maior ou igual a 6, **recuperação** se estiver entre 4 e 6 e **reprovado** se for menor que 4. | decisão encadeada, operadores relacionais e lógicos | 1, 2, 3 |
| T3 | Ler um número inteiro positivo e exibir a soma de todos os inteiros de 1 até ele. | repetição, acumulador | 1, 2, 3 |
| T4 | Ler uma sequência de números inteiros, armazená-la e exibir o maior e o menor valor. | vetor, percurso, comparação | 2, 3 |
| T5 | Ler dois números inteiros e exibir o máximo divisor comum entre eles, calculado por uma função própria. | função, parâmetros, retorno | 2, 3 |
| T6 | Modelar um contador com valor inicial, operação de incremento e consulta de valor, e criar dois contadores independentes. | classe, construtor, atributo, método, instanciação | 3 |

**Por que T1 usa o resto e não o quociente:** a linguagem não tem operador de divisão
inteira, e a divisão real produziria saídas diferentes entre linguagens (3.3333333333333335
em Python e em Java, 3.333333 em C). O resto é inteiro em todas, então a saída
esperada é idêntica — condição para comparar os programas.

**Por que T4, T5 e T6 não existem no nível 1:** o nível introdutório não tem listas, funções
nem classes. A ausência é parte do argumento: é o teto do nível que faz o aluno avançar.
