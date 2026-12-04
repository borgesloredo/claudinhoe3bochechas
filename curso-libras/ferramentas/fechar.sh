#!/bin/bash
# Monta os módulos indicados, salva e envia ao repositório.
cd "$(dirname "$0")" && python3 montar.py "$@" 2>&1 | python3 -c "
import sys,json
for l in sys.stdin:
    try:
        r=json.loads(l);print('M%02d: %d páginas | laudas %s | refs %d'%(r['modulo'],r['paginas'],list(r['laudas'].values()),r['refs']))
    except Exception: print(l.strip())"
cd ../.. && git add -A . && git commit -q -m "Curso de Libras: apostilas e gabaritos dos módulos $*

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01UjiffGRNSLaq1B4AUGWNBp" && git push -q origin feat/skill-construcao-de-ebooks 2>&1 | tail -1
ls curso-libras/fontes/m*/modulo.md
