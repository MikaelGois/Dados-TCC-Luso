# Dados e instrumentos do TCC — Luso

Repositório de dados do Trabalho de Conclusão de Curso **“Uma linguagem de programação
educacional em português com níveis gramaticais”**, de **Mikael dos Santos Gois**, apresentado
ao Bacharelado em Ciência da Computação do Instituto Federal de Sergipe (IFS), Campus Itabaiana,
em 2026.

O repositório reúne o benchmark de custo sintático e os dados da revisão sistemática. O texto da
monografia descreve os dois conjuntos; aqui ficam os arquivos que permitem refazer a medição e
conferir os números.

## Estrutura

```
benchmark/
  programas/           42 programas (Luso, Python, VisuAlg, Portugol, C e Java)
  contagem/
    contagem.csv       medidas e sha256 de cada programa
    contar.py          programa de contagem
    regras.md          regra de contagem
    GUIA-CONFERENCIA.md
    validacao.md       registro da conferência manual
  planilha/
    checklist.csv      checklist manual dos elementos estruturais
    entradas.md        entradas e saídas esperadas
  tarefas.md           os seis enunciados
  README.md            detalhes do benchmark

Revisao_Dados/
  dados/
    triagem.csv        301 registros triados
    extracao.csv       16 estudos extraídos
    qualidade.csv      16 estudos avaliados em oito critérios
  bib/                 ACM.bib, IEEE.bib, Scopus.bib (301 registros)
  Revisão_sistemática.ipynb
  Revisao Mikael.ods   planilha original, com as fórmulas
  figura1_tendencia_anos.png
  figura3_qa_bar_plot.png
  figura4_qa_traffic_light.png
  fluxograma_prisma.png
  README.md            detalhes da revisão
```

## Como reproduzir

### Benchmark

O `contar.py` lê `benchmark/programas/`, o `benchmark/planilha/checklist.csv` e grava
`benchmark/contagem/contagem.csv`. Requer apenas a biblioteca padrão do Python.

```
cd benchmark/contagem
python contar.py
```

O `contagem.csv` tem 42 linhas, uma por programa, com `tokens`, `tokens_s1`, `tokens_s2`,
`tokens_s1s2`, `linhas`, `estruturais`, `estruturais_s3` e o `sha256` de cada arquivo. A regra
está em `benchmark/contagem/regras.md`; a conferência manual, em
`benchmark/contagem/GUIA-CONFERENCIA.md` e `validacao.md`.

### Revisão sistemática

```
cd Revisao_Dados
pip install pandas matplotlib seaborn
jupyter notebook Revisão_sistemática.ipynb
```

O notebook lê `dados/triagem.csv`, `dados/extracao.csv` e `dados/qualidade.csv`, confere o
fechamento 301 − 30 − 255 = 16 e gera as quatro figuras. Os PDFs dos artigos não são
redistribuídos; os `.bib` são os registros das buscas.

## Números

- **42 programas** no benchmark, com **42 linhas** no `contagem.csv`.
- **301** registros triados, **30** duplicatas removidas, **271** avaliados na íntegra,
  **255** excluídos pelos critérios e **16** incluídos.
- **8** estudos vieram da flexibilização (7 de educação básica e 1 com corpo em espanhol).
- Qualidade: **8** estudos com nota ≥ 5,5 e **8** abaixo; as três menores notas são 0, 1 e 1.

A coluna `Duplicado` da triagem marca a linha que tem cópia em outra base, não a linha removida:
são **37** marcadas, **30** removidas e **7** mantidas (as cópias que entraram nos 16). O
detalhamento está em `Revisao_Dados/README.md`.

## Checksums e quebras de linha

Cada linha do `contagem.csv` traz o `sha256` do programa medido. Os programas estão em LF, como
registra o `.gitattributes`; o hash pode ser conferido direto:

```
sha256sum programas/visualg/t4.alg                          # Linux
Get-FileHash programas\visualg\t4.alg -Algorithm SHA256     # Windows
```

O `contar.py` normaliza CRLF para LF antes de calcular, então o hash confere em qualquer sistema.

## Licença

Os dados e o código deste repositório estão sob a licença **MIT** (veja `LICENSE`). O texto da
monografia está sob **CC BY-SA 4.0**. Os registros bibliográficos dos `.bib` mantêm os direitos
dos respectivos editores; os PDFs dos artigos não são redistribuídos.

## Repositórios relacionados

- Código do Luso: https://github.com/MikaelGois/Luso — o acesso está restrito até a conclusão do
  registro.
