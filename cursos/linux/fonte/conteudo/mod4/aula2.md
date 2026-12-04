# O ambiente GNOME

## Objetivos de aprendizagem

- Descrever a filosofia de projeto do GNOME e situar seus principais marcos históricos.
- Utilizar a barra superior, a visão de Atividades, o Dash, a pesquisa e as áreas de trabalho para organizar o trabalho diário.
- Empregar os atalhos de teclado e os gestos que tornam o uso do GNOME mais rápido.
- Operar os aplicativos centrais do ambiente: Arquivos, Configurações, Software e o terminal.
- Configurar idioma, teclado, monitores, energia, impressoras, contas online e recursos de acessibilidade.
- Personalizar o ambiente com o aplicativo Ajustes e com extensões, avaliando os riscos envolvidos, e reconhecer as adaptações feitas pelo Ubuntu.

## Introdução

Na aula anterior você montou o mapa da pilha gráfica e viu que o ambiente de desktop é a camada com a qual convivemos o dia inteiro. Agora vamos entrar no primeiro dos grandes ambientes, e a escolha não é casual: o GNOME é o ambiente padrão do Debian, do Ubuntu e do Fedora Workstation. Se você instalou uma dessas distribuições aceitando as opções sugeridas, é quase certo que o GNOME esteja diante de você neste momento.

O primeiro contato com o GNOME costuma provocar uma reação curiosa em quem vem do Windows: "cadê o menu Iniciar? Cadê a barra de tarefas? Cadê o botão de minimizar?". A sensação de que "está faltando coisa" é compreensível, mas enganosa. O GNOME não tenta imitar o desktop tradicional; ele propõe outro modo de trabalhar, em que uma única tecla abre uma visão geral de tudo o que está acontecendo e a pesquisa substitui a navegação por menus. Quem insiste em usá-lo como se fosse outro sistema se frustra; quem aceita aprender três ou quatro gestos básicos costuma, em poucos dias, achar o modo antigo lento.

Por isso, esta aula tem um espírito prático. Leia com o computador ligado e experimente cada recurso no momento em que ele for apresentado. Uma tecla, em especial, você vai usar centenas de vezes: a tecla **Super**, que no teclado da maioria dos computadores é a tecla com o símbolo do Windows, entre `Ctrl` e `Alt`. Daqui em diante, sempre que aparecer "Super", é dela que estamos falando.

Um esclarecimento sobre as telas: as distribuições entregam o GNOME em versões diferentes e, às vezes, com adaptações. O que descrevemos é o comportamento do GNOME como o projeto o publica, que é o que você encontra no Debian e no Fedora; uma seção específica, mais adiante, mostra o que o Ubuntu altera. Se algum detalhe da sua tela diferir do texto, a diferença provavelmente está na versão ou nessas adaptações, e a documentação oficial de ajuda do GNOME, disponível em português, é a referência para conferir [@gnome_help].

## Filosofia e histórico do GNOME

### De onde veio

O projeto GNOME foi iniciado em 1997 por Miguel de Icaza e Federico Mena, com o objetivo de oferecer um ambiente de desktop completo formado exclusivamente por software livre. O nome nasceu como sigla de *GNU Network Object Model Environment*, expressão que deixou de ser usada como significado, embora o nome tenha permanecido. O projeto faz parte da história do Projeto GNU, que você estudou no Módulo 1, e adota o *toolkit* GTK como base.

A trajetória do ambiente tem três grandes gerações, e conhecê-las ajuda a entender por que existem hoje ambientes "parentes" do GNOME. A primeira versão estável saiu em 1999. A série 2, lançada em 2002, consolidou um desktop clássico de dois painéis, um no alto com menus e outro embaixo com a lista de janelas, que foi por muitos anos a cara do Linux em distribuições como Debian, Ubuntu e Fedora. Em 2011, o GNOME 3 rompeu com esse modelo e introduziu o **GNOME Shell**, com a visão de Atividades. A mudança dividiu opiniões e deu origem a dois projetos que você já conhece de nome: o MATE, que continuou o GNOME 2, e o Cinnamon, que partiu do GNOME 3 para reconstruir um desktop tradicional. Em 2021, o projeto adotou uma numeração nova, começando no 40, e reorganizou a visão geral na horizontal.

::: figura tipo=linha_tempo | titulo=Marcos da história do ambiente GNOME
1997 | Início do projeto GNOME, com a proposta de um desktop totalmente livre baseado em GTK
1999 | Primeira versão estável do ambiente
2002 | GNOME 2 consolida o desktop clássico de dois painéis
2011 | GNOME 3 apresenta o GNOME Shell e a visão de Atividades
2021 | GNOME 40 inaugura a nova numeração e a visão geral horizontal
2026 | GNOME 50 passa a oferecer apenas a sessão Wayland
:::

### As ideias por trás do desenho

Entender a filosofia do GNOME evita boa parte da estranheza inicial. O projeto parte de alguns princípios de desenho que explicam quase tudo o que você vê na tela:

- **Foco na tarefa.** A tela mostra o aplicativo em uso e pouco mais. Não há lista de janelas permanente nem ícones na área de trabalho por padrão. Tudo o que é "gerência" (alternar, abrir, procurar) fica em uma visão separada, a um toque de distância.
- **Bons padrões no lugar de muitas opções.** O ambiente expõe poucas configurações e procura acertar nas escolhas padrão. Quem quer ajustes finos precisa de ferramentas adicionais, que veremos adiante.
- **Coerência entre aplicativos.** Os programas do projeto seguem diretrizes comuns de interface: barra de cabeçalho que une título e botões, menus compactos, o mesmo comportamento para ações equivalentes.
- **Teclado, mouse e toque em pé de igualdade.** Quase tudo pode ser feito por atalhos, por gestos no *touchpad* ou por toque na tela.
- **Acessibilidade como parte do projeto**, e não como acessório, tema que retomaremos em seção própria.

Negus resume a proposta observando que o GNOME moderno foi concebido para reduzir distrações e dar acesso rápido a aplicativos e janelas a partir de uma única visão geral [@negus2020]. Você pode gostar ou não dessa proposta, e há ótimos ambientes para quem prefere outra; mas ela é coerente, e funciona melhor quando usada como foi pensada.

### Ciclo de versões

O GNOME segue um calendário fixo: uma nova versão estável é lançada a cada seis meses, em março e em setembro, e cada versão estável recebe depois algumas atualizações de correção [@m4_gnome_release]. Desde a versão 40, cada lançamento semestral incrementa o número principal (40, 41, 42 e assim por diante).

Para o usuário, o ponto importante é que **a versão do GNOME no seu computador depende da distribuição**, e não do calendário do projeto. Distribuições de versão fixa "congelam" o ambiente na versão disponível quando foram preparadas e mantêm essa versão, com correções, por todo o ciclo de suporte. O Debian 13, por exemplo, traz o GNOME 48 [@m4_debian13notes]; a LTS mais recente do Ubuntu traz uma versão posterior, que já funciona somente em Wayland [@m4_ubuntu2604]. Isso explica por que um vídeo ou um tutorial mostra um recurso que você não encontra: ele pode ser de uma versão mais nova que a sua.

Para saber qual versão está instalada, abra Configurações, vá a Sistema e depois a Sobre (em versões mais antigas, o item Sobre fica diretamente na lista lateral). No terminal, o mesmo dado sai com um comando:

```
$ gnome-shell --version
GNOME Shell 48.4
```

::: saiba Por que não atualizar o GNOME "por fora"
É tentador querer a versão mais nova do ambiente assim que ela é anunciada. Em distribuições de versão fixa, porém, o ambiente de desktop é um conjunto de centenas de pacotes interdependentes, testados em conjunto. Trocar esse conjunto por meio de repositórios não oficiais é uma das formas mais comuns de quebrar um sistema. Se ter sempre a versão mais recente é importante para você, o caminho correto é usar uma distribuição cujo modelo de lançamento ofereça isso (como vimos no Módulo 2), e não forçar a atualização em uma distribuição estável.
:::

## Conhecendo a interface

### A barra superior

Ao entrar no GNOME, você vê o papel de parede e, no alto, uma barra fina e escura. Ela tem três regiões:

- **À esquerda**, o indicador de áreas de trabalho (em versões mais antigas, o botão "Atividades"). Clicar nele abre a visão geral.
- **Ao centro**, a data e a hora. Clicar abre o calendário, a lista de notificações recentes, os compromissos do dia e os controles de mídia do que estiver tocando. Nesse mesmo painel há o interruptor "Não perturbe", que silencia os avisos.
- **À direita**, os ícones de estado (rede, som, bateria). Clicar abre o **menu do sistema**, com as configurações rápidas: volume, brilho, Wi-Fi, Bluetooth, modo de energia, estilo escuro, luz noturna, além dos botões de captura de tela, de Configurações, de bloqueio e de desligar ou encerrar sessão.

A barra superior é fixa e propositalmente discreta. Não há nela lista de janelas abertas nem menu de aplicativos; essas funções pertencem à visão de Atividades.

### A visão de Atividades

Pressione a tecla **Super**. A tela se transforma: as janelas abertas encolhem e se espalham lado a lado, sem sobreposição; no alto surge um campo de pesquisa; logo abaixo, miniaturas das áreas de trabalho; na parte inferior, uma barra de ícones chamada **Dash**. Essa é a **visão de Atividades** (*Activities overview*), o centro de controle do GNOME [@gnome_help]. Pressione Super de novo, ou `Esc`, para voltar.

Também se chega a ela clicando no canto superior esquerdo, levando o ponteiro com um movimento rápido até esse canto (o chamado canto ativo, que pode ser desligado nas configurações) ou deslizando três dedos para cima no *touchpad*.

Na visão de Atividades você faz, a partir de um só lugar, tudo o que em outros sistemas está espalhado entre menu, barra de tarefas e área de trabalho:

- **Alternar entre janelas**: clique na miniatura da janela desejada.
- **Fechar uma janela**: passe o ponteiro sobre a miniatura e clique no "x" que aparece.
- **Abrir um aplicativo favorito**: clique no ícone dele no Dash.
- **Abrir qualquer aplicativo**: clique no botão de grade, na ponta do Dash, ou pressione `Super+A`, para ver todos os programas instalados.
- **Procurar qualquer coisa**: simplesmente comece a digitar.
- **Mover uma janela para outra área de trabalho**: arraste a miniatura até a área desejada.

A figura a seguir resume o fluxo de trabalho típico, que vale a pena treinar até virar reflexo.

::: figura tipo=ciclo | titulo=Fluxo de trabalho básico no GNOME | fonte=@gnome_help
Tecla Super: abre a visão de Atividades
Digitar: pesquisa aplicativo ou arquivo
Enter: abre o primeiro resultado
Trabalhar: aplicativo em primeiro plano
Super outra vez: alterna ou abre outro
:::

### O Dash e a grade de aplicativos

O **Dash** é a barra de ícones da visão de Atividades. Ele reúne os aplicativos favoritos, que você fixou ali, e os aplicativos em execução, marcados com um pequeno ponto abaixo do ícone. Para fixar um programa, abra-o, clique com o botão direito no ícone no Dash e escolha a opção de fixar; para remover, o mesmo menu oferece a opção inversa. Arrastar os ícones muda a ordem. O clique com o botão direito também dá acesso a ações rápidas, como abrir uma nova janela do mesmo programa.

A **grade de aplicativos** mostra todos os programas instalados, em páginas que se percorrem com a roda do mouse ou com gestos. Você pode arrastar um ícone sobre outro para criar uma pasta e, assim, agrupar programas relacionados. Na prática, quem pega o jeito do GNOME quase não usa a grade: a pesquisa é mais rápida.

### A pesquisa

A pesquisa do GNOME é o recurso que mais economiza tempo. Pressione Super e digite, sem clicar em lugar nenhum. Os resultados vêm de várias fontes ao mesmo tempo: aplicativos instalados, painéis das Configurações, arquivos e pastas recentes, contatos, eventos de calendário, caracteres especiais e até contas de calculadora.

::: exemplo A pesquisa em ação
Maria precisa ajustar o brilho da tela, abrir a planilha de despesas e calcular um desconto. Sem tocar no mouse:

1. Pressiona Super, digita `telas` e tecla `Enter`: abre-se o painel Telas das Configurações.
2. Pressiona Super, digita `despesas` e vê, entre os resultados, o arquivo `despesas-2026.ods`; seleciona com a seta e tecla `Enter`.
3. Pressiona Super e digita `349,90*0,85`: o resultado aparece na própria lista, vindo da Calculadora, sem abrir programa algum.

O que cada pessoa encontra na pesquisa depende do que está instalado e do que foi habilitado em Configurações, no painel Pesquisa, onde se escolhem as fontes de resultados e as pastas incluídas.
:::

O erro comum aqui é procurar um programa pelo nome técnico e não o encontrar. A pesquisa usa os nomes traduzidos e as palavras-chave que cada aplicativo declara: o gerenciador de arquivos atende por "Arquivos"; o visualizador de imagens, por "imagem" ou pelo nome traduzido. Se digitar "nautilus" não trouxer resultado na sua versão, tente a função do programa em português.

### Áreas de trabalho

**Áreas de trabalho** (*workspaces*) são telas virtuais independentes: cada uma tem seu próprio conjunto de janelas, e você alterna entre elas como quem troca de mesa. Servem para separar contextos, por exemplo, uma área para o estudo (navegador e apostila), outra para comunicação (e-mail e mensagens), outra para lazer.

No GNOME, as áreas de trabalho são **dinâmicas** por padrão: existe sempre uma área vazia sobrando ao final; quando você coloca uma janela nela, o ambiente cria outra vazia; quando uma área fica sem janelas, ela desaparece. Não é preciso definir de antemão quantas áreas se quer. Quem preferir um número fixo pode configurá-lo no painel Multitarefa das Configurações, onde também se decide se as áreas de trabalho abrangem todos os monitores ou só o principal.

Para alternar entre áreas, use `Super+Page Up` e `Super+Page Down`, deslize três dedos para os lados no *touchpad* ou role a roda do mouse sobre as miniaturas na visão de Atividades. Para levar a janela atual junto, acrescente `Shift` ao atalho.

### Janelas: onde estão os botões?

No GNOME sem adaptações, as janelas trazem apenas o botão de **fechar**. Não há botão de minimizar nem de maximizar. A lógica é que maximizar se faz com um duplo clique na barra de cabeçalho (ou arrastando a janela até o topo da tela), e que minimizar é dispensável quando existem áreas de trabalho e uma visão geral. Arrastar a janela até a borda esquerda ou direita faz com que ela ocupe metade da tela, o que é excelente para trabalhar com dois documentos lado a lado.

Se você sente falta dos botões, eles podem ser reativados com o aplicativo Ajustes, como mostraremos na seção de personalização. O Ubuntu já os traz ativados.

## Atalhos de teclado e gestos

O GNOME recompensa quem usa o teclado. Não tente decorar tudo de uma vez: escolha três atalhos por semana e force-se a usá-los. O quadro a seguir reúne os mais úteis para o dia a dia, conforme a ajuda oficial do ambiente [@gnome_help].

::: quadro titulo=Principais atalhos de teclado do GNOME | fonte=@gnome_help
| Atalho | Ação |
|---|---|
| `Super` | abre ou fecha a visão de Atividades |
| `Super+A` | mostra a grade de aplicativos |
| `Super+Tab` | alterna entre aplicativos abertos |
| `Alt+Tab` | alterna entre aplicativos (ou janelas, conforme a configuração) |
| `Super+'` (tecla acima do Tab) | alterna entre janelas do mesmo aplicativo |
| `Super+Seta para cima` | maximiza a janela |
| `Super+Seta para a esquerda` ou `direita` | encaixa a janela em metade da tela |
| `Super+Page Up` e `Super+Page Down` | muda de área de trabalho |
| `Super+L` | bloqueia a tela |
| `Super+V` | abre a lista de notificações e o calendário |
| `Alt+F2` | abre a caixa para executar um comando |
| `Print Screen` | abre a ferramenta de captura de tela |
:::

Alguns comentários tornam o quadro mais útil. A tecla "acima do Tab" é a que, no teclado brasileiro ABNT2, traz o apóstrofo e as aspas; em teclados de padrão internacional, é a tecla do acento grave. O atalho `Super+número` (por exemplo, `Super+1`) abre ou traz para frente o aplicativo que ocupa aquela posição no Dash: se o navegador é o primeiro favorito, `Super+1` leva você a ele instantaneamente. O `Alt+F4` fecha a janela ativa, como em outros sistemas.

A **ferramenta de captura de tela** merece destaque porque substitui programas que em outros sistemas precisam ser instalados à parte. Ao pressionar `Print Screen`, surge uma interface na qual se escolhe entre capturar uma área selecionada, a tela inteira ou uma janela, e entre fotografia e gravação de vídeo da tela. As imagens vão para a pasta Capturas de tela, dentro de Imagens, e também para a área de transferência, prontas para colar em um documento ou em uma conversa.

Para ver e alterar todos os atalhos, abra Configurações, painel Teclado, e escolha a opção de ver e personalizar atalhos. Ali você pode, por exemplo, criar um atalho personalizado que abre o terminal, caso a sua distribuição não traga um.

::: exemplo Criando um atalho para abrir o terminal
No Debian com GNOME, não há atalho de fábrica para o terminal. Para criar um:

1. Abra Configurações e vá ao painel Teclado.
2. Clique em "Ver e personalizar atalhos" e, no final da lista, em "Atalhos personalizados".
3. Adicione um atalho com o nome `Terminal` e, no campo de comando, o nome do executável do seu aplicativo de terminal (por exemplo, `gnome-terminal`, `kgx` ou `ptyxis`, conforme o que estiver instalado).
4. Clique em "Definir atalho" e pressione `Ctrl+Alt+T`.

Se o atalho não funcionar, o motivo mais provável é o nome do comando. Para descobrir o correto, abra o terminal pelo modo habitual e, na visão de Atividades, confira o nome do aplicativo; em caso de dúvida, o comando `ls /usr/share/applications | grep -i term` lista os arquivos `.desktop` com "term" no nome, o que costuma revelar o executável.
:::

Em notebooks, os **gestos de *touchpad*** são tão importantes quanto os atalhos: deslizar três dedos para cima abre a visão de Atividades (e, repetindo o gesto, a grade de aplicativos); deslizar três dedos para a esquerda ou para a direita troca de área de trabalho. O toque para clicar, a rolagem com dois dedos e o sentido da rolagem são configurados no painel Mouse e touchpad.

## Aplicativos centrais do GNOME

### Arquivos

O gerenciador de arquivos do GNOME chama-se **Arquivos**; seu nome técnico, que você verá em tutoriais e em nomes de pacotes, é **Nautilus**. É com ele que se navega pelas pastas, copiam-se e movem-se arquivos, acessam-se pendrives e pastas compartilhadas na rede.

A janela tem uma barra lateral com atalhos (Pasta pessoal, Recentes, Favoritos, Lixeira, as pastas Documentos, Downloads, Imagens e semelhantes, os dispositivos removíveis e os locais de rede), uma barra de caminho no alto e a área principal, que alterna entre visualização em grade e em lista. A estrutura de diretórios que existe por trás dessas pastas é o assunto do Módulo 5; por ora, basta saber que a sua pasta pessoal é o seu território, onde você pode criar, alterar e apagar à vontade.

Algumas operações e atalhos que você vai usar todos os dias:

- `Ctrl+L` transforma a barra de caminho em um campo de texto, para digitar ou colar um caminho.
- `Ctrl+H` mostra ou oculta os arquivos ocultos (aqueles cujo nome começa com ponto).
- `Ctrl+Shift+N` cria uma pasta; `F2` renomeia o item selecionado.
- `Ctrl+T` abre uma aba, o que facilita arrastar arquivos entre duas pastas.
- `Ctrl+F`, ou simplesmente começar a digitar, pesquisa dentro da pasta atual.
- `Delete` envia para a Lixeira; `Shift+Delete` apaga definitivamente, sem passar pela Lixeira.
- A barra de espaço, com um arquivo selecionado, abre uma pré-visualização rápida, se o visualizador correspondente estiver instalado.

Selecionar vários arquivos e pressionar `F2` abre a **renomeação em lote**, com modelos de numeração e de busca e substituição, muito útil para organizar fotos. O clique com o botão direito oferece compactar e extrair arquivos, sem necessidade de programa adicional.

Para acessar outro computador da rede, use o item de rede ou de outros locais na barra lateral e informe o endereço do servidor no campo apropriado, com o protocolo na frente: `smb://servidor/pasta` para compartilhamentos do tipo Windows, `sftp://usuario@servidor` para máquinas com acesso SSH. Os conceitos de rede envolvidos serão vistos no Módulo 8.

::: atencao
`Shift+Delete` não tem volta. A Lixeira existe justamente para dar uma segunda chance; habitue-se a usar `Delete` e a esvaziar a Lixeira de tempos em tempos. Atenção também aos pendrives e discos externos: ao apagar um arquivo neles, o item vai para uma lixeira oculta **no próprio dispositivo** e continua ocupando espaço até que a Lixeira seja esvaziada com o dispositivo conectado. E nunca retire um pendrive sem antes clicar no ícone de ejetar ao lado do nome dele na barra lateral: a gravação pode não ter terminado, mesmo que a janela de cópia já tenha fechado.
:::

### Configurações

O aplicativo **Configurações** concentra os ajustes do sistema para o usuário. Uma lista lateral reúne os painéis; o campo de pesquisa no alto da lista encontra qualquer opção pelo nome. A organização varia um pouco entre versões, mas os painéis principais são estes:

::: quadro titulo=Principais painéis do aplicativo Configurações do GNOME | fonte=@gnome_help
| Painel | O que se ajusta nele |
|---|---|
| Wi-Fi, Rede e Bluetooth | conexões sem fio e cabeadas, VPN e dispositivos pareados |
| Telas | resolução, escala, orientação, múltiplos monitores e luz noturna |
| Som | dispositivos de saída e de entrada, volumes por aplicativo |
| Energia | modo de energia, suspensão automática e escurecimento da tela |
| Multitarefa | canto ativo, encaixe de janelas e áreas de trabalho |
| Aparência | estilo claro ou escuro, cor de destaque e plano de fundo |
| Aplicativos | permissões e aplicativos padrão por tipo de arquivo |
| Teclado | disposições de teclado, fontes de entrada e atalhos |
| Impressoras | adicionar impressoras e acompanhar a fila de impressão |
| Sistema | idioma e região, data e hora, usuários e informações da máquina |
:::

Veremos os ajustes mais importantes em uma seção própria, logo adiante.

### Software

O aplicativo **Software** é a loja gráfica do GNOME: nele você procura, instala, atualiza e remove programas sem usar o terminal. A tela inicial mostra destaques e categorias; a pesquisa localiza um aplicativo pelo nome ou pela função; a página de cada aplicativo traz descrição, capturas de tela, avaliações e a origem do pacote; a aba de atualizações lista o que há de novo para o sistema e para os aplicativos.

Por trás dessa interface amigável estão os mecanismos de pacotes da distribuição. Ao instalar algo, o Software pede a sua senha e aciona, conforme a origem, o sistema de pacotes nativo ou um formato universal como o Flatpak. Como tudo isso funciona por dentro é assunto de todo o Módulo 7; por enquanto, use a loja sem receio para instalar aplicativos conhecidos e observe, na página de cada um, o campo que informa a origem, pois ele será importante quando você estudar os formatos de pacote.

### Terminal

Todo ambiente traz um aplicativo de terminal, a janela em que se digitam comandos. No GNOME, conforme a distribuição e a versão, ele pode chamar-se Terminal, Console ou Ptyxis; todos servem ao mesmo propósito. Dois atalhos valem em qualquer um deles e evitam um tropeço clássico: para copiar e colar dentro do terminal usa-se `Ctrl+Shift+C` e `Ctrl+Shift+V`, porque `Ctrl+C` tem ali outro significado (interromper o comando em execução). O Módulo 5 será dedicado inteiramente ao terminal.

### Outros aplicativos do conjunto

O GNOME inclui ainda uma coleção de aplicativos básicos com a mesma linguagem visual: editor de texto, visualizador de imagens, visualizador de documentos (para PDF), calculadora, calendário, relógios (com alarmes e cronômetro), tempo, mapas, contatos, o navegador Web e o monitor de recursos do sistema. As distribuições escolhem quais deles instalar por padrão e, às vezes, substituem alguns por alternativas, como o Firefox no lugar do navegador do projeto. Os aplicativos de escritório, de imagem e de mídia que não pertencem ao GNOME serão o assunto da Aula 5.

## Configurando o sistema pelo GNOME

### Idioma e formatos regionais

Em Configurações, no grupo Sistema, o painel **Região e idioma** separa duas coisas que os iniciantes costumam misturar. O **idioma** define a língua dos menus e das mensagens. Os **formatos** definem como se escrevem datas, horas, números e moeda, além da unidade de medida e do tamanho padrão de papel. É possível, por exemplo, manter a interface em inglês para acompanhar um curso estrangeiro e os formatos no padrão do Brasil, com data no formato dia, mês e ano, vírgula decimal e o real como moeda.

Se o português não aparecer na lista ou se partes da interface continuarem em inglês, é sinal de que faltam pacotes de tradução. O instalador costuma trazê-los quando se escolhe o idioma logo na primeira tela (Módulo 3); em sistemas instalados em inglês, a ferramenta de suporte a idiomas da distribuição oferece a instalação dos pacotes que faltam [@ubuntu_docs]. A troca de idioma vale a partir da próxima sessão, e, ao entrar, o ambiente pergunta se você deseja renomear as pastas pessoais (de *Documents* para Documentos, por exemplo).

### Teclado

Um teclado mal configurado é a queixa número um de quem instala Linux no Brasil: o cedilha não sai, o acento aparece separado da letra, a interrogação está em outra tecla. O ajuste fica no painel **Teclado**, em **Fontes de entrada**. Adicione a disposição que corresponde ao seu teclado físico:

- **Português (Brasil)**: para teclados no padrão ABNT2, que têm a tecla `Ç` ao lado do `L`.
- **Inglês (EUA, internacional, com teclas mortas)**: para notebooks importados, sem a tecla `Ç`. Nessa disposição, o acento agudo seguido de `c` produz o cedilha, e os acentos funcionam como teclas mortas (pressiona-se o acento e depois a letra).

É possível manter mais de uma disposição e alternar com `Super+Espaço`; um indicador na barra superior mostra a disposição ativa. O botão de visualização ao lado de cada disposição exibe o desenho do teclado, o que resolve muitas dúvidas. No mesmo painel se define a **tecla de composição** e a tecla que dá acesso aos caracteres alternativos, úteis para símbolos como `ª`, `º` e `€`.

::: exemplo Notebook com teclado sem cedilha
Maria comprou um notebook com teclado no padrão americano. Na instalação, escolheu "Português (Brasil)" e agora as teclas não correspondem ao que está impresso nelas. Para corrigir:

1. Abre Configurações, painel Teclado.
2. Em Fontes de entrada, adiciona "Inglês (EUA, internacional, com teclas mortas)".
3. Remove a disposição "Português (Brasil)", para não alternar por engano.
4. Testa em um editor de texto: `'` seguido de `a` produz `á`; `~` seguido de `a` produz `ã`; `'` seguido de `c` produz `ç`.

Se, na sua versão, a combinação do acento agudo com a letra `c` produzir `ć` em vez de `ç`, a solução mais simples é configurar a tecla de composição ou usar a tecla de caracteres alternativos (`AltGr`) com a vírgula. O idioma da interface continua sendo o português; o que mudou foi apenas a correspondência entre teclas físicas e caracteres.
:::

### Monitores

O painel **Telas** controla resolução, taxa de atualização, orientação e **escala**. A escala multiplica o tamanho de tudo o que é desenhado e é o ajuste correto para telas de altíssima densidade, nas quais textos e ícones ficariam minúsculos. Em sessões Wayland, a escala pode ser definida por monitor, inclusive com valores fracionários, como 125% ou 150%, quando a distribuição habilita esse recurso.

Ao conectar um segundo monitor ou um projetor, o painel passa a mostrar um desenho com as telas. Você escolhe entre **juntar telas** (a área de trabalho se estende pelos dois monitores) e **espelhar** (a mesma imagem nos dois, ideal para apresentações), define qual é a tela principal e arrasta os retângulos para refletir a posição física dos monitores na mesa. O atalho `Super+P` percorre rapidamente esses modos, o que é útil diante de uma plateia.

No mesmo painel está a **luz noturna**, que reduz os tons azulados da tela em horários programados, em geral do pôr ao nascer do sol.

### Energia

O painel **Energia** mostra o estado da bateria e reúne três grupos de ajustes. O **modo de energia** alterna entre perfis como economia, balanceado e desempenho, quando o hardware os oferece. As **opções de economia** definem em quanto tempo a tela escurece e se apaga e se o computador suspende sozinho após um período de inatividade, com valores separados para o uso na bateria e na tomada. Por fim, define-se o **comportamento do botão de energia** e se a porcentagem da bateria aparece na barra superior.

Em um computador de mesa que precisa ficar disponível (por exemplo, para acesso remoto ou para terminar uma cópia demorada), desative a suspensão automática na tomada. Em um notebook, mantenha a suspensão automática na bateria: ela evita encontrar a máquina descarregada dentro da mochila.

### Impressoras

No painel **Impressoras**, o botão de adicionar procura dispositivos conectados por USB e anunciados na rede local. A maior parte das impressoras de rede fabricadas nos últimos anos é reconhecida automaticamente e funciona sem a instalação de *driver* do fabricante, por meio dos padrões de impressão sem *driver* que o sistema de impressão do Linux implementa [@m4_debian_cups]. Selecionada a impressora, ela passa a aparecer na janela de impressão de todos os aplicativos. No mesmo painel você acompanha a fila de trabalhos, cancela impressões presas, define a impressora padrão e ajusta opções como tamanho de papel e impressão frente e verso.

O sistema de impressão por trás desse painel, o CUPS, e os casos em que a impressora não é reconhecida de imediato serão tratados na Aula 5.

### Contas online

O painel **Contas on-line** permite cadastrar, uma única vez, contas de serviços na nuvem para que os aplicativos do ambiente as utilizem. Entre os provedores oferecidos estão, conforme a versão, Google, Microsoft e servidores Nextcloud, além de contas genéricas de e-mail e de calendário. Depois de autenticar, você escolhe quais recursos da conta deseja integrar: e-mail, calendário, contatos, arquivos.

O resultado é prático: os compromissos da conta aparecem no calendário da barra superior, os contatos ficam disponíveis no aplicativo Contatos e o armazenamento na nuvem surge como um local na barra lateral do Arquivos, navegável como se fosse uma pasta. É importante entender que esse acesso a arquivos é feito pela rede a cada operação: não se trata de uma cópia sincronizada no disco, e portanto depende de conexão.

::: atencao
Cadastrar uma conta online em um computador significa deixar ali um acesso permanente aos seus e-mails, contatos e arquivos. Faça isso apenas em máquinas de uso pessoal, com sessão protegida por senha e bloqueio automático de tela. Em computadores compartilhados (laboratório, lan house, telecentro, a máquina de um colega), use os serviços pelo navegador em janela privativa e encerre a sessão ao terminar. A autenticação em duas etapas, recomendada pela Cartilha de Segurança para Internet, reduz o dano caso a senha seja descoberta [@certbr].
:::

### Usuários, data e hora e aplicativos padrão

Três outros ajustes aparecem com frequência. No painel **Usuários**, depois de clicar em desbloquear e informar a senha, é possível criar contas para outras pessoas da casa ou do escritório, definindo se cada uma será de administrador ou padrão. Cada usuário tem sua própria pasta pessoal e suas próprias configurações; o porquê disso e a administração de usuários pelo terminal estão no Módulo 6.

Em **Data e hora**, o sistema acerta o relógio pela internet e define o fuso horário; para o Brasil, confira se o fuso corresponde à sua região, já que o país tem mais de um.

Em **Aplicativos**, a seção de aplicativos padrão define qual programa abre páginas da web, e-mails, músicas, vídeos e fotos. Para tipos de arquivo específicos, o caminho é outro: no Arquivos, clique com o botão direito sobre um arquivo daquele tipo, escolha "Abrir com" e marque a opção de sempre usar o aplicativo selecionado para aquele tipo.

A figura a seguir organiza um roteiro de configuração inicial que resume esta seção.

::: figura tipo=fluxo | titulo=Roteiro de configuração inicial de um computador com GNOME
Idioma e região: definir língua da interface e formatos de data, número e moeda
Teclado: escolher a disposição que corresponde ao teclado físico e testar acentos
Telas: ajustar resolução e escala, e ativar a luz noturna se desejar
Energia: definir suspensão automática e tempo de escurecimento da tela
Impressoras: adicionar a impressora e imprimir uma página de teste
Privacidade: ativar o bloqueio automático de tela e revisar permissões
:::

## Personalização: Ajustes e extensões

### O aplicativo Ajustes

Por decisão de projeto, o aplicativo Configurações mostra apenas as opções consideradas essenciais. Um segundo aplicativo, o **Ajustes** (*GNOME Tweaks*), expõe opções adicionais que o ambiente suporta, mas não exibe. Ele não vem instalado em todas as distribuições; procure por "Ajustes" no Software ou instale o pacote pelo terminal:

```
$ sudo apt install gnome-tweaks
```

Entre os ajustes mais procurados estão:

- **Botões da barra de título**: reativar minimizar e maximizar e escolher se ficam à direita ou à esquerda.
- **Fontes**: definir as fontes da interface, de documentos e de largura fixa, o tamanho e a suavização.
- **Aplicativos de inicialização**: escolher programas que abrem junto com a sessão.
- **Janelas**: comportamento do clique duplo e do clique do meio na barra de título, foco ao passar o mouse.
- **Teclado e mouse**: opções adicionais de disposição, como o comportamento da tecla `Caps Lock`.
- **Aparência**: temas de ícones, de cursor e de aplicativos antigos.

O conteúdo exato do Ajustes muda entre versões, porque opções que amadurecem migram para o aplicativo Configurações.

### Onde as configurações ficam guardadas

As preferências do GNOME e de seus aplicativos ficam em um banco de configurações do usuário chamado **dconf**, e não em dezenas de arquivos de texto. A ferramenta de linha de comando para consultá-lo e alterá-lo é o `gsettings`. Você não precisa dela no dia a dia, mas vale conhecê-la por dois motivos: muitos tutoriais a usam, e ela permite aplicar a mesma configuração em várias máquinas com um único comando. Veja como consultar e alterar o estilo de cores e os botões das janelas:

```
$ gsettings get org.gnome.desktop.interface color-scheme
'default'
$ gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
$ gsettings set org.gnome.desktop.wm.preferences button-layout \
  'appmenu:minimize,maximize,close'
```

O primeiro comando lê o valor atual da chave `color-scheme`; o segundo ativa o estilo escuro, e a mudança é imediata; o terceiro, dividido em duas linhas pela barra invertida, faz reaparecerem os botões de minimizar e maximizar à direita da barra de título. Para desfazer qualquer alteração, o comando `gsettings reset` seguido do esquema e da chave restaura o valor de fábrica.

::: saiba Um editor gráfico para o dconf
Existe um aplicativo chamado Editor do dconf que mostra todas as chaves em forma de árvore, com descrição de cada uma. É uma ferramenta poderosa e, por isso mesmo, exige cuidado: ela permite alterar valores para os quais o ambiente não foi testado. Use-a para consultar; para alterar, prefira o Configurações e o Ajustes. Se alguma mudança deixar o ambiente estranho, o botão de restaurar o valor padrão de cada chave resolve.
:::

### Extensões

As **extensões** são pequenos programas que modificam o próprio GNOME Shell: acrescentam ícones à barra superior, transformam o Dash em um painel sempre visível, adicionam um menu de aplicativos tradicional, organizam janelas em mosaico, mostram ícones de aplicativos em segundo plano. São o mecanismo pelo qual o GNOME, apesar da interface enxuta, pode ser moldado em quase qualquer direção.

Há três origens de extensões: as que acompanham o próprio ambiente, as que a distribuição empacota e as publicadas pela comunidade no site oficial de extensões do projeto. Para administrá-las, use o aplicativo Extensões, que liga, desliga e configura as já instaladas, ou o Gerenciador de extensões, que além disso pesquisa e instala as da comunidade:

```
$ sudo apt install gnome-shell-extension-manager
$ gnome-extensions list
ubuntu-appindicators@ubuntu.com
ubuntu-dock@ubuntu.com
ding@rastersoft.com
```

O segundo comando lista as extensões instaladas; a saída acima é a de um Ubuntu, que já traz três extensões próprias. Cada extensão é identificada por um nome no formato de endereço.

Extensões, porém, têm um custo que precisa ser dito com clareza. Elas se apoiam em partes internas do GNOME Shell que mudam de uma versão para outra; quando o ambiente é atualizado, uma extensão pode deixar de funcionar até que seu autor a adapte. Extensões da comunidade são escritas por voluntários, executam com os mesmos direitos da sua sessão e podem, se mal escritas, tornar o ambiente lento ou instável.

::: atencao
Trate extensões como trataria qualquer programa de terceiros. Instale poucas, somente de origem conhecida, e dê preferência às que a distribuição empacota. Depois de uma atualização do sistema, se a sessão ficar instável, a primeira providência é desligar todas as extensões (o aplicativo Extensões tem um interruptor geral no alto da janela) e religá-las uma a uma, até encontrar a culpada. Em um computador de trabalho ou de laboratório, quanto menos extensões, menos chamados de suporte.
:::

::: exemplo Deixando o GNOME com cara de desktop tradicional
Seu José, 62 anos, usou o Windows por duas décadas e está aprendendo Linux no Debian. A filha, Carla, quer facilitar a transição sem trocar de ambiente. Ela faz três ajustes:

1. No Ajustes, reativa os botões de minimizar e maximizar.
2. Pelo Gerenciador de extensões, instala e ativa uma extensão que mantém o Dash sempre visível como uma barra na parte inferior da tela.
3. Fixa no Dash os cinco programas que o pai usa: navegador, Arquivos, editor de textos, visualizador de documentos e calculadora.

Carla anota em um papel quais extensões instalou, para saber o que desligar se algo falhar após uma atualização. Ela também mostra ao pai a tecla Super e a pesquisa, para que ele possa, com o tempo, experimentar o modo próprio do GNOME. Se, depois de algumas semanas, seu José continuar desconfortável, a alternativa mais simples será instalar um ambiente de desenho tradicional, como os que veremos nas próximas aulas, em vez de empilhar extensões.
:::

## Acessibilidade

O GNOME reúne os recursos de acessibilidade em um painel próprio das Configurações, organizado por tipo de necessidade, e permite acrescentar à barra superior um menu de acessibilidade para ligar e desligar os recursos rapidamente [@gnome_help]. Os principais grupos são:

- **Visão**: alto contraste, texto grande, redução de animações, tamanho do cursor, ampliação de tela (lupa, com fator de ampliação e opções de acompanhamento do ponteiro) e o **leitor de tela Orca**, que lê em voz alta o conteúdo da interface e pode trabalhar com linhas braille.
- **Audição**: alertas visuais, que fazem a tela ou a janela piscar no lugar do som de aviso, e amplificação de volume.
- **Digitação**: teclado virtual na tela, teclas de aderência (as teclas `Ctrl`, `Alt` e `Shift` ficam "presas" até a tecla seguinte, permitindo combinações com uma só mão), teclas lentas (ignoram toques muito rápidos) e teclas de repercussão (ignoram toques repetidos involuntários).
- **Apontar e clicar**: controle do ponteiro pelo teclado numérico, clique por permanência do ponteiro, simulação do clique secundário mantendo o botão pressionado e ajuste do intervalo do clique duplo.

O leitor de tela pode ser ligado e desligado a qualquer momento, inclusive na tela de login, com o atalho `Alt+Super+S`. Vale conhecer esse atalho mesmo que você não use o recurso: se um dia o computador "começar a falar" sozinho, é provável que alguém o tenha acionado sem querer, e a mesma combinação o desliga.

Recursos de acessibilidade não servem apenas a pessoas com deficiência. Texto grande ajuda em apresentações e em telas pequenas; a lupa é útil ao demonstrar um procedimento a uma turma; a redução de animações deixa o ambiente mais ágil em máquinas modestas; as teclas de aderência ajudam quem está com uma das mãos imobilizada. Explore o painel sem receio: tudo ali se liga e desliga com um clique.

## O GNOME no Ubuntu

O Ubuntu utiliza o GNOME como ambiente padrão, mas com um conjunto de adaptações próprias, de modo que a experiência difere da que se tem no Debian ou no Fedora. Saber o que é do GNOME e o que é do Ubuntu evita confusão ao seguir tutoriais. As diferenças mais visíveis são estas:

- **Dock sempre visível.** O Dash aparece fora da visão de Atividades, como uma barra vertical à esquerda. Sua posição, tamanho dos ícones e comportamento de ocultação se ajustam em Configurações, em um painel que só existe no Ubuntu.
- **Botões de minimizar e maximizar** presentes em todas as janelas.
- **Ícones na área de trabalho**, inclusive a pasta pessoal, o que o GNOME sem adaptações não oferece.
- **Indicadores de aplicativos** na barra superior, para programas que rodam em segundo plano.
- **Tema visual e fonte próprios**, com cor de destaque configurável.
- **Atalho `Ctrl+Alt+T`** para abrir o terminal, já definido de fábrica.
- **Loja própria.** No lugar do aplicativo Software, o Ubuntu traz a sua central de aplicativos, voltada principalmente ao formato Snap, que você estudará no Módulo 7.

Tecnicamente, as três primeiras adaptações são extensões do GNOME Shell mantidas pela própria distribuição, como você viu na saída do comando `gnome-extensions list`. Por serem mantidas e testadas pela distribuição a cada versão, não trazem o risco de incompatibilidade das extensões de terceiros.

::: figura tipo=comparativo | titulo=GNOME como publicado pelo projeto e GNOME adaptado pelo Ubuntu | fonte=@ubuntu_docs
GNOME no Debian e no Fedora | Dash visível só em Atividades; Janelas apenas com botão fechar; Área de trabalho sem ícones; Aplicativo Software como loja; Sem atalho de fábrica para o terminal
GNOME no Ubuntu | Dock fixo na lateral esquerda; Botões minimizar e maximizar; Ícones na área de trabalho; Central de aplicativos própria; Ctrl+Alt+T abre o terminal
:::

Nenhuma das duas formas é "a correta". A do Ubuntu suaviza a chegada de quem vem de outros sistemas; a do projeto é mais fiel à proposta original. O que você aprendeu nesta aula (visão de Atividades, pesquisa, áreas de trabalho, atalhos, Configurações) vale integralmente para ambas. E, como o Ubuntu oferece sabores oficiais com outros ambientes, quem gosta da distribuição mas não do GNOME tem alternativas sem sair dela, como vimos no Módulo 2.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** dominar o fluxo de trabalho do GNOME e realizar a configuração inicial de uma estação. Tempo estimado: 1 hora e 30 minutos. Use um sistema com GNOME (Debian, Ubuntu ou Fedora), instalado ou em máquina virtual.

1. Verifique a versão do ambiente em Configurações, no item Sobre, e no terminal com `gnome-shell --version`. Anote a versão e o tipo de sessão (`echo $XDG_SESSION_TYPE`).
2. Pressione Super e identifique: campo de pesquisa, miniaturas das áreas de trabalho, janelas abertas e Dash. Pressione `Super+A` e percorra a grade de aplicativos.
3. Abra, usando apenas o teclado (Super, digitar o nome e `Enter`), o navegador, o Arquivos, o editor de texto e a calculadora.
4. Organize as janelas em três áreas de trabalho: navegador na primeira, Arquivos e editor de texto na segunda, calculadora na terceira. Use a visão de Atividades para arrastar as janelas e depois alterne entre as áreas com `Super+Page Up` e `Super+Page Down`.
5. Na segunda área, encaixe o Arquivos na metade esquerda da tela e o editor de texto na metade direita, com `Super+Seta`.
6. Fixe no Dash os três aplicativos que você mais usa e remova um que não usa. Teste o atalho `Super+1`.
7. No Arquivos, crie em Documentos a pasta `curso-linux` com `Ctrl+Shift+N`; dentro dela, crie pelo editor de texto um arquivo chamado `anotacoes.txt` com duas linhas. Mostre os arquivos ocultos da pasta pessoal com `Ctrl+H`, observe-os e oculte-os novamente.
8. Use a pesquisa (Super e digitar `anotacoes`) para localizar e abrir o arquivo criado.
9. Pressione `Print Screen`, capture apenas a janela do Arquivos e localize a imagem na pasta de capturas de tela.
10. Em Configurações: confira idioma e formatos; em Teclado, verifique a disposição e use o botão de visualização; em Telas, ative a luz noturna; em Energia, ajuste o tempo de escurecimento da tela; em Privacidade e segurança, ative o bloqueio automático de tela.
11. Crie um atalho personalizado para o terminal, se a sua distribuição não tiver um, seguindo o exemplo desta aula.
12. Instale o Ajustes (`sudo apt install gnome-tweaks`), reative os botões de minimizar e maximizar (se não estiverem ativos) e depois confira o valor correspondente com `gsettings get org.gnome.desktop.wm.preferences button-layout`.
13. Abra o painel Acessibilidade, ative o texto grande e a lupa, experimente por alguns minutos e desative. Ligue e desligue o leitor de tela com `Alt+Super+S`.
14. Liste as extensões instaladas com `gnome-extensions list` e registre o resultado. Escreva um parágrafo relatando quais recursos do GNOME você pretende adotar no dia a dia e quais sentiu dificuldade de usar.

### Exercícios de fixação

**Questão 1.** Descreva dois princípios de desenho do GNOME e explique como cada um aparece na interface.

**Questão 2.** No GNOME, pressionar a tecla Super e começar a digitar faz com que o ambiente:
a) abra o terminal para receber um comando.
b) pesquise simultaneamente aplicativos, configurações e arquivos.
c) troque a disposição do teclado.
d) crie uma nova área de trabalho.
e) abra o menu do sistema com as configurações rápidas.

**Questão 3.** O que são áreas de trabalho dinâmicas? Dê um exemplo de como organizar o seu dia de estudo ou de trabalho em três áreas.

**Questão 4.** Um usuário apagou arquivos de um pendrive com a tecla `Delete`, mas o espaço livre do dispositivo não aumentou. A explicação mais provável é que:
a) o pendrive está com defeito físico.
b) o GNOME não consegue apagar arquivos em dispositivos removíveis.
c) os arquivos foram para a lixeira do próprio pendrive, que precisa ser esvaziada.
d) é necessário reiniciar a sessão para o espaço ser liberado.
e) os arquivos foram copiados para a pasta pessoal.

**Questão 5.** Qual é a diferença entre o aplicativo Configurações e o aplicativo Ajustes? Cite um ajuste que só se faz pelo segundo.

**Questão 6.** Sobre as extensões do GNOME Shell, é correto afirmar que:
a) são obrigatórias para o funcionamento do ambiente.
b) nunca deixam de funcionar após atualizações.
c) só podem ser instaladas pelo administrador do sistema, com `sudo`.
d) podem deixar de funcionar quando o ambiente muda de versão, e por isso devem ser poucas e de origem confiável.
e) substituem o gerenciador de login.

**Questão 7.** Explique por que a versão do GNOME instalada no Debian estável pode ser diferente da versão mais recente anunciada pelo projeto, e por que isso não é um defeito.

**Questão 8.** Cite três adaptações que o Ubuntu faz no GNOME e indique por qual mecanismo técnico parte delas é implementada.

### Pesquisa complementar orientada

1. Na ajuda oficial do GNOME (help.gnome.org), em português, localize a página de atalhos de teclado úteis. Escolha dez atalhos que não foram citados nesta aula e monte um cartão de consulta em uma página.
2. No manual do projeto GNOME que descreve o planejamento de lançamentos, verifique o calendário de versões. Registre qual é a versão estável vigente, em que mês foi lançada, qual versão está instalada no seu sistema e quantas versões as separam.
3. Na documentação oficial do Ubuntu ou nas notas de lançamento da versão LTS vigente, identifique as mudanças informadas para o ambiente de desktop. Escreva um resumo de até quinze linhas, separando o que é novidade do GNOME e o que é adaptação da distribuição.

## Resumo da aula

O GNOME é o ambiente padrão de várias das distribuições mais usadas e propõe um modo de trabalhar centrado na tarefa: a tela mostra o aplicativo em uso, e a gerência de janelas e aplicativos fica concentrada na visão de Atividades, aberta com a tecla Super. A partir dela, a pesquisa encontra programas, configurações e arquivos; o Dash guarda os favoritos; e as áreas de trabalho dinâmicas separam contextos sem exigir planejamento prévio.

Você conheceu os aplicativos centrais do ambiente (Arquivos, Configurações, Software e o terminal), aprendeu os atalhos e gestos mais úteis e percorreu os ajustes que todo usuário precisa fazer: idioma e formatos, disposição do teclado, monitores, energia, impressoras, contas online e aplicativos padrão. Viu também que opções adicionais ficam no aplicativo Ajustes, que as preferências são guardadas no dconf e que as extensões permitem remodelar o ambiente, com riscos de compatibilidade que pedem moderação.

Por fim, tratamos dos recursos de acessibilidade, do ciclo semestral de versões do projeto, da razão pela qual cada distribuição traz uma versão diferente e das adaptações que o Ubuntu aplica sobre o GNOME.

- A tecla Super abre a visão de Atividades; digitar em seguida aciona a pesquisa.
- Áreas de trabalho são dinâmicas por padrão; `Super+Page Up` e `Super+Page Down` alternam entre elas.
- Arquivos (Nautilus) é o gerenciador de arquivos; `Ctrl+H` mostra ocultos e `Ctrl+L` permite digitar o caminho.
- Configurações reúne os ajustes essenciais; Ajustes e `gsettings` dão acesso aos demais.
- A disposição do teclado deve corresponder ao teclado físico: ABNT2 ou internacional com teclas mortas.
- Extensões são poderosas, mas dependem da versão do ambiente; use poucas e de origem confiável.
- O painel Acessibilidade reúne leitor de tela, lupa, alto contraste, teclado virtual e ajustes de digitação e de ponteiro.
- O GNOME lança versões em março e setembro; a versão instalada depende da distribuição.
- O Ubuntu adapta o GNOME com dock fixo, botões de janela, ícones na área de trabalho e loja própria.

## Estudo de caso

Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de empresas são inventados.

**Contexto.** O escritório Prado & Nogueira Contabilidade, em Uberlândia, tem seis funcionários. Para renovar três computadores sem comprar novas licenças de sistema operacional, a sócia Helena Prado decidiu, com apoio do técnico autônomo Wesley, adotar o Ubuntu na versão LTS nessas máquinas. O sistema contábil que o escritório usa funciona pelo navegador, e os demais trabalhos são planilhas, documentos de texto, leitura de PDF e e-mail. Os três funcionários que receberam as máquinas novas são Márcia, com vinte anos de casa e de Windows; Diego, estagiário de 19 anos; e o próprio sócio, Paulo Nogueira.

**Problema.** Na primeira semana, as reações foram muito diferentes. Diego descobriu a tecla Super e a pesquisa e passou a trabalhar mais rápido do que antes. Paulo reclamou apenas de que as letras estavam pequenas no monitor novo, de alta resolução. Márcia, porém, ficou perdida: "as janelas somem", dizia, porque procurava uma barra de tarefas com a lista de programas abertos; abria o mesmo programa várias vezes por não perceber que ele já estava aberto; e não encontrava a impressora da recepção. Ao tentar ajudar, Diego instalou no computador dela, de uma vez, oito extensões que encontrou em um vídeo. O ambiente ficou mais parecido com o que ela conhecia, mas passou a travar ao abrir a visão geral, e, depois de uma atualização do sistema, a barra inferior que uma das extensões criava deixou de aparecer. Márcia pediu o computador antigo de volta. Para completar, Wesley notou que Márcia havia cadastrado sua conta pessoal de e-mail nas contas online da máquina, que fica na recepção e é usada por outras pessoas na hora do almoço.

**Análise.** Wesley tratou as queixas uma a uma, em vez de aceitar o veredito de que "o sistema não serve". Para Paulo, o problema era de escala do monitor: bastava ajustá-la no painel Telas e, se necessário, ativar o texto grande. Para a impressora, o caminho era o painel Impressoras, verificando se a máquina e a impressora estavam na mesma rede.

O caso de Márcia tinha três camadas. A primeira era de hábito: ela buscava referências visuais permanentes (lista de janelas, botões de minimizar) que o Ubuntu oferece em parte, por meio do dock fixo, mas que ela ainda não havia aprendido a ler; ninguém lhe mostrara que o ponto ao lado do ícone indica um programa aberto. A segunda era técnica: as oito extensões, instaladas sem critério, eram a causa provável dos travamentos, e uma delas não acompanhou a atualização do ambiente. A terceira era de segurança e privacidade: uma conta pessoal permanentemente conectada em uma máquina de uso compartilhado.

Wesley desligou todas as extensões de terceiros pelo interruptor geral e confirmou que os travamentos cessaram. Em seguida, avaliou duas saídas com Helena: manter o ambiente padrão do Ubuntu, sem extensões de terceiros, e dedicar uma hora de treinamento a Márcia com um cartão de atalhos; ou instalar, apenas na máquina dela, um sabor da distribuição com ambiente de desenho tradicional. Ponderou que a segunda opção atenderia Márcia mais depressa, mas criaria duas interfaces diferentes para ele manter e para os colegas se ajudarem. Quanto à conta de e-mail, orientou a remoção da conta pessoal das contas online, a criação de um usuário separado para o uso eventual de terceiros e a ativação do bloqueio automático de tela.

**Questões para reflexão**

1. Por que as mesmas máquinas, com o mesmo sistema, produziram experiências tão diferentes para Diego, Paulo e Márcia? O que isso ensina sobre o critério de usabilidade visto na Aula 1?
2. Que erros Diego cometeu ao instalar as extensões? Que procedimento Wesley usou para confirmar a causa dos travamentos, e como ele poderia identificar exatamente qual extensão era a responsável?
3. Entre treinar Márcia no ambiente padrão e instalar para ela um ambiente tradicional, qual opção você escolheria? Liste vantagens e custos de cada uma para o escritório.
4. Que riscos existiam em manter a conta pessoal de Márcia cadastrada nas contas online da máquina da recepção? As medidas propostas por Wesley são suficientes?
5. Que ajustes de configuração inicial, se feitos no dia da entrega das máquinas, teriam evitado parte das queixas da primeira semana?
