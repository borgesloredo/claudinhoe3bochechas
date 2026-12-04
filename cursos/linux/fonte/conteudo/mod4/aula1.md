# Ambientes gráficos: conceitos e componentes

## Objetivos de aprendizagem

- Explicar por que, no Linux, a interface gráfica é um conjunto de programas separado do núcleo do sistema operacional.
- Identificar as camadas da pilha gráfica: servidor de exibição ou compositor, gerenciador de janelas, *toolkits*, ambiente de desktop e gerenciador de login.
- Diferenciar X11 de Wayland e descobrir qual dos dois está em uso em uma sessão.
- Distinguir ambiente de desktop de gerenciador de janelas e reconhecer os principais ambientes disponíveis (GNOME, KDE Plasma, Xfce, Cinnamon, MATE e LXQt).
- Instalar um segundo ambiente gráfico em um sistema Debian ou Ubuntu e alternar entre ambientes na tela de login.
- Aplicar critérios objetivos (consumo de recursos, usabilidade e acessibilidade) para escolher um ambiente adequado a cada situação.

## Introdução

No Módulo 3 você preparou a mídia de instalação, particionou o disco e colocou um Linux para funcionar, seja diretamente no computador, seja em uma máquina virtual. Ao terminar a instalação e reiniciar, apareceu uma tela pedindo o seu nome de usuário e a sua senha; depois dela, uma área de trabalho com papel de parede, ícones, um relógio e um menu de aplicativos. É a partir desse ponto que este módulo começa: vamos entender o que é, de fato, essa "cara" do sistema e aprender a usá-la com desenvoltura no dia a dia.

Quem chega do Windows ou do macOS costuma tratar a interface gráfica e o sistema operacional como uma coisa só. Nesses sistemas, a aparência das janelas, a barra de tarefas e o menu principal são definidos pelo fabricante, e não há como trocá-los por outros. No Linux a história é diferente, e essa diferença costuma causar estranheza nas primeiras semanas: duas pessoas podem usar exatamente a mesma distribuição, na mesma versão, e ter telas completamente distintas. Uma vê um painel no alto e uma barra de ícones à esquerda; a outra vê uma barra na parte de baixo com um menu no canto, muito parecida com o que conhecia no Windows. Nenhuma das duas está "errada": elas apenas escolheram (ou receberam) **ambientes de desktop** diferentes.

Essa liberdade é ótima, mas só é útil para quem entende as peças do jogo. Sem esse entendimento, a variedade vira confusão: tutoriais da internet mostram telas que não batem com a sua, os nomes dos programas mudam de um ambiente para outro e a pergunta "qual é o melhor?" parece não ter resposta. Nesta aula você vai montar o mapa mental que organiza tudo isso. Vamos abrir a "caixa-preta" da interface gráfica e ver que ela é formada por camadas com papéis bem definidos, cada uma substituível.

Você não precisa decorar siglas. O objetivo é que, ao final, você consiga olhar para qualquer computador com Linux e responder a quatro perguntas: quem desenha a tela, quem cuida das janelas, quem fornece o painel e os aplicativos básicos, e quem pediu a senha na entrada. Com isso, as próximas quatro aulas (GNOME, KDE Plasma, Xfce e ambientes leves, e aplicativos do cotidiano) ficarão muito mais fáceis, porque você saberá em que "prateleira" guardar cada novidade.

Um aviso prático antes de começar: nesta aula aparecem alguns comandos de terminal. Eles são simples, de consulta, e você pode digitá-los exatamente como estão. O estudo sistemático do terminal começa no Módulo 5; aqui o terminal é apenas uma lanterna para enxergar o que a interface gráfica esconde.

## A interface gráfica não é o sistema operacional

### O núcleo trabalha sem janelas

Um sistema operacional, na definição clássica, é a camada de software que gerencia o hardware e oferece serviços aos programas: divide o tempo do processador entre os processos, administra a memória, organiza os arquivos em disco e controla os dispositivos de entrada e saída [@tanenbaum2016]. Nada nessa lista exige janelas, ícones ou mouse. O núcleo do Linux (o *kernel*, que você conheceu no Módulo 1) funciona perfeitamente em máquinas que não têm sequer um monitor ligado: servidores de internet, roteadores, caixas eletrônicos, placas dentro de televisores.

A forma de o usuário conversar com o sistema é chamada de **interface de usuário**. Os livros de sistemas operacionais costumam distinguir duas grandes famílias: a interface de linha de comando, em que se digitam instruções em texto, e a interface gráfica, em que se manipulam objetos visuais com um dispositivo apontador [@silberschatz2015]. Em sistemas da tradição Unix, da qual o Linux é herdeiro, a interface gráfica sempre foi tratada como um programa a mais, executado por cima do núcleo com os mesmos direitos de qualquer outro aplicativo de usuário, e não como parte do núcleo.

Essa decisão de projeto tem consequências práticas que você vai sentir no dia a dia:

- **A interface pode ser trocada.** Como é um conjunto de programas comuns, pode ser removida, substituída ou instalada em mais de uma versão ao mesmo tempo.
- **A interface pode nem existir.** Um servidor costuma ser instalado sem ambiente gráfico, o que economiza memória e reduz a quantidade de software a manter atualizado.
- **Uma falha gráfica não derruba o sistema.** Se o programa que desenha a tela travar, o núcleo continua funcionando; muitas vezes basta reiniciar apenas a parte gráfica, sem desligar a máquina.
- **O terminal está sempre disponível.** Mesmo com a tela gráfica congelada, é possível acessar um console de texto para investigar o problema.

::: saiba Consoles virtuais: a porta dos fundos
Em praticamente todas as distribuições, o Linux mantém vários **consoles virtuais** em modo texto, acessíveis pelas combinações `Ctrl+Alt+F1` até `Ctrl+Alt+F6`. Em geral, um ou dois deles são ocupados pela tela de login gráfica e pela sua sessão; os demais mostram um pedido de login em texto puro. Se a interface gráfica travar, pressione `Ctrl+Alt+F3`, entre com usuário e senha e você terá um terminal funcional. Para voltar à parte gráfica, experimente `Ctrl+Alt+F1` ou `Ctrl+Alt+F2` (o número varia entre distribuições). Em máquinas virtuais, a combinação pode ser capturada pelo sistema hospedeiro; o VirtualBox, por exemplo, oferece um menu para enviar essas teclas ao convidado.
:::

### Uma comparação para fixar a ideia

Pense em um carro. O motor, a transmissão e os freios são o que faz o veículo andar: correspondem ao núcleo e aos serviços básicos do sistema. O painel, o volante, os bancos e o acabamento são o que o motorista vê e toca: correspondem à interface gráfica. Em um carro comum, você não troca o painel; nos sistemas proprietários, também não. No Linux, é como se a montadora entregasse o mesmo motor com vários painéis à escolha, e ainda permitisse que você mesmo trocasse o painel depois, em casa, sem mexer no motor.

O erro comum de quem está começando é atribuir ao "Linux" características que são do ambiente gráfico. Frases como "não gostei do Linux porque não tem barra de tarefas" ou "o Linux é pesado no meu notebook" quase sempre descrevem um ambiente específico, e não o sistema. Trocar de ambiente, muitas vezes, resolve a queixa sem trocar de distribuição. Guarde essa ideia; ela será retomada na Aula 4, quando tratarmos de computadores antigos.

::: exemplo Mesma distribuição, três "caras"
Imagine três computadores de uma mesma escola, todos com a versão estável do Debian. No da secretaria foi instalado o GNOME, com seu painel superior e a visão de Atividades. No do laboratório, com máquinas mais modestas, foi instalado o Xfce, com um menu simples e baixo consumo de memória. No da direção, cuja diretora veio do Windows, foi instalado o KDE Plasma, com barra inferior e menu no canto esquerdo. Os três recebem as mesmas atualizações de segurança, usam os mesmos repositórios e rodam o mesmo LibreOffice. A equipe de suporte administra as três máquinas com os mesmos comandos. O que muda é apenas a camada de apresentação.
:::

## A pilha gráfica em camadas

### Visão geral

Quando você move o mouse e o ponteiro acompanha, ou quando clica em um botão e uma janela se abre, várias peças de software cooperam. O conjunto dessas peças é chamado de **pilha gráfica**, porque elas se apoiam umas nas outras como andares de um prédio. A figura a seguir mostra as camadas de cima (o que você vê) para baixo (o que fala com o hardware).

::: figura tipo=camadas | titulo=Camadas da pilha gráfica em um desktop Linux | fonte=@ward2021
Aplicativos: navegador, editor de textos, gerenciador de arquivos, terminal
Ambiente de desktop: painel, menus, configurações, notificações e aplicativos básicos integrados
Toolkits gráficos: bibliotecas como GTK e Qt, que desenham botões, menus e caixas de diálogo
Gerenciador de janelas e compositor: bordas, posição, foco, efeitos e montagem da imagem final
Servidor de exibição ou protocolo gráfico: X11 (Xorg) ou Wayland, que ligam programas à tela e aos dispositivos de entrada
Kernel Linux e drivers: controle da placa de vídeo, do teclado, do mouse e da tela sensível ao toque
Hardware: placa de vídeo, monitor, teclado, mouse, touchpad
:::

Vamos percorrer essa pilha de baixo para cima, porque cada andar só faz sentido depois de conhecer o que o sustenta.

### Hardware, kernel e drivers

Na base estão os dispositivos físicos. O kernel fala com eles por meio de *drivers* (como vimos no Módulo 3, em geral carregados como módulos). Para a placa de vídeo, o kernel oferece um subsistema que define a resolução, a taxa de atualização e a memória de vídeo, e entrega aos programas autorizados uma forma padronizada de desenhar na tela. Para teclado, mouse e *touchpad*, o kernel transforma os sinais elétricos em eventos ("a tecla A foi pressionada", "o mouse andou três unidades para a direita") e os disponibiliza para quem estiver cuidando da interface.

Você não precisa interagir com essa camada diretamente, mas ela explica um fato importante: quando a interface gráfica apresenta falhas de imagem, resolução errada ou lentidão em animações, a causa frequentemente está no *driver* de vídeo, e não no ambiente de desktop. É por isso que, na pós-instalação (Módulo 3), demos atenção aos drivers adicionais.

### Servidor de exibição: o intermediário entre programas e tela

Imagine dez programas abertos, cada um querendo desenhar na mesma tela e receber os mesmos cliques. Alguém precisa organizar esse trânsito: decidir que pedaço da tela pertence a qual programa e entregar cada clique ao programa certo. Esse papel é do **servidor de exibição** (*display server*). No Linux existem hoje duas tecnologias para isso, o X11 e o Wayland, que estudaremos com calma na próxima seção.

O nome "servidor" confunde quem pensa em servidores de internet. Aqui, "servidor" é o programa que presta o serviço de tela e de entrada; os "clientes" são os aplicativos que pedem para aparecer. Seu navegador é um cliente do servidor de exibição, assim como o editor de textos e o relógio do painel.

### Gerenciador de janelas e compositor

O servidor de exibição sabe mostrar retângulos de imagem, mas não decide onde cada janela fica, qual está na frente, como se redimensiona ou que aparência têm a barra de título e os botões de fechar e minimizar. Essas decisões pertencem ao **gerenciador de janelas** (*window manager*). É ele que responde quando você arrasta uma janela pela barra de título, quando pressiona `Alt+Tab` para alternar entre programas ou quando encosta uma janela na borda da tela e ela ocupa metade do espaço.

O **compositor** é a peça que junta as imagens de todas as janelas em uma única imagem final antes de enviá-la ao monitor. É a composição que permite sombras, transparências, miniaturas ao vivo das janelas e animações suaves, além de evitar o efeito de imagem "rasgada" durante a rolagem. Nos ambientes modernos, gerenciador de janelas e compositor são o mesmo programa. No GNOME, esse programa chama-se Mutter; no KDE Plasma, KWin; no Xfce, xfwm4.

### Toolkits: as caixas de peças dos programadores

Quem escreve um aplicativo gráfico não desenha cada botão ponto a ponto. Usa uma biblioteca pronta, chamada ***toolkit***, que fornece botões, menus, barras de rolagem, caixas de seleção e janelas de diálogo. Os dois *toolkits* dominantes no Linux são o **GTK**, base do GNOME, do Xfce, do Cinnamon e do MATE, e o **Qt**, base do KDE Plasma e do LXQt. Um aplicativo feito em GTK funciona normalmente em um ambiente baseado em Qt, e vice-versa; a única diferença perceptível costuma ser um visual ligeiramente distinto das janelas de abrir e salvar arquivo, e o fato de que, ao instalar o primeiro aplicativo de "outra família", o sistema baixa também as bibliotecas correspondentes.

### Ambiente de desktop: o conjunto integrado

Por fim, o **ambiente de desktop** (*desktop environment*) reúne tudo o que transforma um punhado de janelas soltas em uma experiência coerente: painel ou barra, menu de aplicativos, área de notificações, central de configurações, gerenciador de arquivos, controle de volume, rede e energia, tela de bloqueio, além de um conjunto de aplicativos básicos com aparência e comportamento uniformes. O ambiente inclui um gerenciador de janelas próprio (ou adota um), usa um *toolkit* preferencial e segue um conjunto de diretrizes de desenho.

Os manuais de administração descrevem o desktop Linux exatamente dessa forma: não como um produto único, mas como componentes independentes que as distribuições selecionam e integram [@nemeth2018 @ward2021]. A distribuição escolhe um ambiente como padrão, testa a combinação e a entrega pronta; você, porém, continua livre para mudar.

::: quadro titulo=Peças da pilha gráfica e exemplos de programas que as implementam | fonte=@hertzog2022
| Camada | Papel | Exemplos |
|---|---|---|
| Servidor de exibição | liga programas à tela e à entrada | Xorg (X11), compositores Wayland |
| Gerenciador de janelas | posição, foco e bordas das janelas | Mutter, KWin, xfwm4, Openbox |
| Toolkit | componentes visuais para programas | GTK, Qt |
| Ambiente de desktop | painel, menus, configurações, aplicativos | GNOME, KDE Plasma, Xfce, LXQt |
| Gerenciador de login | autentica e inicia a sessão gráfica | GDM, SDDM, LightDM |
:::

## X11 e Wayland: duas formas de levar a imagem à tela

### O X Window System

O **X Window System**, conhecido como **X11** (por estar na versão 11 do seu protocolo) ou simplesmente **X**, nasceu nos anos 1980 no ambiente universitário e tornou-se o sistema de janelas padrão dos Unix [@tanenbaum2016]. A implementação usada nas distribuições Linux é o **Xorg**. Durante décadas, todo desktop Linux foi um desktop X11, e a maior parte da documentação antiga que você encontrará pressupõe esse modelo.

O X11 foi desenhado em torno de uma ideia poderosa para a época: a transparência de rede. O servidor X roda na máquina que tem o monitor e o teclado; os programas clientes podem rodar nessa mesma máquina ou em outra, do outro lado da rede, e mesmo assim aparecer na tela local. Em laboratórios universitários com terminais simples ligados a computadores centrais, isso era precioso.

No modelo X11 há três papéis separados. O servidor X controla tela e entrada. O gerenciador de janelas é um cliente especial que decide posições e bordas. O compositor, quando existe, é outro cliente especial que monta a imagem final. Essa separação trouxe flexibilidade (qualquer gerenciador de janelas funciona com o mesmo servidor), mas também idas e vindas de mensagens entre programas para cada quadro desenhado. Além disso, o protocolo acumulou recursos antigos que os aplicativos modernos já não usam, mas que precisam ser mantidos por compatibilidade.

Há também uma questão de segurança inerente ao desenho do X11: por padrão, qualquer aplicativo conectado ao servidor consegue observar as teclas digitadas em outras janelas e capturar a imagem da tela inteira. Em uma época de máquinas isoladas isso não preocupava; hoje, com programas vindos de muitas origens, é uma fragilidade.

### O Wayland

O **Wayland** é um protocolo mais recente, criado para substituir o X11 com um desenho mais simples de desenvolver, estender e manter. A mudança central é de arquitetura: no Wayland, **o compositor é o próprio servidor de exibição**. Não existe um servidor genérico único, equivalente ao Xorg; cada ambiente de desktop traz o seu compositor, que acumula os papéis de servidor de exibição, gerenciador de janelas e compositor em um só processo [@m4_wayland]. No GNOME, esse programa continua sendo o Mutter; no KDE Plasma, o KWin. Os aplicativos falam diretamente com ele.

A figura a seguir resume a diferença entre os dois modelos.

::: figura tipo=comparativo | titulo=Organização de uma sessão X11 e de uma sessão Wayland | fonte=@m4_wayland
Sessão X11 | Servidor Xorg controla tela e entrada; Gerenciador de janelas é um cliente separado; Compositor é outro cliente; Aplicativos podem observar uns aos outros; Transparência de rede embutida no protocolo
Sessão Wayland | O compositor é o servidor de exibição; Janelas, composição e entrada em um só processo; Cada aplicativo enxerga apenas a própria janela; Captura de tela passa por autorização; Aplicativos X11 rodam via XWayland
:::

Do ponto de vista do usuário, as vantagens mais citadas do Wayland são três. A primeira é o isolamento: um aplicativo não enxerga as teclas digitadas nem o conteúdo de outras janelas, e a captura ou o compartilhamento de tela passam por um pedido de autorização mediado pelo ambiente. A segunda é a qualidade de imagem: cada quadro é montado de forma completa antes de ir ao monitor, o que elimina "rasgos" na imagem. A terceira é o melhor tratamento de telas modernas, como monitores com densidades de pontos diferentes ligados ao mesmo computador, cada um com seu fator de escala.

### XWayland: a ponte de compatibilidade

E os milhares de aplicativos escritos para X11? Eles continuam funcionando. Uma sessão Wayland inclui o **XWayland**, um servidor X completo que roda como cliente do compositor Wayland; as janelas dos programas antigos aparecem ao lado das novas, e o usuário normalmente não percebe a diferença. Os *toolkits* modernos (GTK e Qt nas versões atuais) já falam Wayland nativamente, de modo que a maioria dos aplicativos de uso cotidiano nem precisa dessa ponte.

### Onde estamos nessa transição

A transição do X11 para o Wayland levou muitos anos e está em fase final nos grandes ambientes. Alguns marcos confirmados, que ajudam a entender o que você verá no seu computador:

- O GNOME removeu a sessão X11 na versão 50, lançada em março de 2026; a partir dela, só é possível iniciar o GNOME em Wayland, mantendo-se o XWayland para aplicativos antigos. O Ubuntu 26.04 LTS, que traz essa versão, informa em suas notas que a sessão do Ubuntu Desktop roda apenas em Wayland [@m4_ubuntu2604].
- O projeto KDE anunciou que o Plasma 6.8 deixará de oferecer sessão X11, passando a ter somente a sessão Wayland, também com XWayland para compatibilidade [@m4_kde_wayland].
- O Debian 13 traz GNOME 48, KDE Plasma 6.3, LXQt 2.1.0 e Xfce 4.20 [@m4_debian13notes]; nessas versões, GNOME e Plasma usam Wayland como padrão e ainda oferecem a sessão X11 como alternativa na tela de login.
- Ambientes como o Xfce e o MATE ainda funcionam principalmente sobre X11, com suporte a Wayland em desenvolvimento.

Como esses detalhes mudam a cada lançamento, a atitude correta não é decorar a situação de hoje, e sim saber **verificar** o que o seu sistema está usando.

### Como descobrir se a sessão é X11 ou Wayland

Abra o aplicativo de terminal do seu ambiente e digite o comando a seguir. Ele pede ao sistema que mostre o conteúdo de uma variável de ambiente que a sessão gráfica define ao iniciar.

```
$ echo $XDG_SESSION_TYPE
wayland
```

A resposta será `wayland` ou `x11`. Se aparecer `tty`, você está em um console de texto, fora de uma sessão gráfica. Outra variável útil informa qual ambiente de desktop está em execução:

```
$ echo $XDG_CURRENT_DESKTOP
GNOME
```

No Ubuntu, a resposta costuma ser `ubuntu:GNOME`, indicando o GNOME com as adaptações da distribuição; no Plasma, `KDE`; no Xfce, `XFCE`. Essas variáveis são definidas pelo gerenciador de sessões de login do systemd e pelo gerenciador de login no momento em que a sessão começa.

::: exemplo Conferindo a sessão com o loginctl
O comando `loginctl`, que faz parte do systemd, lista as sessões abertas na máquina. Maria quer confirmar o tipo da sua sessão:

```
$ loginctl list-sessions
SESSION  UID USER  SEAT  TTY  STATE  IDLE SINCE
      2 1000 maria seat0 tty2 active no   -

1 sessions listed.
$ loginctl show-session 2 -p Type -p Desktop
Type=wayland
Desktop=gnome
```

A primeira saída mostra que há uma sessão, de número 2, pertencente à usuária `maria`. O segundo comando pede duas propriedades dessa sessão: o tipo (`wayland`) e o ambiente (`gnome`). As colunas exibidas pelo `list-sessions` variam um pouco conforme a versão do systemd; o que importa é localizar o número da sua sessão.
:::

### O que muda na prática para você

Para o uso comum (navegar, editar documentos, assistir a vídeos), X11 e Wayland são indistinguíveis. As diferenças aparecem em situações específicas, resumidas no quadro a seguir.

::: quadro titulo=Diferenças práticas entre sessões X11 e Wayland para o usuário | fonte=@m4_wayland
| Situação | Em X11 | Em Wayland |
|---|---|---|
| Compartilhar tela em videochamada | o aplicativo captura diretamente | o ambiente pede autorização e você escolhe a janela |
| Programas de automação de teclado e mouse | funcionam sem restrição | dependem de suporte do ambiente |
| Monitores com escalas diferentes | suporte limitado | escala por monitor |
| Aplicativos muito antigos | funcionam nativamente | funcionam via XWayland |
| Reiniciar só a parte gráfica | possível em vários ambientes | em geral exige encerrar a sessão |
:::

::: atencao
Muitos tutoriais antigos ensinam "truques" que só funcionam em X11, como usar o comando `xrandr` para configurar monitores, `xkill` para fechar janelas travadas ou `xdotool` para simular teclas. Em uma sessão Wayland, esses comandos não têm efeito sobre as janelas nativas ou afetam apenas os programas que rodam via XWayland. Antes de seguir um tutorial que mexe em tela, teclado ou janelas, verifique o tipo da sua sessão com `echo $XDG_SESSION_TYPE` e prefira as ferramentas do próprio ambiente (o aplicativo de Configurações) para ajustar monitores e teclado.
:::

## Gerenciador de janelas, ambiente de desktop e padrões de integração

### Ambiente de desktop x gerenciador de janelas

Agora podemos responder com precisão a uma dúvida muito frequente: qual é a diferença entre um **gerenciador de janelas** e um **ambiente de desktop**?

O gerenciador de janelas cuida de uma tarefa só: as janelas. Ele não traz painel, não traz menu de aplicativos, não traz gerenciador de arquivos nem central de configurações. É possível usar o Linux apenas com um gerenciador de janelas; o resultado é uma tela vazia em que os programas são abertos por atalhos de teclado ou por um menu que surge com o botão direito do mouse. Usuários experientes às vezes preferem esse arranjo por ser extremamente leve e controlável, e montam o restante peça por peça (um painel de um projeto, um lançador de outro).

O ambiente de desktop é o pacote completo. Ele **contém** um gerenciador de janelas e acrescenta tudo o que se espera de um computador pessoal pronto para uso. A relação é de parte e todo: todo ambiente de desktop tem um gerenciador de janelas, mas um gerenciador de janelas sozinho não é um ambiente de desktop.

::: figura tipo=comparativo | titulo=O que cada solução entrega ao usuário
Gerenciador de janelas | Bordas e barra de título; Mover e redimensionar; Alternar janelas; Áreas de trabalho virtuais; Atalhos de teclado
Ambiente de desktop | Tudo o que o gerenciador de janelas faz; Painel e menu de aplicativos; Central de configurações; Gerenciador de arquivos; Notificações e bandeja; Aplicativos básicos integrados
:::

Para quem está começando, a recomendação é clara: use um ambiente de desktop completo. Gerenciadores de janelas isolados (inclusive os de mosaico, que situaremos na Aula 4) são um caminho interessante para depois, quando você já souber o que cada peça faz e quiser montar a sua própria combinação.

::: exemplo Reconhecendo as peças em uma tela real
Maria está diante de um Ubuntu recém-instalado e decide nomear o que vê. A barra no alto, com relógio e ícones de rede e volume, é parte do **ambiente de desktop** (o GNOME Shell). A janela do navegador Firefox é um **aplicativo**. A barra de título do terminal, com o botão de fechar, é desenhada em cooperação entre o aplicativo e o **gerenciador de janelas e compositor** (Mutter), que também produz a animação quando ela minimiza a janela. O botão "Salvar" dentro do editor de textos vem do ***toolkit*** GTK. A tela que pediu a senha ao ligar é o **gerenciador de login** (GDM). Por baixo de tudo, o Mutter atua como compositor **Wayland**, conversando com o kernel para acender os pontos do monitor.
:::

### Os padrões do freedesktop.org

Se cada ambiente é um projeto independente, como um mesmo aplicativo aparece no menu de todos eles? Como o ícone de um programa instalado surge automaticamente no GNOME, no Plasma e no Xfce? A resposta está em um conjunto de especificações comuns, mantidas no âmbito do projeto **freedesktop.org** e identificadas pela sigla **XDG**. Elas definem, entre outras coisas:

- **Arquivos `.desktop`**: pequenos arquivos de texto que descrevem um aplicativo (nome, ícone, comando para executar, categoria). Ficam em `/usr/share/applications` (programas do sistema) e em `~/.local/share/applications` (programas do usuário). Todos os ambientes leem esses arquivos para montar seus menus.
- **Diretórios padronizados do usuário**: configurações em `~/.config`, dados de aplicativos em `~/.local/share` e arquivos temporários reaproveitáveis em `~/.cache`. Voltaremos a eles na Aula 5, ao falar de cópia de segurança das configurações pessoais.
- **Pastas pessoais conhecidas**: Documentos, Downloads, Imagens, Músicas, Vídeos, Modelos, Público e Área de trabalho, criadas no primeiro login e traduzidas para o idioma do sistema.
- **Lixeira, ícones, tipos de arquivo e notificações**: regras comuns para que arquivos apagados em um gerenciador de arquivos apareçam na lixeira de outro, para que temas de ícones sirvam a vários ambientes e para que cada tipo de arquivo seja associado a um aplicativo padrão.

O texto a seguir é um arquivo `.desktop` simplificado. Você não precisa criá-lo; basta reconhecer a estrutura, que é a mesma em qualquer ambiente.

```
[Desktop Entry]
Type=Application
Name=Calculadora
Comment=Fazer cálculos aritméticos e científicos
Exec=gnome-calculator
Icon=org.gnome.Calculator
Categories=Utility;Calculator;
```

A linha `Name` é o que aparece no menu; `Exec` é o comando executado ao clicar; `Icon` aponta o ícone; `Categories` decide em que seção do menu o programa será listado. Quando um aplicativo instalado não aparece no menu, a causa costuma estar aqui: o arquivo `.desktop` não existe, está em uma pasta que o ambiente não lê ou contém um comando incorreto.

::: saiba O barramento de mensagens da sessão
Outra peça de integração que você não vê, mas que está sempre em ação, é o **D-Bus**, um barramento de mensagens pelo qual os programas da sessão conversam entre si e com serviços do sistema. É por ele que o gerenciador de arquivos fica sabendo que um pendrive foi conectado, que o controle de volume avisa o ambiente de que o som mudou e que um aplicativo pede para exibir uma notificação. Ward descreve o D-Bus como um dos elementos que dão coesão ao desktop Linux moderno [@ward2021]. Para o usuário, o importante é saber que essa cooperação existe e que ela independe do *toolkit* de cada programa.
:::

### Aplicativos de um ambiente funcionam em outro?

Sim. Você pode usar o gerenciador de arquivos do KDE dentro do GNOME, ou o editor de textos do GNOME dentro do Xfce. O que acontece, ao instalar o primeiro aplicativo de outra família, é o sistema de pacotes trazer junto as bibliotecas necessárias, o que ocupa espaço em disco e, enquanto o programa estiver aberto, um pouco mais de memória. A integração visual pode não ser perfeita (cores e ícones ligeiramente diferentes), mas a funcionalidade é completa. Essa possibilidade é muito útil: escolhe-se o ambiente pelo conjunto e, pontualmente, adota-se o aplicativo de outro projeto quando ele atende melhor a uma necessidade.

## Gerenciador de login e sessão do usuário

### Quem pede a senha

A tela que aparece ao ligar o computador, com a lista de usuários e o campo de senha, é um programa chamado **gerenciador de login** ou **gerenciador de exibição** (*display manager*). Ele tem três tarefas: apresentar a tela de entrada, conferir a identidade do usuário junto ao sistema de autenticação e, se a senha estiver correta, iniciar a sessão gráfica escolhida em nome daquele usuário.

Cada grande ambiente tem um gerenciador de login associado, mas a combinação não é obrigatória. Os mais comuns são:

- **GDM** (*GNOME Display Manager*): padrão em sistemas com GNOME, como o Ubuntu e o Debian com GNOME.
- **SDDM** (*Simple Desktop Display Manager*): tradicionalmente usado com o KDE Plasma e com o LXQt.
- **LightDM**: leve e independente de ambiente, comum com Xfce, MATE e Cinnamon.

Um gerenciador de login consegue iniciar qualquer ambiente instalado. É perfeitamente possível entrar no Xfce a partir do GDM ou no Plasma a partir do LightDM. Por isso, quando você instala um segundo ambiente, não precisa trocar o gerenciador de login; basta escolher a sessão desejada na tela de entrada.

Em sistemas Debian e Ubuntu, um arquivo de texto registra qual gerenciador de login é o padrão. Você pode consultá-lo assim:

```
$ cat /etc/X11/default-display-manager
/usr/sbin/gdm3
```

A resposta mostra o caminho do programa; no exemplo, o GDM (cujo pacote e executável se chamam `gdm3` nessas distribuições). Apesar de o arquivo ficar em um diretório com "X11" no nome, por razões históricas, ele vale também para sessões Wayland.

### Do botão de ligar à área de trabalho

Vale a pena enxergar a sequência completa, porque ela ajuda a localizar problemas. A figura a seguir resume as etapas desde a inicialização até a área de trabalho pronta.

::: figura tipo=fluxo | titulo=Da inicialização do sistema à sessão gráfica do usuário | fonte=@systemd_docs
Inicialização: o kernel é carregado e o systemd inicia os serviços do sistema
Alvo gráfico: o systemd alcança o alvo graphical.target e inicia o gerenciador de login
Tela de login: o gerenciador de login exibe os usuários e permite escolher a sessão
Autenticação: a senha é conferida e uma sessão é registrada para o usuário
Sessão gráfica: o compositor ou o servidor X é iniciado com o ambiente escolhido
Inicialização automática: painel, serviços do usuário e programas de início automático são carregados
:::

Dois pontos dessa sequência merecem comentário. O primeiro é o **alvo gráfico**. O systemd, que estudaremos no Módulo 8, organiza a inicialização em "alvos"; um computador de mesa tem como alvo padrão o `graphical.target`, enquanto um servidor sem interface costuma usar o `multi-user.target`. Você pode consultar o alvo padrão da sua máquina:

```
$ systemctl get-default
graphical.target
```

O segundo ponto é a **escolha da sessão**. Na tela de login, depois de selecionar o usuário e antes de confirmar a senha, existe um pequeno botão (no GDM, um ícone de engrenagem no canto inferior direito; no SDDM e no LightDM, um menu ou ícone em um dos cantos) que lista as sessões disponíveis. Cada item corresponde a um arquivo de descrição instalado junto com o ambiente. Você pode ver essas listas no terminal:

```
$ ls /usr/share/wayland-sessions/
gnome.desktop  plasma.desktop
$ ls /usr/share/xsessions/
plasmax11.desktop  xfce.desktop
```

No exemplo, a máquina oferece GNOME e Plasma em Wayland, e Plasma e Xfce em X11. Os nomes exatos dos arquivos variam conforme a distribuição e a versão; o que importa é a regra: **cada arquivo nesses dois diretórios vira uma opção na tela de login**. O gerenciador de login lembra a última sessão escolhida por usuário, de modo que você só precisa selecionar quando quiser mudar.

### O que é uma sessão

**Sessão** é o período entre a sua entrada e a sua saída do sistema, junto com tudo o que foi iniciado em seu nome nesse intervalo: o compositor, o painel, os serviços de som e de rede do usuário, os programas abertos. Em um sistema multiusuário, cada pessoa tem a sua sessão, com seus próprios processos e suas próprias configurações; duas pessoas podem até manter sessões abertas ao mesmo tempo, alternando pela função "trocar de usuário".

Entender o conceito de sessão esclarece a diferença entre quatro ações que os menus oferecem e que os iniciantes costumam confundir:

- **Bloquear a tela**: a sessão continua aberta, com todos os programas em execução; apenas se exige a senha para voltar a usá-la. Use ao se afastar do computador.
- **Encerrar a sessão** (sair): todos os seus programas são fechados e o computador volta à tela de login, ainda ligado. Use para trocar de ambiente gráfico ou para que configurações de sessão entrem em vigor.
- **Trocar de usuário**: a sua sessão fica em segundo plano e outra pessoa pode entrar.
- **Suspender, reiniciar e desligar**: ações sobre a máquina toda, e não só sobre a sua sessão.

::: atencao
Várias mudanças só passam a valer em uma **nova sessão**: entrar em um novo grupo de usuários, trocar o ambiente de desktop, alterar certas variáveis de ambiente e instalar algumas extensões. Se você fez um ajuste e "nada aconteceu", antes de procurar um defeito, encerre a sessão e entre novamente. Não é preciso reiniciar o computador para isso; reiniciar só é realmente necessário após a atualização de componentes como o kernel, assunto do Módulo 7.
:::

### Programas que iniciam com a sessão

Todo ambiente permite definir programas de **início automático**. A regra comum, também definida pelos padrões XDG, é que arquivos `.desktop` colocados em `~/.config/autostart` sejam executados quando a sessão começa. Os ambientes oferecem telas gráficas para administrar essa lista (no GNOME, pelo aplicativo Ajustes ou pelas configurações de aplicativos; no Plasma, em Configurações do Sistema; no Xfce, em Sessão e inicialização). Uma lista longa de programas de início automático é causa frequente de lentidão ao entrar; por isso, convém revisá-la de tempos em tempos.

## Panorama dos principais ambientes e critérios de escolha

### Seis ambientes que você vai encontrar

Existem dezenas de ambientes de desktop, mas seis deles respondem pela grande maioria das instalações e são os que aparecem como opções nos instaladores do Debian e nos sabores oficiais do Ubuntu [@hertzog2022]. As três próximas aulas detalham os principais; aqui fica a apresentação inicial.

O **GNOME** é o ambiente padrão do Debian, do Ubuntu e do Fedora Workstation. Aposta em uma interface enxuta, com poucas opções visíveis, uma visão geral chamada Atividades e forte uso de pesquisa e de teclado. Usa o *toolkit* GTK e o compositor Mutter [@gnome_help]. É o tema da Aula 2.

O **KDE Plasma** oferece um desktop de aparência tradicional (barra inferior e menu de aplicativos) com enorme capacidade de personalização. Usa o *toolkit* Qt e o compositor KWin [@kde_plasma]. É o tema da Aula 3.

O **Xfce** busca ser rápido e econômico em recursos sem abrir mão de ser visualmente agradável e fácil de usar [@xfce_docs]. É modular, baseado em GTK, e segue a metáfora clássica de painel e menu. É o centro da Aula 4.

O **Cinnamon**, desenvolvido pelo projeto Linux Mint, nasceu como derivação do GNOME 3 para preservar o desenho tradicional de área de trabalho, com painel inferior e menu, sobre tecnologias modernas do GTK.

O **MATE** é a continuação do GNOME 2, a geração anterior do GNOME, mantida e atualizada por uma comunidade que preferiu aquele modelo de dois painéis e menus clássicos.

O **LXQt** é um ambiente leve baseado em Qt, resultado da união de dois projetos anteriores, e indicado para máquinas com poucos recursos.

O quadro a seguir organiza essas informações lado a lado.

::: quadro titulo=Visão comparativa dos principais ambientes de desktop | fonte=@hertzog2022
| Ambiente | Toolkit | Desenho da interface | Perfil típico |
|---|---|---|---|
| GNOME | GTK | visão de Atividades e pesquisa | uso geral, notebooks, telas de toque |
| KDE Plasma | Qt | barra inferior e menu, muito configurável | quem vem do Windows e gosta de ajustar |
| Xfce | GTK | painel e menu clássicos | máquinas modestas, uso estável |
| Cinnamon | GTK | barra inferior e menu tradicionais | transição suave para iniciantes |
| MATE | GTK | dois painéis e menus clássicos | quem prefere o desktop tradicional |
| LXQt | Qt | barra inferior simples | computadores antigos |
:::

### Critério 1: consumo de recursos

Cada ambiente ocupa uma quantidade diferente de memória RAM, de processador e de espaço em disco. Em uma máquina atual, com memória de sobra, essa diferença é irrelevante. Em um computador com pouca memória, ela decide se o uso será confortável ou sofrido, porque o que o ambiente consome deixa de estar disponível para o navegador e para os demais aplicativos.

Como regra geral de ordem de grandeza, sem números absolutos: LXQt e Xfce estão entre os mais econômicos; MATE e Cinnamon ficam em uma faixa intermediária; GNOME e Plasma oferecem mais recursos visuais e serviços em segundo plano, e por isso tendem a pedir mais memória e uma placa de vídeo com aceleração funcionando bem. Fuja de tabelas da internet com números exatos de consumo: os valores mudam a cada versão, dependem da distribuição, do *driver* de vídeo e do que foi configurado para iniciar automaticamente. O caminho confiável é **medir no seu próprio hardware**, o que você aprenderá a fazer na Aula 4 com o comando `free -h` e com o monitor do sistema.

Lembre também de um fato que as comparações costumam omitir: no uso real, o maior consumidor de memória raramente é o ambiente, e sim o navegador com muitas abas. Um ambiente leve ajuda, mas não faz milagre em uma máquina com memória insuficiente para a web atual.

### Critério 2: usabilidade

Usabilidade é a facilidade com que uma pessoa específica realiza suas tarefas. Não existe um ambiente "mais usável" em abstrato; existe o mais adequado a um perfil. Algumas perguntas ajudam:

- **De onde vem o usuário?** Quem passou anos no Windows encontra rapidamente o caminho em ambientes com barra inferior e menu no canto (Plasma, Cinnamon, Xfce na configuração de várias distribuições). Quem vem de celulares e *tablets* costuma se adaptar bem à visão de Atividades do GNOME.
- **O usuário gosta de ajustar ou prefere não mexer?** O Plasma expõe centenas de opções; o GNOME esconde a maioria e aposta em bons padrões. Para um laboratório com muitos usuários, menos opções significam menos chamados de suporte.
- **Como é o equipamento?** Em tela pequena de notebook, ambientes que economizam espaço vertical e usam bem os gestos de *touchpad* fazem diferença. Em computador de mesa com monitor grande, isso pesa menos.
- **Há documentação e ajuda em português?** Os grandes ambientes têm tradução completa e manuais do usuário; isso conta muito para quem está aprendendo.

### Critério 3: acessibilidade

Acessibilidade é a capacidade de o ambiente ser utilizado por pessoas com deficiência visual, auditiva, motora ou cognitiva. Os recursos mais comuns são leitor de tela, ampliador (lupa), alto contraste, texto grande, teclado virtual, teclas de aderência (para pressionar combinações uma tecla por vez), teclas lentas, controle do ponteiro pelo teclado e alertas visuais no lugar de sonoros.

O GNOME é historicamente o ambiente com o conjunto mais integrado de recursos de acessibilidade, incluindo o leitor de tela Orca e um menu de acesso rápido a essas funções [@gnome_help]; o Plasma e os demais ambientes também oferecem recursos nessa área, com graus diferentes de cobertura. Se o computador se destina a uma pessoa com deficiência, ou a um espaço público como biblioteca, telecentro ou laboratório escolar, esse critério deve vir antes dos outros, e a escolha precisa ser testada com o próprio usuário, e não apenas lida em uma tabela.

::: exemplo Aplicando os três critérios
A biblioteca municipal de uma cidade pequena recebeu quatro computadores doados, com pouca memória, para consulta ao acervo e acesso à internet. Um dos frequentadores assíduos tem baixa visão. A bibliotecária, orientada por um voluntário, raciocina assim: pelo critério de recursos, Xfce ou LXQt seriam os candidatos naturais; pelo critério de usabilidade, o público é variado e acostumado ao Windows, o que reforça um ambiente de barra e menu; pelo critério de acessibilidade, é preciso garantir ampliação de tela e texto grande em pelo menos uma das máquinas. A decisão foi instalar Xfce em três computadores e, no quarto, que recebeu um pente de memória a mais, um ambiente com recursos de acessibilidade mais completos, reservado com prioridade para quem precisa de lupa e leitor de tela. A escolha foi validada com o próprio usuário antes de ser adotada.
:::

### Outros critérios que contam

Além dos três principais, considere a **estabilidade e o ritmo de mudanças** (ambientes que mudam pouco entre versões exigem menos retreinamento), a **integração com a distribuição** (o ambiente padrão de cada distribuição é o mais testado nela) e a **disponibilidade de suporte próximo** (se o colega que ajuda você usa Plasma, começar pelo Plasma tem valor). No Módulo 2 você viu como montar uma matriz de decisão com pesos para escolher uma distribuição; o mesmo método serve para escolher o ambiente.

## Como instalar e alternar ambientes

### Antes de instalar: três caminhos

Há três formas de experimentar outro ambiente, da mais segura para a mais invasiva:

1. **Testar em modo *live* ou em máquina virtual.** Baixe a imagem de um sabor que já traga o ambiente desejado (por exemplo, Kubuntu para o Plasma ou Xubuntu para o Xfce) e inicie-a sem instalar, como aprendeu no Módulo 3. É o melhor caminho para uma primeira impressão.
2. **Instalar um sabor ou uma tarefa de desktop desde o início.** Ao instalar o Debian, o instalador apresenta uma tela de seleção de software em que se pode marcar um ou mais ambientes de desktop [@debian_install]. No universo Ubuntu, escolhe-se o sabor na hora de baixar a imagem.
3. **Adicionar um segundo ambiente a um sistema já instalado.** É o que faremos a seguir. Funciona bem, mas traz efeitos colaterais que você precisa conhecer.

### Instalando um segundo ambiente

No Debian, os ambientes são oferecidos como "tarefas", que são pacotes agregadores: instalar a tarefa traz o ambiente e seus aplicativos habituais. O programa `tasksel` apresenta a mesma tela de seleção do instalador:

```
$ sudo tasksel
```

Surge um menu em modo texto; move-se com as setas, marca-se com a barra de espaço e confirma-se com `Tab` e `Enter`. Também é possível instalar a tarefa diretamente pelo nome do pacote. Para o Xfce no Debian:

```
$ sudo apt update
$ sudo apt install task-xfce-desktop
```

No Ubuntu, os pacotes agregadores levam o nome dos sabores. Para obter a experiência completa do Xubuntu ou do Kubuntu em um Ubuntu já instalado:

```
$ sudo apt install xubuntu-desktop
$ sudo apt install kubuntu-desktop
```

O funcionamento do `apt` será estudado em detalhe no Módulo 7. Por enquanto, entenda o essencial: `apt update` atualiza a lista de pacotes disponíveis e `apt install` baixa e instala o pacote pedido com tudo de que ele depende. O `sudo` na frente indica que o comando será executado com privilégios de administrador, e por isso o sistema pede a sua senha.

Durante a instalação de um ambiente que traga outro gerenciador de login, aparece uma tela perguntando qual deles deve ser o padrão (por exemplo, `gdm3` ou `sddm`). Qualquer um serve; na dúvida, mantenha o que já estava em uso. Se quiser rever essa escolha depois, reconfigure o pacote do gerenciador instalado:

```
$ sudo dpkg-reconfigure gdm3
```

::: figura tipo=terminal | titulo=Instalação do ambiente Xfce em um sistema Debian que já tinha o GNOME
$ sudo apt install task-xfce-desktop
[sudo] senha para maria:
Instalando:
  task-xfce-desktop
Instalando dependências:
  xfce4  xfce4-goodies  thunar  xfce4-terminal  lightdm  mousepad  (...)
Resumo:
  Atualizando: 0, Instalando: 143, Removendo: 0, Não atualizando: 0
  Tamanho do download: 96,4 MB
  Espaço necessário: 412 MB
Continuar? [S/n] s
(...)
Configurando lightdm ...
Configurando task-xfce-desktop ...
$ ls /usr/share/xsessions/
xfce.desktop
:::

Os números da figura são ilustrativos; a quantidade de pacotes e o espaço variam conforme o que já está instalado. Observe o hábito que vale ouro: **ler o resumo antes de confirmar**. Se a lista "Removendo" trouxer algo que você não esperava, responda `n` e investigue.

### Alternando entre ambientes

Concluída a instalação, não é preciso reiniciar. Siga este roteiro:

1. Salve seus trabalhos e encerre a sessão pelo menu do sistema (opção "Sair" ou "Encerrar sessão").
2. Na tela de login, clique no seu nome de usuário.
3. Antes de digitar a senha, localize o seletor de sessão (engrenagem ou menu) e escolha o novo ambiente.
4. Digite a senha e entre.

Para voltar ao ambiente anterior, repita o procedimento e selecione-o. A escolha fica memorizada para os próximos logins.

### Efeitos colaterais e como lidar com eles

Ter dois ou mais ambientes instalados é seguro, mas produz alguns efeitos que surpreendem os iniciantes:

- **Menu de aplicativos duplicado.** Cada ambiente traz os seus utilitários; o menu passa a mostrar dois gerenciadores de arquivos, dois terminais, dois editores de texto, duas centrais de configurações. Todos funcionam, mas a central de configurações de um ambiente não altera o outro.
- **Configurações que "vazam".** Temas de ícones, fontes e programas de início automático definidos em um ambiente podem aparecer no outro, porque ambos leem os mesmos diretórios em `~/.config`.
- **Mais espaço em disco e mais atualizações.** Cada ambiente acrescenta centenas de megabytes e mais pacotes a manter atualizados.
- **Remoção trabalhosa.** Remover o pacote agregador não remove automaticamente tudo o que veio com ele; a limpeza completa exige cuidado (assunto do Módulo 7).

::: atencao
Não faça experiências de troca de ambiente no computador de trabalho às vésperas de um prazo. Use uma máquina virtual, onde um *snapshot* (Módulo 3) permite voltar atrás em segundos. Nunca remova o ambiente em uso de dentro da própria sessão sem ter outro já instalado e testado, nem remova o gerenciador de login sem ter outro configurado: você pode terminar em uma tela preta com apenas o console de texto. Se isso acontecer, não se desespere; entre pelo console (`Ctrl+Alt+F3`) e reinstale o pacote do ambiente com `sudo apt install`.
:::

::: saiba Usuários separados para ambientes separados
Uma técnica simples para evitar a mistura de configurações é criar um segundo usuário apenas para experimentar o novo ambiente. Como as configurações ficam na pasta pessoal de cada usuário, o seu perfil principal permanece intacto. Quando decidir qual ambiente adotar, basta apagar o usuário de teste. A criação e a remoção de usuários pela linha de comando serão vistas no Módulo 6; por ora, a central de configurações de qualquer ambiente tem uma seção "Usuários" que faz isso graficamente.
:::

### E se o sistema foi instalado sem interface gráfica?

Em um servidor ou em uma instalação mínima, o sistema inicia em modo texto. Instalar um ambiente segue o mesmo procedimento (`tasksel` ou o pacote da tarefa); ao final, o gerenciador de login é ativado e o alvo padrão passa a ser o gráfico. O caminho inverso também existe: administradores de servidores removem ou desativam a interface gráfica para economizar recursos. Em ambos os casos, o que você aprendeu nesta aula se confirma: a parte gráfica é uma camada opcional sobre um sistema que funciona sem ela.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** identificar as peças da pilha gráfica da sua instalação, instalar um segundo ambiente e alternar entre os dois. Tempo estimado: 1 hora e 30 minutos. Recomenda-se realizar a atividade em uma máquina virtual criada no Módulo 3.

1. Se estiver usando máquina virtual, crie um *snapshot* antes de começar, com o nome "antes-do-segundo-ambiente".
2. Entre na sua sessão gráfica e abra o aplicativo de terminal. Execute `echo $XDG_SESSION_TYPE` e `echo $XDG_CURRENT_DESKTOP`. Anote as duas respostas em um arquivo de texto ou em um caderno.
3. Execute `cat /etc/X11/default-display-manager` e anote qual é o gerenciador de login. Execute `systemctl get-default` e anote o alvo padrão.
4. Liste as sessões disponíveis com `ls /usr/share/wayland-sessions/` e `ls /usr/share/xsessions/`. Se um dos diretórios não existir, o sistema informará; anote isso também.
5. Execute `loginctl list-sessions`, identifique o número da sua sessão e consulte o tipo com `loginctl show-session NÚMERO -p Type`. Compare com a resposta do passo 2.
6. Com as informações coletadas, desenhe (à mão ou em um editor) a pilha gráfica da sua máquina, preenchendo cada camada com o nome do programa correspondente: ambiente, compositor ou gerenciador de janelas, protocolo (X11 ou Wayland) e gerenciador de login.
7. Instale um segundo ambiente. Se o seu sistema usa GNOME, instale o Xfce (`sudo apt install task-xfce-desktop` no Debian ou `sudo apt install xubuntu-desktop` no Ubuntu). Se já usa Xfce, instale outro ambiente oferecido pelo `tasksel`. Leia o resumo antes de confirmar e anote a quantidade de pacotes e o espaço necessário.
8. Se for perguntado sobre o gerenciador de login padrão, mantenha o atual.
9. Encerre a sessão, selecione o novo ambiente na tela de login e entre. Repita os passos 2, 4 e 5 e compare as respostas com as anteriores.
10. No novo ambiente, abra o menu de aplicativos e localize pelo menos dois programas duplicados (por exemplo, dois terminais). Abra cada um e observe as diferenças de aparência.
11. Pressione `Ctrl+Alt+F3`, entre com seu usuário no console de texto, execute `echo $XDG_SESSION_TYPE` e observe a resposta. Digite `exit` e volte à sessão gráfica com `Ctrl+Alt+F1` ou `Ctrl+Alt+F2`.
12. Encerre a sessão e retorne ao ambiente original. Escreva um parágrafo comparando os dois ambientes segundo os critérios de consumo de recursos (impressão de fluidez), usabilidade e acessibilidade (localize onde ficam as opções de acessibilidade em cada um).

### Exercícios de fixação

**Questão 1.** Explique, com suas palavras, por que é possível trocar a interface gráfica de um sistema Linux sem reinstalar o sistema operacional.

**Questão 2.** Em uma sessão Wayland, qual componente desempenha o papel de servidor de exibição?
a) O Xorg, que continua sendo obrigatório.
b) O gerenciador de login.
c) O compositor do ambiente de desktop.
d) O *toolkit* gráfico.
e) O kernel, diretamente, sem intermediários.

**Questão 3.** Diferencie gerenciador de janelas de ambiente de desktop e dê um exemplo de cada.

**Questão 4.** Qual comando permite verificar se a sessão atual utiliza X11 ou Wayland?
a) `systemctl get-default`
b) `echo $XDG_SESSION_TYPE`
c) `cat /etc/X11/default-display-manager`
d) `ls /usr/share/applications`
e) `sudo tasksel`

**Questão 5.** Uma colega instalou o KDE Plasma em um computador que já tinha o GNOME e reclama que o menu ficou com "programas repetidos". Explique o que aconteceu e se isso representa um defeito.

**Questão 6.** Assinale a alternativa que associa corretamente ambiente e *toolkit*.
a) GNOME e Qt.
b) KDE Plasma e GTK.
c) Xfce e Qt.
d) LXQt e Qt.
e) MATE e Qt.

**Questão 7.** Qual é a diferença entre bloquear a tela e encerrar a sessão? Em que situação cada ação é a mais adequada?

**Questão 8.** Cite os três critérios principais apresentados nesta aula para a escolha de um ambiente de desktop e explique por que tabelas de consumo de memória encontradas na internet devem ser vistas com cautela.

### Pesquisa complementar orientada

1. Consulte, no manual *The Debian administrator's handbook* (disponível gratuitamente no site do projeto), a seção sobre desktops gráficos. Elabore um quadro com os ambientes citados e a descrição que o manual dá a cada um, em até dez linhas.
2. Acesse o site oficial do projeto Wayland e leia a página de perguntas frequentes. Escreva um resumo de até quinze linhas explicando, com suas palavras, o que é um compositor Wayland e qual é a função do XWayland.
3. Nas notas de lançamento da versão estável vigente do Debian ou da versão LTS vigente do Ubuntu, localize o trecho que informa as versões dos ambientes de desktop incluídos e o que é dito sobre X11 e Wayland. Registre as informações e a data da consulta.

## Resumo da aula

Nesta aula você viu que a interface gráfica do Linux não faz parte do núcleo do sistema: é um conjunto de programas organizados em camadas, cada uma com uma função e cada uma substituível. Na base ficam o hardware, o kernel e os drivers; acima deles, o servidor de exibição, responsável por ligar os programas à tela e aos dispositivos de entrada; depois o gerenciador de janelas e o compositor; os *toolkits*, que fornecem os componentes visuais aos programadores; e, no topo, o ambiente de desktop, que integra painel, menus, configurações e aplicativos básicos.

Vimos também que há duas tecnologias para o servidor de exibição. O X11, mais antigo, separa servidor, gerenciador de janelas e compositor; o Wayland, mais recente, concentra essas funções no compositor do ambiente e isola melhor os aplicativos entre si, mantendo a compatibilidade com programas antigos por meio do XWayland. A transição está em estágio avançado nos grandes ambientes, e o mais importante é saber verificar qual das duas a sua sessão utiliza.

Por fim, conhecemos o gerenciador de login, o conceito de sessão, os seis ambientes mais difundidos e os critérios para escolher entre eles, além do procedimento para instalar um segundo ambiente e alternar entre os dois pela tela de login.

- A interface gráfica é uma camada opcional; o sistema funciona sem ela e mantém consoles de texto acessíveis.
- Ambiente de desktop é o conjunto completo; gerenciador de janelas é apenas uma de suas peças.
- GTK e Qt são os *toolkits* dominantes; aplicativos de um funcionam em ambientes do outro.
- `echo $XDG_SESSION_TYPE` informa se a sessão é X11 ou Wayland; `echo $XDG_CURRENT_DESKTOP` informa o ambiente.
- O gerenciador de login (GDM, SDDM, LightDM) autentica o usuário e permite escolher a sessão.
- Os padrões XDG do freedesktop.org garantem menus, pastas e configurações compatíveis entre ambientes.
- Consumo de recursos, usabilidade e acessibilidade são os critérios centrais de escolha, sempre verificados no hardware e com os usuários reais.
- Instalar um segundo ambiente é simples, mas duplica aplicativos e pode misturar configurações; teste antes em máquina virtual.

## Estudo de caso

Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de instituições são inventados.

**Contexto.** A Associação Comunitária Vila Esperança, uma ONG de um bairro periférico de Fortaleza, mantém um telecentro com dez computadores usados em cursos de informática básica, elaboração de currículos e acesso a serviços públicos pela internet. As máquinas vieram de doações em momentos diferentes: seis são computadores de mesa mais antigos, com pouca memória, e quatro são mais recentes, doados por uma empresa da região. A coordenadora, Dona Lúcia, conta com dois voluntários: Rafael, estudante de um curso técnico em informática, e Jéssica, monitora das turmas.

**Problema.** Rafael instalou em todas as máquinas a mesma distribuição, com o ambiente gráfico padrão. Nas quatro máquinas mais novas, tudo corre bem. Nas seis antigas, os alunos reclamam: o menu demora a abrir, o navegador engasga e, com duas ou três janelas abertas, o computador "congela". Dona Lúcia ouviu de um conhecido que "Linux é lento mesmo" e cogita pedir a doação de licenças de outro sistema, o que não cabe no orçamento da associação. Jéssica acrescenta outra preocupação: as apostilas que ela preparou trazem capturas de tela do ambiente atual; se cada máquina tiver uma aparência, as aulas viram confusão. Há ainda o caso do seu Antônio, aluno de 68 anos com baixa visão, que só consegue acompanhar a aula quando Jéssica aumenta o tamanho das letras manualmente a cada início de sessão.

**Análise.** Rafael decidiu investigar antes de propor mudanças. Em uma das máquinas antigas, abriu o terminal e confirmou o ambiente em uso e o tipo de sessão. Com o monitor do sistema, observou que, logo após o login e sem nenhum programa aberto, boa parte da memória já estava ocupada; ao abrir o navegador com poucas abas, a memória se esgotava e o sistema passava a usar a área de troca em disco, o que explicava os congelamentos. Nas máquinas novas, com mais memória, o mesmo uso deixava folga. O diagnóstico, portanto, não era "o Linux é lento", e sim "este ambiente é exigente demais para estas seis máquinas".

Em seguida, Rafael criou um usuário de teste em uma das máquinas antigas, instalou um ambiente leve e passou uma tarde usando o computador como os alunos usam. A fluidez melhorou visivelmente. Restavam duas questões: a padronização pedida por Jéssica e a acessibilidade para o seu Antônio. Rafael ponderou três alternativas: manter o ambiente padrão nas dez máquinas e conviver com a lentidão em seis; adotar o ambiente leve apenas nas seis antigas, ficando com duas aparências diferentes no telecentro; ou adotar o ambiente leve nas dez máquinas, padronizando o laboratório. Também verificou, no ambiente leve, onde ficavam as opções de tamanho de fonte e ampliação de tela e se elas permaneciam gravadas entre uma sessão e outra quando o aluno usava sempre o mesmo usuário.

Na reunião com Dona Lúcia e Jéssica, Rafael apresentou o que mediu, as três alternativas e o custo de cada uma: tempo de reinstalação, necessidade de refazer as capturas de tela das apostilas e o período de adaptação dos alunos que já conheciam o ambiente anterior. Propôs um piloto de duas semanas em uma única turma antes da decisão final.

**Questões para reflexão**

1. Que evidências Rafael reuniu para contestar a afirmação de que "Linux é lento mesmo"? Por que medir na própria máquina foi mais convincente do que citar uma comparação encontrada na internet?
2. Entre as três alternativas apresentadas, qual você recomendaria ao telecentro? Justifique considerando consumo de recursos, usabilidade e o trabalho de Jéssica com as apostilas.
3. Como a necessidade do seu Antônio deve entrar na decisão? Que testes você faria com ele antes de definir o ambiente e a forma de uso das contas de usuário?
4. Por que Rafael usou um usuário de teste e propôs um piloto em vez de trocar o ambiente de todas as máquinas de uma vez? Que riscos essa cautela evita?
5. Se a associação receber, no futuro, máquinas mais potentes, o que precisaria ser reavaliado? A decisão sobre o ambiente é definitiva?
