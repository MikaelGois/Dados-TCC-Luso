# Regras da contagem

> Regras fixadas **antes** da medição, para que a contagem seja reproduzível e auditável.
> A definição conceitual está na Metodologia (§4.5); este arquivo é o manual de operação.

## Arquivos

| Arquivo | Papel | Quem produz |
|---|---|---|
| `planilha/checklist.csv` | os cinco elementos do quadro e a coluna da S3, por programa | **manual** |
| `contagem/contagem.csv` | tokens, linhas, elementos e o hash de cada programa | **script** (`contar.py`) |
| `contagem/validacao.md` | os 42 programas conferidos à mão (censo, não amostra) | manual |
| `contagem/GUIA-CONFERENCIA.md` | como conferir à mão, passo a passo | — |
| `programas/` | os 42 programas medidos | — |

A separação é deliberada: uma nova execução do script **não** pode apagar a contagem manual.

## Schema do `checklist.csv` (42 linhas)

| Coluna | Tipo | Regra |
|---|---|---|
| `linguagem` | texto | `Luso`, `Python`, `VisuAlg`, `Portugol`, `C`, `Java` |
| `nivel` | 1, 2, 3 ou `unico` | 1–3 só para a Luso; `unico` nas demais |
| `tarefa` | `T1`…`T6` | |
| `container` | 0/1 | declaração de nível superior que hospeda o programa |
| `entrada` | 0/1 | ponto de entrada |
| `tipos` | inteiro | cada declaração com tipo explícito (U1) |
| `tipos_variavel` | inteiro | cada **variável** com tipo explícito — coluna da S3 |
| `blocos` | inteiro | bloco do container + bloco da entrada |
| `imports` | inteiro | cada importação ou inclusão |
| `observacao` | texto | livre |

`vazio`/`void` **não** conta como tipo: indica ausência de retorno (§4.5).

**Casos que a regra precisa dizer (fixados em 25/11):**

- **Parâmetro conta** como variável com tipo, inclusive `String[] args` do `main` em Java.
- **Retorno de função conta em `tipos`**, quando não é `void`/`vazio`; **não** conta em
  `tipos_variavel`, porque não é variável.
- **Variável de laço declarada no cabeçalho** (`for (int i = …)`) **conta**: a declaração é do
  aluno, onde quer que ele a escreva. Em C, `int i` declarado fora do `for` conta do mesmo
  jeito — é o que mantém as duas linguagens comparáveis. Na Luso, `para i de …` **não declara
  tipo**: o contador não entra na contagem. *(Revisto em 25/11: a versão anterior excluía o
  cabeçalho, o que dava ao Java uma vantagem que o C não tinha.)*
- A classe (`container`) e a `struct` **não** entram em `tipos`: são o container.

`tipos_variavel` só serve à S3: em `inteiro a, b` (U1) `tipos` = 1 e `tipos_variavel` = 2. A
soma `estruturais` usa `tipos`; a S3 usa `tipos_variavel`. Com parâmetros contados, a S3 muda
**só a unidade** — o conjunto de declarações é o mesmo.

## Schema do `contagem.csv` (42 linhas, gerado)

`linguagem`, `nivel`, `tarefa`, `arquivo`, `tokens`, `tokens_s1`, `tokens_s2`,
`tokens_s1s2`, `linhas`, `container`, `entrada`, `tipos`, `tipos_variavel`, `blocos`, `imports`,
`estruturais`, `estruturais_s3`, `sha256`, `observacao`.

- `estruturais` = container + entrada + tipos + blocos + imports (o script confere).
- `estruturais_s3` = a mesma soma trocando `tipos` por `tipos_variavel` (S3).
- `sha256` = hash do arquivo medido; amarra o número ao programa exato. O hash é calculado
  sobre o conteúdo com quebras de linha **LF**, e os programas são versionados com
  `text eol=lf` (`.gitattributes`), de modo que o arquivo no disco já está em LF e o hash
  cru — `sha256sum`, `Get-FileHash` — confere em qualquer sistema.
- `tokens_s2` é sempre preenchido: quando não há nome qualificado, é igual a `tokens`.
- `tokens_s1s2` aplica **as duas sensibilidades juntas** (operador textual e nome qualificado).
  Sem essa coluna, comparar S1 com S2 mistura duas regras: a S2 isolada não aplica a S1, e um
  programa com operador textual pode subir de valor na S2.

## Mapa por linguagem

O que conta como cada elemento, na prática:

| Linguagem | container | entrada | tipos (unidade) | blocos | imports |
|---|---|---|---|---|---|
| Luso 1 | 0 | 0 | 1 por declaração (`inteiro a = 0`) | 0 | 0 |
| Luso 2 | 0 | 1 (`principal()`) | 1 por declaração, incluindo parâmetro | 1 | 0 |
| Luso 3 | 1 (`classe Programa`) | 1 (`principal()`) | 1 por declaração, incluindo parâmetro | 2 | 0 |
| Python | 0 | 0 | 0 (sem declaração de tipo — ver nota) | 0 | só se o programa importar |
| VisuAlg | 1 (`algoritmo "…"`) | 1 (`inicio`) | 1 por linha de declaração, incluindo parâmetros e o retorno | 1 (bloco único) | 0 |
| Portugol | 1 (`programa`) | 1 (`funcao inicio`) | 1 por declaração, incluindo parâmetros e o retorno | 2 | só se houver `importa` |
| C | 0 | 1 (`main`) | 1 por declaração, incluindo parâmetros e o retorno de `main` | 1 | 1 por `#include` |
| Java | 1 (`public class`) | 1 (`main`) | 1 por declaração, incluindo parâmetros, o retorno e o `String[] args` | 2 | 1 por `import` |

**Nota sobre o Python.** O Python **não declara tipo**: `a = int(input())` é atribuição com
**conversão**, e `int(...)` é chamada, não declaração — a variável nasce sem tipo, e o tipo é do
objeto em execução. O custo dessa conversão entra na **contagem de tokens**, não na de elementos
estruturais; por isso `tipos` e `tipos_variavel` ficam em 0, e `estruturais` = `estruturais_s3`
= container + entrada + blocos + imports. Nas outras linguagens, a **declaração** entra nas
**duas** contagens — nos tokens, porque é escrita, e nos elementos, porque é estrutura; não há
dupla contagem, porque as contagens não se somam. Se um programa usasse **anotação**
(`a: int = 0`), a declaração existiria e contaria; nenhum dos seis usa.

Quatro decisões embutidas nesse mapa:

1. **C não tem container**: `int main(void)` é o próprio ponto de entrada; contar os dois
   seria contar a mesma construção duas vezes. O Java tem dois (`class` e `main`) porque são
   duas declarações aninhadas — e é justamente essa a diferença que a contagem de elementos
   estruturais mede.
2. **VisuAlg tem um bloco só**: `algoritmo … inicio … fimalgoritmo` é uma única região
   delimitada; container e entrada compartilham o bloco e ele conta uma vez.
3. **A classe que a tarefa pede não é container**: em Luso 3 e em Python (T6), a classe
   `Contador` faz parte da tarefa; só a classe do programa conta (§4.5).
4. **O tipo escrito uma vez para vários nomes é uma declaração**: `x, y: inteiro` (VisuAlg)
   conta 1; `inteiro x, inteiro y` (Portugol) e `int x, int y` (Java) repetem o tipo e contam 2.
   É a mesma função, com o mesmo custo semântico e custo sintático diferente.

## Tokens

Regra principal: cada identificador, literal, operador ou sinal de pontuação conta uma vez.
Comentários e código inserido pela normalização **não** contam.

- Operador textual de várias palavras: uma por palavra — `maior ou igual a` = 4 tokens.
- Nome qualificado: o separador é sinal — `c1.incrementar` = 3, `System.out.println` = 5,
  `c->valor` = 3.
- Intervalo de vetor: `..` é operador — `vetor[1..100]` conta **três** tokens (`1`, `..`,
  `100`). Em C e Java a dimensão é um literal (`int v[100]`); a diferença de dois tokens é
  custo da notação do VisuAlg, e o benchmark mede a notação.

### Sensibilidade

| Variante | Regra | Serve para |
|---|---|---|
| **S1** (obrigatória) | operador textual de várias palavras = 1 token | mede a dependência da decisão lexical |
| **S2** (opcional, isolada) | acesso a membro inteiro (`.` ou `->`) = 1 token, **sem** aplicar a S1 | mede a dependência do custo de qualificar |
| **S1+S2** (opcional, combinada) | as duas regras juntas: operador textual e nome qualificado valem um token | testa as duas decisões ao mesmo tempo, sem misturar variantes |
| **S3** (tipos por variável) | `tipos` contados por variável, não por declaração | mede a dependência da unidade U1 |

**O que conta como nome qualificado.** É a expressão que nomeia um membro a partir do objeto
que o contém — `c1.incrementar`, `System.out.println`, `c.valor`, `c->valor`. A sintaxe varia
(o ponto nas linguagens orientadas a objeto e nos registros, a seta no acesso por ponteiro em
C), mas o conceito é o mesmo: em todas, o aluno diz de qual objeto vem o membro. O caminho de
uma diretiva de inclusão (`#include <stdio.h>`) **não** entra: ali o ponto separa nome e
extensão de arquivo, não membro.

**Ressalva da seta.** Em C, `->` acumula a desreferência e a qualificação; por isso o S2 retira,
nessa linguagem, um token que carrega também a operação de ponteiro. A diferença é declarada e
não altera a medida principal.

Se a ordenação entre as linguagens se mantiver em S1, S1+S2 e S3, a conclusão não depende da
regra; se mudar, o resultado é sensível e o capítulo deve dizer. A S2 isolada é mantida como
variante de comparação, mas não substitui a S1+S2: ela não aplica a S1 e, por isso, um programa
com operador textual pode subir de valor — foi o que aconteceu com a Luso no T2 (58 na S1, 64 na
S2 isolada, 58 na S1+S2).

## Como o checklist foi produzido

**O que conta como tipo.** Toda declaração com tipo explícito — variável, parâmetro ou
retorno —, inclusive dentro da classe ou da função que a tarefa pede. A exclusão da tarefa
vale para os **elementos estruturais** (a classe da tarefa não é container; a função não é
bloco), não para as declarações: o tipo é exigência da linguagem, não da tarefa. `vazio` e
`void` não contam.

O preenchimento tem duas etapas, e as duas ficam registradas:

1. **Primeira passagem assistida**: uma ferramenta lê os programas e propõe cada célula,
   aplicando este arquivo. A proposta não é a contagem — é um rascunho.
2. **Revisão do autor**: cada uma das 42 linhas é conferida contra o programa, com o
   `GUIA-CONFERENCIA.md` ao lado. O que o autor confirma é o que vale; o que ele corrige é
   registrado em `validacao.md`.

O capítulo só pode dizer que o checklist foi aplicado manualmente **depois** de a revisão das
42 linhas fechar: o número final é o que o autor confere, não o que a ferramenta propõe. Hoje
a revisão está fechada: **42 de 42**, sem divergência de dados (ver `validacao.md`).

## Linhas

Linha física que não seja comentário nem linha em branco, incluindo cabeçalhos, declarações e
comandos (checklist do SEI — Park, 1992). Convenção de formatação fixada para todos os
programas: **um comando por linha, chaves em linha própria**. Blocos de comentário `/* */`
contam como comentário inteiro.

## Programas e tarefas

- 42 programas: Luso 14 (3 + 5 + 6), Python 6, VisuAlg 5, Portugol 5, C 6, Java 6. O T6 do
  VisuAlg e o do Portugol não são expressáveis (D72) e ficaram fora do conjunto.
- Uma linha por programa, ordenadas por linguagem, nível e tarefa.
- Portugol não tem T6 (sem classe nem registro); no VisuAlg o registro não é aceito como
  parâmetro, então o T6 não é expressável (D72) e o arquivo fica em
  `programas/visualg/nao-expressavel/`.

## Conferências que o script faz

1. Cada arquivo de `programas/` tem **exatamente uma** linha — e vice-versa.
2. `estruturais` = soma das cinco colunas do quadro; `estruturais_s3` troca `tipos` por
   `tipos_variavel`. Se a soma não fechar, o script para.
3. Toda linha tem `sha256`; o hash é recalculado a cada execução.
4. `tokens_s1` e `tokens_s2` nunca vazios.

## Estado

- [x] `ver visualg` — **3.0.7.0**, confirmada na execução de 22/11; o `mod` do T1 funciona.
- [x] Regras fixadas: cinco elementos (D58), U1, qualquer delimitador, S1/S2/S3.
- [x] Unidade da S3 fixada em 25/11: parâmetro conta; o retorno conta em `tipos` e não em
  `tipos_variavel`; a variável de laço conta quando o cabeçalho declara o tipo (`for (int i …)`),
  não quando o `para` apenas cria o contador (na Luso).
- [x] Checklist preenchido (42 linhas) — primeira passagem em 22/11.
- [x] Censo das calculadas concluído em 25/11: **42 de 42** (ver `validacao.md`).
- [x] Revisão do autor dos elementos, linha por linha — **42 de 42 em 26/11**, sem divergência
  (ver `validacao.md`).
- [x] `contar.py` escrito e executado.
- [x] Variante **S1+S2** acrescentada em 26/11 (`tokens_s1s2`): as duas sensibilidades juntas. As
  demais colunas não mudaram e os 42 hashes continuam iguais.
