# Templates

- `index-16x9.html` e `index-9x16.html`: filme aprovado (banco fictício maré, 19,6 s). Copie para `hf/index.html` de um projeto `npx hyperframes init`.
- Assets que o HTML espera em `hf/assets/`:
  - `img/coin.jpg`, `img/phone.jpg` (verde já trocado por `screen_map.py`), `img/card.jpg`, `img/jar.jpg`, `img/pix3d.jpg`;
  - `img/symbol.svg`, `img/wave-coral.svg` (estão aqui);
  - `vid/jar.mp4` (Seedance a partir do jar);
  - `fonts/Outfit.ttf` (Google Fonts, OFL).
- O que trocar por marca: cores em `:root`, textos (`#a1 #a2 #b1 #c1 #c2 #m1-3 #app #e1 #e2 #wmIn #tagIn #foot`), linhas do extrato (`.rw`), saldo/meta (`#amt`, `amt.v`), o `matrix3d` do `#ui` e a `transform-origin` do `#cam` (saída de `screen_map.py`) e os tempos `T(x)` (palavra da VO).
- `pix_symbol.svg`: símbolo oficial do Pix (Banco Central, via Wikimedia Commons), referência para o render 3D.
