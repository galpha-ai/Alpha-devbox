#!/usr/bin/env bash
# Reproducible static audit of the Alpöge RH/GRH Lean archive (https://alpo.ge/lean.tar.gz.part01..14).
# Usage: bash alpoge_lean_audit.sh <empty scratch dir>   (needs curl through the session proxy, tar, rg, python3)
# Downloads the 14 parts, reassembles, lists, extracts, and runs: toolchain/lakefile/manifest dump, statement files,
# static scans for sorry/axiom/unsafe/opaque/native_decide/implemented_by/extern/skipKernelTC/addDecl, declaration
# counts, and the transitive import closure of Main.lean.  It does NOT compile anything (no Lean toolchain here).
set -euo pipefail
D="$1"; mkdir -p "$D/dl" "$D/src"; cd "$D/dl"
curl -sS -L --max-time 300 -o remark.pdf https://alpo.ge/remark.pdf
for i in $(seq -w 1 14); do curl -sS -L --max-time 900 -o lean.tar.gz.part$i https://alpo.ge/lean.tar.gz.part$i; done
sha256sum remark.pdf lean.tar.gz.part* 
cat lean.tar.gz.part?? > lean.tar.gz && rm -f lean.tar.gz.part?? && gzip -t lean.tar.gz && echo "gzip OK"
tar -tzf lean.tar.gz > listing.txt; echo "entries: $(wc -l < listing.txt)"
tar -xzf lean.tar.gz -C "$D/src"; cd "$D/src/lean"; du -sh .
echo "=== lean-toolchain ==="; cat lean-toolchain; echo "=== lakefile.toml ==="; cat lakefile.toml
echo "=== mathlib rev ==="; python3 -c "import json;m=json.load(open('lake-manifest.json'));print([(p['name'],p['rev']) for p in m['packages'] if p['name']=='mathlib'])"
echo "=== Statements.lean ==="; cat src/Statements.lean; echo "=== Main.lean ==="; cat src/Main.lean
echo "=== Supplements/Kernels/MainTheorems.lean ==="; cat src/Supplements/Kernels/MainTheorems.lean
cd src
echo "=== static scans (files / matches) ==="
for pat in '\bsorry\b' '\badmit\b' 'sorryAx' '\baxiom\b' '\bopaque\b' '\bunsafe\b' 'native_decide' 'ofReduceBool' 'implemented_by' '@\[extern' 'skipKernelTC' 'addDeclWithoutChecking' 'axiomDecl' '\baddDecl\b' '\bpartial\s+def\b' 'set_option' '\belab\b' 'run_cmd' 'run_tac'; do
  printf "%-26s files: %7s  matches: %9s\n" "$pat" "$(rg -l --no-messages -e "$pat" . | wc -l)" "$(rg -c --no-messages -e "$pat" . | awk -F: '{s+=$NF} END {print s+0}')"
done
echo "=== shadowing check (root-level redefinitions of Mathlib zeta names) ==="
rg -n --no-messages -e '^\s*(noncomputable )?(def|abbrev|theorem|lemma)\s+(riemannZeta|RiemannHypothesis|completedRiemannZeta)\b' . || echo "none"
echo "=== declaration counts ==="
for k in theorem lemma def structure instance; do printf "%-10s %9s\n" $k "$(rg -c --no-messages -e "^\s*(protected |private |noncomputable |scoped |@\[[^]]*\] )*$k\b" . | awk -F: '{s+=$NF} END {print s+0}')"; done
echo "=== transitive import closure of Main ==="
python3 - <<'PY'
import os, re, collections
imp = re.compile(r'^\s*import\s+(\S+)', re.M)
def path(m):
    p = os.path.join(*m.split('.')) + '.lean'; return p if os.path.exists(p) else None
seen, lines, stack, ext = set(), 0, ['Main'], collections.Counter()
while stack:
    m = stack.pop()
    if m in seen: continue
    seen.add(m); p = path(m)
    if p is None: ext[m.split('.')[0]] += 1; continue
    s = open(p, encoding='utf-8', errors='replace').read(); lines += s.count('\n') + 1
    stack.extend(imp.findall(s))
print("project files reachable from Main:", sum(1 for m in seen if path(m)), "lines:", lines, "external:", dict(ext))
PY
echo "=== total ==="; find . -name '*.lean' | wc -l; find . -name '*.lean' -print0 | xargs -0 cat | wc -l
