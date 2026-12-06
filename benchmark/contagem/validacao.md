# Conferência manual da contagem

Conferência **completa** dos 42 programas — não uma amostra. Cada linha registra um programa,
com **dois resultados**: as medidas calculadas pelo script e as medidas que dependem do
checklist manual.

O passo a passo está em `GUIA-CONFERENCIA.md`. Se um número divergir, **pare e corrija a
regra** antes de seguir: divergência em um programa costuma indicar ambiguidade que afeta
outros.

## Registro

| Linguagem | Nível | Tarefa | Data | Calculadas (tokens, S1, S2, linhas) | Elementos (estruturais, S3) | Observação |
|---|---|---|---|---|---|---|
| Luso | 1 | T1 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 1 | T2 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 1 | T3 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 2 | T1 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 2 | T2 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 2 | T3 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 2 | T4 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 2 | T5 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T1 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T2 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T3 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T4 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T5 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Luso | 3 | T6 | 25/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T1 | 23/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T2 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T3 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T4 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T5 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Python | unico | T6 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| VisuAlg | unico | T1 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| VisuAlg | unico | T2 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| VisuAlg | unico | T3 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| VisuAlg | unico | T4 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | tokens 99 (script) → 101 (conferido): `1..100` contado como um token |
| VisuAlg | unico | T5 | 24/11 | ok (tokens, S1, S2, linhas) | ok (26/11) | |
| Portugol | unico | T1 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Portugol | unico | T2 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Portugol | unico | T3 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Portugol | unico | T4 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Portugol | unico | T5 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T1 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T2 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T3 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T4 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T5 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| C | unico | T6 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | parametros contam como variavel (A) |
| Java | unico | T1 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Java | unico | T2 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Java | unico | T3 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Java | unico | T4 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Java | unico | T5 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |
| Java | unico | T6 | 23/11 | ok (tokens, S1, S2, linhas) | ok (25/11) | |

- **Calculadas:** `ok` ou a divergência — `tokens`, `tokens_s1`, `tokens_s2` ou `linhas`.
- **Elementos:** `ok` ou a divergência — `estruturais` ou `estruturais_s3`. Depende do
  `checklist.csv` preenchido.
- **Observação:** só quando divergir — a medida, o valor conferido e o do script
  (ex.: `tokens 99 (script 97)`).

## Como preencher

### Fase 1 — medidas calculadas

1. Rode `python contar.py` e abra a linha do programa no `contagem.csv`.
2. Conte à mão com o `GUIA-CONFERENCIA.md` ao lado: `tokens`, `tokens_s1`, `tokens_s2` e
   `linhas`.
3. Marque a coluna **Calculadas**.
4. Divergiu? Corrija a **regra** (no `regras.md`) **ou o script** (`contar.py`), gere o CSV de
   novo e recontar o programa e os já conferidos daquela linguagem.

### Fase 2 — elementos (depois do checklist)

1. Com o `checklist.csv` preenchido, rode `python contar.py` de novo.
2. Confira `estruturais` (U1) e `estruturais_s3` com o mapa do `regras.md`.
3. Marque a coluna **Elementos**.

## Divergências encontradas

### 1. VisuAlg T4 — `tokens` 101 (script 99) · 24/11

- **Programa:** `programas/visualg/t4.alg`
- **Medida:** `tokens`, `tokens_s1` e `tokens_s2` (as três, pelo mesmo motivo)
- **Conferido:** 101 · **Script (antes):** 99
- **Causa:** **script** — o leitor de número consumia qualquer ponto, e `vetor[1..100]`
  virava um único token; pela regra são três (`1`, `..`, `100`).
- **Correção:** `contar.py` passou a ler um ponto só quando seguido de dígito (os decimais
  `7.5` não mudaram); a regra ficou explícita no `regras.md`; o CSV foi regerado — **uma**
  linha mudou, e o hash do arquivo não.

## Censo concluído — 42 de 42 (calculadas 25/11; elementos 26/11)

As **42 linhas** têm tokens, S1, S2 e linhas conferidos: C (6), Java (6), Portugol (5),
Python (6), VisuAlg (5) e Luso (14).

| Bloco | O que fecha |
|---|---|
| C | S2 segue a D68; T6 = **135** (quatro `c->valor`) |
| Java | T6 = **103** (sem o import não usado) |
| Portugol | S2 = tokens nas cinco linhas: sem acesso a membro e sem inclusão, a D68 não muda nada |
| Python | T4 = **90** (um nome qualificado, `valores.append`) e T6 = **69** (nove acessos a membro: `self.valor`, `c1.incrementar`, `c1.obter`); as demais têm S2 = tokens |
| VisuAlg | S2 = tokens nas cinco; **T4 = 101** (era 99): o script lia `vetor[1..100]` como **um** token; corrigido, `..` é operador e são três (`1`, `..`, `100`). O hash não mudou |
| Luso | **progressão medida**: T1 40 → 54 → 59 e T2 64 → 84 → 89. **L1 T2 tem S1 = 58** — o único caso do conjunto em que S1 < tokens, porque o nível 1 só tem operadores por extenso. **L3 T6 tem S2 = 97**: os mesmos 18 acessos a membro do Python T6 |

**A divergência do T4 do VisuAlg é o caso que valida o censo:** foi a conferência manual que
encontrou o erro do script, e ele afetava **uma** linha — a única do conjunto com intervalo de
vetor. A regra ficou explícita em `regras.md`.

O Portugol tem **cinco** linhas, não seis: o T6 não é expressável (sem classe nem registro), e
o CSV não tem a linha — coerente com a D72.

As **42 linhas** têm a coluna **Elementos** (estruturais e S3) conferida: o censo está
**completo**, calculadas e elementos.

**Elementos conferidos:** **C (6)**, **Java (6)**, **Portugol (5)**, **Python (6)**,
**VisuAlg (5)** e **Luso (14)** — **42 de 42**, em 26/11. As quarenta e duas linhas fecham
`container`, `entrada`, `tipos`, `tipos_variavel`, `blocos`, `imports`, `estruturais` e
`estruturais_s3`.

A fase 2 fechou **sem divergência de dados**: os valores conferidos coincidem com o
`contagem.csv` em todas as linhas. O caso que quase virou divergência foi o VisuAlg T5: a leitura
apressada dava `tipos = 5` (2 parâmetros + retorno + `a, b` + `r`), mas a unidade é a declaração,
e `x, y: inteiro` declara os dois com um tipo. O valor correto é **4**, e é o que o CSV traz. A
dúvida fixou a regra no `regras.md` (decisão 4) e a frase dos parâmetros no §4.5.

Na Luso, as duas linhas em que `tipos` ≠ `tipos_variavel` são o **T5** (6/5) e o **T6** do
nível 3 (5/4): a diferença é sempre o **retorno**, que conta em `tipos` e não em
`tipos_variavel`.

### Unidade da S3 — fixada em 25/11

A revisão do C T6 mostrou que a coluna `tipos_variavel` vinha **excluindo parâmetros**, o que
mudava a unidade **e** o escopo ao mesmo tempo. A regra passou a ser explícita em `regras.md`:
parâmetro conta (inclusive `args`), retorno conta só em `tipos` e **variável de laço conta**,
onde quer que o aluno a declare.

Efeito: **13 linhas** mudaram, só em `tipos_variavel` e `estruturais_s3` — o `estruturais` (a
medida principal) ficou intacto em todas. As linhas são C T5/T6, Java T1–T6, Luso 2/T5, Luso
3/T5, Luso 3/T6, Portugol T5 e VisuAlg T5.

## Pendências conhecidas

- VisuAlg: versão **3.0.7.0**, confirmada na execução de 22/11 (o `mod` do T1 funciona). O T6
  não é expressável (D72).
- Execução (22/11): VisuAlg 3.0.7.0 e Portugol Studio 2.7.5 rodaram T1–T5. O T6 não é
  expressável nas duas: no VisuAlg o registro não é aceito como parâmetro (D72), e no
  Portugol não há classe nem registro.
- Luso: os três níveis executam (D64) e as 14 linhas estão conferidas (25/11); o nível é
  parâmetro de execução (D35 revista).
