# O ambiente KDE Plasma

## Objetivos de aprendizagem

- Situar a comunidade KDE, o *toolkit* Qt e as gerações do ambiente Plasma.
- Utilizar o painel, o lançador de aplicativos, os *widgets*, as áreas de trabalho virtuais e as Atividades do Plasma.
- Empregar o KRunner para abrir programas, localizar arquivos, fazer cálculos e executar comandos.
- Operar os aplicativos centrais do KDE: Dolphin, Configurações do Sistema, Discover, Konsole e KDE Connect.
- Personalizar temas, painéis, atalhos e regras de janelas, sabendo como desfazer alterações.
- Ajustar o ambiente para melhor desempenho e orientar usuários que migram do Windows.

## Introdução

Se o GNOME, que estudamos na aula anterior, aposta em poucas opções e em um modo próprio de trabalhar, o ambiente desta aula faz a aposta oposta. O **KDE Plasma** recebe o usuário com uma tela familiar, com barra na parte inferior, menu de aplicativos no canto esquerdo, relógio e ícones de sistema no canto direito, e, por trás dessa aparência tranquila, oferece a possibilidade de alterar praticamente tudo: a posição e o conteúdo dos painéis, os atalhos, as cores, o comportamento de cada janela.

Essa combinação explica por que o Plasma é a recomendação mais frequente para quem chega do Windows. Os primeiros minutos não exigem reaprendizado: o menu abre onde se espera, as janelas têm os três botões de sempre, a lista de programas abertos está na barra. Ao mesmo tempo, a fartura de opções pode intimidar. É comum o iniciante abrir as Configurações do Sistema, ver dezenas de módulos e sentir que precisa entender todos antes de usar o computador. Não precisa. O lema informal do projeto, simples por padrão e poderoso quando necessário, descreve bem a atitude correta: use o ambiente como ele vem e vá ajustando, um item por vez, aquilo que incomodar.

Nesta aula vamos percorrer o Plasma na mesma ordem em que percorremos o GNOME: de onde veio, como é a interface, quais são os aplicativos centrais, como se personaliza e como se mantém leve. Você notará muitos conceitos repetidos com outros nomes (painel, áreas de trabalho, gerenciador de arquivos, central de configurações), e isso é intencional: o que você aprendeu na Aula 1 sobre as peças de um ambiente de desktop vale aqui integralmente. Notará também novidades sem equivalente direto no GNOME, como os *widgets* na área de trabalho, as Atividades e o KDE Connect, que integra o celular ao computador.

Uma observação sobre o teclado: a documentação do KDE chama de **Meta** a tecla que no GNOME chamamos de Super. É a mesma tecla, a do símbolo do Windows. Para manter a coerência com as telas do Plasma, nesta aula escreveremos Meta. Para praticar, use o Kubuntu (o sabor oficial do Ubuntu com Plasma), o Debian com a tarefa de desktop KDE ou qualquer distribuição com Plasma, instalada ou em modo *live*.

## Filosofia e histórico do KDE

### Uma comunidade, vários produtos

A sigla **KDE** nomeia hoje uma comunidade internacional de software livre, e não um programa. Essa comunidade produz o ambiente de desktop **Plasma**, um conjunto de bibliotecas para desenvolvedores e mais de uma centena de aplicativos, do gerenciador de arquivos a editores de vídeo e programas educativos [@kde_plasma]. Dizer "uso o KDE" é uma forma abreviada e ainda muito comum de dizer "uso o Plasma, o ambiente de desktop do KDE".

O projeto foi anunciado em outubro de 1996 por Matthias Ettrich, então estudante na Alemanha, incomodado com o fato de os aplicativos gráficos para Unix não terem aparência nem comportamento uniformes. A proposta era construir um ambiente completo e coerente sobre o *toolkit* **Qt**. A primeira versão estável foi publicada em 1998. Nos primeiros anos, a licença do Qt era motivo de controvérsia na comunidade de software livre, o que, aliás, foi um dos motivos da criação do GNOME; a questão foi superada quando o Qt passou a ser distribuído sob licenças livres, tema que se liga ao que você estudou no Módulo 1 sobre licenciamento.

Ao longo do tempo, o ambiente passou por reformulações profundas. A geração 4, de 2008, introduziu o nome Plasma para a área de trabalho e o conceito de *widgets*. A geração 5, de 2014, separou os lançamentos em três linhas independentes: o Plasma (o ambiente), as bibliotecas e os aplicativos. A geração 6, lançada no início de 2024, migrou para a versão 6 do Qt e passou a usar Wayland como sessão padrão.

::: figura tipo=linha_tempo | titulo=Marcos da história do KDE e do Plasma
1996 | Matthias Ettrich anuncia o projeto de um ambiente de desktop coerente baseado em Qt
1998 | Publicação da primeira versão estável do ambiente
2008 | A geração 4 introduz o nome Plasma e os widgets na área de trabalho
2014 | O Plasma 5 separa os lançamentos do ambiente, das bibliotecas e dos aplicativos
2024 | O Plasma 6 adota o Qt 6 e a sessão Wayland como padrão
:::

### Versões e sessão gráfica

Assim como acontece com o GNOME, a versão do Plasma no seu computador é a que a distribuição empacotou. O Debian 13, por exemplo, é a primeira versão do Debian com o Plasma 6, na série 6.3 [@m4_debian13notes]. Para conferir, abra o **Centro de Informações** (procure por "Sobre este sistema") ou use o terminal:

```
$ plasmashell --version
plasmashell 6.3.6
```

Quanto ao servidor de exibição, o Plasma 6 usa Wayland por padrão e, nas versões em circulação nas distribuições estáveis, ainda oferece a sessão X11 como alternativa na tela de login. O projeto já anunciou que, a partir do Plasma 6.8, haverá somente a sessão Wayland, com os aplicativos X11 atendidos pelo XWayland [@m4_kde_wayland]. Na prática, a recomendação é simples: use a sessão padrão da sua distribuição e só recorra à alternativa se um programa específico de que você depende não funcionar bem.

### O que o projeto valoriza

Três ideias atravessam o desenho do Plasma e ajudam a prever onde as coisas estão:

- **Familiaridade inicial.** A disposição padrão segue o desktop tradicional. Ninguém precisa de treinamento para abrir um programa ou alternar entre janelas.
- **Controle nas mãos do usuário.** Quase todo elemento da interface tem um menu de contexto com a opção de configurá-lo. A regra prática no Plasma é: **na dúvida, clique com o botão direito**.
- **Integração entre aplicativos.** Os programas do KDE compartilham componentes: a mesma janela de abrir e salvar arquivos, o mesmo acesso a pastas remotas, os mesmos atalhos, o mesmo sistema de notificações.

## A interface do Plasma

### Painel, lançador e bandeja

A tela inicial do Plasma tem um **painel** na borda inferior. Da esquerda para a direita, na configuração padrão, ele contém:

- o **lançador de aplicativos**, botão com o símbolo do Plasma ou da distribuição, equivalente ao menu principal;
- o **gerenciador de tarefas**, com os ícones dos aplicativos fixados e dos que estão abertos;
- a **bandeja do sistema**, com volume, rede, Bluetooth, área de transferência, notificações, bateria e outros indicadores, além de uma seta que revela os itens ocultos;
- o **relógio digital**, que abre o calendário ao ser clicado;
- o botão que **mostra a área de trabalho**, no canto extremo.

O lançador abre com um clique ou com a tecla Meta. Ele traz, à esquerda, os favoritos e as categorias de aplicativos; à direita, os programas da categoria selecionada; no alto, um campo de pesquisa que já está ativo, de modo que basta começar a digitar; na parte inferior, as opções de sessão (bloquear, sair, reiniciar, desligar). Para fixar um programa como favorito ou no gerenciador de tarefas, clique nele com o botão direito e escolha a opção correspondente.

O clique com o botão direito sobre o próprio botão do lançador oferece alternativas ao formato padrão, entre elas um menu clássico em cascata e um painel de tela cheia. Esse é um bom primeiro exemplo da filosofia do ambiente: até o menu principal pode ser trocado.

::: figura tipo=comparativo | titulo=Elementos do painel padrão do Plasma e suas funções | fonte=@kde_plasma
Lado esquerdo | Lançador de aplicativos; Pesquisa integrada ao lançador; Favoritos e categorias; Opções de sessão e energia
Centro | Gerenciador de tarefas; Aplicativos fixados; Janelas abertas com miniaturas; Agrupamento por aplicativo
Lado direito | Bandeja do sistema; Área de transferência; Volume, rede e bateria; Relógio e calendário
:::

### A área de transferência com histórico

Um item discreto da bandeja merece atenção desde já, porque muda o jeito de trabalhar: o gerenciador da **área de transferência**. O Plasma guarda um histórico dos últimos trechos copiados; pressionando `Meta+V`, você vê a lista e escolhe o que colar. Isso permite copiar vários trechos de um documento em sequência e colá-los depois, um a um, em outro.

Vale registrar aqui também um comportamento herdado da tradição Unix, presente em todos os ambientes sobre Linux e que surpreende os recém-chegados: **selecionar um texto com o mouse já o copia** para uma área de transferência secundária, e o **clique com o botão do meio** (ou com a roda do mouse) o cola. É independente do `Ctrl+C` e `Ctrl+V` habituais.

::: atencao
O histórico da área de transferência guarda tudo o que você copia, inclusive senhas copiadas de um gerenciador de senhas ou números de documentos. Em computadores compartilhados, limpe o histórico antes de sair (o painel da área de transferência tem um botão para isso) ou configure-o, com o botão direito sobre o ícone, para não guardar o histórico entre sessões.
:::

### Widgets

No Plasma, quase tudo o que você vê é um ***widget*** (o projeto também usa o termo plasmoide): o lançador, o gerenciador de tarefas, o relógio e a bandeja são *widgets* colocados dentro do painel. *Widgets* também podem ser colocados diretamente na área de trabalho: notas adesivas, previsão do tempo, monitor de uso do processador, calendário, visualização de uma pasta.

Para adicionar um, clique com o botão direito em um espaço vazio da área de trabalho e escolha a opção de adicionar *widgets*. Surge uma lista lateral com pesquisa; arraste o item desejado para a área de trabalho ou para o painel. Clicar e segurar sobre um *widget*, ou entrar no **modo de edição** pelo mesmo menu de contexto, exibe as alças para mover, redimensionar, configurar e remover.

A própria área de trabalho pode funcionar de dois modos, escolhidos nas configurações do plano de fundo: como **visualização de pasta**, em que mostra os arquivos da pasta Área de trabalho, como no Windows, ou como área livre apenas para *widgets*.

::: exemplo Um painel de estudo com widgets
Maria estuda à noite e quer ter à vista três informações. Ela clica com o botão direito na área de trabalho, entra em "Adicionar widgets" e arrasta para a tela:

1. **Notas**, onde escreve as tarefas da semana do curso.
2. **Cronômetro**, para controlar blocos de estudo de 50 minutos.
3. **Monitor do sistema** na variante de memória, para acompanhar o consumo de RAM enquanto faz as práticas na máquina virtual.

Depois, pelo modo de edição, redimensiona os três e os alinha no canto direito da tela. Ao perceber que o cronômetro seria mais útil sempre visível, arrasta-o da área de trabalho para dentro do painel. Tudo isso foi feito sem instalar nenhum programa: os três *widgets* acompanham o Plasma.
:::

### Áreas de trabalho virtuais e visão geral

O Plasma oferece **áreas de trabalho virtuais** com o mesmo propósito das do GNOME, mas com outra lógica: aqui elas são em número fixo, definido por você. Por padrão há apenas uma; para criar outras, abra as Configurações do Sistema e procure por "áreas de trabalho virtuais", onde se definem a quantidade, os nomes e a disposição em linhas. Com mais de uma área, pode-se adicionar ao painel o *widget* **paginador**, que mostra miniaturas das áreas e permite alternar com um clique.

A **visão geral**, aberta com `Meta+W`, é a resposta do Plasma à visão de Atividades do GNOME: mostra todas as janelas lado a lado, as áreas de trabalho e um campo de pesquisa. O atalho `Meta+G` exibe a grade com todas as áreas de trabalho ao mesmo tempo, e as janelas podem ser arrastadas entre elas. Para alternar entre áreas pelo teclado, use `Ctrl+Meta+Seta` para a esquerda ou para a direita.

### Atividades

As **Atividades** são um recurso próprio do Plasma, e o nome engana quem acabou de estudar o GNOME: aqui, uma Atividade é um **espaço de trabalho completo e independente**, com seu próprio papel de parede, seus próprios *widgets*, seus próprios favoritos e seu próprio histórico de arquivos recentes. Enquanto as áreas de trabalho virtuais separam janelas, as Atividades separam contextos inteiros.

Um exemplo torna a diferença concreta. Uma professora pode ter a Atividade "Aulas", com papel de parede sóbrio, notas com o planejamento e atalhos para a pasta de materiais, e a Atividade "Pessoal", com outro visual e outros atalhos. Em cada Atividade ela ainda dispõe de várias áreas de trabalho virtuais. Ao alternar, tudo muda de uma vez. O gerenciamento é feito pelo alternador de Atividades, que se abre com `Meta+Q`, e a troca rápida, com `Meta+Tab`.

Para a maioria dos usuários, as áreas de trabalho virtuais bastam. As Atividades valem a pena para quem usa o mesmo computador em papéis bem distintos e quer separação visual clara entre eles. Não se sinta obrigado a usá-las.

::: quadro titulo=Comparação entre áreas de trabalho virtuais e Atividades no Plasma | fonte=@kde_plasma
| Aspecto | Áreas de trabalho virtuais | Atividades |
|---|---|---|
| O que separam | conjuntos de janelas | contextos completos de uso |
| Papel de parede e widgets | compartilhados | próprios de cada uma |
| Quantidade | fixa, definida pelo usuário | criadas conforme a necessidade |
| Alternância | `Ctrl+Meta+Seta`, paginador, `Meta+G` | `Meta+Tab`, `Meta+Q` |
| Indicado para | organizar janelas no dia a dia | separar papéis, como trabalho e pessoal |
:::

### Gerenciando janelas

As janelas do Plasma trazem os botões de minimizar, maximizar e fechar à direita, e um ícone à esquerda com o menu da janela. Arrastar uma janela até a borda lateral a encaixa em metade da tela; até um canto, em um quarto; até o topo, maximiza. Os equivalentes pelo teclado são `Meta+Seta`. O atalho `Meta+T` abre um editor de **mosaico**, no qual se desenha uma grade personalizada de zonas; depois, arrastar uma janela com a tecla `Shift` pressionada a encaixa na zona escolhida, o que é muito útil em monitores grandes.

Dois recursos do menu da janela (botão direito na barra de título) são pouco conhecidos e muito práticos: **manter acima das outras**, ideal para deixar a calculadora ou um vídeo sempre visível, e **mostrar em todas as áreas de trabalho**.

## KRunner: o atalho para tudo

O **KRunner** é uma barra de pesquisa e de comandos que surge no alto da tela ao pressionar `Alt+Espaço` ou `Alt+F2`. Na área de trabalho, basta começar a digitar, sem clicar em nada, que ele aparece. O KRunner faz o que a pesquisa do lançador faz e mais um pouco, por meio de módulos que podem ser ligados e desligados nas configurações:

- abre aplicativos e painéis das Configurações do Sistema pelo nome;
- localiza arquivos e pastas pelo nome e, se a indexação estiver ativa, pelo conteúdo;
- faz **cálculos**: digite `=1250*0.15` ou simplesmente `1250*0,15`;
- **converte unidades e moedas**: `30 polegadas em cm`, `5 milhas em km`;
- alterna para janelas abertas e para áreas de trabalho pelo nome;
- executa **comandos de terminal** e abre endereços, como `smb://servidor`;
- controla a sessão: `bloquear`, `sair`, `desligar`.

::: exemplo Uma manhã de trabalho só com o KRunner
Sem levar a mão ao mouse, Maria:

1. Pressiona `Alt+Espaço`, digita `dolph` e tecla `Enter`: abre-se o Dolphin.
2. `Alt+Espaço`, `relatorio`: entre os resultados está o arquivo `relatorio-vendas.odt`; seleciona-o com as setas e tecla `Enter`.
3. `Alt+Espaço`, `=3780/12`: lê o resultado `315` e pressiona `Enter` para copiá-lo para a área de transferência.
4. `Alt+Espaço`, `luz noturna`: abre diretamente o módulo de configuração correspondente.
5. `Alt+Espaço`, `bloquear`: bloqueia a tela antes de sair para o almoço.

Os resultados exatos dependem dos módulos habilitados e do idioma do sistema. Se uma conversão ou um comando de sessão não aparecer, experimente o termo em inglês ou verifique os módulos em Configurações do Sistema, na seção de pesquisa.
:::

O erro comum é tratar o KRunner como curiosidade e continuar navegando por menus. Vale o mesmo conselho dado para a pesquisa do GNOME: force-se a usá-lo por uma semana e ele se tornará o caminho natural.

## Aplicativos centrais do KDE

### Dolphin

O **Dolphin** é o gerenciador de arquivos do KDE e um dos pontos altos do ambiente. A janela traz um painel lateral chamado **Locais**, com a pasta pessoal, as pastas conhecidas, a Lixeira, os dispositivos e os locais de rede; uma barra de caminho clicável; e a área principal, com três modos de exibição (ícones, compacto e detalhes).

Os recursos que o distinguem são estes:

- **Divisão da janela** (`F3`): mostra duas pastas lado a lado na mesma janela, perfeita para copiar e mover arquivos arrastando de um lado para o outro.
- **Terminal embutido** (`F4`): abre, na parte inferior, um terminal que acompanha a pasta exibida. Ao navegar com o mouse, o terminal muda de diretório junto. Será um grande aliado nos Módulos 5 e 6.
- **Abas** (`Ctrl+T`) e **barra de filtro** (`Ctrl+I`), que restringe a exibição aos itens cujo nome contém o texto digitado.
- **Painel de informações** (`F11`), com pré-visualização e dados do item selecionado.
- **Caminho editável** (`Ctrl+L`) e **arquivos ocultos** (`Ctrl+H` ou `Alt+.`).
- **Renomeação** com `F2`, inclusive de vários itens ao mesmo tempo, com numeração automática.
- **Ações no menu de contexto**: compactar, extrair, abrir terminal aqui, enviar ao celular pelo KDE Connect.

O Dolphin acessa locais remotos com a mesma naturalidade de pastas locais: basta digitar na barra de caminho um endereço como `smb://servidor/pasta` (compartilhamento do tipo Windows) ou `sftp://maria@servidor/home/maria` (máquina com SSH). Como esse acesso é fornecido por uma camada comum do KDE, qualquer aplicativo do projeto abre e salva arquivos diretamente nesses locais.

::: saiba Clique simples ou clique duplo
Durante muitos anos, o Plasma abriu arquivos e pastas com **um clique**, e não dois, o que provocava aberturas acidentais em quem vinha de outros sistemas. A partir da geração 6, o padrão do projeto passou a ser o clique duplo, mas distribuições e instalações antigas podem manter o clique simples. Se o comportamento estiver diferente do que você prefere, o ajuste fica nas Configurações do Sistema, na seção de comportamento geral, na opção sobre como abrir arquivos e pastas.
:::

### Configurações do Sistema

O aplicativo **Configurações do Sistema** é a central de ajustes do Plasma. A coluna lateral organiza os módulos por grupos, e o campo de pesquisa no alto é, de longe, a forma mais eficiente de usá-lo: digite "teclado", "tela", "atalho" ou "impressora" e os módulos relevantes são destacados. Um recurso valioso para quem está aprendendo é o botão que **realça as configurações alteradas**: com ele ativado, tudo o que difere do padrão de fábrica recebe uma marcação, o que facilita descobrir o que você (ou outra pessoa) mudou.

::: quadro titulo=Grupos de módulos das Configurações do Sistema e o que se ajusta em cada um | fonte=@kde_plasma
| Grupo | Exemplos de ajustes |
|---|---|
| Entrada e saída | mouse, touchpad, teclado, telas, som, impressoras |
| Dispositivos conectados | Bluetooth, discos e câmeras, KDE Connect |
| Rede | Wi-Fi e conexões, VPN, firewall |
| Aparência e estilo | tema global, cores, ícones, papel de parede, fontes |
| Aplicativos e janelas | aplicativos padrão, notificações, comportamento e regras de janelas |
| Área de trabalho | atalhos, pesquisa, áreas de trabalho virtuais, Atividades |
| Segurança e privacidade | bloqueio de tela, arquivos recentes, permissões |
| Idioma e hora | região e idioma, data e hora, verificação ortográfica |
| Sistema | energia, usuários, sessão, inicialização automática, atualizações |
:::

Os nomes e a organização dos grupos mudam um pouco entre versões, mas a pesquisa sempre encontra o módulo. Os ajustes de idioma, teclado, telas e energia seguem os mesmos conceitos que você estudou na aula sobre o GNOME: idioma separado de formatos, disposição ABNT2 ou internacional com teclas mortas, resolução e escala por monitor, perfis de energia e suspensão automática. Não vamos repeti-los; pratique-os na atividade desta aula.

Uma diferença de comportamento em relação ao GNOME merece nota: no Plasma, a maior parte das alterações só vale depois que você clica em **Aplicar**. Se sair de um módulo sem aplicar, o programa pergunta se deseja aplicar ou descartar. E quase todos os módulos têm o botão **Padrões**, que restaura os valores de fábrica daquele módulo.

### Discover

O **Discover** é a loja gráfica do Plasma, com a mesma função do aplicativo Software do GNOME: procurar, instalar, atualizar e remover programas. Ele reúne em uma só interface as diferentes origens configuradas no sistema (os pacotes nativos da distribuição e, se habilitados, formatos como Flatpak e Snap), além de complementos do próprio Plasma, como temas e *widgets*. Na página de cada aplicativo, um seletor de origem mostra de onde aquele programa será instalado quando há mais de uma opção. A página de atualizações lista o que há de novo e permite aplicar tudo de uma vez. Os mecanismos por trás dessas origens são assunto do Módulo 7.

### Konsole, Kate e companhia

O **Konsole** é o terminal do KDE, aberto com `Ctrl+Alt+T`. Tem abas, divisão da janela em vários terminais, perfis de cores e de fonte, e vale nele a mesma regra de todo terminal: copiar e colar com `Ctrl+Shift+C` e `Ctrl+Shift+V`.

Outros aplicativos do projeto que você encontrará em uma instalação típica:

- **Kate** e **KWrite**: editores de texto, o primeiro com recursos para programação.
- **Okular**: visualizador de documentos, que abre PDF e vários outros formatos e permite anotar e destacar trechos.
- **Gwenview**: visualizador de imagens, com recortes e ajustes simples.
- **Spectacle**: captura de tela, acionada pela tecla `Print Screen`, com captura de região, de janela e gravação de vídeo, além de ferramentas de anotação.
- **Ark**: compactador e descompactador de arquivos.
- **Monitor do Sistema**: mostra processos e uso de processador, memória, disco e rede; abre com `Ctrl+Esc` em uma versão resumida.

### KDE Connect

O **KDE Connect** integra o celular ao computador, desde que os dois estejam na mesma rede local. No computador, ele já acompanha o Plasma; no celular, instala-se o aplicativo de mesmo nome a partir da loja de aplicativos do aparelho. O pareamento é feito uma única vez: um dispositivo solicita, o outro aceita, e ambos passam a se reconhecer.

Depois de pareados, os recursos mais usados são:

- **Notificações** do celular exibidas no computador, com possibilidade de responder mensagens pelo teclado.
- **Envio de arquivos** nos dois sentidos, pelo menu de contexto do Dolphin ou pelo menu de compartilhamento do celular.
- **Área de transferência compartilhada**: copiar no celular e colar no computador, e vice-versa.
- **Controle de mídia**: pausar a música do computador pelo celular e pausá-la automaticamente quando chega uma ligação.
- **Entrada remota**: usar a tela do celular como *touchpad* e teclado, ótimo para apresentações.
- **Localizar o aparelho**: fazer o celular tocar, mesmo no silencioso.
- **Navegar pelos arquivos do celular** a partir do Dolphin.

Cada recurso é um módulo que pode ser ligado ou desligado individualmente, em cada dispositivo. O KDE Connect não é exclusivo do Plasma: existem integrações para outros ambientes, inclusive uma extensão para o GNOME.

::: atencao
O KDE Connect só deve ser pareado com aparelhos seus e em redes de confiança. Em redes públicas (cafés, aeroportos, a rede de visitantes de uma empresa), qualquer pessoa na mesma rede pode enviar um pedido de pareamento; **recuse pedidos que você não iniciou** e confira o nome do dispositivo antes de aceitar. Desative os módulos de que não precisa, em especial a entrada remota e a execução de comandos. Se o pareamento não funcionar em casa, a causa mais comum é o *firewall* do computador ou uma configuração do roteador que isola os dispositivos sem fio uns dos outros; os conceitos de *firewall* serão vistos no Módulo 8.
:::

## Personalização profunda

A capacidade de personalização é a marca registrada do Plasma, e os manuais de referência costumam apresentá-lo justamente como o ambiente que mais opções entrega ao usuário [@negus2020]. Para não se perder, pense em quatro frentes: aparência, painéis, atalhos e comportamento das janelas. E adote desde o início uma regra de ouro: **mude uma coisa por vez e anote o que mudou**.

### Aparência: temas em camadas

No Plasma, a aparência é formada por camadas independentes, todas reunidas no grupo de aparência das Configurações do Sistema:

- **Tema global**: um pacote que altera várias camadas de uma vez (cores, estilo dos painéis, ícones, cursor, tela de abertura). O ambiente traz as variantes clara e escura do tema padrão, e a troca entre elas é o ajuste de aparência mais comum.
- **Cores**: o esquema de cores das janelas e a **cor de destaque**, usada em seleções e botões.
- **Estilo de aplicativos**: o desenho dos botões, caixas e barras de rolagem.
- **Estilo do Plasma**: a aparência dos painéis e dos *widgets*.
- **Decorações de janela**: a barra de título e seus botões, inclusive quais botões aparecem e em que ordem.
- **Ícones**, **cursores**, **fontes** e **tela de apresentação**.
- **Papel de parede**, que pode ser imagem fixa, apresentação de imagens ou a foto do dia de serviços suportados.

Em quase todos esses módulos há um botão para **obter novos itens**, que abre um catálogo de temas publicados por usuários na loja de complementos do KDE.

::: atencao
Os temas e *widgets* do catálogo de complementos são contribuições de terceiros, e o próprio ambiente avisa disso antes da instalação. Temas globais e *widgets* podem conter código executável, que roda com as permissões do seu usuário. Um complemento mal escrito, ou mal-intencionado, pode travar a área de trabalho ou danificar arquivos pessoais. Instale apenas itens bem avaliados e com muitos usuários, prefira os que a distribuição oferece em seus repositórios e, em máquinas de trabalho, fique com o que vem com o Plasma. Manter cópia de segurança dos arquivos pessoais, como recomendado desde o Módulo 3, é a proteção que vale para qualquer cenário.
:::

### Painéis sob medida

O painel é totalmente configurável. Clique nele com o botão direito e entre no modo de edição: surge uma barra de controles que permite arrastar o painel para outra borda da tela, alterar a altura e a largura, escolher o alinhamento, definir se ele flutua descolado da borda, se fica sempre visível ou se oculta automaticamente. No mesmo modo, cada *widget* do painel pode ser movido, configurado ou removido, e novos podem ser adicionados, assim como espaçadores para distribuir os elementos.

Também é possível ter **mais de um painel**. Pelo menu de contexto da área de trabalho, adicione um painel vazio ou um dos modelos prontos, entre eles um painel superior com menu global de aplicativos. Com isso, o Plasma consegue reproduzir disposições muito diferentes: barra inferior tradicional, barra superior com dock centralizado embaixo, painel vertical na lateral, o que você preferir.

::: exemplo Dois painéis para um monitor largo
Maria ganhou um monitor ultralargo e quer aproveitar melhor o espaço vertical. Ela decide mover a barra para a lateral:

1. Clica com o botão direito no painel e entra no modo de edição.
2. Arrasta o painel, pelo controle de posição, para a borda esquerda da tela.
3. Ajusta a largura para que os ícones fiquem em tamanho confortável.
4. Clica com o botão direito no gerenciador de tarefas, abre as configurações do *widget* e escolhe mostrar somente ícones.
5. Sai do modo de edição e testa por alguns dias.

Não gostou? Ela repete o primeiro passo e arrasta o painel de volta para baixo. E, se durante as experiências o painel for removido por engano, não há motivo para pânico: botão direito na área de trabalho, opção de adicionar painel, e escolhe-se o modelo de painel padrão, que recria o conjunto original.
:::

### Atalhos de teclado

O módulo de **atalhos** das Configurações do Sistema lista todos os atalhos globais (os que valem em qualquer lugar) e os de cada aplicativo, com pesquisa. Qualquer um pode ser alterado, e é possível criar atalhos que abrem um aplicativo ou executam um comando. O quadro a seguir reúne os atalhos padrão mais úteis; confira-os na sua versão, pois distribuições às vezes os alteram.

::: quadro titulo=Principais atalhos de teclado do Plasma | fonte=@kde_plasma
| Atalho | Ação |
|---|---|
| `Meta` | abre o lançador de aplicativos |
| `Alt+Espaço` ou `Alt+F2` | abre o KRunner |
| `Meta+W` | visão geral das janelas |
| `Meta+G` | grade das áreas de trabalho |
| `Meta+Seta` | encaixa a janela na metade ou no quarto da tela |
| `Meta+D` | mostra a área de trabalho |
| `Meta+E` | abre o Dolphin |
| `Meta+L` | bloqueia a tela |
| `Meta+V` | histórico da área de transferência |
| `Ctrl+Alt+T` | abre o Konsole |
| `Ctrl+Esc` | monitor de atividade do sistema |
| `Print Screen` | captura de tela com o Spectacle |
:::

Um atalho menos conhecido salva o dia quando uma janela trava e não responde ao botão de fechar: `Ctrl+Alt+Esc` transforma o ponteiro em uma caveira; clicar com ela sobre a janela travada encerra à força o programa correspondente. Use com cuidado, pois o que não foi salvo se perde.

### Regras de janelas

As **regras de janelas** são um recurso do gerenciador de janelas KWin que não tem equivalente nos ambientes mais simples: permitem definir, para um aplicativo ou para uma janela específica, propriedades que o ambiente aplicará sempre. Por exemplo:

- abrir o cliente de e-mail sempre na área de trabalho 2;
- abrir o terminal sempre com determinado tamanho e posição;
- manter a calculadora sempre acima das outras janelas;
- abrir o reprodutor de vídeo sempre no segundo monitor, em tela cheia;
- impedir que determinada janela apareça no gerenciador de tarefas.

A forma mais fácil de criar uma regra é a partir da própria janela: botão direito na barra de título, "Mais ações", e a opção de configurar regras especiais para o aplicativo. O ambiente preenche sozinho a identificação da janela; você acrescenta as propriedades desejadas (posição, tamanho, área de trabalho, manter acima) e escolhe, para cada uma, como ela será aplicada: apenas inicialmente, deixando você mudar depois, ou forçada sempre.

::: exemplo Regra para o sistema de vendas ficar sempre no mesmo lugar
Em uma papelaria, o caixa usa um sistema de vendas pelo navegador em um monitor e, no outro, a planilha de estoque. Toda manhã, a atendente Bruna perdia tempo arrastando janelas. O sobrinho dela configurou duas regras:

1. Para a janela do navegador em modo aplicativo com o sistema de vendas: posição no monitor da esquerda, maximizada, aplicada inicialmente.
2. Para a planilha: monitor da direita, maximizada, aplicada inicialmente.

A opção "aplicar inicialmente" foi escolhida de propósito: as janelas abrem no lugar certo, mas Bruna continua livre para movê-las durante o dia. Se ele tivesse escolhido "forçar", a janela se recusaria a sair do lugar, o que costuma ser interpretado como defeito por quem não sabe que a regra existe. As regras criadas ficam listadas nas Configurações do Sistema, no módulo de regras de janelas, onde podem ser editadas ou apagadas.
:::

### Como desfazer quando algo sai errado

A liberdade do Plasma traz um risco previsível: depois de muitas mudanças, o ambiente pode ficar confuso ou com comportamento estranho. Há três níveis de recuperação, do mais suave ao mais drástico:

1. **Botão Padrões** de cada módulo das Configurações do Sistema, combinado com o realce das configurações alteradas, para localizar e reverter mudanças pontuais.
2. **Reaplicar o tema global padrão**, marcando a opção de restaurar também a disposição da área de trabalho, o que recria os painéis originais.
3. **Começar com um perfil limpo**: criar um novo usuário, cuja sessão nasce com as configurações de fábrica. Isso também serve de diagnóstico: se o problema não ocorre no usuário novo, a causa está nas configurações do usuário antigo, guardadas em arquivos dentro de `~/.config`, e não no sistema.

Diferentemente do GNOME, que usa um banco de configurações, o Plasma e os aplicativos do KDE guardam suas preferências em arquivos de texto nessa pasta. Voltaremos a esse assunto na Aula 5, ao tratar da cópia de segurança das configurações pessoais.

## Desempenho: mantendo o Plasma ágil

### O que pesa de verdade

O Plasma carrega a fama antiga de ambiente pesado, formada na época da geração 4. As versões atuais são bem mais econômicas, e em máquinas com memória suficiente o ambiente responde com rapidez. Ainda assim, por oferecer muitos serviços e efeitos, ele dá margem a ajustes quando o equipamento é modesto. Antes de mexer, vale lembrar o princípio enunciado na Aula 1: meça antes de concluir. O Monitor do Sistema mostra quanto de memória e de processador cada programa utiliza; a noção de processo e as ferramentas de linha de comando para acompanhá-los serão aprofundadas no Módulo 8.

Os pontos que mais influenciam a sensação de leveza são estes:

- **Efeitos de área de trabalho e animações.** O KWin compõe a imagem usando a placa de vídeo. Com *driver* de vídeo funcionando bem, os efeitos custam pouco; com *driver* inadequado, tudo fica arrastado. Nas Configurações do Sistema é possível reduzir a velocidade das animações até desligá-las e desativar efeitos individuais, como desfoque e transparências.
- **Indexação de arquivos.** O serviço de pesquisa do KDE percorre a pasta pessoal para permitir buscas por conteúdo. Na primeira execução, ou após copiar um grande volume de arquivos, ele pode ocupar disco e processador por algum tempo. No módulo de pesquisa de arquivos é possível limitar a indexação aos nomes de arquivo, excluir pastas volumosas (como as de máquinas virtuais) ou desligá-la.
- **Programas de início automático e serviços em segundo plano.** O módulo de inicialização automática lista os aplicativos que abrem com a sessão; o de serviços em segundo plano, os pequenos serviços do ambiente. Desative o que não usa.
- ***Widgets* em excesso.** Cada *widget* é um pequeno programa em execução. Uma área de trabalho com dez monitores de sistema animados consome recursos justamente para mostrar o consumo de recursos.
- **Restauração de sessão.** Por padrão, o Plasma pode reabrir no login os aplicativos que estavam abertos ao sair. É cômodo, mas alonga o início; quem prefere começar com a sessão vazia ajusta isso no módulo de sessão da área de trabalho.

A figura a seguir organiza um roteiro de diagnóstico para quando o Plasma parecer lento.

::: figura tipo=fluxo | titulo=Roteiro para investigar lentidão em um computador com Plasma
Medir: abrir o Monitor do Sistema e observar memória, processador e disco em uso
Identificar: ordenar os processos por consumo e localizar o que mais pesa
Vídeo: conferir se o driver de vídeo está correto e reduzir animações e efeitos
Indexação: limitar ou pausar a pesquisa de arquivos se ela estiver ocupando o disco
Inicialização: revisar programas de início automático e a restauração de sessão
Reavaliar: se a memória continuar insuficiente, considerar um ambiente mais leve
:::

::: saiba Memória "usada" não é memória desperdiçada
Ao abrir o Monitor do Sistema, muita gente se assusta ao ver a memória quase toda ocupada. O Linux usa a memória que estaria ociosa para guardar em *cache* dados de arquivos lidos recentemente, o que acelera o sistema, e devolve esse espaço imediatamente quando um programa precisa dele. Por isso, os monitores distinguem a memória efetivamente usada pelos programas daquela ocupada por *cache*, e o indicador que interessa é a memória **disponível**. Os livros de sistemas operacionais explicam esse uso do *cache* como uma estratégia deliberada de aproveitamento da memória principal [@tanenbaum2016]. Você aprenderá a ler esses números com o comando `free -h` na próxima aula.
:::

### Quando o Plasma não é a melhor escolha

Há situações em que o melhor ajuste de desempenho é trocar de ambiente. Em computadores com pouca memória ou com placa de vídeo sem aceleração adequada, um ambiente leve como o Xfce ou o LXQt, assunto da Aula 4, oferecerá uma experiência melhor. O LXQt, aliás, é baseado no mesmo *toolkit* Qt do Plasma, e por isso os aplicativos do KDE se integram visualmente bem a ele. Reconhecer esse limite não é demérito do Plasma: é aplicar o critério de consumo de recursos com honestidade.

## Para quem vem do Windows

### O mapa de equivalências

A semelhança visual com o Windows é o que faz do Plasma um bom ponto de chegada, mas semelhança não é identidade. O quadro a seguir traduz os elementos mais procurados.

::: quadro titulo=Equivalências entre elementos do Windows e do Plasma | fonte=@kde_plasma
| No Windows | No Plasma | Como abrir |
|---|---|---|
| Menu Iniciar | lançador de aplicativos | tecla `Meta` |
| Explorador de Arquivos | Dolphin | `Meta+E` |
| Configurações e Painel de Controle | Configurações do Sistema | pesquisar "configurações" |
| Gerenciador de Tarefas | Monitor do Sistema | `Ctrl+Esc` |
| Executar | KRunner | `Alt+Espaço` |
| Ferramenta de Captura | Spectacle | `Print Screen` |
| Loja de aplicativos | Discover | pesquisar "discover" |
| Prompt de Comando | Konsole | `Ctrl+Alt+T` |
:::

Vários atalhos são os mesmos: `Meta+E`, `Meta+D`, `Meta+L`, `Meta+Seta`, `Alt+Tab`, `Alt+F4`, `Ctrl+C` e `Ctrl+V`. Isso reduz muito o atrito dos primeiros dias.

### O que é diferente de verdade

As diferenças que realmente exigem adaptação não estão na aparência do ambiente, e sim no sistema que está por baixo. Convém explicá-las a qualquer pessoa que você for ajudar a migrar:

- **Não há letras de unidade.** Em vez de `C:` e `D:`, existe uma única árvore de diretórios. Seus arquivos ficam na pasta pessoal, e pendrives e outros discos aparecem no painel Locais do Dolphin. O Módulo 5 trata disso em profundidade.
- **Programas vêm da loja ou dos repositórios**, e não de instaladores baixados de sites. Procurar "baixar programa tal" na web e executar o que aparecer é um hábito que deve ficar para trás, tanto por segurança quanto porque arquivos `.exe` não funcionam diretamente no Linux [@certbr].
- **A senha é pedida para tarefas administrativas.** Instalar programas e alterar configurações do sistema exigem a senha do usuário administrador. É uma proteção, não um incômodo: o significado disso está no Módulo 6.
- **Maiúsculas e minúsculas diferem em nomes de arquivo.** `Relatorio.odt` e `relatorio.odt` são dois arquivos distintos.
- **Nem todo programa do Windows tem versão para Linux.** Para quase tudo existe alternativa, e a Aula 5 é dedicada a isso.
- **As atualizações são do sistema inteiro.** O Discover atualiza de uma só vez o sistema e todos os aplicativos instalados pelos repositórios, sem que cada programa tenha o seu próprio atualizador.

### Um roteiro de acolhimento

Quando você preparar um computador com Plasma para alguém que vem do Windows, algumas providências simples fazem enorme diferença na primeira impressão:

1. Fixe no gerenciador de tarefas os cinco ou seis programas que a pessoa usa.
2. Confira o comportamento de clique (simples ou duplo) e deixe como a pessoa está habituada.
3. Configure o teclado e teste os acentos junto com ela.
4. Adicione a impressora e imprima uma página de teste.
5. Mostre a tecla Meta com pesquisa, o Dolphin com o painel Locais e onde ficam os documentos.
6. Mostre o Discover e explique que é por ali que se instalam e atualizam os programas.
7. Resista à tentação de personalizar demais logo no início: quanto mais próximo do padrão, mais fácil será encontrar ajuda e documentação.

### Como obter o Plasma

Para experimentar o ambiente sem alterar o computador, a forma mais simples é iniciar em modo *live* um sabor que já o traga, como o Kubuntu, um dos sabores oficiais do Ubuntu [@ubuntu_docs]. No Debian, o Plasma pode ser marcado na tela de seleção de software do instalador ou adicionado depois, pelos pacotes de tarefa que o manual do administrador do Debian descreve ao tratar dos desktops gráficos [@hertzog2022]:

```
$ sudo apt install task-kde-desktop
```

No Ubuntu já instalado, o pacote agregador equivalente é o `kubuntu-desktop`. Valem aqui todos os cuidados discutidos na Aula 1 sobre a convivência de dois ambientes na mesma máquina: aplicativos duplicados no menu, configurações que se misturam e a recomendação de fazer os testes em máquina virtual ou com um usuário separado.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** explorar a interface do Plasma, seus aplicativos centrais e seus recursos de personalização, e depois restaurar o estado original. Tempo estimado: 1 hora e 30 minutos. Use o Kubuntu em modo *live* ou em máquina virtual, ou outra distribuição com Plasma.

1. Entre na sessão e confirme, no Centro de Informações (pesquise "Sobre este sistema"), a versão do Plasma, a versão do Qt e a plataforma gráfica (Wayland ou X11). Compare com a saída de `plasmashell --version` e de `echo $XDG_SESSION_TYPE` no Konsole.
2. Abra o lançador com a tecla Meta, percorra as categorias e fixe três aplicativos no gerenciador de tarefas. Troque o formato do lançador (botão direito, opção de alternativas), experimente e retorne ao formato padrão.
3. Use o KRunner (`Alt+Espaço`) para: abrir o Dolphin; calcular 15% de 2.480; converter 12 polegadas em centímetros; abrir o módulo de configuração do teclado.
4. No Dolphin, divida a janela com `F3`, navegue para Documentos de um lado e Downloads do outro, crie uma pasta `curso-linux` em Documentos e, dentro dela, um arquivo de texto (botão direito, Criar novo). Abra o terminal embutido com `F4` e observe o que acontece com ele quando você muda de pasta.
5. Copie três trechos de texto diferentes de uma página da web e use `Meta+V` para colá-los, na ordem inversa, em um arquivo no Kate.
6. Crie quatro áreas de trabalho virtuais nas Configurações do Sistema, dê nomes a elas, adicione o paginador ao painel e distribua janelas entre as áreas. Use `Meta+G` e `Meta+W`.
7. Adicione à área de trabalho os *widgets* Notas e um monitor de memória. Mova um deles para o painel e depois remova-o.
8. Entre no modo de edição do painel, mova-o para o topo da tela, altere a altura e retorne-o à posição original.
9. Troque o tema global para a variante escura, altere a cor de destaque e escolha outro papel de parede. Ative, nas Configurações do Sistema, o realce das configurações alteradas e observe o que foi marcado.
10. Crie uma regra de janela para que o Konsole abra sempre com tamanho e posição definidos por você, com aplicação inicial. Feche e reabra o Konsole para testar. Depois, apague a regra.
11. Crie um atalho global que abra o Kate com `Meta+K` (ou outra combinação livre) e teste-o.
12. Abra o Monitor do Sistema, ordene os processos por uso de memória e anote os cinco maiores consumidores com a sessão em repouso.
13. Se tiver um celular disponível e estiver em uma rede de confiança, instale o aplicativo KDE Connect, faça o pareamento e envie uma foto do celular para o computador. Ao final, desfaça o pareamento se a máquina não for sua.
14. Restaure o tema global padrão e escreva um parágrafo comparando o Plasma com o GNOME quanto à facilidade inicial e à quantidade de opções.

### Exercícios de fixação

**Questão 1.** Explique a diferença entre "KDE" e "Plasma" no uso atual desses nomes.

**Questão 2.** No Plasma, qual recurso permite manter espaços de trabalho com papéis de parede, *widgets* e favoritos próprios, separando contextos como "trabalho" e "pessoal"?
a) Áreas de trabalho virtuais.
b) Regras de janelas.
c) Atividades.
d) Paginador.
e) Tema global.

**Questão 3.** Cite quatro tarefas diferentes que podem ser realizadas pelo KRunner.

**Questão 4.** No Dolphin, as teclas `F3` e `F4` servem, respectivamente, para:
a) renomear o item e criar uma pasta.
b) dividir a janela em duas pastas e abrir o terminal embutido.
c) mostrar arquivos ocultos e abrir uma aba.
d) pesquisar arquivos e abrir o painel de informações.
e) atualizar a exibição e fechar a janela.

**Questão 5.** Um usuário instalou vários temas e *widgets* do catálogo de complementos e o painel desapareceu. Descreva três níveis de recuperação possíveis, do mais suave ao mais drástico.

**Questão 6.** Sobre o KDE Connect, assinale a alternativa correta.
a) Funciona apenas com cabo USB entre o celular e o computador.
b) Exige que celular e computador estejam na mesma rede local e tenham sido pareados.
c) Só funciona se o computador usar o ambiente Plasma.
d) Dispensa qualquer cuidado em redes públicas, pois o pareamento é automático.
e) Substitui o gerenciador de arquivos Dolphin.

**Questão 7.** O que é uma regra de janela? Dê um exemplo de uso e explique a diferença entre aplicar uma propriedade "inicialmente" e "forçar".

**Questão 8.** Aponte três diferenças entre o Windows e um Linux com Plasma que **não** estão na aparência do ambiente e que devem ser explicadas a um usuário em migração.

### Pesquisa complementar orientada

1. No site oficial do KDE, na página do Plasma, e no manual do usuário do ambiente (em userbase.kde.org ou docs.kde.org), identifique cinco recursos que não foram tratados nesta aula. Produza uma lista com o nome de cada recurso e uma frase explicando sua utilidade.
2. Localize, no blog oficial do KDE, o comunicado sobre o futuro da sessão X11 no Plasma. Resuma em até dez linhas o que muda, a partir de qual versão e o que acontece com os aplicativos X11.
3. Consulte as notas de lançamento da versão estável vigente do Debian e a página do sabor Kubuntu e registre qual versão do Plasma cada um oferece. Explique, em um parágrafo, por que as versões não coincidem.

## Resumo da aula

O KDE é uma comunidade de software livre que produz, entre outros projetos, o ambiente de desktop Plasma, baseado no *toolkit* Qt e no gerenciador de janelas KWin. O Plasma combina uma disposição inicial tradicional, familiar a quem vem do Windows, com uma capacidade de configuração que alcança praticamente todos os elementos da interface.

Você conheceu o painel e seus componentes, os *widgets*, as áreas de trabalho virtuais, a visão geral e as Atividades; aprendeu a usar o KRunner como atalho para aplicativos, arquivos, cálculos e comandos; e percorreu os aplicativos centrais: Dolphin, Configurações do Sistema, Discover, Konsole e KDE Connect. Na personalização, vimos as camadas de aparência, a edição de painéis, os atalhos e as regras de janelas, sempre acompanhadas das formas de desfazer alterações.

Tratamos ainda do desempenho, identificando o que realmente consome recursos e como investigar lentidão, e montamos um mapa de equivalências e um roteiro de acolhimento para quem migra do Windows.

- A tecla Meta abre o lançador; `Alt+Espaço` abre o KRunner; `Meta+W` mostra a visão geral.
- Quase tudo no Plasma é um *widget* e quase tudo tem menu de contexto: na dúvida, botão direito.
- Áreas de trabalho virtuais separam janelas; Atividades separam contextos completos.
- O Dolphin oferece divisão de janela (`F3`), terminal embutido (`F4`) e acesso a pastas remotas.
- As Configurações do Sistema exigem clicar em Aplicar e oferecem o botão Padrões e o realce do que foi alterado.
- Complementos de terceiros podem conter código executável; instale com critério.
- Regras de janelas fixam posição, tamanho e área de trabalho de aplicativos específicos.
- Para desempenho: medir primeiro, depois revisar efeitos, indexação e programas de início automático.
- Na migração do Windows, as diferenças importantes estão no sistema (árvore de diretórios, origem dos programas, senha de administrador), e não na aparência.

## Estudo de caso

Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de instituições são inventados.

**Contexto.** A Escola Municipal Professora Dulce Tavares, no interior de Pernambuco, recebeu da secretaria de educação oito computadores novos para a sala dos professores e para a coordenação. As máquinas vieram com uma distribuição Linux com KDE Plasma, definida em um processo de compra do município. Os vinte e dois professores usavam, até então, três computadores antigos com Windows. A secretaria designou o técnico Gilberto para acompanhar a implantação durante um mês, e a vice-diretora, professora Sandra, ficou como ponto de contato na escola.

**Problema.** Na primeira semana, a adoção foi melhor do que Sandra esperava: os professores encontraram o menu, abriram o navegador, acessaram o diário eletrônico. Os problemas vieram depois. O professor Caio, de informática, entusiasmou-se com as possibilidades de personalização e, em duas máquinas da sala dos professores, trocou o tema global por um baixado do catálogo de complementos, moveu o painel para o topo, substituiu o lançador por um de tela cheia e encheu a área de trabalho de *widgets*. Como as máquinas eram usadas por todos com uma única conta, chamada `professor`, os colegas passaram a encontrar, a cada dia, um computador diferente. A professora Ivone, perto de se aposentar, parou de usar as máquinas "porque cada hora o menu está em um lugar". Em uma das máquinas, o painel sumiu de vez depois que alguém tentou desfazer as mudanças. Em outra, uma janela do diário eletrônico abria sempre minúscula, no canto, e ninguém sabia por quê. Além disso, professores reclamaram de que o histórico da área de transferência mostrava trechos copiados por colegas, inclusive um número de CPF.

**Análise.** Gilberto percebeu que os defeitos não eram do ambiente, e sim da combinação entre um ambiente muito configurável e uma conta única compartilhada por vinte e duas pessoas. O painel desaparecido foi resolvido reaplicando o tema global padrão com restauração da disposição da área de trabalho. A janela minúscula tinha origem em uma regra de janela criada por engano, com a opção de forçar tamanho e posição; ele a localizou no módulo de regras de janelas e a apagou. Para o tema de terceiros, usou o realce das configurações alteradas e os botões de padrão para voltar ao estado original.

O problema de fundo exigia uma decisão de organização. Gilberto levou três propostas a Sandra. A primeira: manter a conta única, mas com um acordo de não alterar a aparência, o que dependeria de disciplina coletiva. A segunda: criar uma conta para cada professor, de modo que as personalizações de cada um ficassem restritas à própria sessão e os dados (inclusive o histórico da área de transferência e os arquivos recentes) não se misturassem; isso exigiria um pequeno treinamento sobre encerrar a sessão ao sair. A terceira: manter a conta compartilhada apenas em duas máquinas de consulta rápida, com a restauração periódica das configurações, e contas individuais nas demais. Discutiram também o papel do professor Caio, cujo entusiasmo, bem direcionado, poderia fazer dele o multiplicador do uso do ambiente na escola, e a situação da professora Ivone, que precisava, acima de tudo, de previsibilidade.

**Questões para reflexão**

1. Por que a conta única compartilhada transformou a capacidade de personalização do Plasma, que é uma qualidade, em fonte de problemas? Como o conceito de sessão, visto na Aula 1, ajuda a explicar isso?
2. Que recursos do próprio ambiente Gilberto usou para diagnosticar e desfazer cada um dos três defeitos (painel sumido, janela minúscula, tema de terceiros)?
3. Avalie as três propostas de organização das contas. Qual você recomendaria e que orientações daria aos professores sobre bloquear a tela e encerrar a sessão?
4. O episódio do CPF no histórico da área de transferência envolve dados pessoais. Que medidas técnicas e de conduta reduziriam esse tipo de exposição em computadores compartilhados?
5. Como aproveitar o interesse do professor Caio e, ao mesmo tempo, atender à necessidade de estabilidade da professora Ivone?
