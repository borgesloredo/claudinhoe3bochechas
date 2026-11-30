---
name: motion-app-premium
description: Cria motion premium de marca no estilo "app de banco/fintech" (nível Nubank) — celular com a UI do app, objetos 3D renderizados (moeda, cartão, pote), lista de produtos com objeto trocando, maré/onda da marca e end card — em 16:9 e Reel 9:16, com HyperFrames (HTML→vídeo) + renders 3D gerados (Higgsfield ou outro gerador de imagem/vídeo). Use quando pedirem motion de app, vídeo de marca, vídeo de produto digital, "igual ao do Nubank", Reel de fintech/SaaS ou para adaptar esse vídeo a outra marca.
---

# Motion de app premium (16:9 + Reel 9:16)

Receita aprovada em 30/11/2026 depois de 4 rodadas de reprovação. O exemplo completo (banco fictício "maré") está em `templates/`. Leia `references/licoes.md` antes de começar: é o que separa "premium" de "cara de IA".

## Regra de ouro
Fique no **gênero da referência** (motion de app: fundo claro, celular, UI real, lista com objeto trocando, objeto 3D, end card) e suba só o **acabamento**. Não copie as cenas da referência trocando o logo; não troque o gênero por filme com gente.
- **3D sempre renderizado** (luz, material, sombra de verdade). Nunca 3D feito em CSS.
- **Informação dentro da UI do app**, nunca em cards brancos soltos ao lado do celular.
- **Objeto 3D solto no fundo**, nunca dentro de caixa/painel com sombra.
- **Marca de terceiro** (Pix, Visa, Apple Pay) aparece com o **logo oficial** em 3D, nunca com objeto genérico.

## Ferramentas
- **HyperFrames**: `npx hyperframes init|check|snapshot|render` (HTML + GSAP → MP4, determinístico). Se houver a skill `hyperframes` instalada, siga o contrato dela. Rode com `HYPERFRAMES_NO_TELEMETRY=1`.
- **Gerador 3D**: Higgsfield (MCP `higgsfield`: `generate_image_batch`, `generate_video_batch`, `jobs_wait`, `media_upload`) com GPT Image 2.6 `quality:high` 2k e Seedance 2.5 `omni_reference` + `start_image` 1080p 5 s sem áudio. Outro gerador serve se respeitar `references/prompts.md`.
- **Python 3 + Pillow**, **ffmpeg**, um **TTS** para a VO (ex.: Gemini TTS) e um **ASR** com tempo por palavra (ex.: faster-whisper).

## Fluxo
1. **Marca.** Escreva `BRAND-LOCK.md` (modelo: `templates/BRAND-LOCK.example.md`): nome, 5 cores com papel, fonte, símbolo SVG, motion, "nunca". Marca fictícia leva no fim "Banco fictício · peça conceito" e nenhuma taxa real.
2. **Roteiro + VO (~18 s).** 6 a 8 frases curtas. Arco: dor ("o dinheiro escorre") → virada com o recurso visual da marca (onda/maré) → app mostrando o ganho → produtos (lista) → payoff → logo. Gere a VO e tire o tempo de cada palavra. Toda animação fica amarrada à palavra (+0,3 s de atraso da VO). Transcreva a VO antes de usar: TTS erra ("Tem dia" sai "tendia").
3. **Renders** (`references/prompts.md`): moeda da marca, celular com **tela verde chroma lisa**, cartão, pote/objeto do produto, logo de terceiro a partir do PNG oficial. Todos no **mesmo fundo creme do filme** (ex. `#FCF1EA`). Anime 1 ou 2 em vídeo (moeda girando, pote enchendo). Confira cada imagem antes de seguir (logo deformado, verde com reflexo).
4. **Tela do app no celular.** `python3 scripts/screen_map.py phone.png --canvas 1920x1080 --ui 400x948 --out-img hf/assets/img/phone.jpg` gera o `matrix3d` do `#ui` e troca o verde por quase-preto. A UI é HTML vivo (saldo contando, líquido subindo, extrato entrando).
5. **Composição.** Copie `templates/index-16x9.html` e troque textos, cores, assets e tempos. Cenas do template:
   - S1 moedas flutuam e caem, "escorre." pinga letra a letra;
   - S2 onda coral (SVG) cobre a tela;
   - S3 zoom de 14x de dentro do líquido da UI até o celular, depois punch-in de 1,5x para a UI ficar legível;
   - S4 lista Pix/Cartão/Reserva com barra, e o objeto 3D trocando à direita, sem caixa;
   - S5 o pote em vídeo, com crossfade a partir do mesmo enquadramento;
   - S6 a maré sobe e o end card fecha (símbolo enchendo, wordmark, tagline).
6. **Check + snapshot** (`npx hyperframes check --json`, `snapshot --at t1,t2,...`) nos pontos de transição. Olhe as imagens e corrija colisão de texto, quadro vazio e faixa clara no zoom. `content_overlap` na saída de um texto e na entrada do próximo, com máscara, costuma ser falso positivo: confira no quadro.
7. **Render** (`npx hyperframes render -o out/silent.mp4`, ~10–15 min para 20 s em CPU) → áudio com `scripts/mix_audio.py` (VO + música com ducking + SFX nos frames das ações) → mux `ffmpeg -c:v libx264 -crf 20 -c:a aac` → `scripts/review_sheet.sh` e crítica dura contra a referência.
8. **Reel 9:16.** Use `templates/index-9x16.html`:
   - mesmo timeline e mesmo mix;
   - título em cima, objeto embaixo;
   - foto 16:9 do celular dentro de `#rig` com `scale(1.3)` e borda com máscara suave (a UI vai junto);
   - vídeo 16:9 do objeto a ~0,8x, com máscara em cima e embaixo sobre fundo da mesma cor;
   - recalcule as `transform-origin` dos zooms.

## Armadilhas que já custaram uma rodada
- **autoAlpha + tween de opacity no mesmo elemento**: quando o render vai ao fim e volta, o texto some no início. Mostre e esconda com `tl.set(sel,{visibility})` e anime só `opacity`.
- **Origem do zoom de dentro do líquido** fora do líquido gera uma faixa clara no primeiro quadro. Mapeie o ponto da UI para o canvas (`ui_center_on_canvas` / homografia) e confira o snapshot.
- **Máscara de texto com acento** (é, ã): parta de `yPercent:135`, não de 110.
- **Vídeo gerado que gira** (moeda) mostra o perfil no meio do giro: use `data-media-start` no trecho em que o logo está de frente.
- **Vídeo gerado com push-in** (pote) cresce até a borda: deixe o texto longe e use máscara de borda suave.
- **`letterSpacing` em tween** reprova no check. Anime `scale`.
- **Painel que abre na cena seguinte**: dentro do painel, mostre o MESMO enquadramento do vídeo seguinte (mesmo offset) e faça crossfade. O corte fica invisível.
- **Música** da incompetech (Kevin MacLeod) é CC BY 4.0: ponha o crédito na legenda.
- **Custo de referência** (Higgsfield, 30/11): imagem GPT 2.6 high 2k de ~10 a ~130 créditos (com imagem de referência saiu caro); Seedance 1080p 5 s ~150+. O pacote inteiro (16:9 + Reel) custou ~1.250 créditos com as rodadas de erro.

## Entrega
`out/<marca>_16x9.mp4` e `out/<marca>_reel.mp4`, `REVIEW.md` com o que foi corrigido e o que ficou de limite (o que não foi conferido, como a música, diga que não conferiu).
