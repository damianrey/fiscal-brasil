"""Imprime a árvore de um elemento de um pacote de schemas (PL) da NF-e/CT-e.

Uso: python arvore_xsd.py <elemento> <pasta_do_PL> [profundidade]
Ex.: python arvore_xsd.py IBSCBS C:/.../PL_010i_v1.02
     python arvore_xsd.py gEstornoCred C:/.../PL_010i_v1.02

Saída: um nome por linha, indentado; "[min..max]" quando não é 1..1; "|" = alternativa de xs:choice.
Use SEMPRE antes de escrever XPath/find() de um campo da Reforma: nomes parecidos variam por grupo
(ex.: gEstornoCred tem vIBSEstCred/vCBSEstCred, não vIBS/vCBS). Requer lxml.
"""
import sys
from pathlib import Path

from lxml import etree

X = "{http://www.w3.org/2001/XMLSchema}"


def main(alvo: str, pasta: Path, prof_max: int = 8) -> None:
    docs = [etree.parse(str(p)) for p in sorted(pasta.glob("*.xsd"))]
    tipos = {c.get("name"): c for d in docs for c in d.iter(X + "complexType") if c.get("name")}

    def filhos(node):
        for ch in node:
            if ch.tag == X + "element":
                yield ch
            elif ch.tag in (X + "sequence", X + "choice", X + "all", X + "complexContent", X + "extension"):
                yield from filhos(ch)
                if ch.tag == X + "extension" and ch.get("base", "").split(":")[-1] in tipos:
                    yield from filhos(tipos[ch.get("base").split(":")[-1]])

    def mostrar(el, ind):
        if ind > prof_max:
            return
        mn, mx = el.get("minOccurs", "1"), el.get("maxOccurs", "1")
        occ = "" if (mn, mx) == ("1", "1") else f" [{mn}..{mx}]"
        escolha = "|" if el.getparent().tag == X + "choice" else ""
        print("  " * ind + escolha + (el.get("name") or el.get("ref", "?")) + occ)
        t = el.get("type")
        corpo = tipos.get(t.split(":")[-1]) if t else el.find(X + "complexType")
        if corpo is not None:
            for c in filhos(corpo):
                mostrar(c, ind + 1)

    achados = [el for d in docs for el in d.iter(X + "element") if el.get("name") == alvo]
    if not achados:
        sys.exit(f"elemento {alvo!r} não encontrado em {pasta}")
    for el in achados:  # o mesmo nome pode existir em mais de um lugar (ex.: gPagAntecipado em ide e det)
        caminho, p = [], el.getparent()
        while p is not None:
            if p.tag == X + "element" or (p.tag == X + "complexType" and p.get("name")):
                caminho.append(p.get("name"))
            p = p.getparent()
        print("# dentro de:", " < ".join(caminho[:4]) or "(raiz)")
        mostrar(el, 0)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 8)
