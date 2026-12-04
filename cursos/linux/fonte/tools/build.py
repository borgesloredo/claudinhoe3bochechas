"""Montador ABNT: conteudo .md -> DOCX (python-docx) -> PDF (LibreOffice), sumario em duas passagens."""
import os, re, json, subprocess, sys, shutil, hashlib
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import parser as P, figs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = 'Arial'; ANO = '2026'; ACESSO = '4 dez. 2026'
J, C, L, R = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT

def load_bank(extra=None):
    bank = json.load(open(os.path.join(ROOT, 'refs', 'banco.json'), encoding='utf-8'))
    if extra and os.path.exists(extra):
        bank.update(json.load(open(extra, encoding='utf-8')))
    return bank

class Doc:
    def __init__(self, bank, figdir):
        self.d = Document(); self.bank = bank; self.used = []; self.figdir = figdir
        self.nfig = self.nquad = self.ntab = 0
        self.heads = []  # (level, text) na ordem
        self.erros = []
        os.makedirs(figdir, exist_ok=True)
        st = self.d.styles['Normal']; st.font.name = FONT; st.font.size = Pt(12)
        st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
        for lv in (1, 2, 3):
            h = self.d.styles['Heading %d' % lv]; h.font.name = FONT; h.font.size = Pt(12)
            h.font.color.rgb = RGBColor(0, 0, 0); h.font.bold = lv != 3 or True; h.font.italic = (lv == 3)
            rf = h.element.rPr.rFonts
            for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), FONT)
            for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
                if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
            pf = h.paragraph_format; pf.space_before = Pt(18 if lv > 1 else 0); pf.space_after = Pt(12)
            pf.line_spacing = 1.5; pf.alignment = L; pf.keep_with_next = True
        s = self.d.sections[0]; self._page(s, 0, 0, 0, 0)

    def _page(self, s, top, left, bottom, right):
        s.page_width = Cm(21); s.page_height = Cm(29.7)
        s.top_margin = Cm(top); s.left_margin = Cm(left); s.bottom_margin = Cm(bottom); s.right_margin = Cm(right)
        s.header_distance = Cm(2 if top else 0); s.footer_distance = Cm(1 if top else 0)

    # ---------- inline ----------
    def cite(self, m):
        narr = m.group(1) == '!'; body = m.group(2)
        loc = ''
        if '|' in body: body, loc = body.split('|', 1); loc = loc.strip()
        keys = [k.strip().lstrip('@') for k in re.split(r'[\s,;]+', body) if k.strip()]
        parts = []
        for k in keys:
            if k not in self.bank:
                self.erros.append('citacao sem referencia: ' + k); parts.append('[VERIFICAR: %s]' % k); continue
            if k not in self.used: self.used.append(k)
            b = self.bank[k]
            if narr: parts.append('%s (%s%s)' % (b.get('narr', b['autor']), b['ano'], ', ' + loc if loc else ''))
            else: parts.append('%s, %s%s' % (b['autor'], b['ano'], ', ' + loc if loc else ''))
        return ' e '.join(parts) if narr else '(' + '; '.join(parts) + ')'

    def runs(self, p, text, size=None, bold=None, italic=None, color=None):
        text = P.CITE.sub(self.cite, text)
        bs = it = False
        for seg in re.split(r'(`[^`]+`)', text):
            if not seg: continue
            if seg.startswith('`') and seg.endswith('`') and len(seg) > 2:
                r = p.add_run(seg[1:-1]); r.font.name = 'Courier New'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Courier New')
                if size: r.font.size = Pt(size)
                if bold or bs: r.bold = True
                if italic or it: r.italic = True
                continue
            # alterna estados; '*' isolado entre espacos/digitos e mantido literal
            parts = re.split(r'(\*\*\*|\*\*|\*)', seg)
            for k, tok in enumerate(parts):
                if tok in ('***', '**', '*'):
                    prev = parts[k - 1] if k else ''; nxt = parts[k + 1] if k + 1 < len(parts) else ''
                    literal = tok == '*' and ((prev[-1:].isspace() or prev == '') and (nxt[:1].isspace() or nxt == '')) and not it
                    if not literal:
                        if tok == '***': bs = not bs; it = not it
                        elif tok == '**': bs = not bs
                        else: it = not it
                        continue
                if not tok: continue
                r = p.add_run(tok)
                if bold or bs: r.bold = True
                if italic or it: r.italic = True
                if size: r.font.size = Pt(size)
                if color: r.font.color.rgb = RGBColor.from_string(color)
        return p

    def runs_bold_mixed(self, p, inner, size, color):
        for t2 in re.split(r'(\*[^*]+\*)', inner):
            if not t2: continue
            it = t2.startswith('*') and t2.endswith('*') and len(t2) > 2
            r = p.add_run(t2[1:-1] if it else t2); r.bold = True
            if it: r.italic = True
            if size: r.font.size = Pt(size)
            if color: r.font.color.rgb = RGBColor.from_string(color)

    def para(self, text='', align=J, indent=1.25, spacing=1.5, size=None, bold=None, italic=None, left=0, after=0, before=0, keep=False, cont=None, hang=None):
        p = (cont or self.d).add_paragraph(); pf = p.paragraph_format
        pf.alignment = align; pf.line_spacing = spacing; pf.space_after = Pt(after); pf.space_before = Pt(before)
        if hang is not None: pf.left_indent = Cm(left + hang); pf.first_line_indent = Cm(-hang)
        else:
            pf.left_indent = Cm(left)
            if indent: pf.first_line_indent = Cm(indent)
        if keep: pf.keep_with_next = True
        if text: self.runs(p, text, size=size, bold=bold, italic=italic)
        return p

    def heading(self, level, text, num=None, pagebreak=None, center=False, toc=True):
        label = ('%s %s' % (num, text)) if num else text
        if level == 1: label = label.upper()
        h = self.d.add_heading(level=level); self.runs(h, label)
        if level == 1: h.paragraph_format.page_break_before = True
        if center: h.paragraph_format.alignment = C
        if toc: self.heads.append((level, label))
        else: self.heads.append((level, None))
        return h

    # ---------- blocos ----------
    def shade(self, cell, fill):
        tcPr = cell._element.get_or_add_tcPr(); sh = OxmlElement('w:shd')
        sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), fill); tcPr.append(sh)

    def borders(self, cell, **kw):
        tcPr = cell._element.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
        for edge in ('top', 'left', 'bottom', 'right'):
            v = kw.get(edge)
            e = OxmlElement('w:' + edge)
            if v: e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(v[0])); e.set(qn('w:color'), v[1]); e.set(qn('w:space'), '0')
            else: e.set(qn('w:val'), 'nil')
            b.append(e)
        tcPr.append(b)

    def margins(self, cell, v=140):
        tcPr = cell._element.get_or_add_tcPr(); m = OxmlElement('w:tcMar')
        for edge in ('top', 'left', 'bottom', 'right'):
            e = OxmlElement('w:' + edge); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); m.append(e)
        tcPr.append(m)

    def box(self, b):
        cores = {'saiba': ('E8F1FA', '1C75BC'), 'atencao': ('E8F5EC', '2BA84A'), 'exemplo': ('F2F4F5', '5B6770')}
        fill, col = cores[b['kind']]
        t = self.d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0); self.shade(c, fill); self.margins(c, 160)
        self.borders(c, left=(36, col), top=(4, col), bottom=(4, col), right=(4, col))
        p = c.paragraphs[0]; p.paragraph_format.line_spacing = 1.5; p.paragraph_format.space_after = Pt(2)
        titulo = P.BOX[b['kind']] + ((': ' + b['titulo']) if b['titulo'] else '')
        self.runs(p, titulo, bold=True, color=col if b['kind'] != 'exemplo' else '333D44')
        self.blocks(b['blocks'], cont=c, inbox=True)
        self.para('', spacing=1.0, indent=0)

    def code(self, b, cont=None):
        t = (cont or self.d).add_table(rows=1, cols=1); c = t.cell(0, 0); self.shade(c, 'F3F3F3'); self.margins(c, 110)
        self.borders(c, left=(4, '9AA5AD'), top=(4, '9AA5AD'), bottom=(4, '9AA5AD'), right=(4, '9AA5AD'))
        p = c.paragraphs[0]; p.paragraph_format.line_spacing = 1.0
        for k, ln in enumerate(b['lines']):
            if k: p.add_run().add_break()
            r = p.add_run(ln); r.font.name = 'Courier New'; r.font.size = Pt(10)
            r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Courier New')
        if cont is None: self.para('', spacing=1.0, indent=0)
        else: cont.add_paragraph().paragraph_format.line_spacing = 1.0

    def fonte(self, attrs, cont=None):
        f = attrs.get('fonte', '').strip().lstrip('@')
        if f and f in self.bank:
            if f not in self.used: self.used.append(f)
            b = self.bank[f]; txt = 'Fonte: elaborado pelo autor (%s), com base em %s (%s).' % (ANO, b.get('narr', b['autor']), b['ano'])
        else:
            if f: self.erros.append('fonte de ilustracao sem referencia: ' + f)
            txt = 'Fonte: elaborado pelo autor (%s).' % ANO
        self.para(txt, align=C, indent=0, spacing=1.0, size=10, after=12, before=4, cont=cont)

    def fig(self, b):
        a = b['attrs']; tipo = a.get('tipo', 'fluxo')
        if tipo not in figs.TIPOS: self.erros.append('tipo de figura invalido: ' + tipo); return
        self.nfig += 1
        h = hashlib.md5((tipo + '\n'.join(b['lines'])).encode()).hexdigest()[:12]
        path = os.path.join(self.figdir, 'fig_%s.png' % h)
        w, hh = figs.render(tipo, [re.sub(r'\*+|`', '', x) if tipo not in ('terminal',) else x for x in b['lines']], path)
        self.para('Figura %d – %s' % (self.nfig, a.get('titulo', '').replace('`', '')), align=C, indent=0, spacing=1.0, size=10, before=6, after=4, keep=True)
        p = self.para('', align=C, indent=0, spacing=1.0, keep=True)
        wcm = 15.5 if tipo != 'terminal' else 15.5; hcm = wcm * hh / w
        if hcm > 19: wcm *= 19 / hcm
        p.add_run().add_picture(path, width=Cm(wcm))
        self.fonte(a)

    def table(self, b):
        rows = b['rows']
        if not rows: self.erros.append('quadro/tabela vazio'); return
        a = b['attrs']; quadro = b['t'] == 'quadro'
        if quadro: self.nquad += 1; cap = 'Quadro %d – %s' % (self.nquad, a.get('titulo', ''))
        else: self.ntab += 1; cap = 'Tabela %d – %s' % (self.ntab, a.get('titulo', ''))
        self.para(cap, align=C, indent=0, spacing=1.0, size=10, before=6, after=4, keep=True)
        nc = max(len(r) for r in rows)
        t = self.d.add_table(rows=len(rows), cols=nc); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        if quadro: t.style = 'Table Grid'
        t.autofit = False
        wts = []
        for j in range(nc):
            mx = max(len(re.sub(r'[*`]', '', r[j])) if j < len(r) else 0 for r in rows)
            wts.append(min(max(mx, 7), 55))
        tot = float(sum(wts)); wcm = [max(1.6, 16.0 * w / tot) for w in wts]; sc = 16.0 / sum(wcm); wcm = [w * sc for w in wcm]
        for j in range(nc): t.columns[j].width = Cm(wcm[j])
        tblPr = t._tbl.tblPr
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        for old_w in tblPr.findall(qn('w:tblW')): tblPr.remove(old_w)
        tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(16.0 / 2.54 * 1440))); tw.set(qn('w:type'), 'dxa'); tblPr.append(tw)
        for i, r in enumerate(rows):
            trPr = t.rows[i]._tr.get_or_add_trPr(); e = OxmlElement('w:cantSplit'); e.set(qn('w:val'), 'true'); trPr.append(e)
            for j in range(nc): t.cell(i, j).width = Cm(wcm[j])
            for j in range(nc):
                c = t.cell(i, j); txt = r[j] if j < len(r) else ''
                p = c.paragraphs[0]; p.paragraph_format.line_spacing = 1.0; p.paragraph_format.alignment = L
                self.runs(p, txt.replace('<br>', ' '), size=10, bold=(i == 0) or None)
                self.margins(c, 70)
                if i == 0: self.shade(c, 'DCE9F5')
                if not quadro:
                    k = ('000000')
                    self.borders(c, top=(8, k) if i <= 1 else None, bottom=(8, k) if i in (0, len(rows) - 1) else None)
            if i == 0:
                trPr = t.rows[0]._tr.get_or_add_trPr(); e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); trPr.append(e)
        self.fonte(a)

    def blocks(self, blocks, cont=None, inbox=False, nums=None):
        """nums: (prefixo H1, contador) para numerar h2/h3."""
        for b in blocks:
            t = b['t']
            if t == 'p' and b['text'].startswith('@@refs:'):
                ks = b['text'][7:].split()
                for k in ks:
                    if k not in self.bank: self.erros.append('ref inexistente: ' + k)
                for ref in sorted((self.bank[k]['ref'] for k in ks if k in self.bank), key=lambda x: re.sub(r'[*_]', '', x).lower()):
                    self.para(ref, align=L, indent=0, spacing=1.0, after=12)
            elif t == 'p':
                if inbox: self.para(b['text'], indent=0, cont=cont, after=4)
                else: self.para(b['text'])
            elif t == 'h2' and nums is not None:
                nums[1] += 1; nums[2] = 0; self.heading(2, b['text'], '%s.%d' % (nums[0], nums[1]))
            elif t == 'h3' and nums is not None:
                nums[2] += 1; self.heading(3, b['text'], '%s.%d.%d' % (nums[0], nums[1], nums[2]))
            elif t in ('h1', 'h2', 'h3'):
                self.para(b['text'], indent=0, bold=True, cont=cont)
            elif t == 'ul':
                for it in b['items']: self.para('•\t' + it, left=0 if inbox else 1.25, hang=0.6, cont=cont, indent=0)
            elif t == 'ol':
                for k, it in enumerate(b['items'], 1): self.para('%d.\t%s' % (k, it), left=0 if inbox else 1.25, hang=0.75, cont=cont, indent=0)
            elif t == 'alt':
                self.para(b['text'], left=1.25, hang=0.6, cont=cont, indent=0)
            elif t == 'quote':
                self.para(b['text'], left=4, indent=0, spacing=1.0, size=10, after=12, before=6, cont=cont)
            elif t == 'code': self.code(b, cont)
            elif t == 'box':
                if inbox: self.blocks(b['blocks'], cont=cont, inbox=True)
                else: self.box(b)
            elif t == 'fig':
                if inbox: self.erros.append('figura dentro de box')
                else: self.fig(b)
            elif t in ('quadro', 'tabela'):
                if inbox: self.erros.append('quadro dentro de box')
                else: self.table(b)
            elif t == 'erro': self.erros.append(b['text'])

    def referencias(self):
        self.heading(1, 'Referências', center=True)
        items = sorted((self.bank[k]['ref'] for k in self.used), key=lambda s: re.sub(r'[*_]', '', s).lower())
        for ref in items:
            self.para(ref, align=L, indent=0, spacing=1.0, after=12)

    # ---------- estrutura ----------
    def capa(self, img):
        p = self.d.paragraphs[0] if self.d.paragraphs else self.d.add_paragraph()
        p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
        p.add_run().add_picture(img, width=Cm(21), height=Cm(29.69))

    def nova_secao(self, header_num=None):
        s = self.d.add_section(WD_SECTION.NEW_PAGE); self._page(s, 3, 3, 2, 2)
        s.header.is_linked_to_previous = False; s.footer.is_linked_to_previous = False
        if header_num is not None:
            hp = s.header.paragraphs[0]; hp.alignment = R
            for typ, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
                r = hp.add_run(); r.font.size = Pt(10); r.font.name = FONT
                if typ:
                    e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), typ); r._element.append(e)
                else:
                    e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r._element.append(e)
            pg = OxmlElement('w:pgNumType'); pg.set(qn('w:start'), str(header_num)); s._sectPr.append(pg)
        return s

    def rosto(self, linhas_topo, titulo, subtitulo, nota, rodape):
        for l in linhas_topo: self.para(l, align=C, indent=0, bold=True)
        for _ in range(7): self.para('', indent=0)
        self.para(titulo, align=C, indent=0, bold=True)
        if subtitulo: self.para(subtitulo, align=C, indent=0)
        for _ in range(4): self.para('', indent=0)
        self.para(nota, left=7.5, indent=0, spacing=1.0)
        n = 7
        for _ in range(n): self.para('', indent=0)
        for l in rodape: self.para(l, align=C, indent=0)

    def sumario(self, entries):
        """entries: [(level, label, page)]"""
        p = self.para('SUMÁRIO', align=C, indent=0, bold=True, after=12); p.paragraph_format.page_break_before = True
        for level, label, page in entries:
            p = self.d.add_paragraph(); pf = p.paragraph_format; pf.line_spacing = 1.5; pf.space_after = Pt(0); pf.alignment = L
            label = re.sub(r'[*`]', '', label)
            m = re.match(r'^(\d+(?:\.\d+)*)\s+(.*)$', label)
            pf.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            if m:
                pf.left_indent = Cm(1.6); pf.first_line_indent = Cm(-1.6); pf.tab_stops.add_tab_stop(Cm(1.6))
                txt = m.group(1) + '\t' + m.group(2)
            else: txt = label
            r = p.add_run(txt + '\t' + str(page)); r.bold = (level == 1)

    def save(self, path): self.d.save(path)

def to_pdf(docx, outdir):
    prof = '/tmp/claude-0/s/010658049265/scratchpad/curso/tmp/lo_' + hashlib.md5(docx.encode()).hexdigest()[:8]
    subprocess.run(['soffice', '-env:UserInstallation=file://' + prof, '--headless', '--convert-to', 'pdf', '--outdir', outdir, docx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
    return os.path.join(outdir, os.path.splitext(os.path.basename(docx))[0] + '.pdf')

def outline_pages(pdf):
    from pypdf import PdfReader
    r = PdfReader(pdf); out = []
    def walk(items):
        for it in items:
            if isinstance(it, list): walk(it)
            else: out.append((it.title, r.get_destination_page_number(it) + 1))
    walk(r.outline)
    return out, len(r.pages)

def two_pass(make, docx_path, tmpdir):
    """make(toc_entries, start) -> Doc (ja montado). Retorna (heads com paginas, total de paginas)."""
    os.makedirs(tmpdir, exist_ok=True)
    doc = make(None, 1)
    tmp = os.path.join(tmpdir, os.path.basename(docx_path)); doc.save(tmp)
    pdf = to_pdf(tmp, tmpdir); out, total = outline_pages(pdf)
    heads = doc.heads
    if len(out) != len(heads): raise RuntimeError('outline %d != heads %d' % (len(out), len(heads)))
    first_text = out[0][1]
    start = first_text - 1
    paged = [(lv, lab, pg - 1) for (lv, lab), (_, pg) in zip(heads, out)]
    doc = make(paged, start); doc.save(docx_path)
    pdf = to_pdf(docx_path, os.path.dirname(docx_path)); out2, total2 = outline_pages(pdf)
    if [p for _, p in out2] != [p for _, p in out]:
        paged = [(lv, lab, pg - 1) for (lv, lab), (_, pg) in zip(doc.heads, out2)]
        doc = make(paged, out2[0][1] - 1); doc.save(docx_path); pdf = to_pdf(docx_path, os.path.dirname(docx_path)); out2, total2 = outline_pages(pdf)
    return doc, [(lv, lab, pg) for (lv, lab), (_, pg) in zip(doc.heads, out2)], total2
