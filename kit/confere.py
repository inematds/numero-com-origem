#!/usr/bin/env python3
"""confere.py — acha no relatório os números que ninguém sabe de onde vieram.

Uso: python3 kit/confere.py relatorio.md --enderecos enderecos.csv --definicoes definicoes.csv

Ele confere se cada número tem endereço completo e se bate com o valor que uma pessoa anotou do sistema.
Ele NÃO abre o seu sistema e NÃO sabe se o sistema está certo.
Saída: 0 = todos com origem completa; 1 = há número a resolver; 2 = não deu para conferir.
"""
import argparse
import csv
import io
import re
import sys
import unicodedata
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ESCALA = {"mil": 1000, "milhão": 10**6, "milhões": 10**6, "milhao": 10**6, "milhoes": 10**6, "mi": 10**6,
          "bilhão": 10**9, "bilhões": 10**9, "bilhao": 10**9, "bilhoes": 10**9, "bi": 10**9}
DATA = re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{4}\b")
ANO = re.compile(r"(19|20)\d{2}")
NUM = re.compile(r"(?P<sinal>(?<![\w)])[-−]\s?)?(?P<moeda>(?:R|US|A)\$|€)?\s?(?P<sinal2>[-−])?"
                 r"(?P<n>\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)(?![\d])"
                 r"(?:\s?(?P<escala>milhões|milhoes|milhão|milhao|bilhões|bilhoes|bilhão|bilhao|mil|mi|bi)\b)?"
                 r"(?P<pct>\s?%|\s+por cento\b)?", re.I)
CAMPOS = ("medida", "periodo", "sistema", "data", "conta", "valor_no_sistema", "conferido_por")
NOME = {"medida": "medida", "periodo": "período", "sistema": "sistema", "data": "data", "conta": "conta",
        "valor_no_sistema": "valor no sistema", "conferido_por": "quem conferiu"}


class Erro(Exception):
    pass


def chave(t):
    t = unicodedata.normalize("NFD", (t or "").strip().lower())
    return re.sub(r"\s+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))


def numero(m):
    """(unidade, valor, folga do arredondamento escrito)."""
    escala = ESCALA.get((m["escala"] or "").lower(), 1)
    casas = len(m["n"].split(",")[1]) if "," in m["n"] else 0
    v = Decimal(m["n"].replace(".", "").replace(",", ".")) * escala
    if m["sinal"] or m["sinal2"]:
        v = -v
    unidade = "%" if m["pct"] else (m["moeda"] or "").upper()
    return unidade, v, Decimal(escala) / (Decimal(10) ** casas) / 2


def le_numero(t):
    m = NUM.fullmatch((t or "").strip())
    return numero(m) if m else None


def do_relatorio(texto):
    """Lista de (linha, texto, número) e lista do que ficou de fora (datas, anos, numeração)."""
    achados, fora = [], []
    for i, linha in enumerate(texto.splitlines(), 1):
        limpa = linha
        for rx in (re.compile(r"^\s*(?:#+\s*)?\d+(?:\.\d+)*[.)]\s"), DATA):
            for m in rx.finditer(limpa):
                fora.append((i, m[0].strip()))
            limpa = rx.sub(lambda m: "·" * len(m[0]), limpa)
        for m in NUM.finditer(limpa):
            antes = limpa[m.start("n") - 1] if m.start("n") else " "
            if antes.isalpha() or antes in "_.,":        # parte de código ou nome: T3, v1.2
                fora.append((i, m[0].strip()))
                continue
            if ANO.fullmatch(m["n"]) and not (m["moeda"] or m["escala"] or m["pct"]):
                fora.append((i, m[0].strip()))
                continue
            achados.append((i, m[0].strip(), numero(m)))
    return achados, fora


def le_texto(arq):
    b = Path(arq).read_bytes()
    for cod in ("utf-8-sig", "cp1252"):
        try:
            return b.decode(cod)
        except UnicodeDecodeError:
            pass
    raise Erro(f"não consegui ler {arq}. Salve como texto (UTF-8).")


def le_tabela(arq, exigidas):
    t = le_texto(arq)
    sep = ";" if ";" in t.split("\n", 1)[0] else ","
    linhas = list(csv.DictReader(io.StringIO(t), delimiter=sep))
    tem = {chave(c) for c in (linhas[0] if linhas else {}) if c}
    falta = [c for c in exigidas if c not in tem]
    if falta:
        raise Erro(f"{arq}: faltam linhas ou as colunas {', '.join(falta)}.")
    return [{chave(k): (v or "").strip() for k, v in l.items() if k and not isinstance(v, list)} for l in linhas
            if any(isinstance(v, str) and v.strip() for v in l.values())]


def confere(texto, enderecos, definicoes):
    """[(situação, número, linhas, explicação)] — situação 'ORIGEM COMPLETA' ou o problema."""
    achados, fora = do_relatorio(texto)
    defs = defaultdict(list)
    for d in definicoes:
        defs[chave(d["medida"])].append(d)
    reg = defaultdict(list)
    for e in enderecos:
        n = le_numero(e["numero"])
        if not n:
            raise Erro(f"endereços: não entendi o número “{e['numero']}”. Escreva como no relatório, ex.: R$ 12.000,00.")
        reg[n[:2]].append((n, e))
    # a mesma medida, no mesmo período, com dois valores
    vistos = defaultdict(set)
    for e in enderecos:
        v = le_numero(e["valor_no_sistema"])
        if e["medida"] and v:
            vistos[chave(e["medida"]), chave(e["periodo"])].add(v[:2])
    onde, rotulo = defaultdict(list), {}
    for i, t, n in achados:
        onde[n[:2]].append(i)
        rotulo.setdefault(n[:2], (t, n))
    saida = []
    for k, linhas in onde.items():
        t, n = rotulo[k]
        if k not in reg:
            saida.append(("SEM ORIGEM", t, linhas, "nenhum endereço registrado. Descubra de onde veio ou tire do relatório."))
            continue
        for _, e in reg[k]:
            situacao, porque = avalia(n, e, defs, vistos)
            saida.append((situacao, t, linhas, porque))
    sobra = [e["numero"] for k, l in reg.items() if k not in onde for _, e in l]
    return saida, fora, sobra


def avalia(n, e, defs, vistos):
    d = defs.get(chave(e["medida"]), [])
    if e["medida"] and (not d or not d[0]["definicao"]):
        return "SEM DEFINIÇÃO", f"“{e['medida']}” não está definida. Escreva em uma frase o que conta e o que não conta."
    if len(d) > 1:
        return "SEM DEFINIÇÃO", f"“{e['medida']}” aparece {len(d)} vezes nas definições. Deixe uma só."
    if d and not d[0]["sistema_oficial"]:
        return "SEM DEFINIÇÃO", f"“{e['medida']}” não tem sistema oficial escolhido."
    if d and e["sistema"] and chave(e["sistema"]) != chave(d[0]["sistema_oficial"]):
        return "FONTE TROCADA", f"veio de “{e['sistema']}”, mas a fonte oficial de “{e['medida']}” é “{d[0]['sistema_oficial']}”."
    falta = [NOME[c] for c in CAMPOS if not e[c]]
    if falta:
        return "FALTA PREENCHER", "falta: " + ", ".join(falta) + "."
    v = le_numero(e["valor_no_sistema"])
    if not v:
        return "FALTA PREENCHER", f"não entendi o valor no sistema: “{e['valor_no_sistema']}”."
    if v[0] != n[0] or abs(v[1] - n[1]) > n[2]:
        return "NÃO BATE", f"o sistema mostra {e['valor_no_sistema']}."
    if len(vistos[chave(e["medida"]), chave(e["periodo"])]) > 1:
        return "DOIS VALORES", f"“{e['medida']}” em {e['periodo']} tem mais de um valor nos endereços."
    return "ORIGEM COMPLETA", f"{e['medida']}, {e['periodo']} · {e['sistema']}, {e['data']} · {e['conta']} · conferido por {e['conferido_por']}"


def main(a=None):
    p = argparse.ArgumentParser(description="Acha os números do relatório que estão sem origem.")
    p.add_argument("relatorio")
    p.add_argument("--enderecos", required=True)
    p.add_argument("--definicoes", required=True)
    a = p.parse_args(a)
    try:
        saida, fora, sobra = confere(le_texto(a.relatorio), le_tabela(a.enderecos, ("numero", *CAMPOS)),
                                     le_tabela(a.definicoes, ("medida", "definicao", "sistema_oficial")))
    except (Erro, OSError) as e:
        print(f"Não deu para conferir: {e}")
        return 2
    if not saida:
        print("Não deu para conferir: não achei nenhum número no relatório.")
        return 2
    ruins = [s for s in saida if s[0] != "ORIGEM COMPLETA"]
    for s in ruins + [s for s in saida if s[0] == "ORIGEM COMPLETA"]:
        print(f"{'✅' if s[0] == 'ORIGEM COMPLETA' else '❌'} {s[0]}: {s[1]} (linha {', '.join(map(str, s[2]))})\n   {s[3]}")
        if len(s[2]) > 1:
            print("   Aparece mais de uma vez: veja se fala da mesma medida em todas as linhas.")
    if fora:
        print("\nNão conferi (data, ano, numeração ou código): " + ", ".join(f"{t} (linha {i})" for i, t in fora))
    if sobra:
        print("\nTem endereço, mas não aparece no relatório: " + ", ".join(sobra))
    print(f"\n{len(saida) - len(ruins)} com origem completa, {len(ruins)} a resolver.")
    print("Origem completa não garante que o sistema está certo. Número escrito por extenso eu não leio.")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
