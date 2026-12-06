# ========================================================================================
# CONTAGEM DO BENCHMARK - TCC Luso
# ========================================================================================
# Le os programas de `programas/` e o checklist manual (`planilha/checklist.csv`) e produz
# `contagem/contagem.csv` com tokens, linhas, elementos do quadro e o hash de cada arquivo.
#
# As regras estao em `contagem/regras.md`; a conferencia manual, em `GUIA-CONFERENCIA.md`.
#
# Uso:
#   python contar.py            # grava contagem.csv (avisa se o checklist estiver em branco)
#   python contar.py --check    # so confere; nao grava nada
#   python contar.py --strict   # exige o checklist completo
# ========================================================================================

import csv
import hashlib
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent          # .../benchmark
PROGRAMAS = BASE / "programas"
CHECKLIST = BASE / "planilha" / "checklist.csv"
SAIDA = BASE / "contagem" / "contagem.csv"

# ---------------------------------------------------------------------------------------
# Configuracao por linguagem
# ---------------------------------------------------------------------------------------
LINGUAGENS = {
    "Luso":     {"dir": "luso",     "ext": ".luso", "linha": ["//"], "bloco": [],           "aspas": ['"']},
    "Python":   {"dir": "python",   "ext": ".py",   "linha": ["#"],  "bloco": [],           "aspas": ['"', "'"]},
    "VisuAlg":  {"dir": "visualg",  "ext": ".alg",  "linha": ["//"], "bloco": [],           "aspas": ['"']},
    "Portugol": {"dir": "portugol", "ext": ".por",  "linha": ["//"], "bloco": [("/*", "*/")], "aspas": ['"']},
    "C":        {"dir": "c",        "ext": ".c",    "linha": ["//"], "bloco": [("/*", "*/")], "aspas": ['"', "'"]},
    "Java":     {"dir": "java",     "ext": ".java", "linha": ["//"], "bloco": [("/*", "*/")], "aspas": ['"', "'"]},
}

OPERADORES = [
    "<<=", ">>=", "++", "--", "->", "<-", ">=", "<=", "==", "!=", "<>",
    "&&", "||", "+=", "-=", "*=", "/=", "%=", "::", "..",
]
PONTUACAO = set("+-*/%<>=!&|^~?:;,.()[]{}")

# Operadores textuais da Luso (S1: o conjunto vale um token)
TEXTUAIS = [
    ["maior", "ou", "igual", "a"],
    ["menor", "ou", "igual", "a"],
    ["maior", "que"],
    ["menor", "que"],
    ["diferente", "de"],
    ["igual", "a"],
]

COLUNAS = [
    "linguagem", "nivel", "tarefa", "arquivo", "tokens", "tokens_s1", "tokens_s2",
    "tokens_s1s2",
    "linhas", "container", "entrada", "tipos", "tipos_variavel", "blocos", "imports",
    "estruturais", "estruturais_s3", "sha256", "observacao",
]

CAMPOS_ELEMENTOS = ["container", "entrada", "tipos", "tipos_variavel", "blocos", "imports"]


# ---------------------------------------------------------------------------------------
# Leitura: remove comentarios preservando strings e quebras de linha
# ---------------------------------------------------------------------------------------
def remover_comentarios(texto, cfg):
    saida = []
    i, n = 0, len(texto)
    aspas = cfg["aspas"]
    while i < n:
        c = texto[i]

        # string
        if c in aspas:
            saida.append(c)
            i += 1
            while i < n:
                ch = texto[i]
                saida.append(ch)
                if ch == "\\" and i + 1 < n:
                    saida.append(texto[i + 1])
                    i += 2
                    continue
                i += 1
                if ch == c:
                    break
            continue

        # comentario de bloco
        achou = False
        for abre, fecha in cfg["bloco"]:
            if texto.startswith(abre, i):
                fim = texto.find(fecha, i + len(abre))
                trecho = texto[i:fim + len(fecha)] if fim != -1 else texto[i:]
                saida.append("".join("\n" if ch == "\n" else " " for ch in trecho))
                i += len(trecho)
                achou = True
                break
        if achou:
            continue

        # comentario de linha
        for marca in cfg["linha"]:
            if texto.startswith(marca, i):
                fim = texto.find("\n", i)
                fim = n if fim == -1 else fim
                saida.append(" " * (fim - i))
                i = fim
                achou = True
                break
        if achou:
            continue

        saida.append(c)
        i += 1

    return "".join(saida)


# ---------------------------------------------------------------------------------------
# Tokenizacao
# ---------------------------------------------------------------------------------------
def tokenizar(texto, cfg):
    tokens = []
    i, n = 0, len(texto)
    while i < n:
        c = texto[i]

        if c.isspace():
            i += 1
            continue

        # string
        if c in cfg["aspas"]:
            j = i + 1
            while j < n:
                if texto[j] == "\\":
                    j += 2
                    continue
                if texto[j] == c:
                    j += 1
                    break
                j += 1
            tokens.append(texto[i:j])
            i = j
            continue

        # numero
        if c.isdigit():
            j = i
            while j < n and texto[j].isdigit():
                j += 1
            # Um unico ponto, e so quando seguido de digito (7.5). O intervalo
            # do vetor ("1..100") fica como 1, .. e 100, porque `..` e operador.
            if j + 1 < n and texto[j] == "." and texto[j + 1].isdigit():
                j += 1
                while j < n and texto[j].isdigit():
                    j += 1
            tokens.append(texto[i:j])
            i = j
            continue

        # identificador
        if c.isalpha() or c == "_":
            j = i
            while j < n and (texto[j].isalnum() or texto[j] == "_"):
                j += 1
            tokens.append(texto[i:j])
            i = j
            continue

        # operadores de varios caracteres
        op = next((o for o in OPERADORES if texto.startswith(o, i)), None)
        if op:
            tokens.append(op)
            i += len(op)
            continue

        if c in PONTUACAO:
            tokens.append(c)
            i += 1
            continue

        # qualquer outro caractere conta como token (nao deve ocorrer)
        tokens.append(c)
        i += 1

    return tokens


# ---------------------------------------------------------------------------------------
# Sensibilidades
# ---------------------------------------------------------------------------------------
def colapsar(tokens, sequencias):
    """Troca cada ocorrencia de uma sequencia de tokens por um unico token."""
    saida = []
    i = 0
    while i < len(tokens):
        casou = False
        for seq in sequencias:
            if tokens[i:i + len(seq)] == seq:
                saida.append(" ".join(seq))
                i += len(seq)
                casou = True
                break
        if not casou:
            saida.append(tokens[i])
            i += 1
    return saida


def sensibilidade_textual(tokens):
    return colapsar(tokens, TEXTUAIS)


def sensibilidade_qualificado(tokens):
    """Nome qualificado (acesso a membro: a.b ou a->b) vale um token."""
    separadores = {".", "->"}
    saida = []
    i = 0
    while i < len(tokens):
        if (i + 2 < len(tokens) and tokens[i].isidentifier()
                and tokens[i + 1] in separadores and tokens[i + 2].isidentifier()):
            j = i
            while (j + 2 < len(tokens) and tokens[j].isidentifier()
                   and tokens[j + 1] in separadores and tokens[j + 2].isidentifier()):
                j += 2
            saida.append("".join(tokens[i:j + 1]))
            i = j + 1
        else:
            saida.append(tokens[i])
            i += 1
    return saida


# ---------------------------------------------------------------------------------------
# Linhas e imports
# ---------------------------------------------------------------------------------------
def contar_linhas(sem_comentario):
    return sum(1 for linha in sem_comentario.splitlines() if linha.strip())


def contar_imports(lingua, sem_comentario):
    if lingua == "C":
        return sum(1 for l in sem_comentario.splitlines() if l.strip().startswith("#include"))
    if lingua == "Java":
        return sum(1 for l in sem_comentario.splitlines() if re.match(r"\s*import\s", l))
    if lingua == "Portugol":
        return sum(1 for l in sem_comentario.splitlines() if re.match(r"\s*importa\s", l))
    return 0


# ---------------------------------------------------------------------------------------
# Coleta dos programas
# ---------------------------------------------------------------------------------------
def arquivos():
    itens = []
    for lingua, cfg in LINGUAGENS.items():
        pasta = PROGRAMAS / cfg["dir"]
        if lingua == "Luso":
            for nivel in ("1", "2", "3"):
                for arq in sorted((pasta / ("nivel" + nivel)).glob("*" + cfg["ext"])):
                    itens.append((lingua, nivel, arq))
        else:
            for arq in sorted(pasta.glob("*" + cfg["ext"])):
                itens.append((lingua, "unico", arq))
    return itens


def tarefa_do_nome(arq):
    m = re.match(r"[tT](\d)", arq.stem)
    if not m:
        raise ValueError("nome de arquivo sem tarefa: " + arq.name)
    return "T" + m.group(1)


# ---------------------------------------------------------------------------------------
# Checklist
# ---------------------------------------------------------------------------------------
def ler_checklist():
    with open(CHECKLIST, encoding="utf-8", newline="") as h:
        linhas = list(csv.DictReader(h))
    return {(l["linguagem"], l["nivel"], l["tarefa"]): l for l in linhas}


def inteiro_ou_vazio(valor):
    texto = (valor or "").strip()
    if texto == "":
        return None
    return int(texto)


# ---------------------------------------------------------------------------------------
# Principal
# ---------------------------------------------------------------------------------------
def main():
    args = sys.argv[1:]
    conferir = "--check" in args
    estrito = "--strict" in args

    checklist = ler_checklist()
    itens = arquivos()
    problemas = []

    if len(itens) != len(checklist):
        problemas.append("programas (%d) e checklist (%d) tem tamanhos diferentes"
                         % (len(itens), len(checklist)))

    linhas_saida = []
    vistos = set()

    for lingua, nivel, arq in itens:
        tarefa = tarefa_do_nome(arq)
        chave = (lingua, nivel, tarefa)
        vistos.add(chave)

        if chave not in checklist:
            problemas.append("sem linha no checklist: %s" % (chave,))
            continue

        texto = arq.read_text(encoding="utf-8")
        cfg = LINGUAGENS[lingua]
        sem_comentario = remover_comentarios(texto, cfg)
        por_linha = [tokenizar(linha, cfg) for linha in sem_comentario.splitlines()]
        tokens = [t for linha in por_linha for t in linha]

        s1 = sensibilidade_textual(tokens)

        # S2: acesso a membro vale um. A linha de diretiva (#include) fica de fora:
        # o ponto ali separa nome e extensao de arquivo, nao membro.
        s2 = []
        for linha_crua, linha_tokens in zip(sem_comentario.splitlines(), por_linha):
            if linha_crua.lstrip().startswith("#"):
                s2.extend(linha_tokens)
            else:
                s2.extend(sensibilidade_qualificado(linha_tokens))

        # S1+S2: as duas sensibilidades juntas. A S1 colapsa o operador textual e a S2
        # colapsa o nome qualificado; a linha de diretiva (#include) fica fora da S2,
        # como na variante isolada. Sem esta coluna, comparar S1 com S2 mistura duas
        # regras diferentes (a S2 nao aplica a S1).
        s1s2 = []
        for linha_crua, linha_tokens in zip(sem_comentario.splitlines(), por_linha):
            linha_s1 = sensibilidade_textual(linha_tokens)
            if linha_crua.lstrip().startswith("#"):
                s1s2.extend(linha_s1)
            else:
                s1s2.extend(sensibilidade_qualificado(linha_s1))

        linha = {
            "linguagem": lingua,
            "nivel": nivel,
            "tarefa": tarefa,
            "arquivo": str(arq.relative_to(BASE)).replace("\\", "/"),
            "tokens": len(tokens),
            "tokens_s1": len(s1),
            "tokens_s2": len(s2),
            "tokens_s1s2": len(s1s2),
            "linhas": contar_linhas(sem_comentario),
            "imports_script": contar_imports(lingua, sem_comentario),
            "sha256": hashlib.sha256(arq.read_bytes().replace(b"\r\n", b"\n")).hexdigest(),
            "observacao": "",
        }

        c = checklist[chave]
        completo = True
        for campo in CAMPOS_ELEMENTOS:
            valor = inteiro_ou_vazio(c.get(campo))
            linha[campo] = valor
            if valor is None:
                completo = False

        if linha["imports"] is not None and linha["imports"] != linha["imports_script"]:
            problemas.append("%s: imports no checklist (%s) != %s no codigo"
                             % (chave, linha["imports"], linha["imports_script"]))

        if completo:
            est = (linha["container"] + linha["entrada"] + linha["tipos"]
                   + linha["blocos"] + linha["imports"])
            est_s3 = (linha["container"] + linha["entrada"] + linha["tipos_variavel"]
                      + linha["blocos"] + linha["imports"])
            linha["estruturais"] = est
            linha["estruturais_s3"] = est_s3
        else:
            linha["estruturais"] = None
            linha["estruturais_s3"] = None
            if estrito:
                problemas.append("%s: checklist incompleto" % (chave,))

        linha["observacao"] = (c.get("observacao") or "").strip()
        linhas_saida.append(linha)

    faltando = set(checklist) - vistos
    for chave in sorted(faltando):
        problemas.append("linha do checklist sem programa: %s" % (chave,))

    linhas_saida.sort(key=lambda l: (l["linguagem"], l["nivel"], l["tarefa"]))

    print("programas: %d | linhas no checklist: %d" % (len(itens), len(checklist)))
    if problemas:
        print("\nPROBLEMAS (%d):" % len(problemas))
        for p in problemas:
            print("  - " + p)
    else:
        print("nenhum problema de consistencia.")

    # resumo rapido de tokens/linhas por linguagem
    print("\ntokens por programa (linguagem: min..max | linhas min..max)")
    for lingua in LINGUAGENS:
        grupo = [l for l in linhas_saida if l["linguagem"] == lingua]
        if grupo:
            t = [l["tokens"] for l in grupo]
            li = [l["linhas"] for l in grupo]
            print("  %-9s %2d programas  tokens %2d..%-3d  linhas %d..%d"
                  % (lingua, len(grupo), min(t), max(t), min(li), max(li)))

    if conferir:
        print("\n--check: nada foi gravado.")
        return 1 if problemas else 0

    with open(SAIDA, "w", encoding="utf-8", newline="") as h:
        escritor = csv.DictWriter(h, fieldnames=COLUNAS, extrasaction="ignore",
                              lineterminator="\n")
        escritor.writeheader()
        for linha in linhas_saida:
            escritor.writerow({k: ("" if linha.get(k) is None else linha.get(k))
                               for k in COLUNAS})

    print("\ngravado: %s" % SAIDA.relative_to(BASE.parent))
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
