"""Montador das apostilas (DOCX + PDF) no padrão ABNT a partir dos arquivos-fonte."""
import os, re, sys, json, copy, subprocess, shutil, unicodedata
from docx import Document
from docx.shared import Cm, Pt, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement
from PIL import Image, ImageDraw, ImageFont
import figuras

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..'))
FONTES = os.environ.get("FONTES_LIBRAS", os.path.join(RAIZ, "fontes"))
CURSO = 'Libras – Língua Brasileira de Sinais: Formação Básica'
INSTITUICAO = 'GRUPO BOLSA+ BRASIL'
ANO = '2026'
FONTE = 'Arial'
BANCO = json.load(open(os.path.join(FONTES, 'referencias.json'), encoding='utf-8'))
MODULOS = {
    1: 'Fundamentos da Libras e legislação', 2: 'Alfabeto datilológico e numerais',
    3: 'Saudações, apresentação e cortesia', 4: 'Cores, formas e objetos',
    5: 'Família, pessoas e sentimentos', 6: 'Natureza, alimentos e bebidas',
    7: 'Verbos, trabalho e cotidiano', 8: 'Tempo, espaço e lazer',
    9: 'Gramática da Libras', 10: 'Narrativas, expressões e conversação'}
AVISOS = []


def aviso(m):
    AVISOS.append(m)


# ------------------------------------------------------------------ capa
def gerar_capa(linhas, destino):
    """linhas: lista de textos (curso, módulo, carga horária) na área livre da arte."""
    im = Image.open(os.path.join(RAIZ, 'capa', 'capa-original.webp')).convert('RGB')
    d = ImageDraw.Draw(im)
    fb = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', 40)
    x, y, larg = 662, 1622, 710
    for texto in linhas:
        for l in figuras.quebra(d, texto, fb, larg):
            d.text((x, y), l, font=fb, fill='white'); y += 48
        y += 18
    im.save(destino, quality=93)
    return destino


# ------------------------------------------------------------------ utilidades docx
def fmt(p, alinh=None, antes=0, depois=0, entre=1.5, recuo1=None, esq=None, manter=False, com_prox=False):
    f = p.paragraph_format
    if alinh is not None: p.alignment = alinh
    f.space_before = Pt(antes); f.space_after = Pt(depois); f.line_spacing = entre
    if recuo1 is not None: f.first_line_indent = Cm(recuo1)
    if esq is not None: f.left_indent = Cm(esq)
    if manter: f.keep_together = True
    if com_prox: f.keep_with_next = True
    return p


def run(p, texto, tam=12, negrito=False, italico=False, cor=None):
    r = p.add_run(texto); r.font.name = FONTE; r.font.size = Pt(tam); r.bold = negrito; r.italic = italico
    r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), FONTE)
    r._r.rPr.rFonts.set(qn('w:cs'), FONTE)
    if cor: r.font.color.rgb = RGBColor(*cor)
    return r


MARCA = re.compile(r'(\*\*.+?\*\*|\*[^*\s][^*]*?\*)')


def rico(p, texto, tam=12, negrito=False):
    """Adiciona texto com **negrito** e *itálico*; quebras de linha viram <br>."""
    for li, linha in enumerate(texto.split('\n')):
        if li: p.add_run().add_break()
        for parte in MARCA.split(linha):
            if not parte: continue
            if parte.startswith('**') and parte.endswith('**') and len(parte) > 4:
                run(p, parte[2:-2], tam, True)
            elif parte.startswith('*') and parte.endswith('*') and len(parte) > 2:
                run(p, parte[1:-1], tam, negrito, True)
            else:
                run(p, parte, tam, negrito)
    return p


def campo(p, instr, tam=10):
    r = p.add_run(); r.font.name = FONTE; r.font.size = Pt(tam)
    for tipo, txt in (('begin', None), (None, instr), ('end', None)):
        if tipo:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tipo)
        else:
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        r._r.append(e)


def sombrear(cel, cor):
    cel._tc.get_or_add_tcPr().append(parse_xml(r'<w:shd {} w:val="clear" w:color="auto" w:fill="{}"/>'.format(nsdecls('w'), cor)))


def bordas_cel(cel, **lados):
    tcPr = cel._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
    for lado in ('top', 'left', 'bottom', 'right'):
        v = lados.get(lado, ('nil', 0, 'auto')); e = OxmlElement('w:' + lado)
        e.set(qn('w:val'), v[0]); e.set(qn('w:sz'), str(v[1])); e.set(qn('w:color'), v[2]); e.set(qn('w:space'), '0'); b.append(e)
    tcPr.append(b)


def margens_cel(cel, cm=0.25):
    tcPr = cel._tc.get_or_add_tcPr(); m = OxmlElement('w:tcMar')
    for lado in ('top', 'start', 'bottom', 'end'):
        e = OxmlElement('w:' + lado); e.set(qn('w:w'), str(int(cm * 567))); e.set(qn('w:type'), 'dxa'); m.append(e)
    tcPr.append(m)


def inline_para_ancora(run_obj, larg_emu, alt_emu):
    """Converte a imagem inline em flutuante, atrás do texto, no canto da página (capa)."""
    inline = run_obj._r.xpath('.//wp:inline')[0]
    anc = parse_xml(
        '<wp:anchor %s distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="0" behindDoc="1" '
        'locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/>'
        '<wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
        '<wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV>'
        '<wp:extent cx="%d" cy="%d"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/></wp:anchor>'
        % (nsdecls('wp'), larg_emu, alt_emu))
    for filho in list(inline):
        if filho.tag in (qn('wp:docPr'), qn('wp:cNvGraphicFramePr'), qn('a:graphic')):
            anc.append(filho)
    inline.getparent().replace(inline, anc)


# ------------------------------------------------------------------ leitura das fontes
def limpar(t):
    return t.replace(' ', ' ').replace('\t', ' ').rstrip()


def ler_blocos(texto):
    """Converte o markdown restrito em lista de blocos."""
    linhas = [limpar(l) for l in texto.replace('\r', '').split('\n')]
    blocos = []; i = 0; n = len(linhas)
    while i < n:
        l = linhas[i]; s = l.strip()
        if not s:
            i += 1; continue
        if s.startswith('```'):
            i += 1; continue
        m = re.match(r'^(#{1,4})\s+(.*)$', s)
        if m:
            blocos.append(('h', len(m.group(1)), m.group(2).strip().strip('#').strip())); i += 1; continue
        if s.lower().startswith('@objetivos'):
            i += 1; itens = []
            while i < n and (linhas[i].strip().startswith(('- ', '* ')) or not linhas[i].strip()):
                if linhas[i].strip(): itens.append(linhas[i].strip()[2:].strip())
                elif itens and i + 1 < n and not linhas[i + 1].strip().startswith(('- ', '* ')): break
                i += 1
            blocos.append(('objetivos', itens)); continue
        m = re.match(r'^>\s*\[([^\]]+)\]\s*(.*)$', s)
        if m:
            tipo = m.group(1).strip().upper(); txt = [m.group(2).strip()]; i += 1
            while i < n and linhas[i].strip().startswith('>') and not re.match(r'^>\s*\[', linhas[i].strip()):
                txt.append(linhas[i].strip().lstrip('>').strip()); i += 1
            blocos.append(('box', tipo, ' '.join(t for t in txt if t))); continue
        if s.startswith('!'):
            m = re.match(r'^!(\w+)\s*(.*)$', s); nome = m.group(1).lower(); resto = m.group(2).strip(); i += 1
            if nome == 'citacao':
                blocos.append(('citacao', resto))
            elif nome == 'quadro':
                tab = []
                while i < n and not linhas[i].strip(): i += 1
                while i < n and linhas[i].strip().startswith('|'):
                    cels = [c.strip() for c in linhas[i].strip().strip('|').split('|')]
                    if not all(re.match(r'^:?-{2,}:?$', c) for c in cels): tab.append(cels)
                    i += 1
                if tab: blocos.append(('quadro', resto, tab))
            elif nome == 'sinais':
                ss = []
                while i < n and linhas[i].strip().startswith('{'):
                    bruto = linhas[i].strip().rstrip(',')
                    try:
                        ss.append(json.loads(bruto))
                    except Exception:
                        try:
                            ss.append(json.loads(bruto.replace('“', '"').replace('”', '"')))
                        except Exception:
                            aviso('JSON de sinal inválido: ' + bruto[:80])
                    i += 1
                if ss: blocos.append(('sinais', resto, ss))
            elif nome == 'maos':
                t, _, cods = resto.rpartition('|')
                blocos.append(('maos', t.strip() or 'Configurações de mão', [c for c in re.split(r'[,; ]+', cods.strip()) if c]))
            elif nome == 'fluxo':
                t, _, et = resto.partition('|')
                blocos.append(('fluxo', t.strip(), [e.strip() for e in re.split(r'\s*-+>\s*|\s*→\s*', et) if e.strip()]))
            elif nome == 'linha':
                t, _, it = resto.partition('|'); itens = []
                for x in it.split(';'):
                    a, _, b = x.partition(':')
                    if a.strip() and b.strip(): itens.append((a.strip(), b.strip()))
                if itens: blocos.append(('linha', t.strip(), itens))
            elif nome in ('alfabeto', 'numeros', 'parametros', 'locais'):
                blocos.append((nome,))
            else:
                aviso('Diretiva desconhecida: ' + s[:60])
            continue
        if s.startswith('|') and i + 1 < n and linhas[i + 1].strip().startswith('|'):
            tab = []
            while i < n and linhas[i].strip().startswith('|'):
                cels = [c.strip() for c in linhas[i].strip().strip('|').split('|')]
                if not all(re.match(r'^:?-{2,}:?$', c) for c in cels): tab.append(cels)
                i += 1
            blocos.append(('quadro', 'Quadro-síntese', tab)); continue
        if re.match(r'^([-*•]\s+|\d+[.)]\s+|[a-e]\)\s+)', s):
            itens = []
            while i < n and linhas[i].strip() and re.match(r'^([-*•]\s+|\d+[.)]\s+|[a-e]\)\s+)', linhas[i].strip()):
                itens.append(linhas[i].strip()); i += 1
                while i < n and linhas[i].strip() and linhas[i].startswith('  ') and not re.match(r'^([-*•]\s+|\d+[.)]\s+|[a-e]\)\s+)', linhas[i].strip()):
                    itens[-1] += ' ' + linhas[i].strip(); i += 1
            blocos.append(('lista', itens)); continue
        par = [s]; i += 1
        while i < n and linhas[i].strip() and not re.match(r'^(#{1,4}\s|!|>\s*\[|\||[-*•]\s+|\d+[.)]\s+|@|```)', linhas[i].strip()):
            par.append(linhas[i].strip()); i += 1
        if len(par) > 1 and sum(len(x) for x in par) / len(par) < 115:
            blocos.append(('p', '\n'.join(par), True))
        else:
            blocos.append(('p', ' '.join(par), False))
    return blocos


# ------------------------------------------------------------------ documento
class Doc:
    def __init__(self):
        self.d = Document(); self.nfig = 0; self.nquad = 0; self.sumario = []  # (nivel, texto)
        st = self.d.styles['Normal']; st.font.name = FONTE; st.font.size = Pt(12)
        st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), FONTE)
        for nome in ('Heading 1', 'Heading 2', 'Heading 3'):
            h = self.d.styles[nome]; h.font.name = FONTE; h.font.size = Pt(12); h.font.color.rgb = RGBColor(0, 0, 0)
            h.font.bold = False; h.font.italic = False
            rf = h.element.get_or_add_rPr().get_or_add_rFonts()
            for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), FONTE)
            for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
                if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
        s = self.d.sections[0]
        self._margens(s)
        self.n1 = 0; self.n2 = 0; self.n3 = 0

    def _margens(self, s):
        s.page_width = Cm(21); s.page_height = Cm(29.7)
        s.top_margin = Cm(3); s.left_margin = Cm(3); s.bottom_margin = Cm(2); s.right_margin = Cm(2)
        s.header_distance = Cm(2); s.footer_distance = Cm(1)

    # ---- pré-textuais
    def capa(self, caminho):
        p = self.d.add_paragraph(); fmt(p, entre=1.0)
        r = p.add_run(); r.add_picture(caminho, width=Cm(21), height=Cm(29.7))
        inline_para_ancora(r, int(Cm(21)), int(Cm(29.7)))
        s = self.d.add_section(WD_SECTION.NEW_PAGE); self._margens(s)
        s.header.is_linked_to_previous = False; s.footer.is_linked_to_previous = False
        pg = OxmlElement('w:pgNumType'); pg.set(qn('w:start'), '1'); s._sectPr.append(pg)

    def rosto(self, titulo, subtitulo, natureza):
        def c(txt, tam=12, neg=False, antes=0):
            p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, antes=antes); run(p, txt, tam, neg); return p
        c(INSTITUICAO, 12, True)
        for _ in range(8): c('')
        c(titulo.upper(), 14, True)
        c('')
        c(subtitulo, 12, True)
        for _ in range(4): c('')
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, entre=1.0, esq=8); run(p, natureza, 10)
        for _ in range(9): c('')
        c(ANO, 12, True)

    def quebra_pagina(self):
        self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def sumario_pagina(self, entradas, paginas):
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, depois=12); run(p, 'SUMÁRIO', 12, True)
        for k, (nivel, txt) in enumerate(entradas):
            p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.LEFT, entre=1.15, esq=0)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            t = txt if len(txt) < 78 else txt[:75] + '...'
            run(p, t.upper() if nivel == 1 else t, 12, nivel == 1)
            run(p, '\t' + str(paginas[k] if paginas else 0).rjust(3, '0' if not paginas else ' ').strip(), 12, nivel == 1)

    def iniciar_textual(self):
        s = self.d.add_section(WD_SECTION.NEW_PAGE); self._margens(s)
        for e in s._sectPr.findall(qn('w:pgNumType')): s._sectPr.remove(e)
        s.header.is_linked_to_previous = False
        p = s.header.paragraphs[0]; fmt(p, WD_ALIGN_PARAGRAPH.RIGHT, entre=1.0); campo(p, 'PAGE', 10)

    # ---- títulos
    def h1(self, txt, numerado=True, nova_pagina=True):
        if numerado:
            self.n1 += 1; self.n2 = 0; self.n3 = 0; rot = '%d %s' % (self.n1, txt.upper())
        else:
            rot = txt.upper()
        p = self.d.add_paragraph(style='Heading 1')
        fmt(p, WD_ALIGN_PARAGRAPH.LEFT if numerado else WD_ALIGN_PARAGRAPH.CENTER, antes=0, depois=18, com_prox=True)
        p.paragraph_format.page_break_before = nova_pagina
        run(p, rot, 12, True); self.sumario.append((1, rot)); return rot

    def h2(self, txt):
        self.n2 += 1; self.n3 = 0; rot = '%d.%d %s' % (self.n1, self.n2, txt)
        p = self.d.add_paragraph(style='Heading 2'); fmt(p, WD_ALIGN_PARAGRAPH.LEFT, antes=18, depois=12, com_prox=True)
        run(p, rot.upper(), 12, False); self.sumario.append((2, rot.upper())); return rot

    def h3(self, txt):
        self.n3 += 1; rot = '%d.%d.%d %s' % (self.n1, self.n2, self.n3, txt)
        p = self.d.add_paragraph(style='Heading 3'); fmt(p, WD_ALIGN_PARAGRAPH.LEFT, antes=12, depois=8, com_prox=True)
        run(p, rot, 12, True); return rot

    # ---- corpo
    def par(self, txt, preservar=False):
        p = self.d.add_paragraph()
        if preservar:
            fmt(p, WD_ALIGN_PARAGRAPH.LEFT, depois=6, esq=1.25, manter=True)
        else:
            fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, recuo1=1.25)
        rico(p, txt); return p

    def lista(self, itens):
        for it in itens:
            m = re.match(r'^([-*•]\s+|(\d+[.)])\s+|([a-e]\))\s+)(.*)$', it)
            marc = '•' if m.group(1).strip() in ('-', '*', '•') else m.group(1).strip()
            p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, esq=1.9)
            p.paragraph_format.first_line_indent = Cm(-0.65)
            run(p, marc + ' ', 12); rico(p, m.group(4))

    def citacao(self, txt):
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, antes=6, depois=12, entre=1.0, esq=4); rico(p, txt, 10)

    def box(self, tipo, txt):
        cores = {'SAIBA MAIS': ('E8F1FA', '175C99'), 'ATENÇÃO': ('FDF0E1', 'E87814'), 'ATENCAO': ('FDF0E1', 'E87814'), 'EXEMPLO': ('E9F6EC', '26964E')}
        fundo, borda = cores.get(tipo, ('F0F0F0', '5A5A5A'))
        rot = {'ATENCAO': 'ATENÇÃO'}.get(tipo, tipo)
        t = self.d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0); sombrear(c, fundo); margens_cel(c, 0.3)
        bordas_cel(c, left=('single', 36, borda), top=('single', 4, borda), bottom=('single', 4, borda), right=('single', 4, borda))
        p = c.paragraphs[0]; fmt(p, WD_ALIGN_PARAGRAPH.LEFT, entre=1.0, depois=4, com_prox=True)
        run(p, rot, 11, True, cor=tuple(int(borda[i:i + 2], 16) for i in (0, 2, 4)))
        p2 = c.add_paragraph(); fmt(p2, WD_ALIGN_PARAGRAPH.JUSTIFY, entre=1.15); rico(p2, txt, 11)
        sp = self.d.add_paragraph(); fmt(sp, entre=1.0, depois=4)

    def _legenda(self, txt, com_prox=True):
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, antes=8, depois=3, entre=1.0, com_prox=com_prox); run(p, txt, 10, True)

    def _fonte_il(self, txt=None):
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, antes=3, depois=12, entre=1.0)
        run(p, txt or 'Fonte: elaborado pelo autor (%s).' % ANO, 10)

    def figura(self, titulo, caminho_tam, fonte_txt=None, larg_cm=16.0, max_alt=20.5):
        caminho, (w, h) = caminho_tam
        self.nfig += 1
        alt = larg_cm * h / w
        if alt > max_alt: larg_cm = larg_cm * max_alt / alt
        self._legenda('Figura %d - %s' % (self.nfig, titulo.rstrip('.')))
        p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, entre=1.0, com_prox=True)
        p.add_run().add_picture(caminho, width=Cm(larg_cm))
        self._fonte_il(fonte_txt)

    def quadro(self, titulo, tab):
        self.nquad += 1
        ncol = max(len(r) for r in tab)
        self._legenda('Quadro %d - %s' % (self.nquad, titulo.rstrip('.')))
        t = self.d.add_table(rows=len(tab), cols=ncol); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, linha in enumerate(tab):
            for j in range(ncol):
                c = t.cell(i, j); margens_cel(c, 0.12); p = c.paragraphs[0]
                fmt(p, WD_ALIGN_PARAGRAPH.LEFT if i else WD_ALIGN_PARAGRAPH.CENTER, entre=1.0)
                rico(p, linha[j] if j < len(linha) else '', 10, negrito=(i == 0))
                if i == 0: sombrear(c, 'D9E6F2')
            if i == 0:
                trPr = t.rows[0]._tr.get_or_add_trPr(); e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); trPr.append(e)
        self._fonte_il()

    def blocos(self, blocos, nivel_base=2):
        """Renderiza blocos; títulos ## -> h2 e ### -> h3."""
        for b in blocos:
            k = b[0]
            if k == 'h':
                (self.h2 if b[1] <= nivel_base else self.h3)(b[2])
            elif k == 'p': self.par(b[1], b[2])
            elif k == 'lista': self.lista(b[1])
            elif k == 'objetivos': self.lista(['- ' + x for x in b[1]])
            elif k == 'box': self.box(b[1], b[2])
            elif k == 'citacao': self.citacao(b[1])
            elif k == 'quadro': self.quadro(b[1], b[2])
            elif k == 'sinais':
                ss = b[2]; grupos = [ss[i:i + 4] for i in range(0, len(ss), 4)]
                if len(grupos) > 1 and len(grupos[-1]) == 1:
                    grupos[-2:] = [grupos[-2][:3], grupos[-2][3:] + grupos[-1]] if len(grupos[-2]) == 4 else grupos[-2:]
                for gi, g in enumerate(grupos):
                    suf = ' (parte %d de %d)' % (gi + 1, len(grupos)) if len(grupos) > 1 else ''
                    self.figura('Fichas de sinais: ' + b[1] + suf, figuras.fig_sinais(g))
            elif k == 'maos':
                ok = [c for c in b[2] if figuras.mao(c.upper(), 50)]
                if ok: self.figura(b[1], figuras.fig_maos(ok))
            elif k == 'fluxo':
                if 2 <= len(b[2]) <= 6: self.figura(b[1], figuras.fig_fluxo(b[2]))
            elif k == 'linha':
                its = b[2]
                for gi in range(0, len(its), 5):
                    self.figura(b[1] + ('' if len(its) <= 5 else ' (parte %d)' % (gi // 5 + 1)), figuras.fig_linha(its[gi:gi + 5]))
            elif k == 'alfabeto': self.figura('Alfabeto manual da Libras (mão direita, vista de quem observa o sinalizador)', figuras.fig_alfabeto())
            elif k == 'numeros': self.figura('Numerais de 0 a 4 em Libras', figuras.fig_numeros())
            elif k == 'parametros': self.figura('Os cinco parâmetros que formam um sinal', figuras.fig_parametros())
            elif k == 'locais': self.figura('Principais pontos de articulação dos sinais', figuras.fig_locais())

    def referencias(self, refs):
        self.h1('Referências', numerado=False)
        for r in refs:
            p = self.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.LEFT, entre=1.0, depois=12); rico(p, r, 12)

    def salvar(self, caminho):
        self.d.save(caminho)


# ------------------------------------------------------------------ referências citadas
def refs_citadas(texto):
    usados = []
    for r in BANCO:
        formas = [r['cite']]
        autor, ano = r['cite'].rsplit(', ', 1)
        formas.append('%s (%s)' % (autor.replace('; ', ' e '), ano)); formas.append('%s (%s' % (autor, ano))
        if r.get('alt'): formas.append(r['alt'])
        if any(f in texto for f in formas): usados.append(r)
    return usados


def citacoes_desconhecidas(texto):
    conhecidos = set(r['cite'] for r in BANCO)
    achados = set()
    for m in re.finditer(r'\(([^()]{3,160})\)', texto):
        for parte in m.group(1).split(';'):
            pass
        for mm in re.finditer(r"([A-ZÁÉÍÓÚÂÊÔÃÕÇ][\w'’\-]+(?:; [A-ZÁÉÍÓÚÂÊÔÃÕÇ][\w'’\-]+)*), (\d{4}[a-z]?)", m.group(1)):
            c = '%s, %s' % (mm.group(1), mm.group(2))
            if c not in conhecidos and not any(k.endswith(c) for k in conhecidos): achados.add(c)
    for mm in re.finditer(r"\b([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-zà-ú\-]+(?: e [A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-zà-ú\-]+)?) \((\d{4}[a-z]?)\)", texto):
        c = '%s, %s' % (mm.group(1).replace(' e ', '; '), mm.group(2))
        if c not in conhecidos and not any(k.endswith(c) for k in conhecidos): achados.add(c)
    return sorted(achados)


# ------------------------------------------------------------------ PDF
def para_pdf(docx):
    d = os.path.dirname(docx)
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', d, docx], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    return docx[:-5] + '.pdf'


def norm(t):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t)).strip().upper()


def paginas_dos_titulos(pdf, entradas):
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    pags = [[norm(l) for l in p.split('\n')] for p in txt.split('\f')]
    res = []; ini = 0
    # a busca começa depois do sumário (linhas com pontilhado)
    for i, p in enumerate(pags):
        if any('....' in l for l in p): ini = i + 1
    atual = ini
    for nivel, t in entradas:
        alvo = norm(t)[:45]; achou = None
        for i in range(atual, len(pags)):
            if any(l.startswith(alvo) or (len(l) > 8 and alvo.startswith(l) and len(l) > len(alvo) * 0.6) for l in pags[i]):
                achou = i; break
        if achou is None:
            achou = atual; aviso('Título não localizado no PDF: ' + t[:60])
        atual = achou; res.append(achou)  # índice físico (capa = 0) == número impresso
    return res, len(pags)


# ------------------------------------------------------------------ apostila do módulo
def secoes_modulo(txt):
    partes = {}; atual = None
    for l in txt.replace('\r', '').split('\n'):
        m = re.match(r'^##\s+(.*)$', l.strip())
        if m:
            atual = norm(m.group(1)); partes[atual] = []; continue
        if l.startswith('# '): partes['TITULO'] = [l[2:].strip()]; continue
        if atual: partes[atual].append(l)
    return {k: '\n'.join(v).strip() for k, v in partes.items()}


def achar(partes, *chaves):
    for k, v in partes.items():
        if any(c in k for c in chaves): return v
    return ''


def montar_modulo(n, saida_dir, gab_dir):
    pasta = os.path.join(FONTES, 'm%02d' % n); titulo = MODULOS[n]
    aulas = []
    for a in range(1, 5):
        t = open(os.path.join(pasta, 'aula%d.md' % a), encoding='utf-8').read()
        bl = ler_blocos(t); tit = next((b[2] for b in bl if b[0] == 'h' and b[1] == 1), 'Aula %d' % a)
        tit = re.sub(r'^Aula\s*\d+\s*[-–—:]\s*', '', tit, flags=re.I)
        aulas.append((tit, [b for b in bl if not (b[0] == 'h' and b[1] == 1)], t))
    mod = secoes_modulo(open(os.path.join(pasta, 'modulo.md'), encoding='utf-8').read())
    todo = '\n'.join(a[2] for a in aulas) + '\n' + '\n'.join(mod.values())
    refs = refs_citadas(todo)
    for c in citacoes_desconhecidas(todo): aviso('M%02d: citação fora do banco: %s' % (n, c))
    base = 'Libras_Modulo_%02d_%s' % (n, re.sub(r'[^A-Za-z0-9]+', '_', unicodedata.normalize('NFKD', titulo).encode('ascii', 'ignore').decode()).strip('_'))
    capa = gerar_capa([CURSO, 'Módulo %d – %s' % (n, titulo), 'Carga horária: 20 horas'], os.path.join(RAIZ, 'img', 'capa_m%02d.jpg' % n))
    docx = os.path.join(saida_dir, base + '.docx')

    def construir(paginas):
        D = Doc()
        D.capa(capa)
        D.rosto(CURSO, 'Módulo %d – %s' % (n, titulo),
                'Apostila do Módulo %d do curso livre de formação inicial e continuada %s, ofertado na modalidade de educação a distância (EAD) autoinstrucional. Carga horária do módulo: 20 horas.' % (n, CURSO))
        D.quebra_pagina()
        marc = len(D.d.paragraphs)
        D.sumario_pagina(construir.entradas, paginas) if construir.entradas else None
        D.iniciar_textual()
        D.h1('Apresentação do módulo', nova_pagina=False)
        p = D.par('**Módulo %d – %s**' % (n, titulo)); p.paragraph_format.first_line_indent = Cm(0)
        p = D.par('**Carga horária:** 20 horas (4 aulas de 5 horas)'); p.paragraph_format.first_line_indent = Cm(0)
        D.blocos([b for b in ler_blocos(achar(mod, 'APRESENTA')) if b[0] != 'h'])
        D.h2('Objetivos do módulo'); D.blocos(ler_blocos(achar(mod, 'OBJETIVO')))
        D.h2('Organização da carga horária')
        D.quadro('Aulas e carga horária do Módulo %d' % n,
                 [['Aula', 'Título', 'Carga horária']] + [['Aula %d' % (i + 1), a[0], '5 h'] for i, a in enumerate(aulas)] + [['Total', '', '20 h']])
        for i, (tit, bl, _) in enumerate(aulas):
            D.h1('Aula %d – %s' % (i + 1, tit))
            obj = [b for b in bl if b[0] == 'objetivos']; resto = [b for b in bl if b[0] != 'objetivos']
            D.h2('Objetivos de aprendizagem')
            D.par('Ao final desta aula, com carga horária de 5 horas, você deverá ser capaz de:')
            if obj: D.blocos(obj)
            D.blocos(resto)
        D.h1('Avaliação do módulo')
        D.par('Responda às dez questões a seguir, que abrangem as quatro aulas do módulo. Cada questão tem apenas uma alternativa correta e vale 1,0 ponto. Para aprovação no módulo, é necessário aproveitamento mínimo de 70% (7 acertos). O gabarito comentado é disponibilizado em arquivo separado.')
        for q in questoes:
            p = D.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, antes=10, com_prox=True); rico(p, '**%s** %s' % (q[0], q[1]))
            for j, alt in enumerate(q[2]):
                pa = D.d.add_paragraph(); fmt(pa, WD_ALIGN_PARAGRAPH.JUSTIFY, entre=1.15, esq=1.25, com_prox=(j < len(q[2]) - 1)); rico(pa, alt)
        D.h1('Glossário', numerado=False)
        for it in gloss:
            p = D.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, depois=4); rico(p, it)
        D.referencias([r['ref'] for r in refs])
        construir.entradas = D.sumario
        D.salvar(docx)
        return D

    # questões
    questoes = []; atual = None
    for l in achar(mod, 'AVALIA').split('\n'):
        s = l.strip()
        if not s: continue
        m = re.match(r'^\**(\d+)[.)]\**\s*(.*)$', s)
        if m and not re.match(r'^[a-e]\)', s):
            atual = [m.group(1) + '.', m.group(2).strip().strip('*'), []]; questoes.append(atual)
        elif atual and re.match(r'^[-*\s]*[a-eA-E]\)', s):
            atual[2].append(re.sub(r'^[-*\s]*', '', s))
        elif atual:
            if atual[2]: atual[2][-1] += ' ' + s
            else: atual[1] += ' ' + s
    if len(questoes) != 10: aviso('M%02d: %d questões na avaliação' % (n, len(questoes)))
    gloss = [re.sub(r'^[-*•]\s+', '', l.strip()) for l in achar(mod, 'GLOSS').split('\n') if l.strip()]
    construir.entradas = []
    construir(None)                       # 1ª passada: coleta títulos
    construir(None); pdf = para_pdf(docx)  # 2ª: sumário com marcadores
    pags, total = paginas_dos_titulos(pdf, construir.entradas)
    construir(pags); pdf = para_pdf(docx)  # 3ª: sumário com páginas
    pags2, total = paginas_dos_titulos(pdf, construir.entradas)
    if pags2 != pags:
        construir(pags2); pdf = para_pdf(docx); pags2, total = paginas_dos_titulos(pdf, construir.entradas)
    # laudas por aula
    ini = [pg for (niv, t), pg in zip(construir.entradas, pags2) if niv == 1]
    tits = [t for (niv, t) in construir.entradas if niv == 1]
    laudas = {}
    for i, t in enumerate(tits):
        if ' AULA ' in ' ' + t: laudas[t[:10]] = (ini[i + 1] - ini[i]) if i + 1 < len(ini) else 0
    # gabarito
    gab = montar_gabarito(n, titulo, achar(mod, 'GABARITO'), gab_dir)
    return {'modulo': n, 'docx': docx, 'pdf': pdf, 'paginas': total, 'laudas': laudas, 'gabarito': gab, 'refs': len(refs)}


def montar_gabarito(n, titulo, texto, gab_dir):
    D = Doc()
    for t, tam in ((INSTITUICAO, 12), (CURSO.upper(), 12), ('Módulo %d – %s' % (n, titulo), 12), ('GABARITO DA AVALIAÇÃO DO MÓDULO', 14)):
        p = D.d.add_paragraph(); fmt(p, WD_ALIGN_PARAGRAPH.CENTER, depois=6); run(p, t, tam, True)
    D.par('Cada questão vale 1,0 ponto. Aproveitamento mínimo para aprovação no módulo: 70% (7 acertos).')
    linhas = [['Questão', 'Resposta', 'Justificativa']]
    for l in texto.split('\n'):
        m = re.match(r'^[-*\s]*\**(\d+)[.)]\**\s*\**([a-eA-E])\)?\**\s*[-–—:.)]*\s*(.*)$', l.strip())
        if m: linhas.append([m.group(1), m.group(2).lower(), m.group(3).strip()])
    if len(linhas) != 11: aviso('M%02d: gabarito com %d linhas' % (n, len(linhas) - 1))
    D.quadro('Gabarito comentado da avaliação do Módulo %d' % n, linhas)
    base = os.path.join(gab_dir, 'Gabarito_Modulo_%02d.docx' % n)
    D.salvar(base); para_pdf(base)
    return base


def montar_plano(saida_dir):
    txt = open(os.path.join(FONTES, 'plano.md'), encoding='utf-8').read()
    bl = ler_blocos(txt); refs = refs_citadas(txt)
    for c in citacoes_desconhecidas(txt): aviso('Plano: citação fora do banco: %s' % c)
    capa = gerar_capa([CURSO, 'Plano Pedagógico do Curso', 'Carga horária: 200 horas'], os.path.join(RAIZ, 'img', 'capa_plano.jpg'))
    docx = os.path.join(saida_dir, 'Plano_Pedagogico_Libras_Formacao_Basica.docx')
    est = {'e': []}

    def construir(paginas):
        D = Doc(); D.capa(capa)
        D.rosto(CURSO, 'Plano Pedagógico do Curso', 'Plano pedagógico do curso livre de formação inicial e continuada %s, ofertado na modalidade de educação a distância (EAD) autoinstrucional. Carga horária total: 200 horas.' % CURSO)
        D.quebra_pagina()
        if est['e']: D.sumario_pagina(est['e'], paginas)
        D.iniciar_textual(); primeiro = True; grupo = []
        def despejar():
            if grupo: D.blocos(grupo); grupo.clear()
        for b in bl:
            if b[0] == 'h' and b[1] == 1:
                despejar(); D.h1(b[2], nova_pagina=not primeiro); primeiro = False
            else: grupo.append(b)
        despejar()
        D.referencias([r['ref'] for r in refs]); est['e'] = D.sumario; D.salvar(docx)
    construir(None); construir(None); pdf = para_pdf(docx)
    pags, total = paginas_dos_titulos(pdf, est['e'])
    construir(pags); pdf = para_pdf(docx); p2, total = paginas_dos_titulos(pdf, est['e'])
    if p2 != pags: construir(p2); para_pdf(docx)
    return {'docx': docx, 'paginas': total, 'refs': len(refs)}



if __name__ == '__main__':
    if sys.argv[1:2] == ['plano']:
        d = os.path.join(RAIZ, 'entrega', 'Curso_Libras_Formacao_Basica'); os.makedirs(d, exist_ok=True)
        print(montar_plano(d)); [print('AVISO:', a) for a in AVISOS]; sys.exit()
    mods = [int(x) for x in sys.argv[1:]] or list(range(1, 11))
    saida = os.path.join(RAIZ, 'entrega', 'Curso_Libras_Formacao_Basica', 'Apostilas'); gab = os.path.join(RAIZ, 'entrega', 'Curso_Libras_Formacao_Basica', 'Gabaritos')
    os.makedirs(saida, exist_ok=True); os.makedirs(gab, exist_ok=True)
    for n in mods:
        r = montar_modulo(n, saida, gab)
        print(json.dumps(r, ensure_ascii=False))
    for a in AVISOS: print('AVISO:', a)
