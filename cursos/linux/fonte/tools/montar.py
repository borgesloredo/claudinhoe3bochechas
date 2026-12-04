"""Gera apostila + gabarito de um modulo nas pastas finais. Uso: montar.py N"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apostila as A, lint
ROOT = A.ROOT; OUT = os.path.join(ROOT, 'saida', 'Curso_Linux')
def modulo(n):
    m = A.CUR['modulos'][n - 1]
    rel = A.build_modulo(n, os.path.join(OUT, 'Apostilas'))
    src = os.path.join(ROOT, 'conteudo', 'mod%d' % n)
    g = A.build_simples(os.path.join(src, 'gabarito.md'), os.path.join(OUT, 'Gabaritos', 'Linux_Modulo_%02d_Gabarito.docx' % n),
        [A.CUR['instituicao']], 'LINUX', 'Módulo %d – %s' % (n, m['nome']),
        'Gabarito comentado da avaliação e respostas dos exercícios de fixação do Módulo %d do curso livre %s. Material de uso do tutor ou para conferência após a realização das atividades.' % (n, A.CUR['curso']),
        extra_bank=os.path.join(src, 'refs_extra.json'))
    rel['gabarito'] = g
    json.dump(rel, open(os.path.join(ROOT, 'tmp', 'rel_mod%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    return rel
if __name__ == '__main__':
    n = int(sys.argv[1]); r = modulo(n)
    print('Modulo %d: %d paginas | fig %d quadros %d tabelas %d refs %d | erros: %s | gabarito %s' % (n, r['paginas'], r['fig'], r['quadros'], r['tabelas'], r['refs'], r['erros'], r['gabarito']))
    for lab, pg in r['secoes']: print('   %3d p.  %s' % (pg, lab))
