# Entradas e saídas esperadas

As mesmas entradas são usadas em todas as linguagens. A saída esperada é idêntica, linha
por linha — é o que permite dizer que os programas são equivalentes.

## T1 — soma, diferença, produto e resto

Entrada: `17` e `5`

```
22
12
85
2
```

## T2 — média de três notas

| Entrada | Saída esperada |
|---|---|
| `7.5`, `6.0`, `4.5` (média 6.0) | `aprovado` |
| `5.0`, `4.0`, `3.0` (média 4.0) | `recuperacao` |
| `3.0`, `3.0`, `3.0` (média 3.0) | `reprovado` |

## T3 — soma de 1 até n

Entrada: `10`

```
55
```

## T4 — maior e menor de uma sequência

Entrada: `4` (quantidade) e os valores `8`, `3`, `15`, `7`

```
15
3
```

## T5 — máximo divisor comum

Entrada: `48` e `18`

```
6
```

## T6 — dois contadores independentes

Sem entrada. Saída esperada:

```
1
2
10
```

(O primeiro contador começa em 0 e é incrementado duas vezes; o segundo começa em 10 e não
é incrementado — a saída prova que os dois objetos não compartilham estado.)
