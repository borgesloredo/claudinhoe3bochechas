import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parser as P, figs
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def count(blocks, t, kind=None):
    n = 0
    for b in blocks:
        if b['t'] == t and (kind is None or b.get('kind') == kind): n += 1
        if 'blocks' in b: n += count(b['blocks'], t, kind)
    return n
def main(n):
    src = os.path.join(ROOT, 'conteudo', 'mod%d' % n); err = 0
    bank = json.load(open(os.path.join(ROOT, 'refs', 'banco.json'), encoding='utf-8'))
    ex = os.path.join(src, 'refs_extra.json')
    if os.path.exists(ex):
        try: bank.update(json.load(open(ex, encoding='utf-8')))
        except Exception as e: print('ERRO refs_extra.json invalido:', e); err += 1
    usadas = set()
    def check(name, blocks, raw):
        nonlocal err
        for t in P.walk_text(blocks):
            for k in P.cite_keys(t or ''):
                usadas.add(k)
                if k not in bank: print('ERRO %s: chave de citacao inexistente: %s' % (name, k)); err += 1
        for b in blocks:
            if b['t'] == 'erro': print('ERRO %s: %s' % (name, b['text'])); err += 1
            if b['t'] == 'fig':
                tp = b['attrs'].get('tipo')
                if tp not in figs.TIPOS: print('ERRO %s: tipo de figura invalido: %s' % (name, tp)); err += 1
                if not b['attrs'].get('titulo'): print('ERRO %s: figura sem titulo' % name); err += 1
                if not b['lines']: print('ERRO %s: figura sem dados' % name); err += 1
            if b['t'] in ('quadro', 'tabela'):
                if not b['attrs'].get('titulo'): print('ERRO %s: quadro/tabela sem titulo (use ::: quadro titulo=...)' % name); err += 1
                if len(b['rows']) < 2: print('ERRO %s: quadro/tabela sem linhas' % name); err += 1
            if b['t'] == 'code':
                for l in b['lines']:
                    if len(l) > 80: print('AVISO %s: linha de codigo com %d caracteres: %s' % (name, len(l), l[:40]))
        if re.search(r'\((?:[A-Z][\wÀ-ú.]+(?:;? [A-Z][\wÀ-ú.]+)*), (?:19|20)\d\d[a-z]?(?:, p\. \d+)?\)', raw):
            print('ERRO %s: citacao escrita a mao (use [@chave])' % name); err += 1
        if '####' in raw: print('ERRO %s: nivel #### nao permitido' % name); err += 1
        if raw.count('[VERIFICAR]'): print('AVISO %s: %d marcacao(oes) [VERIFICAR]' % (name, raw.count('[VERIFICAR]')))
    for k in range(1, 6):
        f = os.path.join(src, 'aula%d.md' % k)
        if not os.path.exists(f): print('FALTA aula%d.md' % k); err += 1; continue
        raw = open(f, encoding='utf-8').read(); bl = P.parse(raw)
        w = P.words(bl); h2 = [b['text'] for b in bl if b['t'] == 'h2']
        nf, nq = count(bl, 'fig'), count(bl, 'quadro') + count(bl, 'tabela')
        ns, na, ne = count(bl, 'box', 'saiba'), count(bl, 'box', 'atencao'), count(bl, 'box', 'exemplo')
        nc = len(P.CITE.findall(raw))
        print('aula%d: %d palavras | fig %d | quadros %d | saiba %d | atencao %d | exemplo %d | citacoes %d | secoes H2 %d' % (k, w, nf, nq, ns, na, ne, nc, len(h2)))
        if not bl or bl[0]['t'] != 'h1': print('ERRO aula%d: primeira linha deve ser "# Titulo"' % k); err += 1
        for req in ('Objetivos de aprendizagem', 'Introdução', 'Atividades de aprendizagem', 'Resumo da aula', 'Estudo de caso'):
            if req not in h2: print('ERRO aula%d: falta a secao "## %s"' % (k, req)); err += 1
        if w < 7200: print('ERRO aula%d: %d palavras (minimo 7200)' % (k, w)); err += 1
        for nome, v, mn in (('figuras', nf, 3), ('quadros/tabelas', nq, 2), ('saiba', ns, 2), ('atencao', na, 2), ('exemplo', ne, 3), ('citacoes', nc, 8)):
            if v < mn: print('ERRO aula%d: %s = %d (minimo %d)' % (k, nome, v, mn)); err += 1
        check('aula%d' % k, bl, raw)
    for f, mn in (('apresentacao.md', 350), ('avaliacao.md', 900), ('gabarito.md', 1500), ('glossario.md', 500)):
        p = os.path.join(src, f)
        if not os.path.exists(p): print('FALTA', f); err += 1; continue
        raw = open(p, encoding='utf-8').read(); bl = P.parse(raw); w = P.words(bl)
        print('%s: %d palavras' % (f, w))
        if w < mn: print('ERRO %s: %d palavras (minimo %d)' % (f, w, mn)); err += 1
        check(f, bl, raw)
        if f == 'avaliacao.md':
            q = len(re.findall(r'\*\*Questão \d+\.\*\*', raw)); a = sum(1 for b in bl if b['t'] == 'alt')
            if q != 20 or a != 100: print('ERRO avaliacao: %d questoes e %d alternativas (esperado 20 e 100)' % (q, a)); err += 1
        if f == 'glossario.md':
            g = sum(1 for b in bl if b['t'] == 'p' and b['text'].startswith('**'))
            if g < 30: print('ERRO glossario: %d termos (minimo 30)' % g); err += 1
    print('fontes distintas citadas:', len(usadas))
    if len(usadas) < 8: print('ERRO: menos de 8 fontes distintas no modulo'); err += 1
    print('RESULTADO:', 'OK' if not err else '%d ERRO(S)' % err)
    return err
if __name__ == '__main__':
    sys.exit(1 if main(int(sys.argv[1])) else 0)
