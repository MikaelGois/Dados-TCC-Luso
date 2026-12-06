# Benchmark de custo sintático

Dados e instrumentos da avaliação do TCC. O que está aqui é o que o documento cita; o
resto fica neste repositório e é referenciado pelo capítulo de resultados.

## Estrutura

```
benchmark/
  programas/
    luso/nivel1|nivel2|nivel3/   .luso
    python/                      .py
    visualg/                     .alg
    portugol/                    .por
    c/                           .c
    java/                        .java
  contagem/
    contagem.csv                 medidas e sha256 de cada programa
    contar.py                    programa de contagem
    regras.md                    regra de contagem
    GUIA-CONFERENCIA.md          passo a passo da conferência
    validacao.md                 registro da conferência manual
  planilha/
    checklist.csv                checklist manual dos elementos estruturais
    entradas.md                  entradas e saídas esperadas de cada tarefa
  tarefas.md                     os seis enunciados, sem referência a linguagem
```

O diretório `contagem/` reúne `contar.py`, `regras.md`, `contagem.csv`, `GUIA-CONFERENCIA.md` e
`validacao.md`.

## Estado

| Linguagem | Programas | Verificação |
|---|---|---|
| Luso nível 1 | T1–T3 (3) | **executados** com `-n 1` — aceite de 24/11 |
| Luso nível 2 | T1–T5 (5) | **executados** com `-n 2` — aceite de 24/11 |
| Luso nível 3 | T1–T6 (6) | **executados** com `-n 3` — T6 imprime 1, 2, 10 |
| Python | T1–T6 (6) | **executados** — 8 de 8 casos conferem |
| C | T1–T6 (6) | **compilados e executados** — 8 de 8 conferem |
| Java | T1–T6 (6) | **compilados e executados** — 8 de 8 conferem |
| VisuAlg | T1–T5 (5) | **executados** em 3.0.7.0 — **7 de 7** casos possíveis (T1, T2×3, T3, T4, T5); o T6 não é expressável (registro não é aceito como parâmetro) |
| Portugol Studio | T1–T5 (5) | **executados** em 2.7.5 — **7 de 7** casos possíveis; o T6 não existe (sem classe nem registro) |

São **42 programas**: o T6 do VisuAlg e o do Portugol não são expressáveis (D72) e ficaram fora
do conjunto. Os casos de
teste são os de `planilha/entradas.md`: oito execuções (T2 roda três vezes, uma por ramo).

Cada programa Java se chama `T1.java` … `T6.java` e declara `public class T1` … `T6`, porque
o compilador exige que o nome do arquivo coincida com o da classe pública. Compila-se com
`javac T1.java` e executa-se com `java T1`.

## Onde cada tarefa se aplica

| Tarefa | Luso 1 | Luso 2 | Luso 3 | VisuAlg | Portugol |
|---|---|---|---|---|---|
| T4 (vetor) | não | sim | sim | sim | sim |
| T5 (função) | não | sim | sim | sim | sim |
| T6 (classe ou registro) | não | não | sim | **não** (registro não é parâmetro) | **não** |

O Portugol Studio não tem classe nem registro: T6 só se escreveria com variáveis soltas ou
vetores paralelos, que produzem a saída mas não modelam a operação — por isso T6 não foi
escrita nele. O VisuAlg tem registro, mas não aceita registro como tipo de parâmetro: o T6 foi
escrito com registro e subprogramas e a ferramenta devolveu, em 22/11, "O tipo de dados
'TCONTADOR' não foi reconhecido", tanto por valor quanto por referência. A ausência nas duas é
da linguagem; o arquivo do VisuAlg fica em `programas/visualg/nao-expressavel/` como registro
do teste. Nenhuma das duas autoriza dizer que uma ferramenta é superior à outra: o que a
comparação delimita é o que cada modelo permite expressar.

## Diferenças que a medição capta

**T1 em VisuAlg** usa `mod` (palavra) onde as demais usam `%` — diferença de léxico que a
contagem registra, não escolha de estilo.

**T2 em Java** precisa de `useLocale(Locale.US)`. O motivo é que o Java segue a localidade
da máquina e, em pt-BR, o `Scanner` espera vírgula decimal; a entrada `7.5` falha sem a
linha. A Luso tem o problema oposto: adota o ponto, herdado do Python, e não segue a
convenção brasileira. É **um problema de localização dos dois lados**, registrado no
capítulo de resultados como lacuna da Luso — não como vantagem de nenhuma das duas.

## Três diferenças de implementação, declaradas

**Vetor fixo no C.** `t4.c` declara `int valores[100]`, porque C não tem lista de tamanho
dinâmico na biblioteca padrão. O programa vale para `n` até 100; acima disso o
comportamento não é o da tarefa. As demais linguagens não têm esse limite, e a diferença
não afeta a contagem — afeta o alcance do programa.

**Índice no Portugol Studio.** `t4.por` foi escrito com índice 0, como a Luso; o VisuAlg usa
índice 1. Os dois programas rodaram na versão usada na disciplina, cada um com a convenção da
sua ferramenta.

**Registro no VisuAlg.** `t6.alg` (em `nao-expressavel/`) declara `TContador = registro` e usa
parâmetros `var`, o que corresponderia ao `struct` e às funções com ponteiro do T6 em C.
Testado em 3.0.7.0: a ferramenta aceita registro como variável, mas não como tipo de
parâmetro — o mesmo erro aparece com passagem por valor. Por isso o T6 não entra na comparação
(D72).

## Validação do instrumento

As seis tarefas foram testadas contra a linguagem **antes** da medição. Uma não passou: T1
pedia o quociente da divisão, e a divisão real imprime resultados com precisão diferente em
cada linguagem, o que quebra a exigência de saída idêntica. A tarefa passou a pedir o resto,
e os programas foram escritos depois do ajuste.

## Regra de contagem

Vale o que está na Metodologia (seção 4.5). A medida tem três contagens: a de **tokens**, a de
**linhas** (SLOC) e a de **elementos do quadro**.

- conta-se cada unidade lexical que o aluno digita — identificador, literal, operador ou
  sinal —, uma vez cada; o operador textual de várias palavras vale um por palavra
  (`maior ou igual a` = 4, `>=` = 1);
- o ponto de um nome qualificado é sinal (`c1.incrementar` = 3, `java.util.Scanner` = 5);
- comentários não contam;
- conta-se apenas o código escrito pelo aluno, nunca o que a normalização insere;
- **linhas**: a linha física que não seja comentário nem linha em branco, com um comando por
  linha e chaves em linha própria;
- **elementos do quadro**: container, entrada, declarações de tipo, blocos do quadro e imports, cada
  um uma vez; a tarefa (classes, funções e estruturas de controle) não entra.

A sensibilidade **não é uma quarta medida**: é a contagem de tokens refeita com outra regra —
operador textual = 1 (obrigatória) e, se der tempo, nome qualificado = 1. Serve para testar
se a ordenação entre as linguagens depende da regra.

Os detalhes por extenso estão em `contagem/regras.md`.

## Publicação

Os arquivos deste diretório são publicados no repositório dos dados
(`github.com/MikaelGois/Dados-TCC-Luso`), junto com o notebook da revisão sistemática, e citados no
Apêndice B do TCC.
