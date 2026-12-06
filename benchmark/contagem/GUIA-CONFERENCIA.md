# Guia de conferência manual

> Como conferir, à mão, cada número deste conjunto — e como testar a execução dos programas.
> Serve a dois leitores: **quem produziu os dados** (conferência interna) e **quem quer
> auditá-los**.
> A regra canônica está em `regras.md`; se os dois divergirem, **vale o `regras.md`**.
> Atualizado em 25/11/2026.

## 1. A regra de ouro

Conferir **não** é chegar ao número do script; é verificar se a regra foi aplicada **do mesmo
jeito em todas as linguagens**. Se a sua contagem divergir da do script, há duas hipóteses — e
elas exigem decisões diferentes:

| Hipótese | O que fazer |
|---|---|
| o script errou (léxico, comentário, string) | corrigir o script e rodar de novo |
| a regra é ambígua naquele ponto | **parar**, corrigir o `regras.md`, recontar o que já foi feito |

Nunca ajuste o número para "bater" com o script.

## 2. O conjunto de dados

| Arquivo | O que é | Quem produz |
|---|---|---|
| `programas/` | os 42 programas medidos, por linguagem (e por nível, na Luso) | autor |
| `planilha/tarefas.md` | os seis enunciados, sem referência a linguagem | autor |
| `planilha/entradas.md` | as entradas e as saídas esperadas de cada execução | autor |
| `planilha/checklist.csv` | os cinco elementos do quadro e a coluna da S3, por programa | autor |
| `contagem/regras.md` | a regra de contagem (canônica) | autor |
| `contagem/contar.py` | o script que gera o CSV e confere a consistência | autor |
| `contagem/contagem.csv` | tokens, linhas, elementos e o hash de cada programa | script |
| `contagem/validacao.md` | o resultado da conferência manual, linha por linha | autor |
| `contagem/GUIA-CONFERENCIA.md` | este guia | autor |

O conjunto é autossuficiente: com estes arquivos a contagem pode ser refeita **sem consultar o
código do transpilador**. É isso que a torna auditável.

## 3. Pré-requisitos e reprodução

Só é preciso **Python 3.10 ou superior**. Nada mais.

Na pasta `contagem/`:

```bash
python contar.py --check    # confere e NÃO grava
python contar.py --strict   # confere exigindo o checklist completo
python contar.py            # regrava contagem.csv
```

Saída esperada do `--check`:

```
programas: 42 | linhas no checklist: 42
nenhum problema de consistência.
```

O que o script confere:

1. cada arquivo de `programas/` tem **exatamente uma** linha no checklist — e vice-versa;
2. `imports` do checklist bate com o código (`#include`, `import`, `importa`);
3. `estruturais` = soma dos cinco elementos; `estruturais_s3` troca `tipos` por
   `tipos_variavel`;
4. o `sha256` é recalculado para cada programa.

Se algo faltar, ele lista o problema e devolve código de saída **1**. O `--check` não escreve
nada — é o comando certo para quem só quer verificar.

## 4. A regra, em uma página

### 4.1 Tokens

Cada identificador, número, texto, operador ou sinal de pontuação conta **uma vez**, na ordem
em que aparece. Comentário não entra.

- operador textual de várias palavras: uma por palavra — `maior ou igual a` = **4**;
- nome qualificado: o separador é sinal — `c1.incrementar` = **3**, `System.out.println` = **5**;
- intervalo de vetor: `..` é operador — `vetor[1..100]` = **3** (`1`, `..`, `100`);
- `#include <stdio.h>` = **7** (`#`, `include`, `<`, `stdio`, `.`, `h`, `>`).

### 4.2 Sensibilidades

| Variante | Regra | Serve para |
|---|---|---|
| **S1** | operador textual de várias palavras = 1 token | mede a dependência da regra lexical |
| **S2** | acesso a membro (`.` ou `->`) = 1 token; o caminho de `#include` **não** entra | mede a dependência do custo de qualificar |
| **S3** | `tipos` contados por **variável**, não por declaração | mede a dependência da unidade |

### 4.3 Linhas

Linha física que tem código. **Não** contam: linha em branco e linha só de comentário. Conta:
linha com código e comentário no fim. Convenção fixada para todos os programas: **um comando
por linha, chaves em linha própria**.

### 4.4 Elementos (U1)

| Elemento | Regra |
|---|---|
| `container` | declaração de nível superior que hospeda o programa (0/1) |
| `entrada` | ponto de entrada (0/1) |
| `tipos` | cada declaração com tipo explícito |
| `blocos` | bloco do container + bloco da entrada |
| `imports` | cada importação ou inclusão |

`estruturais` = soma dos cinco; `estruturais_s3` é a mesma soma trocando `tipos` por
`tipos_variavel`.

**Cinco casos que a regra fixa** (25/11):

- **parâmetro conta** como variável com tipo, inclusive `String[] args` do `main` em Java;
- **tipo escrito uma vez para vários nomes é uma declaração**: `x, y: inteiro` conta 1;
  `inteiro x, inteiro y` conta 2 (é por isso que o VisuAlg T5 dá 4 e o Portugol T5 dá 5);
- **retorno conta em `tipos`** (se não for `void`/`vazio`), **não** em `tipos_variavel`;
- **variável de laço no cabeçalho** (`for (int i = …)`) **conta** — o tipo está no cabeçalho, é
  declaração; já `para i de …` **não declara** o contador: na Luso ele não conta; no VisuAlg e no
  Portugol, ele foi declarado antes e conta lá;
- **classe e `struct`** são o `container`, não entram em `tipos`;
- **Python não declara tipo**: `a = int(input())` é chamada de conversão, não declaração — não
  soma `tipos`; a anotação (`a: int = 0`) somaria, mas não é usada nos programas.

O mapa de cada elemento por linguagem está no `regras.md`.

## 5. Conferir um programa, passo a passo

1. **tokens** — na ordem, ignorando comentários. Cuidado com string que contém `//` ou `#`
   (é um token só) e com bloco `/* */` (nada dentro conta).
2. **S1** — só a Luso muda: cada operador textual vale 1.
3. **S2** — cada nome qualificado vale 1. Em C, `c->valor` = 3 na principal e **1** no S2.
4. **linhas** — linha física com código.
5. **elementos** — pelo mapa. A classe que a **tarefa** pede não é container.
6. **S3** — cada variável: parâmetro conta, retorno não, laço no cabeçalho conta.

## 6. Exemplo resolvido — C T6

```c
typedef struct { int valor; } Contador;                // um campo tipado
void contador_iniciar(Contador *c, int inicio) { … }   // dois parâmetros tipados
void contador_incrementar(Contador *c) { … }           // um parâmetro
int contador_obter(Contador *c) { … }                  // um parâmetro; o retorno NÃO é variável
int main(void) { … }                                   // void não é tipo
    Contador c1, c2;                                   // uma declaração, duas variáveis
```

| Trecho | `tipos` (U1) | `tipos_variavel` (S3) |
|---|---|---|
| campo `valor` | 1 | 1 |
| `iniciar(Contador *c, int inicio)` | 2 | 2 |
| `incrementar(Contador *c)` | 1 | 1 |
| `obter(Contador *c)` | **2** (parâmetro + retorno) | **1** |
| `main(void)` | **1** (retorno) | **0** |
| `Contador c1, c2;` | **1** | **2** |
| **Total** | **8** | **7** |

Somando: `estruturais` = 0 + 1 + **8** + 1 + 1 = **11**; `estruturais_s3` = 0 + 1 + **7** + 1 +
1 = **10**.

Um caso simples de U1, o **Java T1**: `container` 1, `entrada` 1, `tipos` 4 (`args`, `sc`, `a`,
`b`), `blocos` 2, `imports` 1 → **9**.

## 7. Conferir a execução

As entradas e as saídas esperadas estão em `planilha/entradas.md`. O transpilador da Luso está
em https://github.com/MikaelGois/Luso — a **contagem** não depende dele; só a execução dos
programas da Luso.

| Linguagem | Como rodar | Observação |
|---|---|---|
| Python | `python t1.py` | entrada pelo teclado |
| C | `gcc t1.c -o t1.exe` e `.\t1.exe` | Windows; no Linux, `./t1` |
| Java | `javac T1.java` e `java T1` | a classe pública é `T1` |
| VisuAlg | abrir o `.alg` e F9 | executado em 3.0.7.0 |
| Portugol | abrir no Portugol Studio e executar | executado em 2.7.5 |
| Luso | `luso -n 1 t1.luso` (introdutório), `-n 2`, `-n 3` | os **três níveis** executam; sem `-n`, vale o padrão |

São **oito execuções** por linguagem: T1 (1) + T2 (3, um por ramo) + T3 (1) + T4 (1) + T5 (1) +
T6 (1). No VisuAlg e no Portugol são **sete**: o T6 não é expressável (D72), e o arquivo do
VisuAlg fica em `programas/visualg/nao-expressavel/` como registro do teste.

Compare a saída **linha por linha**. Em T2, registre os três casos.

## 8. Verificar o hash

Cada linha do `contagem.csv` traz o `sha256` do programa medido. Para conferir por fora:

```bash
sha256sum programas/visualg/t4.alg                          # Linux
Get-FileHash programas\visualg\t4.alg -Algorithm SHA256     # Windows
```

O hash é calculado sobre o conteúdo com quebras de linha **LF**. No repositório os programas
estão em LF (`.gitattributes`: `text eol=lf`), então o `Get-FileHash` confere **direto**, sem
conversão. O `contar.py` também normaliza CRLF→LF antes de calcular; por isso, um `Get-FileHash`
num arquivo baixado ou salvo com CRLF **não** confere, mesmo com o conteúdo igual. Se o hash
divergir, o arquivo não é o que foi medido: **não use o número** daquela linha.

## 9. O que o número significa — e o que não significa

O que se mede é a **superfície sintática** que o aluno precisa escrever para resolver a mesma
tarefa.

**Significa:** quantos tokens, linhas e elementos estruturais cada notação exige; como esse
custo varia entre os níveis da Luso e entre as linguagens.

**Não significa:** carga cognitiva, aprendizagem, qualidade do ensino, tempo de execução. São
seis tarefas pequenas — o conjunto não sustenta conclusão sobre programas grandes, e a T6 mede
o custo de **emular** o modelo de objetos, não a equivalência entre classe e registro.

Essa fronteira está declarada na Metodologia (§4.5) e nas ameaças à validade.

## 10. Onde registrar o que se encontrou

**Quem produziu os dados:** `validacao.md`, uma linha por programa — data, `ok` ou a
divergência, e a observação com a medida, o valor conferido e o do script.

**Quem audita:** registre programa, medida, valor encontrado, valor do `contagem.csv` e o que
você fez para chegar ao seu número, e abra uma issue no repositório do trabalho. Divergência
com causa identificada é contribuição, não erro.

## Apêndice — armadilhas

| Situação | O que pode dar errado | Como evitar |
|---|---|---|
| `"http://x"` | o `//` da string ser tratado como comentário | o texto é 1 token |
| `/* ... */` em várias linhas | contar as linhas internas | o bloco não conta |
| `#include <stdio.h>` | contar `stdio.h` como 1 | são 7 tokens; no S2 **não** colapsa |
| `vetor[1..100]` | contar tudo como um | são 3: `1`, `..`, `100` |
| `maior ou igual a` | contar como 1 na principal | são 4; só o S1 usa 1 |
| `>=` / `<=` / `!=` / `++` | contar como dois sinais | operador composto é 1 |
| `c->valor` | contar a seta como dois sinais | 3 na principal; 1 no S2 |
| `int a, b;` | contar 2 em `tipos` | U1 manda 1; a S3 manda 2 |
| `void` / `vazio` | contar como tipo | é ausência de retorno |
| `algoritmo "T1"` | esquecer o container | VisuAlg tem container 1 |
| classe da tarefa | contar como container | é tarefa, não container |
| `for (int i …)` | não contar `i` | conta: é declaração de variável, como em C |
| `int(input())` | contar como declaração de tipo | é chamada de conversão; o Python não declara tipo |
