import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, parser as P, figs
ROOT = B.ROOT
CUR = json.load(open(os.path.join(ROOT, 'curso.json'), encoding='utf-8'))

def rd(path):
    return open(path, encoding='utf-8').read() if os.path.exists(path) else ''

def split_title(text):
    bl = P.parse(text)
    if bl and bl[0]['t'] == 'h1': return bl[0]['text'], bl[1:]
    return None, bl

def slug(n, nome):
    return 'Modulo_%02d' % n

def build_modulo(n, outdir):
    m = CUR['modulos'][n - 1]; src = os.path.join(ROOT, 'conteudo', 'mod%d' % n)
    bank = B.load_bank(os.path.join(src, 'refs_extra.json'))
    capa = os.path.join(ROOT, 'tmp', 'capa_mod%d.jpg' % n)
    figs.capa(os.path.join(ROOT, 'assets', 'capa_base.webp'), capa, n, m['nome'], CUR['horas_modulo'])
    def make(toc, start):
        d = B.Doc(bank, os.path.join(ROOT, 'tmp', 'figs_mod%d' % n))
        d.capa(capa)
        d.nova_secao()
        d.rosto([CUR['instituicao']], 'LINUX', 'Módulo %d – %s' % (n, m['nome']),
                'Apostila do Módulo %d do curso livre %s, de formação inicial e continuada, ofertado na modalidade de educação a distância (EAD) autoinstrucional. Carga horária do módulo: %d horas.' % (n, CUR['curso'], CUR['horas_modulo']),
                ['Brasil', B.ANO])
        ents = [e for e in (toc or []) if e[0] <= 2 and e[1]]
        if toc is None:
            # placeholder com o mesmo numero de linhas: calculado depois; usa passagem previa de titulos
            ents = make.prev or []
        d.sumario(ents)
        d.nova_secao(header_num=start)
        d.heads = []
        d.heading(1, 'Apresentação do módulo', '1')
        d.blocks(P.parse(rd(os.path.join(src, 'apresentacao.md'))), nums=['1', 0, 0])
        for k in range(1, 6):
            tit, bl = split_title(rd(os.path.join(src, 'aula%d.md' % k)))
            d.heading(1, 'Aula %d – %s' % (k, tit or m['aulas'][k - 1]), str(k + 1))
            d.blocks(bl, nums=[str(k + 1), 0, 0])
        d.heading(1, 'Avaliação do módulo', '7')
        d.blocks(P.parse(rd(os.path.join(src, 'avaliacao.md'))), nums=['7', 0, 0])
        d.heading(1, 'Glossário', center=True)
        for b in P.parse(rd(os.path.join(src, 'glossario.md'))):
            if b['t'] == 'p': d.para(b['text'], indent=0, after=6)
        d.referencias()
        return d
    # pre-passagem so para obter a lista de titulos (define o tamanho do sumario)
    make.prev = []
    d0 = make(None, 1)
    make.prev = [(lv, lab, 0) for lv, lab in d0.heads if lv <= 2 and lab]
    os.makedirs(outdir, exist_ok=True)
    nome = 'Linux_Modulo_%02d_Apostila' % n
    doc, heads, total = B.two_pass(make, os.path.join(outdir, nome + '.docx'), os.path.join(ROOT, 'tmp', 'pass_mod%d' % n))
    h1 = [(lab, pg) for lv, lab, pg in heads if lv == 1]
    rel = {'modulo': n, 'paginas': total, 'erros': sorted(set(doc.erros)), 'secoes': []}
    for i, (lab, pg) in enumerate(h1):
        fim = h1[i + 1][1] if i + 1 < len(h1) else total + 1
        rel['secoes'].append((lab, fim - pg))
    rel['fig'] = doc.nfig; rel['quadros'] = doc.nquad; rel['tabelas'] = doc.ntab; rel['refs'] = len(doc.used)
    return rel

def build_simples(md_path, out_docx, topo, titulo, subtitulo, nota, extra_bank=None, capa=None, refs=True):
    """Documento com folha de rosto, sumario e secoes primarias a partir de H1 do arquivo."""
    bank = B.load_bank(extra_bank)
    text = rd(md_path)
    def make(toc, start):
        d = B.Doc(bank, os.path.join(ROOT, 'tmp', 'figs_' + os.path.basename(out_docx)))
        s = d.d.sections[0]; d._page(s, 3, 3, 2, 2)
        d.rosto(topo, titulo, subtitulo, nota, ['Brasil', B.ANO])
        ents = [e for e in (toc or make.prev) if e[0] <= 2 and e[1]]
        d.sumario(ents)
        d.nova_secao(header_num=start)
        d.heads = []
        n1 = 0; nums = None
        for b in P.parse(text):
            if b['t'] == 'h1':
                n1 += 1; d.heading(1, b['text'], str(n1)); nums = [str(n1), 0, 0]
            else: d.blocks([b], nums=nums)
        if refs and d.used: d.referencias()
        return d
    make.prev = []
    d0 = make(None, 1); make.prev = [(lv, lab, 0) for lv, lab in d0.heads if lv <= 2 and lab]
    os.makedirs(os.path.dirname(out_docx), exist_ok=True)
    doc, heads, total = B.two_pass(make, out_docx, os.path.join(ROOT, 'tmp', 'pass_' + os.path.basename(out_docx)))
    return {'paginas': total, 'erros': sorted(set(doc.erros))}

if __name__ == '__main__':
    n = int(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'saida', 'teste')
    print(json.dumps(build_modulo(n, out), ensure_ascii=False, indent=1))
