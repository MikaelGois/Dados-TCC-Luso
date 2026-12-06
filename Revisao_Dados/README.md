# Dados e análise da revisão sistemática

Notebook que reproduz as contagens e as figuras da revisão sistemática do TCC e alimenta o
protocolo e a análise de qualidade do capítulo 3.

## O que ele reproduz

| Etapa | Valor | Origem |
|---|---|---|
| Registros identificados | 473 (ACM 28, IEEE 24, Scopus 421) | registros de busca de cada base — **entrada**, não recalculável aqui |
| Removidos pelo filtro de metadados | 172 | idem |
| Registros triados | 301 | `dados/triagem.csv` |
| Duplicatas removidas | 30 | linhas marcadas como duplicadas **e** excluídas |
| Registros avaliados na íntegra | 271 | 301 − 30 |
| Excluídos pelos critérios | 255 | `Status = Excluído`, descontadas as duplicatas |
| Estudos incluídos | 16 | `Status = Incluído` |

A Scopus é um indexador e pode repetir o mesmo trabalho várias vezes. A planilha marca **37**
registros como duplicados, e não 30: 30 foram removidos e as sete linhas excedentes são as
cópias que permaneceram no conjunto de estudos, uma de cada par. O notebook faz essa distinção
explicitamente e verifica o fechamento com `assert` (301 − 30 − 255 = 16).

### A coluna `Duplicado`

A coluna marca a linha que **tem cópia** em outra base, não a linha removida. Dos 301 triados:

- **37** linhas marcadas;
- **30** removidas (o outro lado dos pares);
- **7** mantidas (as cópias que entraram nos 16 incluídos).

A distribuição é: 7 pares com 1 incluído + 1 excluído (14 marcadas, 7 removidas, 7 mantidas),
10 pares com os dois excluídos (20 marcadas, 20 removidas) e 1 trio com os três excluídos
(3 marcadas, 3 removidas). O fechamento é 301 − 30 = 271; 271 − 255 = 16.

Os totais de 473 e 172 são as contagens informadas pelas bases antes dos filtros e ficam como
constantes declaradas no notebook. O que foi exportado são os **301** registros que restaram
depois dos filtros aplicados nas próprias bases; as exportações estão em
`bib/` (`ACM.bib` 9, `IEEE.bib` 13,
`Scopus.bib` 279, de 3 e 5 de julho de 2026) e coincidem com as 301 linhas de
`dados/triagem.csv`.

## Como rodar

```
pip install pandas matplotlib seaborn
```

Depois, execute as células em ordem (Jupyter, VS Code ou Google Colab). O notebook lê os
arquivos da pasta `dados/` e grava quatro figuras em PNG no diretório atual:

- `fluxograma_prisma.png` — fluxo de identificação e seleção;
- `figura1_tendencia_anos.png` — distribuição por ano;
- `figura3_qa_bar_plot.png` — risco de viés por critério (QA1–QA8);
- `figura4_qa_traffic_light.png` — matriz de risco por estudo.

As figuras do TCC não são estas: no documento, o fluxo PRISMA e os dois gráficos de qualidade
são gerados em TikZ/PGFPlots, dentro do próprio LaTeX, para que os números fiquem no texto e
acompanhem qualquer correção.

## Protocolo

O protocolo final é o do TCC, capítulo 3.1. A planilha `Revisao Mikael.ods` é o registro de
trabalho; onde houver diferença, vale o TCC. As abas `PICOC`, `Questões` e `Critérios` foram
alinhadas ao texto final em 06/12/2026, e a string Scopus foi ajustada para 2021–2026
(`PUBYEAR < 2027`), compatível com os 2026 da triagem. A aba `String` traz as strings completas
por base; o Quadro 2 do TCC é a forma-base.

## Arquivos

- `dados/triagem.csv` — 301 registros, com base, status e critério de exclusão;
- `dados/extracao.csv` — 16 estudos, com desenho, público, resultados e limitações;
- `dados/qualidade.csv` — notas de 0 a 1 nos oito critérios, com justificativa e trecho;
- `Revisão_sistemática.ipynb` — notebook que reproduz as contagens e as figuras;
- `Revisao Mikael.ods` — planilha original, com as fórmulas;
- `bib/ACM.bib`, `bib/IEEE.bib`, `bib/Scopus.bib` — exportações das buscas (301 registros);
- `fluxograma_prisma.png`, `figura1_tendencia_anos.png`, `figura3_qa_bar_plot.png` e
  `figura4_qa_traffic_light.png` — figuras geradas pelo notebook.

Os PDFs dos artigos não são redistribuídos; os `.bib` são os registros de busca.

Fonte: planilha `Revisao Mikael.ods` (aba por aba), exportada para CSV. A planilha `.ods`
contém as fórmulas originais. O `extracao.csv` foi regravado com as 17 colunas do cabeçalho;
a exportação original trazia dez colunas vazias no fim, que faziam o pandas deslocar os campos.
