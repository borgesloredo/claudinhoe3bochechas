# Plugins

Plugin = pacote de skills/comandos instalado de um marketplace (loja). Todos de terceiros: só link, sem cópia.

Instalar: `/plugin marketplace add <dono/repo>` e depois `/plugin install <plugin>@<marketplace>`.

**Para marcar que você usa:** troque o espaço vazio da sua coluna por ✅ e faça commit. Plugin novo: adicione uma linha.

| Plugin | O que faz | Origem | Matheus | Arthur | Lucas |
|---|---|---|:-:|:-:|:-:|
| `superpowers` | Brainstorm, plano, TDD, revisão | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `hookify` | Cria regras/hooks a partir de erros | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `pr-review-toolkit` | Revisão de PR com vários agentes | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `commit-commands` | Comandos de commit e PR | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `claude-code-setup` | Analisa o projeto e recomenda hooks, skills, MCPs e subagentes, sem alterar arquivos | [Anthropic](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | ✅ | | |
| `feature-dev` | Desenvolvimento guiado de funcionalidade | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `code-review` | Revisão de código | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `claude-md-management` | Mantém o CLAUDE.md | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `swift-lsp` | Suporte a Swift | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `vercel` | Deploy e ferramentas Vercel | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | ✅ | | |
| `document-skills` | docx, pdf, pptx, xlsx | [anthropics/skills](https://github.com/anthropics/skills) | ✅ | | |
| `example-skills` | Skills de exemplo (design, MCP, slides) | [anthropics/skills](https://github.com/anthropics/skills) | ✅ | | |
| `claude-api` | Referência da API da Anthropic | [anthropics/skills](https://github.com/anthropics/skills) | ✅ | | |
| `caveman` | Respostas curtas, menos token | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | ✅ | | |
| `ponytail` | Código mínimo | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | ✅ | | |
| `ui-ux-pro-max` | Design UI/UX, slides, marca | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ✅ | | |
| `context7` | Documentação atualizada de bibliotecas | [upstash/context7](https://github.com/upstash/context7) | ✅ | | |
| `understand-anything` | Grafo e guia de um código | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | ✅ | | |
| `hyperframes` | Vídeo em HTML/código | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | ✅ | | |
| `aia-harness` | Estrutura e auditoria de projetos | [leandrosilvaferreira/claude-plugins-registry](https://github.com/leandrosilvaferreira/claude-plugins-registry) | ✅ | | |

## Ferramentas externas

Ferramentas e plugins de terceiros catalogados por referência. Registro aqui não significa instalação nem aprovação para produção.

| Ferramenta | O que faz | Origem | Status |
|---|---|---|---|
| `G0DM0D3` | Interface de red team que disputa respostas entre dezenas de modelos usando prompts de jailbreak | [elder-plinius/G0DM0D3](https://github.com/elder-plinius/G0DM0D3) | Não instalado. Exige OpenRouter/Venice ou modelos locais, guarda chave no navegador e ativa telemetria de metadados por padrão |
| `OmniRoute` | Gateway de modelos com troca de provedor quando uma rota falha ou atinge a cota | [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | MIT. Não instalado. O gateway recebe as requisições e gerencia credenciais de provedores. As cotas gratuitas são de terceiros, não uma franquia garantida. |
| `Claude-Mem` | Registra atividade do agente e recupera contexto em sessões futuras | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Apache-2.0. Não instalado. Adiciona outro registro de atividade além da memória do Hermes. O observador comercial tem teste com meio de pagamento e assinatura opcional. |
| `Gump` | SaaS que pega vídeo viral de TikTok/Reels, reescreve roteiro pro seu produto, edita e gera variações de hook para Reels de teste | [gump.io](https://gump.io) | Pago, sem código aberto. Creator US$ 49/mês (600 créditos), teste de 3 dias com cartão. Não instalado. Divulgado por campanha de UGC "comenta GUMP" em vários idiomas. O teste A/B em si é o Reels de teste nativo do Instagram, grátis |
| `Headroom` | Reduz o volume de logs, arquivos e saídas de ferramentas enviado ao modelo | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | Apache-2.0. Não instalado. Precisa de teste com dados sintéticos antes de intermediar o contexto real; economia e qualidade variam por tarefa. |
| `Task Observer` | Registra correções recorrentes e prepara atualizações de skills para revisão | [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/skills/task-observer/SKILL.md) | CC BY 4.0. Não ativado. Cria registros persistentes de sessão; as propostas não alteram as skills ativas sem aprovação. |
| `youtube-agent-skill` (6 restantes: yt-script, yt-comment, yt-plan, yt-shorts, yt-seo, yt-audit) | Roteiro com 21 ganchos, comentários, plano semanal, Shorts, SEO e auditoria de canal | [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | Não publicadas aqui. Só prompt ou heurística em inglês e já cobertas por skills locais de gancho e Shorts. As 5 com script testado estão em `skills/yt-*` |
| `LongCat-Video-Avatar 1.6` | Foto ou descrição + áudio viram vídeo falando com boca sincronizada, expressão e corpo, inclusive vídeo longo e com várias pessoas | [meituan-longcat/LongCat-Video](https://github.com/meituan-longcat/LongCat-Video) | MIT, modelo aberto da Meituan. Não instalado, exige GPU grande (oficial usa 2 GPUs; INT8 roda numa RTX 5090 de 32 GB, cerca de 12 min por 15 s em 720p). Teste grátis no Space [victor/LongCat-Video-Avatar-1.6](https://huggingface.co/spaces/victor/LongCat-Video-Avatar-1.6), clipes de 5 s com cota ZeroGPU. Rotular o vídeo como IA |
| `TastyIgniter` | Cardápio online, pedido para entrega e retirada, reserva de mesa e painel para restaurante | [tastyigniter/TastyIgniter](https://github.com/tastyigniter/TastyIgniter) | MIT. Não instalado nem testado. PHP 8.3+ e MySQL. 43 avisos de segurança em dezembro de 2026 (26 altos ou críticos); usar core 4.6.5 ou superior e extensões atualizadas. Sem Pix ou Mercado Pago no pacote de pagamento oficial; tema Orange sem tradução pt-BR |
| `Color Grade AI` | Mede cor e exposição de um quadro e gera LUT `.cube` para igualar clipes no Resolve, Premiere ou ffmpeg | [isaacrowntree/color-grade-ai](https://github.com/isaacrowntree/color-grade-ai) | MIT. Não instalado. Gerar LUT exige Ruby 2.7+. As LUTs prontas do repo funcionaram no ffmpeg |
| `Audacity MCP` | Controla o Audacity pelo Claude, com redução de ruído e masterização | [xDarkzx/Audacity-MCP](https://github.com/xDarkzx/Audacity-MCP) | Apache-2.0. Não instalado nem testado. Só Audacity 3.x aberto no computador, a versão 4 removeu a interface que ele usa |
| `Lemo-Opuscar` | 99 estilos de filme feito em código, com roteiro, narração, trilha e render | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Código MIT, guias CC BY-NC 4.0, por isso só o link. Pode vender os vídeos feitos com ele. Instalado e testado sem GPU pelo Lucas. Um filme leva de 30 a 60 min e gasta bastante token |
| `Blender Skills` | 95 skills que orientam o Claude a modelar, iluminar e animar dentro do Blender | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | MIT. Não instalado nem testado. Exige Blender aberto no computador com o Blender MCP |
| `FounderOS` | Painel único para empresa de uma pessoa, com clientes, vendas, finanças, conteúdo e agentes | [Bennettxai/FounderOS, tag v3-nextjs](https://github.com/Bennettxai/FounderOS/tree/v3-nextjs) | MIT na tag v3-nextjs. Demo testada com Node 22, não instalado. Sem credenciais, os 8 agentes reais testados só devolveram falta de configuração. O chat dos agentes é somente leitura e pede chave da Vercel AI Gateway. A branch main já é outra base, bem mais pesada |
