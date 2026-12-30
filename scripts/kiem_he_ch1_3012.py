#!/usr/bin/env python3
"""Soát ch.I 9C (30/12): tự giải mọi hệ \\begin{cases} trong đề (statement / đề ví dụ) bằng SymPy,
so với cặp nghiệm (x;y)=(..) hoặc "vô nghiệm/vô số nghiệm" ghi trong lời giải.
    .venv/bin/python scripts/kiem_he_ch1_3012.py <k|kt>
"""
import json, re, sys
from pathlib import Path
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor

R = Path(__file__).resolve().parents[1]
D = R / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
T = standard_transformations + (implicit_multiplication_application, convert_xor)


def brace(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{": d += 1
        elif s[j] == "}":
            d -= 1
            if d == 0: return j
    raise ValueError


def tex2py(s):
    s = s.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
    s = re.sub(r"\\\[[^\]]*\]", "", s)
    while True:
        m = re.search(r"\\d?frac\{", s)
        if not m: break
        a0 = m.end() - 1; a1 = brace(s, a0); b1 = brace(s, a1 + 1)
        s = s[:m.start()] + "((" + s[a0 + 1:a1] + ")/(" + s[a1 + 2:b1] + "))" + s[b1 + 1:]
    while True:
        m = re.search(r"\\sqrt\{", s)
        if not m: break
        a0 = m.end() - 1; a1 = brace(s, a0)
        s = s[:m.start()] + "sqrt(" + s[a0 + 1:a1] + ")" + s[a1 + 1:]
    s = s.replace("\\cdot", "*").replace("\\times", "*").replace("{", "(").replace("}", ")")
    s = s.replace("\\", "").replace("−", "-")
    return s.strip(" .;,")


def giai(cases):
    eqs, syms = [], set()
    for line in re.split(r"\\\\", cases):
        line = line.strip()
        if not line or "=" not in line: continue
        l, r = line.split("=", 1)
        e = parse_expr(tex2py(l), transformations=T) - parse_expr(tex2py(r), transformations=T)
        eqs.append(e); syms |= e.free_symbols
    syms = sorted(syms, key=str)
    return syms, sp.solve(eqs, syms, dict=True), eqs


def main():
    k = sys.argv[1]
    seed = D / "kiem-tra-chuong/de-kiem-tra-chuong-i.json" if k == "kt" else next(D.glob(f"phieu-{k}-*.json"))
    d = json.load(open(seed))
    for s in d["stages"]:
        for b in s.get("blocks", []):
            if b["type"] == "problem":
                lab, de, lg = b["label"], b.get("statement", ""), b.get("solution", "")
            elif b["type"] == "noted" and b.get("variant") == "example":
                t = b["text"]; i = t.find("Lời giải")
                lab, de, lg = re.match(r"\\textbf\{([^}]*)\}", t).group(1), t[:i], t[i:]
            else:
                continue
            hes = re.findall(r"\\begin\{cases\}(.*?)\\end\{cases\}", de, re.S)
            if not hes: continue
            lg2 = re.sub(r"\[\[fill:([^\]]*)\]\]", r"\1", lg)
            dap = re.findall(r"\(x;\s*y\)\s*=\s*\(([^)]*(?:\([^)]*\)[^)]*)*)\)", lg2)
            dap += re.findall(r"\((?:u|a|m);\s*(?:v|b|n)\)\s*=\s*\(([^)]*)\)", lg2)
            vn = "vô nghiệm" in lg2; vsn = "vô số nghiệm" in lg2
            out = []
            for h in hes:
                try:
                    syms, sol, _ = giai(h)
                    out.append(f"{[str(x) for x in syms]} -> {sol}")
                except Exception as e:
                    out.append(f"KHÔNG PARSE ({e.__class__.__name__}): {h[:80]}")
            print(f"{lab:9} | SymPy: {' || '.join(out)}\n          | lời giải: {dap} {'[vô nghiệm]' if vn else ''}{'[vô số nghiệm]' if vsn else ''}")


main()
