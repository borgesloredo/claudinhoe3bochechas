# Curso livre: Linux – Fundamentos, Comandos e Administração Básica

Grupo Bolsa+ Brasil · EAD autoinstrucional · 200 h · 8 módulos de 25 h · 40 aulas de 5 h.

- `entregaveis/` — plano pedagógico, 8 apostilas e 8 gabaritos, em DOCX e PDF (ver `entregaveis/LEIA-ME.txt`).
- `fonte/` — conteúdo em Markdown restrito (`conteudo/modN/`), banco de referências (`refs/`) e o gerador ABNT (`tools/`).

Regerar um módulo (requer python-docx, pypdf, Pillow e LibreOffice), a partir de `fonte/`:

```bash
python3 tools/lint.py N && python3 tools/montar.py N
```
