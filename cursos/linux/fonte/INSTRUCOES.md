# Guia de redação das apostilas — curso livre "Linux: Fundamentos, Comandos e Administração Básica"

Curso livre EAD autoinstrucional, 200 h, 8 módulos de 25 h, 5 aulas de 5 h por módulo. Instituição: Grupo Bolsa+ Brasil.
Público: iniciantes em informática e profissionais que querem migrar para o Linux (pré-requisito: informática básica).
A matriz completa (módulos e aulas) está em `curso.json`. Cada módulo vira uma apostila em DOCX/PDF gerada por script a partir
de arquivos de texto que você vai escrever. Você NÃO formata nada: só escreve o conteúdo no formato abaixo.

## Arquivos que você entrega (em `conteudo/modN/`)

| Arquivo | Conteúdo |
|---|---|
| `apresentacao.md` | Apresentação do módulo (400–600 palavras), com os H2: `## Título e carga horária`, `## Objetivos do módulo`, `## Como estudar este módulo` (com um quadro: aula, tema, carga horária = 5 h cada, total 25 h) |
| `aula1.md` … `aula5.md` | Uma aula por arquivo (estrutura abaixo) |
| `avaliacao.md` | Avaliação do módulo: 20 questões objetivas (4 por aula), 5 alternativas cada |
| `gabarito.md` | Gabarito comentado da avaliação + respostas dos exercícios de fixação das 5 aulas |
| `glossario.md` | 30 a 45 termos do módulo, em ordem alfabética |
| `refs_extra.json` | Opcional: referências novas que você confirmou (regras abaixo) |

## Estrutura obrigatória de cada aula (`aulaK.md`)

```
# Título da aula (sem "Aula 1 –"; o script numera)

## Objetivos de aprendizagem
(lista de 4 a 6 objetivos, verbos no infinitivo)

## Introdução
(3 a 5 parágrafos, tom dialógico, conecta com a aula anterior e com o cotidiano do aluno)

## (seções de desenvolvimento: de 5 a 8 seções H2, cada uma com subseções ### quando fizer sentido)

## Atividades de aprendizagem
### Atividade prática   (roteiro passo a passo que o aluno executa; ~1h30 de trabalho)
### Exercícios de fixação   (6 a 8 questões, misto de objetivas e discursivas curtas; SEM respostas aqui)
### Pesquisa complementar orientada   (2 ou 3 tarefas de pesquisa em fontes oficiais nomeadas, com o que o aluno deve produzir)

## Resumo da aula
(2 a 4 parágrafos + lista de pontos-chave)

## Estudo de caso
(caso fictício e verossímil no contexto brasileiro — pequena empresa, escola pública, prefeitura, ONG, MEI, lan house, escritório
de contabilidade etc. —, 500 a 800 palavras: contexto, problema, análise, e 3 a 5 "Questões para reflexão". Nomes de pessoas e
empresas são fictícios; deixe isso evidente com "caso fictício elaborado para fins didáticos" na primeira linha.)
```

**Volume mínimo por aula: 7.200 palavras** (o exigido é no mínimo 20 laudas de conteúdo por aula; abaixo de 7.200 palavras não
fecha). Ideal: 7.500–8.500. Além disso, por aula, no mínimo: 3 figuras, 2 quadros/tabelas, 2 boxes "saiba", 2 boxes "atencao",
3 boxes "exemplo". O volume deve vir de conteúdo real: explicações completas, o porquê das coisas, passo a passo comentado,
exemplos resolvidos, comparações, erros comuns e como resolvê-los. É PROIBIDO encher linguiça, repetir parágrafos com outras
palavras ou resumir. Escreva como professor experiente que explica com calma para quem nunca viu o assunto.

Rode `python3 tools/lint.py N` (a partir da pasta `curso/`) sempre que terminar um arquivo: ele conta palavras e elementos e
aponta erros de formato e citações com chave inexistente. Só termine quando o lint do módulo sair sem `ERRO`.

## Formato (Markdown restrito — só o que está aqui é aceito)

- `## Título` e `### Título` (sem números: o script numera 2.1, 2.1.1…). Não use `####` nem `#` além do título da aula.
- Parágrafos separados por linha em branco. Inline: `**negrito**`, `*itálico*` (termos estrangeiros na primeira ocorrência),
  `` `código` `` para comandos, arquivos e caminhos. Não use links Markdown, HTML, emojis nem notas de rodapé.
- Listas: `- item` e `1. item` (um nível só).
- Bloco de comandos/saída de terminal (texto monoespaçado):
  ````
  ```
  $ ls -la
  ```
  ````
  Linhas com no máximo 78 caracteres. Use `$` para usuário comum e `#` para root. Explique a saída no texto.
- Boxes (o título após a palavra-chave é opcional):
  ```
  ::: saiba Título curto
  texto (parágrafos e listas)
  :::

  ::: atencao
  texto
  :::

  ::: exemplo Título curto
  texto; pode conter bloco ``` de comandos
  :::
  ```
- Quadro (informação textual) e tabela (dados numéricos); `fonte=@chave` é opcional e indica a fonte em que você se baseou:
  ```
  ::: quadro titulo=Comandos de navegação | fonte=@shotts2019
  | Comando | Função | Exemplo |
  |---|---|---|
  | `pwd` | mostra o diretório atual | `pwd` |
  :::
  ```
  (`::: tabela titulo=...` tem a mesma sintaxe.) Máximo de 5 colunas; células curtas.
- Figuras — são desenhadas automaticamente a partir dos dados. Sintaxe: `::: figura tipo=TIPO | titulo=Título | fonte=@chave`
  (fonte opcional), uma linha de dado por linha, fecha com `:::`. Tipos:
  - `fluxo` — etapas em sequência. Linha: `Título curto: descrição de uma linha` (3 a 7 linhas).
  - `ciclo` — processo circular. Linha: `Título: descrição curta` (3 a 6 linhas; descrições de até 6 palavras).
  - `camadas` — pilha de camadas, de cima para baixo. Linha: `Título: descrição` (3 a 7 linhas).
  - `arvore` — árvore de diretórios/hierarquia. Indentação de 2 espaços por nível; `# comentário` opcional após o nome (até 16 linhas).
  - `terminal` — "captura de tela" de terminal. Linhas de texto puro, até 85 caracteres, até 22 linhas.
  - `comparativo` — colunas lado a lado. Linha: `Título da coluna | item; item; item` (2 a 4 colunas, até 6 itens curtos cada).
  - `linha_tempo` — cronologia. Linha: `ano | evento` (4 a 10 linhas).
  Não coloque `:` extra nem `|` extra dentro dos textos das figuras. Toda figura, quadro e tabela deve ser chamada no texto
  antes de aparecer ("como mostra a Figura a seguir…" — não escreva o número, pois o script numera; diga "a figura a seguir",
  "o quadro a seguir").
- Citação direta longa (mais de 3 linhas): linha(s) começando com `> ` e terminando com a chamada `[@chave|p. X]`.
- Na avaliação e nos exercícios: enunciado em parágrafo `**Questão 1.** texto`, e alternativas uma por linha, sem linha em
  branco entre elas: `a) …` até `e) …`.
- Glossário: um termo por parágrafo, `**Termo**: definição em uma ou duas frases.`

## Citações e referências (regra mais importante do trabalho)

É PROIBIDO inventar autor, obra, citação, dado estatístico, número de versão, data, DOI ou link.

- Só se cita o que está no banco `refs/BANCO.md` (ou no seu `refs_extra.json`). Citação entre parênteses: `[@chave]` →
  "(Stallman, 2015)". Citação na frase: `[@!chave]` → "Stallman (2015)". Com localizador: `[@chave|cap. 3]`. Duas fontes:
  `[@chave1 @chave2]`. A lista de referências do módulo é montada sozinha a partir das chaves usadas — por isso nunca escreva
  "(Fulano, 2020)" à mão nem uma seção de referências.
- Use citações INDIRETAS (paráfrase) para os livros: não temos os livros em mãos para conferir páginas, então não faça citação
  direta de livro nem indique página de livro. Citação direta só de texto que você mesmo leu numa busca na web em fonte oficial
  (ex.: texto de lei no planalto.gov.br, página do gnu.org), e nesse caso sem página (`[@chave]`).
- Atribua a cada fonte apenas o que ela de fato cobre (ex.: Tanenbaum → conceitos de sistemas operacionais; Shotts → linha de
  comando; Nemeth → administração; FSF → definição de software livre e licenças; FHS → hierarquia de diretórios; Debian/Ubuntu/
  Fedora → suas próprias distribuições). Conhecimento técnico consolidado (o que um comando faz, por exemplo) deve vir ancorado
  na documentação oficial ou nos manuais do banco.
- Cada aula deve ter de 8 a 15 chamadas de citação, variando as fontes; use ao menos 8 fontes distintas no módulo.
- Fatos voláteis (versão atual de distribuição, datas de fim de suporte, requisitos de hardware, números de mercado, nomes de
  ministérios, textos de lei): confirme com a ferramenta de busca na web (WebSearch; se não aparecer, carregue com ToolSearch
  `select:WebSearch`) em fonte oficial antes de escrever. Hoje é 4 de dezembro de 2026. Já confirmado: Debian estável é o 13
  "trixie" (testing: 14 "forky"); a LTS mais recente do Ubuntu é a 26.04 (LTS a cada dois anos, 5 anos de manutenção padrão;
  versões intermediárias a cada 6 meses, com 9 meses de suporte); o CentOS Linux foi descontinuado (o 8 em 31 dez. 2021 e o 7
  em 30 jun. 2024) e o projeto segue como CentOS Stream. Prefira redação que não envelheça ("consulte a versão LTS vigente").
  O acesso direto a sites está bloqueado neste ambiente (curl/WebFetch falham): use apenas a busca.
- Se não conseguir confirmar algo: não use. Se for indispensável, escreva e marque `[VERIFICAR]` ao lado. Nunca pare por isso.
- Estatísticas: só com fonte oficial confirmada na busca (IBGE, CGI.br/Cetic.br, órgãos públicos). Na dúvida, não use números.
- Referência nova: adicione em `conteudo/modN/refs_extra.json`, no mesmo formato do `refs/banco.json`
  (`{"chave": {"autor": "...", "narr": "... (opcional)", "ano": "...", "ref": "REFERÊNCIA ABNT com **título em negrito**. Disponível em: URL. Acesso em: 4 dez. 2026."}}`),
  somente se a busca confirmou autor, título, ano e URL, e somente de: legislação oficial, órgãos públicos (gov.br), SciELO,
  periódicos revisados por pares, editoras reconhecidas, normas técnicas, organismos internacionais e documentação oficial dos
  próprios projetos de software. Proibido: Wikipédia, blogs, fóruns, sites genéricos. Chaves novas com prefixo `mN_`.

## Estilo

- Português do Brasil, claro, didático e dialógico ("você"), com rigor técnico. Frases diretas. Exemplos do contexto brasileiro.
- Cada conceito novo: definição → por que importa → exemplo → erro comum. Comandos: sintaxe → exemplo comentado → saída esperada.
- Distribuição de referência para os exemplos práticos: Debian/Ubuntu (famílias que usam APT), deixando claro quando algo muda
  em outras famílias. Usuário de exemplo: `maria`; máquina: `notebook`.
- Não repita o conteúdo de outras aulas/módulos (veja `curso.json`): quando precisar, remeta ("como vimos no Módulo 5…").
- Sem autopropaganda, sem promessas de emprego/salário, sem "neste e-book". Chame o material de "apostila" e a unidade de "aula".
- Não mencione IA nem o processo de produção.

## Avaliação e gabarito

- `avaliacao.md`: começa com um parágrafo de orientações (20 questões, 0,5 ponto cada, aprovação com 70% = 14 acertos, tempo
  sugerido). Questões de múltipla escolha com 5 alternativas, uma correta, cobrindo as 5 aulas (4 por aula), com níveis variados
  (lembrar, compreender, aplicar, analisar). Distribua as respostas corretas de forma equilibrada entre a) e e).
- `gabarito.md`: `# Gabarito da avaliação do módulo` com um quadro (questão, resposta, aula de referência) e, para cada questão,
  um parágrafo de comentário explicando por que a correta é correta. Depois `# Respostas dos exercícios de fixação`, com `## Aula K`
  e as respostas comentadas de cada exercício.
