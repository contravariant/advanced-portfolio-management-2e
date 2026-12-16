"""List every quotation in the survey and say whether its words occur in a corpus document.

Usage: python3 quote_audit.py <folder with the survey .tex files> <folder "sources of alpha">
"""
import re, sys, glob, os
SRC = sys.argv[2] if len(sys.argv) > 2 else "/mnt/user-data/uploads/sources of alpha"   # folder that holds the seven corpus documents
docs = {
 "A6": "astra6/Astra6_alpha.tex", "A6.2": "astra6.2/astra6.2_alpha.tex",
 "F1": "fable2/sources_of_alpha.tex", "F2": "fable2v2/sources_of_alpha.tex",
 "CH": "carbon_high/sources_of_alpha.tex",
 "KS": "kpi-alpha-synthesis-source/kpi-alpha-synthesis.tex",
 "KP": "kpi-alpha-synthesis-source/forecast-protocol-focus.tex",
}
def norm(t):
    t = re.sub(r"\\(textit|textbf|emph|text|mathrm|mathbf)\s*\{", "{", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)            # drop control words
    t = re.sub(r"[{}$~\\]", " ", t)
    t = t.replace("---", " ").replace("--", " ").replace("``", " ").replace("''", " ")
    t = re.sub(r"[^a-z0-9% ]", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()
corp = {k: norm(open(os.path.join(SRC, v), encoding="utf-8", errors="replace").read()) for k, v in docs.items()}
root = sys.argv[1]
for f in sorted(glob.glob(os.path.join(root, "sec*.tex")) + glob.glob(os.path.join(root, "fundamental_alpha_chain_of_transfers.tex")) + glob.glob(os.path.join(root, "survey.tex"))):
    s = open(f).read()
    for m in re.finditer(r"``(.+?)''", s, flags=re.S):
        q = m.group(1)
        nq = norm(q).rstrip(" .,")
        if len(nq.split()) < 2:
            continue
        hits = [k for k, c in corp.items() if nq in c]
        line = s[:m.start()].count("\n") + 1
        print(f"{os.path.basename(f)}:{line:4d} {'OK  ' + ','.join(hits) if hits else 'MISS':14s} | {q[:110]!r}")
