# XFCE e outros ambientes leves

## Objetivos de aprendizagem

- Explicar o que torna um ambiente de desktop "leve" e quais concessões essa leveza envolve.
- Utilizar o Xfce: painel, menu Whisker, gerenciador de arquivos Thunar e gerenciador de configurações.
- Personalizar o Xfce e guardar ou restaurar a disposição dos painéis.
- Comparar Xfce, LXQt, MATE e Cinnamon e situar os gerenciadores de janelas em mosaico.
- Medir o consumo de memória de um ambiente com `free -h` e com o monitor do sistema, interpretando corretamente os números.
- Planejar a revitalização de um computador antigo e a montagem de um laboratório com máquinas modestas.

## Introdução

Nas duas últimas aulas você conheceu os dois ambientes mais completos do mundo Linux. Tanto o GNOME quanto o Plasma pressupõem um computador razoavelmente atual: memória com folga, placa de vídeo com aceleração funcionando, disco rápido. Mas a realidade de muitas casas, escolas, pequenas empresas e projetos sociais no Brasil é outra. Há o notebook de oito ou dez anos que "ainda liga", o computador de mesa herdado do escritório que fechou, o lote de máquinas doadas por uma empresa que renovou o parque, o laboratório da escola montado há mais de uma década. Jogar esses equipamentos fora custa caro para o bolso e para o ambiente; mantê-los com um sistema proprietário antigo e sem atualizações de segurança é um risco.

É aqui que o Linux mostra uma de suas vantagens mais concretas, discutida no Módulo 1 como longevidade e reaproveitamento de hardware. Como a interface gráfica é uma camada trocável, é possível manter um sistema moderno e atualizado por baixo e colocar por cima um ambiente que exija pouco da máquina. O computador que se arrastava volta a ser útil para navegar, escrever, estudar e atender ao público.

Esta aula é sobre essa escolha. O personagem principal é o **Xfce** (escreve-se também XFCE, a grafia antiga, que você verá em muitos textos), o mais difundido dos ambientes leves e um ótimo exemplo de como economia de recursos e conforto de uso podem andar juntos. Em seguida, conheceremos seus vizinhos de categoria, o LXQt, o MATE e o Cinnamon, e situaremos uma família à parte, a dos gerenciadores de janelas em mosaico.

A aula tem também um lado de método. "Leve" e "pesado" são palavras usadas com muita paixão e pouca medição. Você vai aprender a medir o consumo de memória no seu próprio equipamento, a interpretar os números sem cair nas armadilhas mais comuns e a montar um plano realista para dar sobrevida a uma máquina antiga, sabendo inclusive reconhecer quando o limite é do hardware e nenhum ambiente fará milagre.

## O que significa um ambiente ser leve

### Os quatro recursos em disputa

Quando se diz que um ambiente é leve, fala-se do quanto ele exige de quatro recursos do computador:

- **Memória RAM.** É o recurso mais crítico. Tudo o que o ambiente ocupa logo após o login deixa de estar disponível para os aplicativos. Quando a memória acaba, o sistema passa a usar a área de troca em disco, muito mais lenta, e a máquina "engasga".
- **Processador.** Serviços em segundo plano, indexadores de arquivos e animações consomem ciclos de processador, o que em máquinas antigas se traduz em respostas atrasadas e, em notebooks, em menor duração da bateria.
- **Placa de vídeo.** Ambientes modernos dependem de aceleração gráfica para compor a imagem. Em placas antigas ou sem *driver* adequado, a composição recai sobre o processador e tudo fica lento.
- **Disco.** O espaço ocupado pela instalação importa pouco hoje; o que pesa é a velocidade do disco. Em discos rígidos mecânicos, cada programa adicional carregado no início da sessão alonga a espera.

Os livros de sistemas operacionais explicam o mecanismo por trás do primeiro item: quando a memória principal não comporta todos os programas, o sistema recorre à memória virtual e transfere para o disco as páginas menos usadas, operação cujo custo em tempo é muito superior ao de um acesso à memória [@tanenbaum2016 @machado2013]. É por isso que a falta de RAM é sentida como travamento, e não como uma lentidão suave.

### Como um ambiente economiza

Um ambiente leve não é um ambiente "pior programado" ou "incompleto". Ele economiza recursos por decisões de projeto:

- **Menos serviços em segundo plano.** Sem indexação permanente de arquivos, sem sincronização de contas online embutida, sem miniaturas ao vivo de tudo.
- **Componentes modulares e independentes.** Carrega-se apenas o que se usa. Se você não quer ícones na área de trabalho, o programa que os desenha nem precisa ser iniciado.
- **Efeitos visuais opcionais.** A composição pode ser desligada por completo, o que ajuda muito em placas de vídeo antigas.
- **Aplicativos acessórios enxutos.** Editor de texto, visualizador de imagens e terminal fazem o essencial e abrem instantaneamente.
- **Ritmo de mudança lento.** Menos reescritas significam menos camadas novas de software a cada versão.

### O que se perde

Toda economia tem um preço, e convém conhecê-lo antes de escolher. Em geral, os ambientes leves oferecem menos integração pronta (contas online, pesquisa global em arquivos e configurações, integração com o celular), recursos de acessibilidade menos abrangentes, suporte mais tardio a novidades como o Wayland e telas de altíssima densidade, e uma aparência padrão mais sóbria. Para muita gente, nada disso faz falta; para outras pessoas, um desses itens é decisivo. O quadro a seguir resume a troca.

::: quadro titulo=Trocas típicas entre ambientes completos e ambientes leves
| Aspecto | Ambientes completos (GNOME, Plasma) | Ambientes leves (Xfce, LXQt) |
|---|---|---|
| Memória após o login | maior | menor |
| Dependência de aceleração gráfica | alta | baixa ou opcional |
| Integração com serviços e pesquisa global | ampla | básica |
| Recursos de acessibilidade | mais abrangentes | mais limitados |
| Ritmo de novidades | rápido | lento e conservador |
:::

::: saiba Leve não é sinônimo de antigo
Há quem use Xfce em computadores potentes por pura preferência: a interface é previsível, muda pouco de uma versão para outra e sai do caminho. Em uma estação de trabalho com muita memória, a economia do ambiente não faz diferença de desempenho, mas a estabilidade da interface ao longo dos anos é uma qualidade em si. Ambiente leve é uma opção de projeto, e não um prêmio de consolação.
:::

## Xfce: filosofia e componentes

### Origem e proposta

O Xfce foi iniciado em 1996 por Olivier Fourdan e é, portanto, contemporâneo do KDE e anterior ao GNOME. Seu objetivo declarado é ser um ambiente rápido e econômico em recursos do sistema sem deixar de ser visualmente atraente e fácil de usar [@xfce_docs]. O projeto segue a tradição Unix de modularidade e reutilização: é formado por componentes separados que, juntos, fornecem a funcionalidade completa de um desktop, mas que podem ser usados em subconjuntos ou substituídos [@xfce_docs].

O Xfce usa o *toolkit* GTK, o mesmo do GNOME, o que garante boa integração visual com a enorme quantidade de aplicativos GTK existentes. Sua interface segue a metáfora clássica: painel, menu de aplicativos, ícones na área de trabalho, janelas com três botões.

O ritmo de desenvolvimento é deliberadamente conservador. Novas versões estáveis saem em intervalos longos, de cerca de dois anos nas últimas edições, e as mudanças entre elas são incrementais. O Debian 13 traz o Xfce 4.20 [@m4_debian13notes]. Quanto ao servidor de exibição, o Xfce funciona sobre X11; o projeto vem adaptando seus componentes ao Wayland, mas esse suporte ainda é tratado como experimental na série 4.20 e não inclui o gerenciador de janelas próprio do ambiente [@xfce_docs]. Para o usuário, isso significa que, em uma sessão Xfce, a resposta ao comando `echo $XDG_SESSION_TYPE` será, quase certamente, `x11`.

### Os componentes

A modularidade do Xfce fica clara quando se listam suas peças. Cada uma é um programa separado, com nome próprio, que você verá no monitor de tarefas e nos nomes dos pacotes:

::: figura tipo=arvore | titulo=Componentes principais do ambiente Xfce | fonte=@xfce_docs
Xfce
  xfce4-session  # inicia e encerra a sessão
  xfwm4  # gerenciador de janelas e compositor
  xfce4-panel  # painéis e seus itens
  xfdesktop  # papel de parede e ícones da área de trabalho
  xfce4-settings  # gerenciador de configurações
  xfconf  # armazenamento das configurações
  Thunar  # gerenciador de arquivos
  xfce4-appfinder  # localizador de aplicativos
  xfce4-terminal  # emulador de terminal
  xfce4-power-manager  # energia e brilho
  xfce4-notifyd  # notificações
:::

Além desses, o projeto mantém aplicativos acessórios (o editor de texto Mousepad, o visualizador de imagens Ristretto, a ferramenta de captura de tela, o gerenciador de tarefas) e dezenas de itens adicionais para o painel, que as distribuições costumam reunir em um pacote de "extras".

O que essa lista ensina na prática? Primeiro, que cada peça pode ser substituída: há quem use o Xfce com outro gerenciador de janelas ou com outro gerenciador de arquivos. Segundo, que um defeito costuma estar localizado: se os ícones da área de trabalho sumirem, o suspeito é o `xfdesktop`; se o painel desaparecer, o `xfce4-panel`; e reiniciar apenas aquele componente resolve, sem encerrar a sessão.

::: exemplo O painel sumiu: reiniciando só uma peça
Maria estava reorganizando o painel do Xfce quando ele travou e desapareceu. As janelas continuam abertas e o trabalho não foi salvo. Em vez de reiniciar o computador, ela pressiona `Alt+F2`, que abre o localizador de aplicativos, e digita:

```
xfce4-panel
```

O painel reaparece. Se ele estivesse apenas travado, sem ter fechado, o comando adequado seria `xfce4-panel -r`, que reinicia o painel em execução. O mesmo raciocínio vale para a área de trabalho (`xfdesktop`) e para o gerenciador de janelas (`xfwm4 --replace`, quando as bordas das janelas desaparecem). É a modularidade trabalhando a favor do usuário.
:::

### Como obter o Xfce

O caminho mais simples para experimentar é o Xubuntu, sabor oficial do Ubuntu com Xfce, em modo *live*. No Debian, o Xfce é uma das opções da tela de seleção de software do instalador e pode ser adicionado depois com a tarefa correspondente, como você fez na atividade da Aula 1. Outras distribuições conhecidas pela atenção a máquinas modestas também o oferecem como edição oficial. O gerenciador de login mais comum ao lado do Xfce é o LightDM.

## Usando e personalizando o Xfce

### O painel

O **painel** do Xfce é uma barra que hospeda itens (o projeto os chama de *plugins*): menu de aplicativos, lançadores, botões das janelas abertas, alternador de áreas de trabalho, área de notificação, controle de volume, relógio, botões de ação. A disposição padrão varia bastante entre distribuições: o Xfce como publicado pelo projeto traz um painel no alto e um segundo, tipo dock, embaixo; o Xubuntu usa um único painel no alto; outras distribuições o colocam embaixo, à moda do Windows. Não estranhe, portanto, se a sua tela não coincidir com capturas de tela de outros sistemas: é o mesmo ambiente com outra arrumação.

Tudo no painel se ajusta pelo botão direito:

- **Botão direito em um item**: Propriedades (configura aquele item), Mover, Remover.
- **Botão direito em área vazia do painel**, submenu Painel: **Adicionar novos itens** (abre a lista de itens disponíveis) e **Preferências do painel**.

Nas preferências, escolhe-se o painel a editar (pode haver vários), a orientação horizontal ou vertical, o tamanho da linha, o comprimento, se ele se oculta automaticamente, a aparência (cor, opacidade) e, na aba Itens, a ordem dos elementos. Enquanto a janela de preferências está aberta, o painel selecionado fica destacado na tela por uma moldura, e as alças nas extremidades permitem arrastá-lo para outra borda, desde que a opção de travar o painel esteja desmarcada.

::: atencao
O erro mais comum de quem começa a mexer no painel do Xfce é remover um item ou o próprio painel sem querer, porque a opção Remover fica logo ali no menu de contexto. Antes de experimentar, salve a disposição atual. Muitas distribuições trazem o utilitário Perfis do painel, que guarda e restaura arranjos completos; se não estiver instalado, o pacote se chama `xfce4-panel-profiles`. Com um perfil salvo, qualquer bagunça se desfaz em dois cliques.
:::

### O menu Whisker

O Xfce tem um menu de aplicativos simples, em cascata, mas a maior parte das distribuições o substitui pelo **menu Whisker**, um item de painel mais moderno. Ele apresenta, em uma só janela, um campo de pesquisa, a lista de favoritos, os aplicativos usados recentemente, as categorias e os botões de sessão (configurações, bloquear, trocar de usuário, sair).

O uso segue a lógica que você já conhece dos outros ambientes: abra o menu, comece a digitar o nome ou a função do programa e pressione `Enter`. Clicar com o botão direito em um aplicativo permite adicioná-lo aos favoritos, à área de trabalho ou ao painel. Nas propriedades do Whisker (botão direito no ícone do menu) definem-se o ícone e o título do botão, o tamanho dos ícones, a posição das categorias e do campo de pesquisa, e comandos de pesquisa especiais, como prefixos para buscar na web ou abrir páginas de manual.

Em várias distribuições, a tecla Super abre o Whisker. Quando isso não ocorre, basta criar o atalho: no gerenciador de configurações, em Teclado, aba de atalhos de aplicativos, adicione o comando `xfce4-popup-whiskermenu` e associe-o à tecla desejada.

### Thunar

O **Thunar** é o gerenciador de arquivos do Xfce: abre em um instante, tem a interface mais direta entre os gerenciadores que estudamos e, apesar disso, guarda recursos avançados. A janela tem um painel lateral com atalhos (dispositivos, pasta pessoal, Lixeira, favoritos, rede), que pode ser trocado por uma árvore de pastas, a barra de caminho e a área de arquivos em modo de ícones, lista detalhada ou lista compacta.

Os atalhos seguem o padrão dos aplicativos GTK, de modo que o que você aprendeu no Arquivos do GNOME vale aqui: `Ctrl+H` para ocultos, `Ctrl+L` para digitar o caminho, `Ctrl+T` para nova aba, `Ctrl+Shift+N` para nova pasta, `F2` para renomear. Nas versões recentes, `F3` divide a janela em duas pastas.

Dois recursos distinguem o Thunar:

- **Renomeação em massa.** Selecione vários arquivos e pressione `F2`: abre-se uma ferramenta com vários modos (numerar, inserir data, buscar e substituir, trocar maiúsculas e minúsculas, remover caracteres), com pré-visualização do resultado antes de aplicar.
- **Ações personalizadas.** No menu Editar, a opção de configurar ações personalizadas permite acrescentar itens ao menu de contexto que executam um comando sobre os arquivos selecionados. É a porta de entrada para automatizar tarefas repetitivas sem sair do gerenciador de arquivos.

::: exemplo Organizando as fotos da festa junina da escola
A professora Rita descarregou da câmera 180 fotos com nomes como `DSC_0412.JPG`. Ela quer nomes padronizados para publicar no mural digital da escola. No Thunar:

1. Abre a pasta, seleciona tudo com `Ctrl+A` e pressiona `F2`.
2. Na ferramenta de renomeação, escolhe o modo de numeração, com o formato de três dígitos e o texto `festa-junina-2026-` antes do número.
3. Confere, na coluna de pré-visualização, que os nomes ficarão `festa-junina-2026-001.JPG`, `festa-junina-2026-002.JPG` e assim por diante.
4. Aplica um segundo passo com o modo de maiúsculas e minúsculas para deixar a extensão em minúsculas.
5. Clica em renomear.

Em dois minutos, sem instalar nada e sem digitar um comando, a pasta está organizada. A pré-visualização é o que torna a operação segura: nada é alterado antes da confirmação.
:::

O acesso a pendrives, discos externos e pastas de rede no Thunar depende de componentes auxiliares que as distribuições instalam junto. Se os dispositivos removíveis não aparecerem no painel lateral de uma instalação mínima, é sinal de que esses componentes de suporte a volumes não foram instalados.

### O gerenciador de configurações

O **gerenciador de configurações** do Xfce é uma janela com ícones agrupados em Pessoal, Hardware, Sistema e Outros. Cada ícone abre um diálogo pequeno e objetivo. Os que você mais vai usar são:

::: quadro titulo=Principais diálogos do gerenciador de configurações do Xfce | fonte=@xfce_docs
| Diálogo | O que se ajusta |
|---|---|
| Aparência | estilo das janelas, ícones, fontes e suavização |
| Área de trabalho | papel de parede, menus e ícones da área de trabalho |
| Gerenciador de janelas | tema das bordas, botões da barra de título, atalhos e foco |
| Ajustes do gerenciador de janelas | compositor, encaixe e comportamento avançado |
| Painel | os mesmos ajustes das preferências do painel |
| Tela | resolução, taxa de atualização e múltiplos monitores |
| Teclado | repetição, disposição e atalhos de aplicativos |
| Gerenciador de energia | suspensão, brilho e ações da tampa e dos botões |
| Sessão e inicialização | programas de início automático e sessões salvas |
| Aplicativos padrão | navegador, e-mail, gerenciador de arquivos e terminal |
:::

A **disposição do teclado** tem uma particularidade: no diálogo Teclado, aba Disposição, é preciso desmarcar a opção de usar os padrões do sistema para poder adicionar ou trocar disposições (os conceitos de ABNT2 e de teclas mortas são os mesmos vistos na Aula 2). Para **impressoras**, o Xfce não tem ferramenta própria: as distribuições incluem um utilitário genérico de configuração de impressão, sobre o qual falaremos na Aula 5.

No diálogo **Sessão e inicialização**, a aba de início automático lista os programas iniciados com a sessão, e há uma opção para salvar a sessão ao sair, reabrindo os mesmos programas no próximo login. Em máquinas modestas, deixe essa opção desligada e a lista de início automático curta.

### Atalhos de teclado

O Xfce divide os atalhos em dois lugares, o que confunde no começo: os que **abrem programas** ficam no diálogo Teclado, aba de atalhos de aplicativos; os que **manipulam janelas e áreas de trabalho** ficam no diálogo Gerenciador de janelas, aba Teclado. O quadro a seguir traz os padrões mais comuns; as distribuições costumam alterá-los e acrescentar outros, de modo que vale conferir nos dois diálogos.

::: quadro titulo=Atalhos de teclado comuns no Xfce | fonte=@xfce_docs
| Atalho | Ação |
|---|---|
| `Alt+F2` | abre o localizador de aplicativos |
| `Ctrl+Alt+T` | abre o terminal |
| `Ctrl+Alt+D` | mostra a área de trabalho |
| `Ctrl+Alt+L` | bloqueia a tela |
| `Ctrl+Alt+Seta` | muda de área de trabalho |
| `Alt+Tab` | alterna entre janelas |
| `Alt+F4` | fecha a janela |
| `Alt+F10` | maximiza a janela |
| `Super+Seta` | encaixa a janela na metade da tela |
| `Print Screen` | captura de tela |
:::

### Aparência e compositor

A aparência do Xfce se ajusta em três diálogos: **Aparência** (estilo dos componentes dentro das janelas, ícones e fontes), **Gerenciador de janelas** (tema das bordas e disposição dos botões da barra de título) e **Área de trabalho** (papel de parede). Para um visual coerente, convém escolher estilo e bordas que combinem; várias distribuições já trazem pares claro e escuro prontos.

O **compositor** embutido no gerenciador de janelas é o responsável por sombras e transparências. Ele se liga e desliga em Ajustes do gerenciador de janelas, aba Compositor. Em máquinas com placa de vídeo fraca, desligá-lo deixa o arrasto de janelas mais ágil; em compensação, podem surgir "rasgos" na imagem durante a reprodução de vídeo. Teste das duas formas no seu equipamento.

As configurações do Xfce são guardadas pelo componente `xfconf`, em arquivos dentro de `~/.config/xfce4`. Elas podem ser consultadas e alteradas pela linha de comando com `xfconf-query`, o que é útil para aplicar o mesmo ajuste em várias máquinas de um laboratório:

```
$ xfconf-query -c xfwm4 -p /general/use_compositing
true
$ xfconf-query -c xfwm4 -p /general/use_compositing -s false
```

O primeiro comando lê, no canal `xfwm4`, a propriedade que indica se a composição está ativa; o segundo a desliga, com efeito imediato. O gerenciador de configurações traz também um **editor de configurações** gráfico, que mostra todos os canais e propriedades em forma de árvore.

## LXQt, MATE, Cinnamon e os gerenciadores em mosaico

### LXQt

O **LXQt** é o representante leve da família Qt. Surgiu da união de dois projetos: a versão em Qt do antigo ambiente LXDE e o Razor-qt. O manual do administrador do Debian o apresenta, ao lado do Xfce, entre os ambientes indicados para computadores com poucos recursos [@hertzog2022]. É o ambiente do Lubuntu, um dos sabores oficiais do Ubuntu.

A interface é a mais simples entre as que estudamos: um painel inferior com menu de aplicativos, lançadores, lista de janelas, bandeja e relógio. O gerenciador de arquivos chama-se PCManFM-Qt; o terminal, QTerminal; a central de ajustes, Centro de configuração do LXQt. Uma característica curiosa é que o LXQt não tem gerenciador de janelas próprio: ele adota um gerenciador externo, e a escolha pode ser alterada nas configurações de sessão. É o exemplo mais claro, entre os ambientes completos, da separação entre ambiente de desktop e gerenciador de janelas que discutimos na Aula 1.

Por ser baseado em Qt, o LXQt combina bem com os aplicativos do KDE. Quem gosta do Dolphin ou do Okular, mas tem uma máquina fraca demais para o Plasma, encontra no LXQt uma boa base.

Você ainda verá menções ao **LXDE**, o antecessor baseado em GTK. Ele continua disponível em algumas distribuições, mas o esforço de desenvolvimento migrou, em grande parte, para o LXQt.

### MATE

O **MATE** nasceu em 2011 como continuação do GNOME 2, quando o GNOME mudou radicalmente de interface. A proposta é preservar o desktop clássico de dois painéis: no alto, três menus (Aplicativos, Locais e Sistema), atalhos e a área de notificação; embaixo, a lista de janelas e o alternador de áreas de trabalho. O código foi sendo modernizado ao longo dos anos e hoje se apoia nas versões atuais do GTK, mas a experiência de uso é intencionalmente a mesma.

Os aplicativos do MATE têm nomes próprios, criados para que pudessem conviver com os do GNOME: o gerenciador de arquivos é o **Caja**; o editor de texto, o **Pluma**; o visualizador de documentos, o **Atril**; o terminal, o Terminal do MATE; a central de ajustes, o Centro de controle. Em consumo de recursos, o MATE fica em uma faixa intermediária, acima do Xfce e do LXQt e abaixo dos ambientes completos, mas isso depende muito da configuração de cada distribuição.

O MATE é uma boa escolha para quem aprendeu Linux na época do GNOME 2 e para instituições que valorizam uma interface estável e de aparência clássica, com menus textuais que deixam claro onde cada coisa está.

### Cinnamon

O **Cinnamon** é desenvolvido pelo projeto Linux Mint, do qual é o ambiente principal. Surgiu como derivação do GNOME 3, com o objetivo de oferecer um desktop de desenho tradicional sobre tecnologia moderna: painel inferior, menu de aplicativos com pesquisa e categorias, bandeja do sistema e janelas com os três botões.

O gerenciador de arquivos é o **Nemo**, derivado do Nautilus, com recursos como painel duplo e terminal aberto na pasta atual. As Configurações do Sistema reúnem os ajustes em uma janela única e organizada. O Cinnamon aceita pequenos complementos (itens de painel, miniaplicativos de área de trabalho, extensões e temas) instaláveis pela própria central de configurações, e vale para eles a mesma cautela recomendada para extensões do GNOME e complementos do Plasma.

É importante situar o Cinnamon corretamente: ele é **tradicional**, mas não é propriamente **leve**. Utiliza composição acelerada pela placa de vídeo e tem consumo de memória mais próximo do GNOME que do Xfce. Entra nesta aula porque é presença constante nas comparações e porque o próprio Linux Mint oferece, para máquinas modestas, edições com MATE e com Xfce.

A figura a seguir compara os quatro ambientes desta aula.

::: figura tipo=comparativo | titulo=Comparação entre Xfce, LXQt, MATE e Cinnamon | fonte=@hertzog2022
Xfce | Toolkit GTK; Painel e menu Whisker; Arquivos com Thunar; Muito configurável; Indicado a máquinas modestas
LXQt | Toolkit Qt; Painel inferior simples; Arquivos com PCManFM-Qt; Gerenciador de janelas externo; Indicado a máquinas antigas
MATE | Toolkit GTK; Dois painéis e menus clássicos; Arquivos com Caja; Continuação do GNOME 2; Consumo intermediário
Cinnamon | Toolkit GTK; Painel inferior e menu moderno; Arquivos com Nemo; Projeto do Linux Mint; Tradicional mas não leve
:::

### Gerenciadores de janelas em mosaico

Há uma categoria de interface que foge de tudo o que vimos: os **gerenciadores de janelas em mosaico** (*tiling window managers*). Neles, as janelas não flutuam nem se sobrepõem: cada nova janela ocupa automaticamente uma fração da tela, e o espaço é dividido como ladrilhos. Abriu um programa, ele ocupa a tela toda; abriu o segundo, a tela se divide em duas metades; o terceiro divide uma das metades, e assim por diante. Praticamente tudo é comandado pelo teclado, e a configuração é feita em um arquivo de texto.

Exemplos conhecidos são o i3, para X11, e o Sway, que segue a mesma lógica em Wayland. Eles são gerenciadores de janelas no sentido estrito da Aula 1: não trazem gerenciador de arquivos, central de configurações nem aplicativos; o usuário monta o restante. Em troca, consomem pouquíssimos recursos e, para quem passa o dia entre terminais e editores, podem ser extremamente produtivos.

Para um iniciante, esse não é um bom ponto de partida: a curva de aprendizagem é íngreme e exige familiaridade com o terminal e com arquivos de configuração, assuntos dos Módulos 5 e 6. Fica o registro para o futuro, com uma observação: os ambientes completos vêm incorporando ideias do mosaico, como o encaixe de janelas em metades e quartos da tela e o editor de zonas do Plasma, de modo que parte do benefício já está ao seu alcance.

## Medindo o consumo de recursos

### O comando free

Chegou a hora de trocar impressões por números. A ferramenta básica para examinar a memória é o comando `free`, que lê as informações mantidas pelo kernel e as apresenta em uma tabela [@manpages]. A opção `-h` (de *human-readable*, legível por humanos) mostra os valores com unidades. Abra o terminal e execute:

```
$ free -h
          total     usada     livre  compart.  buff/cache  disponível
Mem.:     3,7Gi     1,1Gi     1,3Gi     118Mi       1,5Gi       2,6Gi
Swap:     2,0Gi        0B     2,0Gi
```

Os títulos das colunas aparecem em português ou em inglês (*total*, *used*, *free*, *shared*, *buff/cache*, *available*), conforme o idioma do sistema. O sufixo `Gi` indica gibibytes e `Mi`, mebibytes, unidades binárias próximas do gigabyte e do megabyte. Vamos ler a linha `Mem.`, coluna por coluna:

- **total**: a memória RAM que o sistema reconhece. No exemplo, uma máquina vendida como "4 GB" mostra 3,7 Gi, porque parte é reservada ao hardware e porque as unidades diferem.
- **usada**: a memória ocupada pelos programas e pelo kernel.
- **livre**: a memória que não está sendo usada para absolutamente nada.
- **compart.**: memória compartilhada entre processos; pode ser ignorada nesta análise.
- **buff/cache**: memória que o kernel está usando como *cache* de arquivos e *buffers* de disco. É memória "emprestada": acelera o sistema e é devolvida assim que algum programa precisar.
- **disponível**: a estimativa de quanta memória pode ser entregue a novos programas sem recorrer à área de troca. Soma a memória livre com a parte do *cache* que pode ser liberada.

A linha `Swap` mostra a **área de troca**: o espaço em disco para onde o sistema transfere páginas de memória quando a RAM se esgota. No exemplo, ela tem 2,0 Gi e não está em uso.

::: atencao
A armadilha clássica é olhar a coluna **livre** e concluir que "o Linux está comendo toda a memória". Em um sistema saudável, a memória livre tende a ser pequena, porque o kernel aproveita a RAM ociosa como *cache*, e memória sem uso é memória desperdiçada [@ward2021]. A coluna que responde à pergunta "ainda cabe mais um programa?" é **disponível**. Os sinais de alerta verdadeiros são dois: a coluna disponível próxima de zero e a área de troca em uso crescente enquanto você trabalha.
:::

### Um método para comparar ambientes

Para comparar o consumo de dois ambientes de forma honesta, as condições precisam ser as mesmas. Siga sempre este procedimento:

1. Reinicie o computador, para partir de um estado limpo.
2. Entre na sessão do ambiente que deseja medir.
3. Aguarde dois ou três minutos, sem abrir nada, para que os serviços de início terminem de carregar.
4. Abra apenas o terminal e execute `free -h`.
5. Anote os valores das colunas usada e disponível.
6. Repita o procedimento para o outro ambiente, na mesma máquina.

A figura a seguir mostra a medição feita por Maria em uma máquina virtual com 4 GB de memória, em duas sessões.

::: figura tipo=terminal | titulo=Medição de memória após o login em duas sessões na mesma máquina virtual
$ echo $XDG_CURRENT_DESKTOP
XFCE
$ free -h
               total       usada       livre    compart.  buff/cache  disponível
Mem.:          3,8Gi       690Mi       2,3Gi        34Mi       1,0Gi       3,1Gi
Swap:          2,0Gi          0B       2,0Gi

$ echo $XDG_CURRENT_DESKTOP
GNOME
$ free -h
               total       usada       livre    compart.  buff/cache  disponível
Mem.:          3,8Gi       1,4Gi       1,2Gi        61Mi       1,4Gi       2,4Gi
Swap:          2,0Gi          0B       2,0Gi
:::

Os números da figura são ilustrativos e valem apenas para aquela máquina, com aquela distribuição e naquela versão; os seus serão diferentes. O que importa é o raciocínio: na sessão mais leve, sobram cerca de 700 Mi a mais para os aplicativos. Em um computador com 16 GB, essa diferença é irrelevante. Em um com 4 GB, equivale a várias abas de navegador. Em um com 2 GB, pode ser a diferença entre usar e não usar a máquina.

### O monitor do sistema

Todo ambiente tem um monitor gráfico. No Xfce, o **Gerenciador de tarefas** mostra a lista de processos com o consumo de processador e de memória de cada um, além de gráficos gerais; clicar no título de uma coluna ordena a lista por ela. Ordenando por memória, você descobre em segundos quem são os maiores consumidores.

::: exemplo Descobrindo o verdadeiro vilão
O notebook de Jorge, com 4 GB de memória e Xfce, ficou lento no meio da tarde. Antes de culpar o ambiente, ele abre o Gerenciador de tarefas e ordena os processos por memória. No topo da lista aparecem mais de uma dezena de processos do navegador, que somados passam de 2 Gi; os componentes do Xfce, juntos, não chegam a 300 Mi. No terminal, o `free -h` confirma: coluna disponível com 180 Mi e área de troca com 900 Mi em uso.

O diagnóstico é claro: o problema são as 23 abas abertas, três delas com vídeo. Jorge fecha as abas que não está usando, e a memória disponível sobe para 1,6 Gi. Nenhuma troca de ambiente teria resolvido esse caso; o que resolveu foi medir e mudar um hábito.
:::

A noção de processo, o significado de cada coluna e as ferramentas de linha de comando para acompanhar e encerrar processos serão estudados no Módulo 8. Por ora, basta usar o monitor como instrumento de medição.

## Revitalizando um computador antigo

### Primeiro, o diagnóstico

Antes de instalar qualquer coisa, descubra o que a máquina tem. Os comandos de inventário que você aprendeu no Módulo 3 (`lscpu`, `free -h`, `lsblk`) podem ser executados a partir de um pendrive em modo *live*, sem tocar no disco. Três perguntas decidem o destino do equipamento:

- **O processador é de 64 bits?** A arquitetura de 32 bits está sendo abandonada pelas grandes distribuições. O Debian 13, por exemplo, não oferece mais instalador nem kernel oficial para a arquitetura i386, e suas notas de lançamento recomendam reinstalar esses sistemas como amd64, quando o processador permite, ou aposentar o hardware [@m4_debian13notes]. No resultado do `lscpu`, procure a linha de modos de operação: se constar 64 bits, a máquina aceita um sistema atual.
- **Quanta memória há, e é possível ampliar?** Verifique o total e se a placa aceita mais um pente. Memória usada para computadores antigos costuma ser barata.
- **O disco é mecânico ou de estado sólido?** No resultado do comando `lsblk -d -o NAME,SIZE,ROTA`, o valor 1 na coluna ROTA indica disco mecânico (rotativo); 0 indica SSD.

### As melhorias de hardware que compensam

Duas intervenções de baixo custo costumam transformar uma máquina antiga, e convém considerá-las antes de qualquer ajuste de software:

- **Trocar o disco mecânico por um SSD.** É, de longe, a melhoria de maior impacto percebido: o tempo de inicialização e de abertura de programas cai drasticamente, e o uso eventual da área de troca deixa de paralisar o sistema.
- **Aumentar a memória RAM.** A web atual é exigente; com pouca memória, o navegador sozinho esgota a máquina.

Limpar a poeira interna, verificar a ventilação e, em notebooks, avaliar o estado da bateria completam a revisão. Se o orçamento não permite nenhuma melhoria, o plano de software a seguir ainda ajuda, mas com expectativas mais modestas.

### As escolhas de software

Com o hardware conhecido, monte a pilha de software de baixo para cima:

1. **Distribuição.** Prefira uma com suporte vigente e atualizações de segurança (critérios do Módulo 2). Sistema leve e desatualizado não é solução; é outro problema.
2. **Ambiente.** Xfce ou LXQt para máquinas com pouca memória; MATE como opção intermediária.
3. **Ajustes do ambiente.** Compositor desligado em placas de vídeo fracas, lista de início automático enxuta, sessão sem restauração de programas, poucos itens no painel.
4. **Aplicativos.** Escolhas mais econômicas para as tarefas do dia a dia.
5. **Área de troca.** Configuração adequada de *swap* e, quando fizer sentido, zram.

Sobre os **aplicativos**, a regra é combinar ambiente leve com programas leves. Os acessórios do próprio Xfce (Mousepad para texto simples, Ristretto para imagens) abrem instantaneamente. O LibreOffice funciona em máquinas modestas, embora demore mais a abrir; para textos e planilhas simples existem alternativas menores nos repositórios, como o AbiWord e o Gnumeric. O ponto mais delicado é o **navegador**: não há navegador moderno realmente leve, porque o peso está nas páginas. O que funciona é disciplina de uso: poucas abas abertas, poucos complementos instalados, um bloqueador de anúncios (que reduz o conteúdo carregado) e preferência por versões simples dos serviços quando existirem.

::: saiba Área de troca e zram
A **área de troca** (*swap*), que você definiu na instalação (Módulo 3), é a válvula de segurança da memória: quando a RAM se esgota, o kernel move para o disco as páginas menos usadas. Em disco mecânico, isso é lento, mas evita que programas sejam encerrados à força. O **zram** é um recurso do kernel que cria um dispositivo de blocos dentro da própria RAM, com compressão; usado como área de troca, ele guarda as páginas comprimidas na memória em vez de escrevê-las no disco, trocando um pouco de processador por mais espaço útil [@m4_zram]. Em máquinas com pouca memória e disco lento, costuma melhorar a resposta do sistema. Algumas distribuições o ativam de fábrica; em outras, ele é habilitado com a instalação de um pacote específico. Trate-o como ajuste a experimentar depois que o básico estiver resolvido, medindo antes e depois com `free -h` e com o comando `swapon --show`, que lista as áreas de troca ativas.
:::

A figura a seguir resume o processo de revitalização como um ciclo, porque raramente se acerta de primeira: mede-se, ajusta-se e mede-se de novo.

::: figura tipo=ciclo | titulo=Ciclo de revitalização de um computador antigo
Diagnosticar: inventário de processador, memória e disco
Melhorar hardware: SSD e memória, se possível
Instalar: distribuição atual com ambiente leve
Ajustar: compositor, inicialização e aplicativos
Medir: memória disponível em uso real
Decidir: manter, reajustar ou redestinar
:::

### Expectativas realistas

Honestidade é parte do trabalho técnico. Um computador antigo revitalizado serve muito bem para edição de textos e planilhas, e-mail, navegação moderada, aulas a distância, atendimento em balcão, consulta a sistemas pela web e estudo de Linux. Ele não se tornará adequado para edição de vídeo, jogos recentes ou dezenas de abas com aplicações web pesadas. Quando nem um ambiente leve torna o uso de desktop viável, a máquina ainda pode ter outros destinos úteis, sem interface gráfica: pequeno servidor de arquivos para a casa ou o escritório, servidor de impressão, máquina de laboratório para treinar administração pelo terminal. São usos que você terá condições de montar ao longo dos próximos módulos.

## Laboratório escolar com máquinas modestas

Montar e manter um laboratório é diferente de cuidar de um computador pessoal. São muitas máquinas, muitos usuários, pouca equipe e, quase sempre, equipamentos de gerações diferentes. Os ambientes leves ajudam, mas o sucesso depende mais de organização do que de tecnologia. Os princípios a seguir condensam a experiência descrita nos manuais de administração para ambientes com vários computadores: padronizar, documentar e automatizar o que se repete [@nemeth2018].

### Padronização

Escolha **uma** distribuição, **uma** versão e **um** ambiente para todas as máquinas, dimensionando pela mais fraca do lote. Se o laboratório tem dez máquinas com 4 GB e dez com 8 GB, um ambiente leve em todas dá ao professor uma sala em que todas as telas são iguais, o que vale mais que aproveitar ao máximo as máquinas melhores. Padronize também o arranjo do painel, os aplicativos fixados, o papel de parede e o navegador com sua página inicial.

No Xfce, isso é facilitado por dois recursos que você já conhece: os perfis de painel, que exportam o arranjo para um arquivo e permitem importá-lo nas demais máquinas, e o `xfconf-query`, que aplica ajustes por comando. O projeto documenta ainda um modo quiosque, que permite ao administrador restringir alterações em partes da configuração [@xfce_docs]. Em laboratórios, impedir que o painel seja desmontado por curiosidade poupa muitas horas de suporte.

### Contas de usuário

Há três modelos comuns, cada um com vantagens e custos:

- **Conta única de aluno por máquina**, sem direitos de administrador. É o mais simples; os arquivos de uma turma ficam visíveis para a seguinte, e por isso se orienta o uso de pendrive ou de armazenamento na nuvem da escola para guardar trabalhos.
- **Conta de convidado ou perfil restaurado.** A cada login, ou periodicamente, o perfil do aluno volta ao estado padrão. Elimina a bagunça acumulada e protege a privacidade entre turmas.
- **Contas individuais.** Cada aluno tem a sua. É o melhor para a privacidade e para trabalhos de longo prazo, mas exige administração de usuários em todas as máquinas ou um servidor central de autenticação, o que foge ao escopo deste curso.

Em qualquer modelo, a conta de administrador deve ser separada, com senha conhecida apenas pela equipe responsável. Criação de usuários, grupos e o diretório de modelo que define o perfil inicial de novas contas são assuntos do Módulo 6.

::: exemplo Um padrão para o laboratório do 9º ano
O professor Marcelo cuida de dezoito computadores doados à escola. Ele prepara uma máquina-modelo com Xfce: um painel inferior com menu Whisker, navegador, gerenciador de arquivos e suíte de escritório fixados; compositor desligado; nenhuma restauração de sessão; papel de parede com o nome da escola. Salva o arranjo com o utilitário de perfis do painel e copia o arquivo para um pendrive.

Em cada uma das outras máquinas, entra com a conta `aluno`, importa o perfil do painel e executa três comandos `xfconf-query` que anotou em um arquivo de texto. Leva cerca de cinco minutos por computador. Em um caderno, registra a data, a versão do sistema e o que foi configurado. Quando, meses depois, uma máquina aparece com o painel desmontado, a correção leva um minuto: importar o perfil outra vez.
:::

### Manutenção e uso pedagógico

Três rotinas mantêm um laboratório saudável: **atualizações** aplicadas em todas as máquinas em dia combinado, e não no meio de uma aula (o procedimento está no Módulo 7); **inventário e registro** do que foi instalado e alterado em cada máquina, ainda que em uma planilha simples; e uma **máquina reserva ou imagem de referência** a partir da qual um computador com defeito possa ser refeito rapidamente, usando as técnicas de cópia e clonagem que você começou a ver no Módulo 3.

Do lado pedagógico, os repositórios das distribuições trazem bons programas educativos livres, como a coleção de atividades GCompris, para os anos iniciais, e aplicativos de matemática, geografia, idiomas e digitação; o Ubuntu tem inclusive um sabor oficial voltado à educação. Vale lembrar que, quando o laboratório armazena dados de alunos (listas de nomes, trabalhos, fotografias), a escola está tratando dados pessoais, muitos deles de crianças e adolescentes, aos quais a Lei Geral de Proteção de Dados Pessoais dedica regras específicas de proteção [@brasil2018]. Perfis restaurados e orientação para não deixar arquivos pessoais nas máquinas são, também, medidas de proteção de dados.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** usar e personalizar o Xfce e medir comparativamente o consumo de memória de dois ambientes. Tempo estimado: 1 hora e 30 minutos. Use a máquina virtual em que você instalou um segundo ambiente na Aula 1 (com Xfce e outro ambiente) ou o Xubuntu em modo *live* para as etapas de uso.

1. Reinicie a máquina virtual, entre na sessão Xfce, aguarde três minutos e execute `echo $XDG_SESSION_TYPE` e `free -h`. Anote os valores de memória usada e disponível.
2. Abra o Gerenciador de tarefas (pelo menu ou com o comando `xfce4-taskmanager`), ordene por memória e anote os cinco maiores processos. Identifique entre eles os componentes do Xfce estudados nesta aula.
3. Salve a disposição atual do painel com o utilitário de perfis do painel (instale `xfce4-panel-profiles` se necessário).
4. Personalize o painel: adicione um lançador para o editor de texto, um monitor de carga do sistema e o alternador de áreas de trabalho; mova o relógio; altere o tamanho da linha.
5. Abra as propriedades do menu Whisker e altere o ícone e a posição do campo de pesquisa. Adicione três aplicativos aos favoritos.
6. No Thunar, crie a pasta `teste-renomear` em Documentos e, dentro dela, dez arquivos vazios (botão direito, Criar documento, Arquivo vazio, ou copie e cole um mesmo arquivo várias vezes). Selecione todos, pressione `F2` e renomeie-os em massa para `aula4-01` a `aula4-10`, mantendo a extensão.
7. No gerenciador de configurações: troque o estilo em Aparência e o tema das bordas em Gerenciador de janelas; em Teclado, crie um atalho de aplicativo que abra o Thunar com `Super+E`, se ainda não existir.
8. Desligue o compositor em Ajustes do gerenciador de janelas, arraste uma janela pela tela e observe. Confira o valor com `xfconf-query -c xfwm4 -p /general/use_compositing`. Religue o compositor pelo comando, usando `-s true`.
9. Encerre o painel de propósito: pressione `Alt+F2`, execute `xfce4-panel -q` e observe a tela. Traga-o de volta com `Alt+F2` e o comando `xfce4-panel`.
10. Restaure a disposição original do painel a partir do perfil salvo no passo 3.
11. Reinicie a máquina virtual, entre no outro ambiente instalado, aguarde três minutos e repita o passo 1.
12. Monte uma tabela com as duas medições (ambiente, memória usada, memória disponível) e calcule a diferença. Em seguida, em cada ambiente, abra o navegador com cinco abas de sites de notícias e meça de novo.
13. Escreva uma conclusão de dez linhas: qual foi a diferença entre os ambientes em repouso? Quanto o navegador acrescentou? Em uma máquina real com 4 GB de memória, o que pesaria mais na experiência de uso?

### Exercícios de fixação

**Questão 1.** Cite três decisões de projeto que fazem um ambiente de desktop consumir menos recursos e duas funcionalidades que costumam ser sacrificadas em troca.

**Questão 2.** Na saída do comando `free -h`, a coluna que melhor indica quanta memória pode ser entregue a novos programas sem uso da área de troca é:
a) total.
b) usada.
c) livre.
d) buff/cache.
e) disponível.

**Questão 3.** Explique o que significa dizer que o Xfce é modular e dê um exemplo de situação em que essa característica ajuda o usuário a resolver um problema.

**Questão 4.** Associe corretamente o ambiente ao seu gerenciador de arquivos.
a) Xfce e Caja; MATE e Thunar.
b) Xfce e Thunar; MATE e Caja; Cinnamon e Nemo.
c) LXQt e Nemo; Cinnamon e PCManFM-Qt.
d) Xfce e Dolphin; LXQt e Nautilus.
e) MATE e Nemo; Cinnamon e Caja.

**Questão 5.** Um colega afirma: "instalei o Cinnamon no computador antigo da minha avó porque ele é o mais leve". Comente a afirmação com base no que foi estudado.

**Questão 6.** Sobre os gerenciadores de janelas em mosaico, é correto afirmar que:
a) são ambientes de desktop completos, com central de configurações e gerenciador de arquivos.
b) organizam as janelas automaticamente sem sobreposição e são operados principalmente pelo teclado.
c) exigem mais memória que o GNOME e o Plasma.
d) são a opção mais indicada para iniciantes.
e) funcionam apenas em telas sensíveis ao toque.

**Questão 7.** Descreva o procedimento correto para comparar o consumo de memória de dois ambientes de desktop na mesma máquina e explique por que cada cuidado é necessário.

**Questão 8.** Você recebeu um computador de mesa antigo, com processador de 64 bits, 4 GB de memória e disco mecânico, para uso de recepção em uma pequena clínica (sistema pela web, e-mail e textos). Proponha um plano de revitalização em cinco passos, indicando o que faria no hardware e no software.

### Pesquisa complementar orientada

1. Na documentação oficial do Xfce (docs.xfce.org), consulte as páginas do painel e do Thunar. Produza um guia de uma página com cinco recursos que não foram apresentados nesta aula, explicando para que serve cada um.
2. Nas notas de lançamento da versão estável vigente do Debian, localize o que é dito sobre as arquiteturas suportadas, em especial a de 32 bits. Escreva um parágrafo explicando as consequências para quem possui um computador muito antigo.
3. Na documentação do kernel Linux, leia a introdução da página sobre o zram e, na documentação da sua distribuição, verifique se ele é ativado por padrão. Registre o que encontrou e como o recurso poderia ser habilitado, sem necessariamente fazê-lo.

## Resumo da aula

Ambientes leves economizam memória, processador e placa de vídeo por decisões de projeto: menos serviços em segundo plano, componentes modulares, efeitos opcionais e aplicativos acessórios enxutos. Em troca, oferecem menos integração e novidades mais lentas. O Xfce é o principal representante da categoria: baseado em GTK, formado por componentes independentes, com interface clássica de painel e menu e grande capacidade de ajuste.

Você aprendeu a usar o painel e seus itens, o menu Whisker, o gerenciador de arquivos Thunar, com sua renomeação em massa e suas ações personalizadas, e o gerenciador de configurações; viu onde ficam os atalhos, como ligar e desligar o compositor e como consultar e alterar configurações com `xfconf-query`. Conheceu também o LXQt, o MATE e o Cinnamon, este último tradicional mas não propriamente leve, e situou os gerenciadores de janelas em mosaico.

Na parte de método, aprendeu a ler a saída do `free -h`, a comparar ambientes em condições iguais e a usar o monitor do sistema para encontrar os maiores consumidores. Com isso, montamos um roteiro de revitalização de computadores antigos e discutimos a organização de um laboratório com máquinas modestas.

- Leveza é opção de projeto, com ganhos e perdas; não é sinônimo de ambiente inferior.
- O Xfce é modular: painel, área de trabalho e gerenciador de janelas são programas separados e podem ser reiniciados individualmente.
- Salve o perfil do painel antes de experimentar; restaure-o quando algo sair errado.
- Thunar renomeia arquivos em massa com pré-visualização e aceita ações personalizadas.
- LXQt é a opção leve em Qt; MATE continua o GNOME 2; Cinnamon é tradicional, mas depende de composição acelerada.
- Em `free -h`, a coluna que importa é a de memória disponível; *cache* não é memória perdida.
- Compare ambientes sempre na mesma máquina, após reiniciar e aguardar alguns minutos.
- Na revitalização, SSD e memória são as melhorias de maior impacto; o navegador é o maior consumidor.
- Em laboratórios, padronização, registro e contas bem planejadas valem mais que qualquer ajuste fino.

## Estudo de caso

Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de estabelecimentos são inventados.

**Contexto.** A Lan House e Papelaria Ponto Certo funciona há doze anos em um bairro de Belém. O proprietário, seu Raimundo, mantém oito computadores para clientes, usados para imprimir boletos e documentos, acessar serviços do governo, fazer inscrições em concursos e, por estudantes da vizinhança, para trabalhos escolares. As máquinas são de 64 bits, têm 4 GB de memória e discos mecânicos, e rodavam uma versão antiga de um sistema proprietário que deixou de receber atualizações de segurança. A sobrinha dele, Tainá, estudante de um curso técnico, propôs migrar as máquinas para Linux.

**Problema.** Seu Raimundo tem três preocupações. A primeira é financeira: não há dinheiro para trocar os computadores, e ele ouviu que seria preciso comprar máquinas novas. A segunda é operacional: os clientes têm pouca familiaridade com informática, e ele não quer passar o dia explicando onde fica cada coisa. A terceira é de privacidade: é comum encontrar, nas máquinas, documentos esquecidos por clientes anteriores, como comprovantes, currículos e cópias de documentos de identidade, e sessões de e-mail deixadas abertas no navegador. Tainá fez uma primeira tentativa instalando, em uma das máquinas, uma distribuição com o ambiente gráfico padrão. O resultado desanimou o tio: o sistema levava minutos para iniciar e ficava lento ao abrir o navegador e o leitor de PDF ao mesmo tempo.

**Análise.** Tainá decidiu trabalhar com medições. Na máquina de teste, verificou com `free -h` que, após o login, restava pouca memória disponível, e que com o navegador aberto a área de troca entrava em uso; com o disco mecânico, cada uso da área de troca congelava a tela por segundos. Com `lsblk`, confirmou o tipo de disco. Em seguida, instalou o Xfce na mesma máquina e repetiu as medições nas mesmas condições: a memória disponível após o login aumentou de forma apreciável, e o uso típico de um cliente (navegador com duas ou três abas e um PDF) passou a caber na RAM.

Ela então montou uma proposta em etapas, com custos. Etapa um, sem gasto: Xfce em todas as máquinas, compositor desligado, painel inferior com menu e quatro lançadores grandes (navegador, arquivos, editor de texto e impressão), perfil do painel salvo para restauração rápida. Etapa dois, com gasto pequeno: SSD nas duas máquinas mais usadas, para avaliar o ganho antes de investir nas demais. Etapa três, de organização: uma conta de cliente sem direitos de administrador, com o perfil restaurado ao estado padrão a cada troca de cliente ou, no mínimo, no fim do dia, navegador configurado para não guardar histórico nem senhas, e um aviso impresso ao lado de cada monitor lembrando de sair das contas e de não deixar arquivos na máquina. Tainá também considerou o LXQt, que nas suas medições consumiu ainda menos memória, mas concluiu que a diferença era pequena diante da familiaridade que ela própria tinha com o Xfce para dar suporte ao tio.

**Questões para reflexão**

1. Por que a primeira tentativa de Tainá fracassou, e que evidências ela reuniu para explicar o fracasso ao tio sem recorrer a opiniões?
2. A proposta separa medidas sem custo, de baixo custo e de organização. Que vantagens há em apresentar o plano dessa forma a um pequeno empresário?
3. Tainá preferiu o Xfce ao LXQt mesmo tendo medido consumo menor no segundo. Esse critério de decisão é legítimo? Que outros fatores, além do consumo de memória, pesam na escolha de um ambiente para um negócio?
4. Quais das medidas propostas respondem diretamente ao problema dos documentos e sessões esquecidos pelos clientes? Que relação elas têm com a proteção de dados pessoais?
5. Se, depois de tudo, uma das oito máquinas continuar inadequada para atender clientes, que outros usos seu Raimundo poderia dar a ela dentro do próprio negócio?
