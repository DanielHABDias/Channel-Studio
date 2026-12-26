#!/usr/bin/env python3
"""Compara um vídeo com os anteriores do canal e aponta repetição e marcas de texto de IA.

Uso: python3 variedade.py <pasta-do-projeto> [pastas dos anteriores, até 5]
Lê resumo.json com falas e beats, ou project.json local compatível. Não julga gosto: cada achado diz onde está e o que mudar.
"""
import json
import re
import statistics as st
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

MARCAS = {
    "contraste pronto (não é X, é Y)": r"\bnão (é|foi|era|se trata)( só| apenas)?\b[^.!?]{3,60}[,;.] ?(é|foi|era|mas sim|se trata)\b",
    "fecho vazio": r"\b(isso muda tudo|e é aí que tudo muda|isso diz muito sobre|é isso que torna|e foi aí que tudo)\b",
    "aforismo solene": r"\b(no fundo|no fim das contas|o verdadeiro (custo|vilão|poder|herói) (é|era|não))\b",
    "locução de trailer": r"\b(prepare-se|imagine um mundo|o que você vai ver|mergulh\w+ (em|no|na|fundo)|uma jornada)\b",
    "muleta": r"\b(repara (só|nisso|bem)|pensa nisso|olha só isso)\b",
}
PALAVRA = re.compile(r"[\wÀ-ÿ]+")


def ler(pasta):
    resumo = Path(pasta) / "resumo.json"
    if resumo.is_file():
        v = json.loads(resumo.read_text("utf-8"))
        return {"id": v["id"], "tipo": v["tipo"], "falas": [(str(i), fala) for i, fala in enumerate(v["falas"])], "beats": v["beats"]}
    p = json.loads((Path(pasta) / "project.json").read_text("utf-8"))
    roteiro = ((p.get("creative") or {}).get("script") or {}).get("chapters") or []
    falas = [(b["id"], b.get("text", "")) for c in roteiro for b in c.get("blocks", []) if b.get("type") == "narration" and b.get("text", "").strip()]
    beats = (p.get("motion") or {}).get("beats") or []
    return {"id": p.get("productionId") or p.get("title") or str(pasta), "tipo": p.get("type"), "falas": falas, "beats": beats}


def frases(falas):
    return [f.strip() for _, t in falas for f in re.split(r"(?<=[.!?…])\s+", t) if len(PALAVRA.findall(f)) > 1]


def trechos(falas, n=6):
    out = set()
    for _, t in falas:
        p = [x.lower() for x in PALAVRA.findall(t)]
        out |= {" ".join(p[i:i + n]) for i in range(len(p) - n + 1)}
    return out


def fatia(valores):
    total = len(valores)
    return {k: v / total for k, v in Counter(valores).items()} if total else {}


def semelhanca(a, b):
    return sum(min(a.get(k, 0), b.get(k, 0)) for k in set(a) | set(b))


def do_video(v):
    out = []
    for nome, padrao in MARCAS.items():
        for bid, texto in v["falas"]:
            for m in re.finditer(padrao, texto, re.I):
                out.append(("texto", f"{nome}: \"{m[0][:80]}\" (bloco {bid})"))
    tam = [len(PALAVRA.findall(f)) for f in frases(v["falas"])]
    if len(tam) >= 15 and st.pstdev(tam) / st.mean(tam) < .38:
        out.append(("texto", f"frases quase do mesmo tamanho (média {st.mean(tam):.0f} palavras): misturar curta e longa"))
    inicios = Counter(" ".join(PALAVRA.findall(t.lower())[:2]) for _, t in v["falas"])
    for k, n in inicios.items():
        if n >= 4 and n / len(v["falas"]) > .15:
            out.append(("texto", f"{n} blocos começam com \"{k}\""))
    b = v["beats"]
    if len(b) >= 12:
        dur = [x["duration"] for x in b]
        if st.pstdev(dur) / st.mean(dur) < .35:
            out.append(("ritmo", f"beats quase iguais (média {st.mean(dur):.1f} s): falta trecho rápido e plano que respira"))
        seguidos = maior = 1
        for x, y in zip(b, b[1:]):
            seguidos = seguidos + 1 if x["scene"] == y["scene"] and not (y.get("props") or {}).get("cheia") else 1
            maior = max(maior, seguidos)
        if maior >= 5:
            out.append(("cena", f"{maior} beats seguidos com o mesmo tipo de cena"))
        tr = fatia([x.get("transicao", "fluida") for x in b[1:]])
        k, f = max(tr.items(), key=lambda i: i[1])
        if f > .85 and k != "corte":
            out.append(("transição", f"{f:.0%} das passagens são \"{k}\""))
        som = Counter(s["name"] for x in b for s in x.get("sfx") or [])
        total = sum(som.values())
        if total >= 10 and som.most_common(1)[0][1] / total > .4:
            out.append(("som", f"\"{som.most_common(1)[0][0]}\" é {som.most_common(1)[0][1] / total:.0%} dos efeitos"))
        midias = Counter(str((x.get("props") or {}).get("midia")) for x in b if (x.get("props") or {}).get("midia"))
        for m, n in midias.items():
            if n >= 5:
                out.append(("imagem", f"{m} aparece em {n} beats"))
        sem = [x["id"] for x in b if x["scene"] == "evidencia" and not (x.get("props") or {}).get("midia")]
        if sem:
            out.append(("imagem", f"evidência sem mídia: {', '.join(sem[:6])}"))
    return out


def contra(v, a):
    out = []
    comuns = sorted(trechos(v["falas"]) & trechos(a["falas"]))
    if comuns:
        out.append(("texto", f"{len(comuns)} trecho(s) de 6 palavras iguais, ex.: \"{comuns[0]}\""))
    f1, f2 = frases(v["falas"])[:2], frases(a["falas"])[:2]
    if f1 and f2 and SequenceMatcher(None, " ".join(f1).lower(), " ".join(f2).lower()).ratio() > .6:
        out.append(("abertura", "as duas primeiras frases têm a mesma construção"))
    b1, b2 = [x["scene"] for x in v["beats"]], [x["scene"] for x in a["beats"]]
    if len(b1) >= 6 and len(b2) >= 6:
        if b1[:5] == b2[:5]:
            out.append(("abertura", f"mesmas 5 primeiras cenas: {' → '.join(b1[:5])}"))
        if (s := semelhanca(fatia(b1), fatia(b2))) > .9:
            out.append(("cena", f"mistura de cenas {s:.0%} igual"))
        caixas = lambda p: [e.get("preset") for x in p["beats"] for e in x.get("extras") or [] if e.get("tipo") == "caixinha"]
        if len(caixas(v)) >= 3 and caixas(v) == caixas(a):
            out.append(("caixinha", "mesma sequência de caixinhas"))
    return out


def main(args):
    if not args:
        print(__doc__)
        return 2
    v = ler(args[0])
    anteriores = [a for a in map(ler, args[1:6]) if a["tipo"] == v["tipo"]]
    print(f"# {v['id']}: {len(v['falas'])} falas, {len(v['beats'])} beats")
    achados = do_video(v)
    for area, texto in achados:
        print(f"- [{area}] {texto}")
    repetido = Counter()
    for a in anteriores:
        for area, texto in contra(v, a):
            repetido[area] += 1
            print(f"- [{area}] igual a {a['id']}: {texto}")
    for area, n in repetido.items():
        if n >= 3:
            print(f"- [FÓRMULA] {area} repetida em {n} vídeos: mudar neste")
    if not achados and not repetido:
        print("- nada encontrado por medida; falta a leitura de cara-de-ia.md")
    print(f"Comparado com {len(anteriores)} anterior(es) do mesmo formato.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
