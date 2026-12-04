# O que é uma distribuição Linux

## Objetivos de aprendizagem

- Explicar o que é uma distribuição Linux e diferenciar kernel, sistema operacional e distribuição.
- Identificar os componentes que formam uma distribuição: kernel, ferramentas GNU, sistema de inicialização, gerenciador de pacotes, repositórios, ambiente gráfico e instalador.
- Reconhecer as principais famílias de distribuições e o que cada família herda da distribuição de origem.
- Comparar os modelos de lançamento de versão fixa, LTS e *rolling release*, relacionando cada um a um tipo de uso.
- Interpretar informações de ciclo de vida, suporte e arquitetura antes de adotar uma distribuição.
- Distinguir o que é comum a praticamente todas as distribuições daquilo que muda de uma para outra.

## Introdução

No Módulo 1 você conheceu a história que levou ao sistema que hoje chamamos de Linux: o Projeto GNU construiu as ferramentas, Linus Torvalds escreveu o kernel e a soma das duas coisas resultou em um sistema operacional completo e livre. Ficou no ar, porém, uma pergunta muito prática, que quase todo iniciante faz na primeira semana de estudo: "se o Linux é um só, por que, quando procuro como instalar, aparecem Ubuntu, Debian, Fedora, Mint e dezenas de outros nomes?". Esta aula existe para responder a essa pergunta com calma.

Pense em uma feijoada. Feijão-preto, carnes, temperos, arroz, couve e laranja são os ingredientes; mas ninguém come "ingredientes". Alguém precisa escolher as carnes, decidir o ponto do tempero, cozinhar na ordem certa, montar o prato e servir. Dois restaurantes que partem dos mesmos ingredientes entregam feijoadas diferentes, cada uma ao gosto de um público. Com o software livre acontece algo parecido: o kernel Linux, as ferramentas GNU, os ambientes gráficos e milhares de programas existem como projetos separados, publicados cada um em seu próprio endereço na internet. Uma **distribuição** é o trabalho de reunir tudo isso, testar a combinação, empacotar, colocar um instalador na frente e manter o conjunto atualizado.

Se você usa um celular Android, já convive com a mesma lógica sem perceber. O Android de um fabricante não é igual ao de outro: mudam a aparência, os aplicativos que vêm instalados e o prazo durante o qual o aparelho recebe atualizações, embora a base seja a mesma. No mundo dos computadores, essa variedade é ainda maior, porque as licenças livres permitem que qualquer pessoa ou organização monte a sua própria combinação.

Ao longo das próximas páginas vamos abrir uma distribuição como quem abre o capô de um carro: ver quais são as peças, quem as fabrica e o que o "montador" acrescenta. Depois vamos organizar o aparente caos em famílias, entender os modelos de lançamento e aprender a ler duas informações que evitam muita dor de cabeça: até quando uma versão recebe correções e em quais processadores ela funciona. Você ainda não precisa ter o Linux instalado para acompanhar esta aula; a instalação é assunto do Módulo 3. Os comandos que aparecem aqui servem para você reconhecer as saídas quando chegar a hora — e, se já tiver acesso a uma máquina com Linux, pode experimentá-los desde já, pois nenhum deles altera o sistema.

## Do kernel ao sistema completo

### Kernel não é sistema operacional, e sistema operacional não é distribuição

Três palavras costumam ser usadas como se fossem sinônimas, e a confusão entre elas atrapalha o estudo. Vale separá-las logo no início.

O **kernel** (ou núcleo) é o programa que conversa diretamente com o hardware. É ele que decide qual processo usa o processador a cada instante, distribui a memória, controla discos, placas de rede e demais dispositivos, e oferece aos outros programas um conjunto de serviços padronizados para que eles não precisem conhecer os detalhes de cada equipamento [@tanenbaum2016]. Linux, em sentido estrito, é o nome desse núcleo. Sozinho, ele não faz nada que um usuário reconheça como "usar o computador": não tem janela, não tem comando para listar arquivos, não tem navegador.

O **sistema operacional**, no sentido que interessa a quem usa a máquina, é o kernel somado ao conjunto de programas básicos que tornam o computador utilizável: o interpretador de comandos, as ferramentas para manipular arquivos, as bibliotecas das quais os demais programas dependem, os utilitários de administração. No caso que estudamos, a maior parte desses programas básicos veio do Projeto GNU, e é por isso que a Free Software Foundation defende o nome GNU/Linux para o sistema completo [@stallman_gnulinux]. Você viu essa discussão no Módulo 1; aqui basta guardar a ideia de que o kernel é uma peça, e não o todo.

A **distribuição** é o sistema operacional entregue como produto pronto: kernel, programas básicos e mais uma grande seleção de aplicativos, tudo compilado, organizado em pacotes, acompanhado de um instalador, de uma política de atualizações e de uma comunidade ou empresa responsável. [@!negus2020] descreve as distribuições justamente como esse trabalho de integração que transforma componentes dispersos em um sistema instalável e sustentável ao longo do tempo. Debian, Ubuntu, Fedora, openSUSE e Arch Linux são distribuições; todas usam o kernel Linux, mas cada uma toma decisões próprias sobre o que acompanha o kernel e sobre como o conjunto é mantido.

A figura a seguir mostra essas camadas empilhadas, do hardware até aquilo que o usuário enxerga.

::: figura tipo=camadas | titulo=Camadas de uma distribuição Linux, do usuário ao hardware
Aplicativos: navegador, suíte de escritório, editores, jogos
Ambiente gráfico: área de trabalho, janelas, menus e tela de login
Gerenciador de pacotes e repositórios: instala, atualiza e remove programas
Shell, ferramentas GNU e bibliotecas: comandos básicos e a biblioteca C
Sistema de inicialização: liga os serviços na ordem certa
Kernel Linux: processos, memória, arquivos e dispositivos
Hardware: processador, memória, discos, rede e periféricos
:::

Repare que a camada dos aplicativos e a do ambiente gráfico são as mais visíveis, mas são também as mais fáceis de trocar. É perfeitamente possível ter duas máquinas com a mesma distribuição e aparências completamente diferentes, assim como duas distribuições distintas com a mesma aparência. Guardar isso evita um erro comum de iniciante: julgar uma distribuição apenas pela captura de tela.

### O que o trabalho de uma distribuição acrescenta

Se todos os componentes são livres e estão disponíveis na internet, alguém poderia montar o próprio sistema do zero, baixando o código-fonte do kernel, compilando, depois compilando o compilador, as bibliotecas, o shell e assim por diante. Isso é possível — existe até um projeto educacional dedicado a ensinar esse caminho —, mas consome dias de trabalho e exige conhecimento que só se adquire depois de muita prática. A distribuição poupa esse esforço e, mais importante, assume tarefas que continuam existindo depois da instalação:

- **Seleção**: entre vários programas que fazem a mesma coisa, escolher quais entram por padrão e quais ficam disponíveis como opção.
- **Compilação e empacotamento**: transformar o código-fonte de cada projeto em pacotes prontos para instalar, no formato da distribuição.
- **Integração**: garantir que as versões escolhidas funcionem juntas, que os menus encontrem os programas, que os serviços iniciem na ordem certa.
- **Controle de qualidade**: testar o conjunto antes de liberar uma versão e corrigir incompatibilidades.
- **Segurança**: acompanhar as falhas descobertas em cada componente e publicar correções para os usuários durante o período de suporte.
- **Infraestrutura**: manter servidores de download, espelhos, sistema de relato de falhas, documentação e canais de atendimento.
- **Identidade e regras**: definir o que pode entrar na distribuição (por exemplo, apenas software livre ou também drivers proprietários), quem decide e como se resolve um conflito.

[@!hertzog2022] dedicam os primeiros capítulos de seu manual a mostrar como, no Debian, cada uma dessas tarefas é responsabilidade de pessoas e equipes identificadas, com regras públicas. A lição vale para qualquer distribuição séria: por trás do arquivo que você baixa existe uma organização, e conhecer essa organização ajuda a prever se o sistema continuará recebendo cuidados daqui a alguns anos.

::: saiba A sigla "distro"
No dia a dia, em fóruns e vídeos, você vai encontrar a forma abreviada *distro*. É apenas um apelido para distribuição. Também é comum ouvir "sabor" (*flavor* ou *flavour*) para variações oficiais de uma mesma distribuição, que mudam principalmente o ambiente gráfico, e "derivada" para uma distribuição construída a partir de outra. Veremos exemplos de cada caso nas próximas aulas.
:::

## Os componentes de uma distribuição

Vamos agora examinar as peças uma a uma. Para cada componente, procure entender três coisas: o que ele faz, quem o desenvolve e que tipo de decisão a distribuição toma em relação a ele.

### O kernel

O kernel Linux é desenvolvido por uma comunidade mundial coordenada por Linus Torvalds, e suas versões oficiais são publicadas no endereço do projeto. Ali as versões são classificadas em categorias: a linha principal em desenvolvimento, as versões estáveis mais recentes e as chamadas versões de longo prazo, que recebem correções por vários anos [@kernel_org]. Nenhuma distribuição usa o kernel exatamente como sai dali. Cada uma escolhe uma versão, define quais recursos e drivers serão compilados, aplica as próprias correções e passa a mantê-la durante o ciclo de vida do produto.

Essa escolha tem consequências práticas. Uma distribuição que privilegia estabilidade adota um kernel de longo prazo e fica com ele por anos, recebendo apenas correções; uma distribuição que privilegia novidade troca de kernel com frequência. Hardware lançado há poucos meses costuma funcionar melhor em kernels recentes, porque os drivers chegam primeiro às versões novas. Já um servidor que precisa se comportar do mesmo modo por muito tempo se beneficia de um kernel que muda pouco.

Para saber qual kernel está em uso em uma máquina, usa-se o comando `uname` com a opção `-r` (de *release*):

```
$ uname -r
6.12.48+deb13-amd64
```

Na saída acima, típica de um Debian 13, os primeiros números identificam a versão do kernel de origem, e o restante é a marca que a distribuição acrescenta para indicar a sua própria compilação e a arquitetura. Em um Ubuntu ou em um Fedora o formato do sufixo é outro, mas a lógica é a mesma. Um erro comum é comparar distribuições apenas por esse número: como cada distribuição leva correções de versões novas para o kernel que mantém, um número menor não significa, por si só, um sistema menos seguro.

### Ferramentas GNU, shell e bibliotecas

Logo acima do kernel está o conjunto de programas que dá ao sistema o seu jeito de Unix. Fazem parte dele o shell, que interpreta os comandos digitados; os utilitários básicos para copiar, mover, listar e examinar arquivos; as ferramentas de texto; o compilador; e a biblioteca C, peça da qual praticamente todo programa depende para pedir serviços ao kernel. Na maioria das distribuições esses componentes vêm do Projeto GNU: o shell Bash, o pacote de utilitários básicos conhecido como Coreutils e a biblioteca C conhecida como glibc.

É graças a esse conjunto comum que um comando aprendido em uma distribuição funciona nas demais. Quando você estudar, no Módulo 5, os comandos de navegação e manipulação de arquivos, estará aprendendo ferramentas que existem igualmente no Debian, no Fedora ou no Arch. [@!shotts2019] organiza todo o seu livro sobre a linha de comando sem se prender a uma distribuição específica exatamente por esse motivo.

Há exceções que confirmam a regra. Algumas distribuições voltadas a sistemas muito pequenos substituem as ferramentas GNU por um único programa compacto que imita os comandos básicos e trocam a glibc por uma biblioteca C mais enxuta. O resultado ocupa pouquíssimo espaço, mas alguns programas feitos pensando na glibc podem não funcionar sem ajustes. Voltaremos a esse caso na Aula 4, ao tratar de distribuições para contêineres.

### O sistema de inicialização

Quando o computador é ligado, o kernel é carregado na memória e, assim que termina de reconhecer o hardware, entrega o controle ao primeiro programa do sistema, que recebe o número de processo 1. Esse programa é o **sistema de inicialização** (em inglês, *init*). Cabe a ele montar os sistemas de arquivos, iniciar os serviços — rede, registro de eventos, impressão, tela de login — na ordem correta e, depois, supervisioná-los enquanto a máquina estiver ligada [@ward2021].

A grande maioria das distribuições atuais, incluindo Debian, Ubuntu, Fedora, a família Red Hat, openSUSE e Arch, adota o **systemd**, um conjunto de programas que cuida da inicialização, dos serviços e de várias outras funções do sistema [@systemd_docs]. Algumas distribuições preferem alternativas mais simples, por convicção técnica ou por buscarem um sistema menor. Para o usuário comum a diferença é invisível; para quem administra, ela determina quais comandos são usados para iniciar, parar e habilitar serviços. Você aprenderá a usar o `systemctl`, comando de controle do systemd, no Módulo 8.

Para descobrir qual programa ocupa o papel de processo número 1, pode-se perguntar ao sistema:

```
$ ps -p 1 -o comm=
systemd
```

O comando `ps` lista processos; a opção `-p 1` seleciona o processo de número 1, e `-o comm=` pede que seja mostrado apenas o nome do programa, sem cabeçalho. A resposta `systemd` confirma o sistema de inicialização em uso.

### Gerenciador de pacotes e repositórios

Este é o componente que mais diferencia as distribuições entre si e, ao mesmo tempo, o que mais diferencia o Linux da experiência que você talvez tenha com o Windows. Em vez de procurar cada programa no site do fabricante, baixar um instalador e executar, no Linux a própria distribuição mantém grandes depósitos de programas já preparados, chamados **repositórios**. Cada programa é entregue na forma de um **pacote**: um arquivo que contém os arquivos do programa e uma ficha com nome, versão, descrição e a lista de outros pacotes de que ele precisa para funcionar, as chamadas dependências. O **gerenciador de pacotes** é a ferramenta que consulta os repositórios, baixa os pacotes pedidos, resolve as dependências, instala, atualiza e remove [@debian_reference].

As famílias de distribuições se distinguem, em grande parte, pelo formato de pacote e pelo gerenciador que usam. A família Debian usa pacotes `.deb` e a ferramenta APT; a família Red Hat e a família SUSE usam pacotes `.rpm`, com as ferramentas DNF e Zypper, respectivamente; o Arch Linux tem formato e ferramenta próprios, o Pacman. A ideia é sempre a mesma, e quem entende bem um gerenciador aprende outro em pouco tempo, mas os comandos não são intercambiáveis. Todo o Módulo 7 é dedicado ao APT, e lá você encontrará também um quadro de equivalência com as outras ferramentas.

O repositório é, na prática, onde mora boa parte da qualidade de uma distribuição. É dele que depende a resposta a perguntas como: o programa de que preciso está disponível? Em que versão? Quem o empacotou e quem corrige as falhas? Os pacotes são assinados digitalmente, de modo que o gerenciador consiga verificar que vieram mesmo da distribuição e não foram alterados no caminho — assunto que também será aprofundado no Módulo 7.

::: exemplo Um mesmo pedido em três famílias
Suponha que você queira instalar o editor de imagens GIMP. Em cada família, o pedido é feito com a ferramenta da casa. Os comandos abaixo exigem privilégio de administrador, por isso aparecem com o prompt `#`.

```
# apt install gimp        (Debian, Ubuntu, Linux Mint)
# dnf install gimp        (Fedora, RHEL, Rocky Linux, AlmaLinux)
# zypper install gimp     (openSUSE)
# pacman -S gimp          (Arch Linux e derivadas)
```

Observe o que é igual: você não informa endereço de site nem baixa instalador; diz apenas o nome do pacote, e a ferramenta busca no repositório da distribuição. Observe também o que muda: o nome do comando e, às vezes, o nome do pacote. Não é preciso decorar esta lista agora; ela serve para mostrar que a diferença entre famílias é mais de vocabulário do que de conceito.
:::

### Ambiente gráfico

O ambiente gráfico é o conjunto de programas que desenha a área de trabalho: painel, menus, janelas, gerenciador de arquivos, central de configurações e tela de login. Diferentemente do que ocorre em sistemas proprietários, ele não é parte fixa do sistema operacional. Existem vários ambientes desenvolvidos por projetos independentes — GNOME, KDE Plasma, Xfce, Cinnamon, MATE, LXQt, entre outros —, cada um com filosofia e consumo de recursos próprios [@gnome_help @kde_plasma @xfce_docs].

Diante dessa variedade, as distribuições adotam uma de três posturas. Algumas elegem um ambiente como padrão e concentram nele os testes, oferecendo os demais como opção. Outras publicam edições paralelas, uma para cada ambiente, com o mesmo sistema por baixo. E há as que perguntam ao usuário, durante a instalação, qual ambiente ele deseja. Em servidores, o usual é não instalar ambiente gráfico algum: o sistema é administrado por linha de comando, muitas vezes a distância, e os recursos da máquina ficam reservados para os serviços. O Módulo 4 é inteiramente dedicado aos ambientes de desktop; por ora, fixe a ideia de que distribuição e ambiente gráfico são escolhas separadas.

### Instalador e mídia de instalação

O instalador é o programa que conduz o usuário desde a mídia de instalação até o sistema gravado no disco: pergunta idioma, teclado e fuso horário, ajuda a dividir o disco, cria a conta do usuário, copia os pacotes e configura o carregador de inicialização. Cada distribuição tem o seu, com graus diferentes de simplicidade. Há instaladores com meia dúzia de telas, pensados para quem nunca instalou um sistema, e há distribuições em que a instalação é feita digitando comandos, o que dá controle total e exige conhecimento prévio [@debian_install].

Além do instalador, a distribuição define em que formatos entrega a mídia. O mais comum é a imagem ISO, um arquivo que representa o conteúdo completo de um disco e que pode ser gravado em um pendrive. Muitas distribuições oferecem imagens que funcionam em modo *live*, isto é, iniciam o sistema completo a partir do pendrive, sem tocar no disco do computador, para que se possa testar antes de instalar. A preparação da mídia, o modo *live* e o passo a passo da instalação são conteúdos do Módulo 3.

### Configurações padrão, documentação e identidade

Os últimos componentes são menos palpáveis, mas pesam muito na experiência. Cada distribuição decide com que configurações o sistema sai da caixa: se o firewall vem ativo, se o usuário criado na instalação pode administrar a máquina, quais serviços iniciam automaticamente, quais aplicativos vêm instalados, qual é o papel de parede. Decide também onde ficam certos arquivos de configuração quando o padrão permite mais de uma possibilidade — sempre dentro da estrutura geral de diretórios descrita pelo padrão FHS, que você estudará no Módulo 5 [@fhs2015].

Fazem parte do produto, ainda, a documentação oficial, a tradução para o português, os canais de suporte e o nome com suas regras de uso. Uma distribuição se apresenta ao sistema por meio de um pequeno arquivo de texto padronizado, o `/etc/os-release`, que qualquer programa ou pessoa pode consultar para saber onde está:

```
$ cat /etc/os-release
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
VERSION_ID="13"
VERSION="13 (trixie)"
VERSION_CODENAME=trixie
ID=debian
HOME_URL="https://www.debian.org/"
SUPPORT_URL="https://www.debian.org/support"
BUG_REPORT_URL="https://bugs.debian.org/"
```

O comando `cat` simplesmente exibe o conteúdo do arquivo. Cada linha traz um campo e seu valor. `PRETTY_NAME` é o nome completo, pronto para ser mostrado a pessoas; `VERSION_ID` é o número da versão; `VERSION_CODENAME` é o codinome; `ID` é o identificador curto, em minúsculas, usado por programas. As últimas linhas indicam onde obter ajuda e onde relatar falhas. Em distribuições derivadas aparece mais um campo importante, `ID_LIKE`, que informa de qual distribuição aquela é parente — voltaremos a ele ao falar de famílias.

O quadro a seguir resume os componentes vistos, com exemplos e com a pergunta que você deve se fazer sobre cada um ao avaliar uma distribuição.

::: quadro titulo=Componentes de uma distribuição Linux e o que observar em cada um
| Componente | Função | Exemplos | O que observar |
|---|---|---|---|
| Kernel | Gerencia o hardware e os processos | Linux, em versão escolhida pela distribuição | Versão e política de atualização |
| Ferramentas básicas | Shell, comandos e bibliotecas | Bash, Coreutils, glibc | Se segue o conjunto GNU usual |
| Inicialização | Liga e supervisiona os serviços | systemd, OpenRC | Qual sistema é usado |
| Pacotes | Instala e atualiza programas | APT, DNF, Zypper, Pacman | Formato e tamanho do repositório |
| Ambiente gráfico | Área de trabalho e janelas | GNOME, KDE Plasma, Xfce | Padrão e opções oferecidas |
| Instalador | Grava o sistema no disco | Gráfico ou em modo texto | Facilidade e modo *live* |
| Projeto | Regras, suporte e documentação | Comunidade, empresa ou ambas | Quem mantém e por quanto tempo |
:::

::: atencao
Não confunda a aparência com a distribuição. Vídeos e capturas de tela mostram quase sempre o ambiente gráfico e o tema escolhido, que podem ser instalados em praticamente qualquer distribuição. As características que realmente distinguem uma distribuição — repositórios, gerenciador de pacotes, ciclo de suporte e organização responsável — não aparecem em imagem alguma. Antes de escolher, leia a página oficial do projeto, e não apenas resenhas.
:::

## Por que existem tantas distribuições

### A liberdade de modificar e redistribuir, na prática

A multiplicidade de distribuições é consequência direta das liberdades do software livre que você estudou no Módulo 1. Se qualquer pessoa pode estudar, modificar e redistribuir o programa, inclusive em versão modificada [@fsf_freesw], então qualquer grupo insatisfeito com as decisões de uma distribuição pode criar outra, aproveitando todo o trabalho já feito. Em sistemas proprietários isso é juridicamente impossível; no software livre é esperado e, muitas vezes, saudável.

As motivações para criar uma distribuição costumam cair em poucas categorias:

- **Público diferente**: uma distribuição pensada para administradores experientes pode ser árida para iniciantes, e alguém resolve fazer uma versão mais amigável a partir dela.
- **Finalidade específica**: servidores, computadores antigos, laboratórios escolares, testes de segurança, placas pequenas como o Raspberry Pi ou edição de áudio e vídeo pedem seleções de programas e ajustes distintos.
- **Divergência técnica**: discordância sobre o sistema de inicialização, sobre a frequência de atualização ou sobre o formato de pacotes.
- **Divergência de princípios**: algumas distribuições aceitam drivers e programas proprietários para facilitar a vida do usuário; outras só admitem software livre.
- **Interesse comercial**: empresas constroem produtos com suporte pago sobre uma base comunitária, ou criam distribuições para acompanhar seus equipamentos e serviços.
- **Necessidade local**: governos, universidades e comunidades montam versões com idioma, programas e configurações adequados à sua realidade.

[@!raymond2001], ao descrever o modelo de desenvolvimento que apelidou de bazar, mostra como projetos abertos crescem pela soma de contribuições de gente com interesses diferentes. As distribuições são esse bazar visto de longe: muitas barracas, cada uma com sua especialidade, todas abastecidas pelos mesmos fornecedores.

### Variedade não é desordem

Para quem chega, a quantidade de nomes assusta. Há, porém, três fatos que tornam o cenário bem mais simples do que parece.

O primeiro é que a enorme maioria das distribuições deriva de um punhado de distribuições-mãe e herda delas quase tudo. Quem entende as cinco ou seis famílias principais entende o mapa inteiro. O segundo é que as distribuições não competem no sentido em que produtos proprietários competem: elas compartilham código o tempo todo. Uma correção feita no kernel beneficia todas; uma melhoria em um ambiente gráfico chega a todas as distribuições que o oferecem. O terceiro é que, para a maior parte dos usos, a escolha se resume a poucas opções bem estabelecidas. Ninguém precisa avaliar centenas de alternativas, do mesmo modo que ninguém prova todos os restaurantes da cidade antes de almoçar.

Existem custos, e é honesto reconhecê-los. A variedade dispersa esforços, obriga fabricantes de programas a testar em mais de um ambiente e confunde o iniciante. Parte da resposta da comunidade a esse problema são os padrões comuns — a hierarquia de diretórios, o arquivo `os-release`, as interfaces do kernel — e os formatos de pacotes universais, que você conhecerá no Módulo 7. [@!weber2004], estudando a organização dos projetos de código aberto, observa que a possibilidade permanente de bifurcação funciona também como mecanismo de governança: quem conduz um projeto sabe que precisa ouvir a comunidade, pois ela pode seguir outro caminho levando o código consigo.

::: exemplo Como nasce uma derivada
Imagine uma secretaria municipal de educação que queira padronizar os laboratórios de informática das escolas. Em vez de instalar uma distribuição genérica e configurar máquina por máquina, a equipe técnica parte de uma distribuição consolidada, acrescenta os programas educacionais usados pelos professores, define o idioma português do Brasil, o teclado ABNT2 e o papel de parede da rede, bloqueia configurações que os alunos não devem alterar e gera uma nova imagem de instalação. Tecnicamente, nasceu uma distribuição derivada. Ela continua usando os repositórios da distribuição de origem para receber atualizações de segurança; o trabalho da secretaria se concentra apenas naquilo que é próprio da rede. Esse é o padrão de boa parte das derivadas: pouco código novo e muita seleção e configuração.
:::

### Bifurcação, derivada e remasterização

Três termos aparecem nas discussões sobre o tema e convém distingui-los. Uma **bifurcação** (*fork*) ocorre quando um grupo copia o código de um projeto e passa a desenvolvê-lo de forma independente, sem mais acompanhar o original. Uma **derivada** mantém o vínculo: aproveita continuamente os pacotes da distribuição de origem e acrescenta ou substitui apenas uma parte. Uma **remasterização** é o caso mais simples: a mesma distribuição, com outra seleção de programas e outra aparência, sem repositório próprio.

A distinção importa por causa da sustentabilidade. Uma derivada pequena, que apenas personaliza, depende inteiramente da distribuição-mãe para as correções de segurança; se a equipe que a mantém desaparecer, o usuário perde pouca coisa e pode migrar para a origem. Já uma derivada que substitui muitos pacotes por versões próprias assume para si a responsabilidade de mantê-los. Ao avaliar uma distribuição pouco conhecida, pergunte sempre: de onde vêm as atualizações de segurança e quantas pessoas cuidam do que é exclusivo dela?

## Famílias de distribuições

### A ideia de parentesco

Dizemos que duas distribuições pertencem à mesma **família** quando uma foi construída a partir da outra, ou quando ambas descendem de uma origem comum, e por isso compartilham o formato de pacote, o gerenciador, a organização dos arquivos de configuração e boa parte da documentação. O parentesco tem valor prático imediato: um tutorial escrito para o Debian quase sempre funciona no Ubuntu e no Linux Mint; um procedimento descrito para o Red Hat Enterprise Linux costuma valer para o Rocky Linux e o AlmaLinux. Quando você não encontra ajuda específica para a sua distribuição, procurar ajuda para a distribuição-mãe é o primeiro recurso.

O próprio sistema informa esse parentesco. No arquivo `/etc/os-release` de uma derivada, o campo `ID_LIKE` lista as distribuições das quais ela é próxima. Veja o trecho relevante em um Ubuntu:

```
$ grep -E '^(ID|ID_LIKE)=' /etc/os-release
ID=ubuntu
ID_LIKE=debian
```

O comando `grep` filtra linhas de um arquivo; aqui ele mostra apenas as que começam com `ID=` ou `ID_LIKE=`. A leitura é direta: esta máquina roda Ubuntu, que é "parecido com" Debian. Em um Linux Mint baseado no Ubuntu, o mesmo campo traz os dois ancestrais, Ubuntu e Debian; em um Rocky Linux, aparecem os nomes da família Red Hat. Você estudará o `grep` com detalhe no Módulo 5; por enquanto, basta saber ler a saída.

A figura a seguir apresenta as famílias principais e algumas de suas integrantes mais conhecidas. Ela não pretende ser completa; é um mapa para orientar as próximas três aulas.

::: figura tipo=arvore | titulo=Principais famílias de distribuições Linux
Distribuições Linux
  Família Debian  # pacotes .deb e APT
    Debian
    Ubuntu  # e seus sabores oficiais
      Linux Mint
    Kali Linux e Raspberry Pi OS
  Família Red Hat  # pacotes .rpm e DNF
    Fedora
    Red Hat Enterprise Linux
    Rocky Linux e AlmaLinux
  Família SUSE  # pacotes .rpm e Zypper
    openSUSE Leap e Tumbleweed
  Família Arch  # Pacman
    Arch Linux e derivadas
  Slackware e independentes
    Slackware, Gentoo, Alpine
:::

### Família Debian

O Debian é um projeto comunitário iniciado em 1993, mantido por voluntários de vários países e guiado por documentos públicos que definem seus compromissos com o software livre e com os usuários [@debian_sobre @debian_contrato]. É conhecido pela estabilidade, pelo enorme repositório e por servir de base para um número muito grande de outras distribuições. A mais famosa delas é o Ubuntu, mantido pela empresa Canonical, que por sua vez deu origem a outra geração de derivadas, como o Linux Mint. Distribuições especializadas, como o Kali Linux, voltado a testes de segurança, e o Raspberry Pi OS, feito para as placas de mesmo nome, também pertencem a esse tronco.

O traço técnico comum é o pacote `.deb` e o gerenciador APT. Como os exemplos práticos desta apostila usam Debian e Ubuntu, a Aula 2 será inteiramente dedicada a essas duas distribuições.

### Família Red Hat

A segunda grande família gira em torno da empresa Red Hat e de seu produto corporativo, o Red Hat Enterprise Linux, conhecido pela sigla RHEL. Fazem parte dela o Fedora, distribuição comunitária patrocinada pela empresa, na qual as novidades aparecem primeiro; o CentOS Stream, que funciona como etapa intermediária de desenvolvimento do RHEL; e as distribuições compatíveis com o RHEL mantidas por outras organizações, como Rocky Linux e AlmaLinux. O formato de pacote é o `.rpm`, e o gerenciador atual é o DNF. Essa família é muito presente em servidores de empresas e órgãos públicos, e será o tema da Aula 3.

### Família SUSE

De origem alemã, a SUSE mantém uma distribuição corporativa e patrocina o projeto comunitário openSUSE, que publica duas distribuições com propostas distintas: o Leap, de versões fixas, e o Tumbleweed, de atualização contínua. Embora use o mesmo formato `.rpm` da família Red Hat, a família SUSE tem gerenciador próprio, o Zypper, e ferramentas de administração características. Trataremos dela na Aula 4.

### Família Arch

O Arch Linux é uma distribuição independente, criada no início dos anos 2000, que se define como simples, no sentido de entregar os programas o mais próximo possível de como seus desenvolvedores originais os publicam, com o mínimo de alterações [@m2_arch]. Não tem versões numeradas: atualiza-se continuamente. A instalação tradicional é feita por comandos, o que a torna uma escola excelente para quem quer entender cada peça do sistema e uma escolha pouco indicada para o primeiro contato. Diversas derivadas oferecem a mesma base com instalador gráfico e configurações prontas. Também será assunto da Aula 4.

### Slackware e as distribuições independentes

O Slackware, lançado em 1993, é a distribuição mais antiga ainda em atividade e mantém, de propósito, um desenho tradicional e enxuto. Ao lado dele há um grupo de distribuições que não descendem de nenhuma das famílias anteriores e desenvolveram ferramentas próprias: o Gentoo, em que os programas são compilados na máquina do usuário; o Alpine, minúsculo e muito usado em contêineres; entre outras. Elas mostram que, com os mesmos ingredientes, é possível seguir receitas bem diferentes.

O quadro a seguir consolida as famílias, para consulta rápida.

::: quadro titulo=Famílias de distribuições, formato de pacote e ferramenta principal
| Família | Formato | Ferramenta | Integrantes conhecidas | Onde aparece mais |
|---|---|---|---|---|
| Debian | `.deb` | APT | Debian, Ubuntu, Linux Mint | Desktops, servidores, ensino |
| Red Hat | `.rpm` | DNF | Fedora, RHEL, Rocky, AlmaLinux | Servidores corporativos |
| SUSE | `.rpm` | Zypper | openSUSE Leap e Tumbleweed | Empresas, desktops |
| Arch | próprio | Pacman | Arch Linux e derivadas | Usuários avançados |
| Independentes | variados | próprias | Slackware, Gentoo, Alpine | Usos específicos |
:::

::: saiba Família não é hierarquia de qualidade
Pertencer a uma família não torna uma distribuição melhor nem pior. Uma derivada pode ser mais indicada para iniciantes do que a distribuição da qual descende, justamente por ter sido criada com esse propósito; e a distribuição-mãe pode ser preferível em um servidor, por ter menos camadas entre você e a origem dos pacotes. O parentesco informa de onde vêm os pacotes e que documentação se aplica, e nada além disso.
:::

## Modelos de lançamento

Toda distribuição precisa resolver um dilema permanente. Os programas evoluem sem parar: saem versões novas do kernel, dos ambientes gráficos, dos navegadores. O usuário quer novidades e quer hardware recente funcionando; mas quer também um sistema previsível, que não mude de comportamento a cada semana. Como não é possível maximizar as duas coisas ao mesmo tempo, cada distribuição escolhe um ponto de equilíbrio, que chamamos de **modelo de lançamento**.

### Versão fixa

No modelo de **versão fixa** (em inglês, *fixed release* ou *point release*), a distribuição escolhe, em determinada data, as versões de todos os programas, testa o conjunto durante semanas ou meses e o publica com um número ou um nome. A partir daí, aquela versão só recebe correções de segurança e de falhas graves; os programas não mudam de versão principal. Passado algum tempo, sai uma nova versão da distribuição, com programas mais recentes, e o usuário decide quando migrar.

A vantagem é a previsibilidade. Um procedimento que funciona hoje funcionará daqui a seis meses, porque nada de essencial mudou. Para empresas, escolas e qualquer ambiente em que várias pessoas dependem da mesma máquina, isso vale ouro. A desvantagem é que os programas vão ficando antigos em relação ao que os desenvolvedores originais já publicaram, e hardware lançado depois da versão pode não ser reconhecido. O Debian estável é o exemplo clássico desse modelo: uma nova versão é publicada, em média, a cada dois anos, e nada entra nela sem longo período de testes [@debian_releases].

### Suporte de longo prazo

**LTS** é a sigla de *long-term support*, suporte de longo prazo. Trata-se de uma versão fixa cuja manutenção é garantida por um período estendido, medido em anos. Nem toda versão de uma distribuição é LTS: no Ubuntu, por exemplo, uma versão LTS é publicada a cada dois anos e recebe cinco anos de manutenção padrão, enquanto as versões intermediárias, que saem a cada seis meses, são mantidas por apenas nove meses [@ubuntu_ciclo]. A lógica é oferecer dois trilhos: um para quem quer estabilidade e outro para quem quer experimentar as novidades e aceita atualizar com frequência.

Para quem está começando, a recomendação geral é simples: em máquinas de uso real, prefira a versão LTS vigente. Você terá um sistema atual o bastante e não será obrigado a fazer uma atualização de versão a cada poucos meses. As distribuições corporativas levam essa ideia ao extremo, com ciclos de cerca de dez anos por versão principal [@m2_redhat_ciclo].

### Atualização contínua

No modelo de **atualização contínua** (*rolling release*), não existem versões da distribuição. Há um único fluxo: assim que uma versão nova de um programa é empacotada e passa pelos testes da distribuição, ela chega aos usuários na atualização seguinte. Instala-se uma vez e atualiza-se para sempre. Arch Linux e openSUSE Tumbleweed são os exemplos mais conhecidos [@m2_arch @m2_opensuse_tw].

A vantagem é ter sempre programas recentes e suporte rápido a hardware novo, sem o trabalho periódico de migrar de versão. O preço é a mudança constante. De vez em quando uma atualização altera o comportamento de um programa, exige intervenção manual ou, mais raramente, causa uma falha. O usuário de uma distribuição desse tipo precisa atualizar com regularidade, ler os avisos do projeto antes de atualizar e saber se virar quando algo sai do esperado. Não é modelo para o computador da recepção de uma clínica; pode ser ótimo para o notebook de um desenvolvedor.

### Modelos intermediários

Entre os extremos existem combinações. Algumas distribuições de versão fixa têm ciclos curtos, de aproximadamente seis meses, e mantêm cada versão por pouco mais de um ano, como faz o Fedora, cujas versões são mantidas até algumas semanas após o lançamento da segunda versão seguinte, o que resulta em cerca de treze meses [@fedora_ciclo]. Outras mantêm a base do sistema fixa e atualizam continuamente apenas os aplicativos. E há distribuições que oferecem, além da versão estável, ramos de teste que se comportam como atualização contínua, usados por quem ajuda a preparar a próxima versão.

A figura a seguir compara os três modelos principais lado a lado.

::: figura tipo=comparativo | titulo=Modelos de lançamento de distribuições
Versão fixa | Programas congelados na data do lançamento; Só correções durante o ciclo; Nova versão a cada período; Exemplo Debian estável
LTS | Versão fixa com manutenção de anos; Indicada para uso em produção; Migração planejada e rara; Exemplo Ubuntu LTS e RHEL
Atualização contínua | Sem versões numeradas; Programas sempre recentes; Exige atenção a cada atualização; Exemplo Arch e Tumbleweed
:::

::: exemplo Três pessoas, três modelos
Dona Lúcia mantém sozinha o computador do caixa de sua papelaria. Ela precisa que o sistema ligue todos os dias exatamente do mesmo jeito e não tem tempo para lidar com surpresas. O modelo adequado é uma versão LTS: correções de segurança automáticas, nenhuma mudança de comportamento por anos.

Rafael estuda desenvolvimento de software e quer experimentar as versões mais novas das linguagens e ferramentas assim que saem. Aceita reservar meia hora por semana para atualizar e, se algo quebrar, encara como aprendizado. Uma distribuição de ciclo curto ou de atualização contínua atende bem.

A cooperativa de crédito onde Tânia trabalha roda um sistema de gestão em um servidor que precisa ser auditado e não pode parar. O fornecedor do sistema homologa versões específicas de distribuição. Ali a escolha recai sobre uma distribuição corporativa de ciclo longo, e cada migração de versão é um projeto planejado com meses de antecedência.

Nenhuma das três escolhas é "a melhor"; cada uma é a melhor para aquele cenário.
:::

::: atencao
Estabilidade, no vocabulário das distribuições, significa "muda pouco", e não necessariamente "trava menos". Uma versão estável pode conter uma falha conhecida que só será corrigida na versão seguinte, justamente porque a política é não trocar programas no meio do ciclo. E uma distribuição de atualização contínua pode funcionar sem tropeços por anos. Ao ler que uma distribuição é "estável", entenda: o comportamento dela é previsível ao longo do tempo.
:::

## Comunitária ou corporativa, ciclo de vida e suporte

### Quem está por trás da distribuição

Saber quem mantém uma distribuição ajuda a prever como ela se comportará no futuro. Há, basicamente, três arranjos.

Nas distribuições **comunitárias**, as decisões são tomadas por voluntários organizados segundo regras do próprio projeto, sem uma empresa dona. O Debian é o exemplo mais conhecido: seus desenvolvedores elegem um líder, votam resoluções e se orientam por um contrato social público. O Arch Linux segue arranjo semelhante. O suporte é prestado pela comunidade, em listas de discussão, fóruns e documentação, e empresas independentes podem vender serviços sobre o sistema.

Nas distribuições **corporativas**, uma empresa desenvolve e vende o produto, quase sempre na forma de assinatura que inclui suporte técnico, certificação de hardware e de programas de terceiros, e garantias contratuais de atendimento. O código continua livre, como as licenças exigem; o que se vende é o serviço em torno dele. O Red Hat Enterprise Linux e o SUSE Linux Enterprise são os casos típicos. Esse modelo de negócio foi discutido no Módulo 1.

O terceiro arranjo é o das distribuições **comunitárias com patrocínio empresarial**. A empresa paga parte dos desenvolvedores e da infraestrutura e tem influência nas decisões, mas o projeto é aberto à participação e gratuito. Fedora, patrocinado pela Red Hat, e openSUSE, patrocinado pela SUSE, funcionam assim. O Ubuntu fica em posição particular: é desenvolvido por uma empresa, a Canonical, com participação comunitária, é distribuído gratuitamente e tem serviços comerciais opcionais.

Nenhum arranjo é melhor em abstrato. Uma empresa oferece contrato, telefone para ligar e alguém a quem responsabilizar; em troca, pode mudar o rumo do produto por razões comerciais, como aconteceu com o CentOS, caso que estudaremos na Aula 3. Uma comunidade bem estabelecida oferece independência e continuidade — o Debian atravessa décadas sem depender do caixa de ninguém —, mas não assina contrato de atendimento. [@!nemeth2018] recomendam que a escolha, em ambiente profissional, leve em conta exatamente esse ponto: de quem você espera receber correções e ajuda nos próximos anos.

### O ciclo de vida de uma versão

Toda versão de uma distribuição de versão fixa nasce, é mantida e morre. Esse percurso se chama **ciclo de vida**, e a data em que a manutenção termina é conhecida como **fim de vida** ou pela sigla em inglês **EOL** (*end of life*). Depois dessa data, a versão continua funcionando, mas deixa de receber correções. As falhas de segurança descobertas dali em diante ficam abertas para sempre.

A figura a seguir representa as fases típicas desse ciclo.

::: figura tipo=ciclo | titulo=Ciclo de vida de uma versão de distribuição
Desenvolvimento: pacotes novos entram
Congelamento: só correções e testes
Lançamento: versão publicada
Manutenção: correções de segurança
Fim de vida: sem atualizações
Migração: troca pela versão nova
:::

Cada projeto divide a fase de manutenção a seu modo. No Debian, a versão estável recebe atenção integral da equipe de segurança por cerca de três anos e, em seguida, passa aos cuidados de uma equipe de suporte de longo prazo por mais cerca de dois anos, com cobertura mais restrita. No Ubuntu, as versões LTS têm cinco anos de manutenção padrão. Nas distribuições corporativas, o ciclo é dividido em fases com níveis decrescentes de atualização ao longo de aproximadamente dez anos. Os números exatos mudam com o tempo e de versão para versão; por isso, o hábito a adquirir não é decorar prazos, e sim saber onde consultá-los: toda distribuição séria publica uma página oficial com o calendário de suas versões.

### Por que o fim de vida importa tanto

Usar um sistema que não recebe mais correções é um dos erros mais comuns e mais graves na administração de computadores. A Cartilha de Segurança para Internet do CERT.br insiste que manter os sistemas atualizados é medida básica de proteção, porque boa parte dos ataques explora falhas já conhecidas e já corrigidas pelos fabricantes [@certbr]. Em uma versão em fim de vida, a correção simplesmente não existe.

O problema aparece de forma silenciosa. O servidor da empresa "sempre funcionou", ninguém mexe nele há anos, e por isso mesmo ninguém percebeu que a versão instalada deixou de ser mantida. Em um computador doméstico, o sinal costuma ser outro: o gerenciador de pacotes passa a exibir erros ao procurar atualizações, porque os repositórios daquela versão foram movidos para um arquivo histórico.

::: exemplo Conferindo se uma versão ainda é mantida
Maria assumiu o suporte de um pequeno escritório e encontrou um computador com Linux instalado há bastante tempo. O primeiro passo foi identificar a distribuição e a versão:

```
$ grep -E '^(PRETTY_NAME|VERSION_ID)=' /etc/os-release
PRETTY_NAME="Ubuntu 20.04.6 LTS"
VERSION_ID="20.04"
```

Com o nome e o número em mãos, ela abriu a página oficial de ciclo de versões do Ubuntu e procurou a linha correspondente. A leitura mostrou que a manutenção padrão daquela versão terminou cinco anos depois do lançamento, ou seja, em 2025. Conclusão: a máquina está fora da manutenção padrão e precisa de um plano — migrar para a LTS vigente ou, se isso não for possível de imediato, avaliar a cobertura estendida que o fornecedor oferece. O procedimento levou dois minutos e evitou que o escritório continuasse exposto sem saber. O mesmo roteiro vale para qualquer distribuição: identificar, consultar a página oficial, decidir.
:::

::: atencao
Antes de instalar qualquer distribuição em uma máquina de uso real, verifique a data de fim de manutenção da versão que você está baixando. Tutoriais antigos, vídeos de anos atrás e até pendrives guardados na gaveta levam muita gente a instalar versões que já não recebem correções. Baixe sempre a versão vigente indicada na página oficial do projeto.
:::

### Suporte comunitário e suporte comercial

A palavra suporte tem dois sentidos que convém não misturar. **Suporte no sentido de manutenção** é a publicação de correções pela distribuição durante o ciclo de vida; é disso que falamos até aqui. **Suporte no sentido de atendimento** é ter a quem recorrer quando surge uma dúvida ou um problema.

O atendimento comunitário acontece em fóruns, listas de discussão, salas de bate-papo e sistemas de perguntas e respostas mantidos pelos projetos. É gratuito, costuma ser de boa qualidade e não tem prazo garantido: responde quem pode, quando pode. O atendimento comercial é contratado de uma empresa — a própria desenvolvedora da distribuição ou uma prestadora de serviços local — e tem prazos definidos em contrato. Uma pequena empresa brasileira que usa Debian ou Ubuntu no servidor, por exemplo, pode perfeitamente contratar um técnico ou uma consultoria da cidade para cuidar da máquina; o fato de a distribuição ser comunitária não impede a existência de suporte pago em torno dela.

## Arquiteturas de processador

### O que é arquitetura e por que aparece no nome do arquivo

Ao entrar na página de download de uma distribuição, você encontrará arquivos com nomes como `debian-13.2.0-amd64-netinst.iso` ou `ubuntu-26.04-desktop-arm64.iso`. O trecho `amd64` ou `arm64` indica a **arquitetura** de processador para a qual aquele sistema foi compilado. Arquitetura, aqui, é o conjunto de instruções que o processador entende. Programas compilados para uma arquitetura não rodam diretamente em outra, do mesmo modo que um texto em japonês não é lido por quem só conhece o alfabeto latino [@silberschatz2015].

O kernel Linux foi adaptado para um número enorme de arquiteturas, e essa é uma das razões de ele estar presente desde relógios e roteadores até supercomputadores. Para quem está começando, duas arquiteturas cobrem praticamente todos os casos:

- **amd64**, também chamada **x86_64** ou x64: é a arquitetura de 64 bits dos processadores Intel e AMD usados na quase totalidade dos computadores de mesa e notebooks. O nome amd64 vem do fato de a AMD ter criado essa extensão de 64 bits; ele vale igualmente para processadores Intel. Esse é um ponto que confunde muita gente: quem tem um processador Intel deve baixar a imagem amd64, sim.
- **arm64**, também chamada **aarch64**: é a arquitetura de 64 bits dos processadores ARM, presentes em celulares, em placas como o Raspberry Pi, em parte dos notebooks mais recentes e em servidores de nuvem.

Outras arquiteturas aparecem em contextos específicos: **armhf**, para placas ARM de 32 bits mais antigas; **riscv64**, para processadores de padrão aberto RISC-V; **ppc64el** e **s390x**, para servidores de grande porte. A antiga arquitetura de 32 bits dos PCs, chamada **i386** ou x86, está sendo abandonada: no Debian 13, por exemplo, ela deixou de ser oferecida para novas instalações e permanece apenas como apoio para executar programas antigos de 32 bits em máquinas amd64 [@m2_debian_trixie]. Isso tem consequência prática para quem pretende reaproveitar computadores muito antigos, com processadores que só operam em 32 bits: será preciso procurar distribuições que ainda atendam esse hardware, tema que retomaremos na Aula 4.

O quadro a seguir relaciona os nomes mais usados, pois cada família de distribuições adota uma nomenclatura.

::: quadro titulo=Nomes de arquitetura mais encontrados em páginas de download
| Nome no Debian e Ubuntu | Nome no Fedora e outros | Processadores | Onde se encontra |
|---|---|---|---|
| amd64 | x86_64 | Intel e AMD de 64 bits | Desktops, notebooks, servidores |
| arm64 | aarch64 | ARM de 64 bits | Raspberry Pi, celulares, nuvem |
| armhf | armv7hl | ARM de 32 bits | Placas e embarcados antigos |
| i386 | i686 | Intel e AMD de 32 bits | PCs muito antigos |
| riscv64 | riscv64 | RISC-V de 64 bits | Placas de desenvolvimento |
:::

### Como descobrir a arquitetura de uma máquina

Em um sistema Linux já em funcionamento, dois comandos respondem à pergunta. O primeiro pergunta ao kernel:

```
$ uname -m
x86_64
```

A opção `-m` (de *machine*) mostra a arquitetura do hardware como o kernel a enxerga. A resposta `x86_64` corresponde ao que o Debian chama de amd64. Em uma placa Raspberry Pi com sistema de 64 bits, a resposta seria `aarch64`.

O segundo comando, disponível na família Debian, pergunta ao sistema de pacotes para qual arquitetura a distribuição instalada foi compilada:

```
$ dpkg --print-architecture
amd64
```

Na maioria das máquinas as duas respostas se correspondem. Elas podem divergir em casos especiais, como um sistema de 32 bits instalado em processador de 64 bits. Se você ainda está no Windows e quer saber que imagem baixar, a informação aparece nas configurações do sistema, na seção de informações sobre o computador, como "tipo de sistema"; o Módulo 3 mostrará o caminho com detalhes e ensinará comandos de inventário de hardware.

A figura a seguir reúne, em uma única sessão de terminal, os comandos de identificação apresentados nesta aula. Guarde-a como referência: com cinco comandos curtos é possível saber em que distribuição, versão, kernel, arquitetura e sistema de inicialização se está.

::: figura tipo=terminal | titulo=Identificando distribuição, versão, kernel e arquitetura
maria@notebook:~$ grep PRETTY_NAME /etc/os-release
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
maria@notebook:~$ uname -r
6.12.48+deb13-amd64
maria@notebook:~$ uname -m
x86_64
maria@notebook:~$ dpkg --print-architecture
amd64
maria@notebook:~$ ps -p 1 -o comm=
systemd
:::

## O que é igual e o que muda entre distribuições

### O que você leva de uma distribuição para outra

Uma preocupação legítima de quem começa é: "se eu aprender em uma distribuição e depois precisar usar outra, perco tudo?". A resposta é não, e é importante entender por quê. A maior parte do que se estuda em um curso como este é comum a todas as distribuições:

- **O kernel e seu comportamento**: processos, memória, permissões de arquivos, usuários e grupos funcionam do mesmo jeito.
- **A linha de comando**: o shell Bash e os comandos básicos de arquivos e de texto são os mesmos, porque vêm dos mesmos projetos.
- **A estrutura de diretórios**: `/home` para os arquivos dos usuários, `/etc` para configurações, `/var` para dados variáveis e assim por diante, conforme o padrão FHS.
- **Os conceitos de administração**: serviços, registros de eventos, rede, agendamento de tarefas, cópias de segurança.
- **Os aplicativos**: LibreOffice, Firefox, GIMP e os demais programas são os mesmos; mudam a versão disponível e o modo de instalar.
- **Os ambientes gráficos**: o GNOME do Fedora e o GNOME do Debian são o mesmo projeto, com ajustes de cada distribuição.

É por isso que certificações profissionais de entrada, como a Linux Essentials, organizam seus conteúdos em torno de conhecimentos válidos para qualquer distribuição [@lpi_essentials]. Quem domina os fundamentos se adapta a uma distribuição nova em dias, não em meses.

### O que realmente muda

As diferenças se concentram em poucos pontos, e conhecê-los de antemão acelera muito a adaptação:

- **Gerenciamento de pacotes**: comandos, formato e nomes de pacotes.
- **Versões dos programas**: decorrem do modelo de lançamento; uma distribuição conservadora terá versões mais antigas.
- **Programas instalados por padrão**: o que vem pronto e o que precisa ser instalado.
- **Ferramentas próprias de configuração**: assistentes gráficos, utilitários de rede, instalador.
- **Localização de alguns arquivos de configuração**: por exemplo, a configuração de rede e a de serviços específicos podem estar em diretórios distintos.
- **Políticas de segurança padrão**: mecanismos de controle de acesso adicionais ativados ou não, firewall ligado ou não.
- **Política quanto a software proprietário**: drivers e codecs incluídos, oferecidos à parte ou ausentes.
- **Ciclo de vida, comunidade e documentação**: prazos de manutenção, idioma do material disponível, canais de ajuda.

O quadro a seguir organiza essa comparação.

::: quadro titulo=O que é comum e o que varia entre distribuições Linux
| Aspecto | É comum | Varia |
|---|---|---|
| Kernel | O projeto de origem | Versão e configuração |
| Linha de comando | Shell e comandos básicos | Utilitários extras instalados |
| Diretórios | Estrutura geral do FHS | Detalhes de alguns caminhos |
| Programas | Os mesmos aplicativos | Versão e modo de instalar |
| Serviços | Conceitos e, quase sempre, o systemd | Nomes de alguns serviços |
| Atualizações | A ideia de repositório | Ferramenta, frequência e prazo |
:::

::: exemplo Um mesmo problema em duas distribuições
Um técnico acostumado ao Ubuntu é chamado para verificar por que o servidor web de um cliente, instalado em uma distribuição da família Red Hat, não responde. Ele nunca usou aquela distribuição. O que ele já sabe e continua valendo: o serviço é controlado pelo `systemctl`; os registros de eventos são lidos com `journalctl`; os arquivos de configuração ficam abaixo de `/etc`; as permissões de arquivos funcionam do mesmo modo. O que ele precisa descobrir: o pacote e o serviço do servidor web Apache, que no Ubuntu se chamam `apache2`, ali se chamam `httpd`; as atualizações são feitas com `dnf`, e não com `apt`; e existe um mecanismo adicional de segurança ativo por padrão, que pode estar bloqueando o acesso a uma pasta. Com meia hora de leitura da documentação oficial da distribuição, ele resolve o chamado. O conhecimento de base permitiu concentrar a pesquisa apenas no que era diferente.
:::

### Uma estratégia de estudo

Diante disso, a estratégia que adotamos nesta apostila é a mesma recomendada pela maioria dos bons materiais de introdução: escolher uma família como referência, aprender nela os fundamentos com profundidade e, a cada tópico, registrar o que muda nas demais. Nossa referência são Debian e Ubuntu, pela ampla documentação, pela grande presença em desktops, servidores e nuvem e pela facilidade de encontrar ajuda em português. Quando você estiver confortável nessa base, visitar outra família será um exercício de comparação, e não um recomeço.

Um erro frequente de quem começa é trocar de distribuição a cada dificuldade, na esperança de que "a outra" não tenha aquele problema. Quase sempre a dificuldade está em um conceito — permissões, pacotes, particionamento — que reaparecerá em qualquer distribuição. Vamos discutir esse comportamento, conhecido como *distro hopping*, na Aula 5.

## Atividades de aprendizagem

### Atividade prática

**Objetivo**: produzir a "ficha de identidade" de três distribuições, usando apenas fontes oficiais, e treinar a leitura de páginas de download e de ciclo de vida. Tempo estimado: 1 hora e 30 minutos. Você precisará de um navegador e de um editor de textos ou caderno. Não é necessário ter Linux instalado; se tiver, faça também a etapa opcional.

1. Crie um documento com o título "Fichas de distribuições" e prepare uma tabela com as colunas: nome; família; organização responsável; modelo de lançamento; versão vigente; fim da manutenção da versão vigente; formato de pacote e gerenciador; ambiente gráfico padrão; arquiteturas oferecidas.
2. Abra o site oficial do Debian. Localize a página que apresenta o projeto e a página de versões. Preencha a primeira linha da tabela. Anote o codinome da versão estável e o da versão em teste.
3. Abra o site oficial do Ubuntu. Localize a página que descreve o ciclo de versões. Preencha a segunda linha, registrando qual é a versão LTS vigente, em que mês e ano ela foi lançada e até quando vai a manutenção padrão.
4. Abra o site oficial do Fedora e localize, na documentação, a página sobre o ciclo de vida das versões. Preencha a terceira linha.
5. Em cada um dos três sites, vá até a página de download e observe os nomes dos arquivos oferecidos. Copie para o documento o nome de um arquivo de cada distribuição e destaque, em cada nome, o trecho que indica a versão e o trecho que indica a arquitetura.
6. Compare as três linhas da tabela. Escreva um parágrafo respondendo: qual das três mantém uma versão por mais tempo? Qual troca de versão com mais frequência? Para qual tipo de uso você indicaria cada uma, com base apenas nessas informações?
7. Etapa opcional, para quem já tem acesso a um computador com Linux: abra o terminal e execute, um por vez, os comandos `cat /etc/os-release`, `uname -r`, `uname -m` e `ps -p 1 -o comm=`. Copie as saídas para o documento e, ao lado de cada uma, explique com suas palavras o que ela informa. Nenhum desses comandos altera o sistema.
8. Encerre o documento com uma lista de três dúvidas que surgiram durante a pesquisa. Guarde o arquivo: ele será reaproveitado na atividade da Aula 5, quando você montará uma matriz de decisão.

Critério de autoavaliação: a atividade está bem-feita se todas as informações da tabela vierem de páginas oficiais dos projetos, se as datas de fim de manutenção estiverem preenchidas e se você conseguir explicar, sem consultar a apostila, a diferença entre os modelos de lançamento das três distribuições.

### Exercícios de fixação

**Questão 1.** Explique, com suas palavras, a diferença entre kernel, sistema operacional e distribuição. Use um exemplo do cotidiano para ilustrar.

**Questão 2.** Assinale a alternativa que apresenta apenas componentes escolhidos e integrados pela distribuição, e não pelo projeto do kernel.
a) Agendador de processos, gerenciamento de memória e drivers de disco.
b) Gerenciador de pacotes, instalador e ambiente gráfico padrão.
c) Chamadas de sistema, sistema de arquivos virtual e pilha de rede.
d) Drivers de rede, gerenciamento de memória e instalador.
e) Agendador de processos, shell e chamadas de sistema.

**Questão 3.** Uma distribuição informa, em seu arquivo `/etc/os-release`, os campos `ID=linuxmint` e `ID_LIKE="ubuntu debian"`. O que essa informação permite concluir sobre o gerenciador de pacotes e sobre a documentação que provavelmente se aplica a ela?

**Questão 4.** Sobre os modelos de lançamento, é correto afirmar que:
a) na atualização contínua, o sistema precisa ser reinstalado a cada nova versão.
b) uma versão LTS recebe programas em suas versões mais novas durante todo o ciclo.
c) na versão fixa, os programas mudam de versão principal a cada atualização de segurança.
d) uma versão LTS é uma versão fixa com período de manutenção estendido.
e) a atualização contínua é a mais indicada para máquinas que não podem sofrer mudanças.

**Questão 5.** O que significa dizer que uma versão de distribuição chegou ao fim de vida? Cite dois riscos de continuar a usá-la em um computador conectado à internet.

**Questão 6.** Um colega tem um notebook com processador Intel de 64 bits e está em dúvida porque a página de download só oferece imagens "amd64" e "arm64". Qual ele deve baixar? Justifique.

**Questão 7.** Cite três conhecimentos adquiridos em uma distribuição que podem ser aproveitados integralmente em outra e três pontos em que será preciso consultar a documentação específica.

**Questão 8.** Diferencie distribuição comunitária, distribuição corporativa e distribuição comunitária com patrocínio empresarial, dando um exemplo de cada.

### Pesquisa complementar orientada

1. Na página do Projeto GNU intitulada "Linux e o sistema GNU", leia a argumentação sobre o nome do sistema. Em seguida, visite a página "Sobre o Debian" e observe como o projeto se refere ao próprio sistema. Produza um texto de dez a quinze linhas relacionando o que leu com a distinção entre kernel e distribuição apresentada nesta aula.
2. No endereço oficial do kernel Linux, observe a lista de versões publicada na página inicial e identifique as categorias em que elas são classificadas. Depois, descubra na página oficial de uma distribuição à sua escolha qual versão do kernel acompanha a versão vigente. Produza um quadro com duas colunas — "o que o projeto do kernel publica" e "o que a distribuição entrega" — e três linhas de comparação.
3. Na página oficial de ciclo de versões do Ubuntu e na página de versões do Debian, localize as informações sobre prazos de manutenção. Produza uma linha do tempo simples, à mão ou em editor de textos, mostrando para cada uma das duas distribuições a versão vigente, a data de lançamento e a data prevista para o fim da manutenção padrão.

## Resumo da aula

Nesta aula você aprendeu que Linux, em sentido estrito, é o nome do kernel, e que o sistema que instalamos no computador é uma distribuição: o kernel reunido às ferramentas básicas, a um sistema de inicialização, a um gerenciador de pacotes com seus repositórios, a um ambiente gráfico, a um instalador e a um conjunto de decisões, regras e serviços mantidos por uma comunidade ou empresa. O trabalho da distribuição não termina na instalação: é ela que acompanha as falhas descobertas em cada componente e entrega as correções durante o ciclo de vida.

Vimos que a quantidade de distribuições decorre das liberdades do software livre e que o cenário se organiza em poucas famílias — Debian, Red Hat, SUSE, Arch e um grupo de independentes —, identificadas principalmente pelo formato de pacote e pelo gerenciador. Comparamos os modelos de lançamento e mostramos que a escolha entre versão fixa, LTS e atualização contínua é uma escolha entre previsibilidade e novidade. Discutimos quem mantém as distribuições, o que é ciclo de vida, por que o fim de vida exige atenção e como ler as informações de arquitetura nas páginas de download.

Por fim, separamos o que é comum a todas as distribuições daquilo que varia, o que justifica a estratégia desta apostila: aprender os fundamentos em uma família de referência e registrar as diferenças das demais.

Pontos-chave:

- O kernel é uma peça; a distribuição é o sistema completo, integrado e mantido.
- Os componentes de uma distribuição são desenvolvidos por projetos independentes; a distribuição seleciona, empacota, integra, testa e atualiza.
- Famílias compartilham formato de pacote, gerenciador e documentação; o campo `ID_LIKE` do arquivo `/etc/os-release` revela o parentesco.
- Versão fixa privilegia previsibilidade; LTS é versão fixa com manutenção longa; atualização contínua privilegia novidade e exige acompanhamento.
- Toda versão tem data de fim de manutenção, publicada em página oficial; usar versão em fim de vida é risco de segurança.
- Para computadores comuns, a arquitetura é amd64 (x86_64), inclusive em processadores Intel; arm64 atende placas e equipamentos com processador ARM.
- Fundamentos, linha de comando e estrutura de diretórios valem para qualquer distribuição; gerenciamento de pacotes, versões e ferramentas próprias são o que muda.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a organização citadas não existem.

A Associação Comunitária Vila Esperança, na periferia de uma capital nordestina, mantém um telecentro com doze computadores doados por uma empresa da região. As máquinas têm processadores de 64 bits, 4 GB de memória e discos rígidos mecânicos. Chegaram sem sistema operacional. A associação não tem verba para licenças e decidiu usar Linux. A coordenadora, Jussara, pediu a três voluntários que sugerissem o que instalar, e cada um trouxe uma proposta.

Wesley, estudante de um curso técnico, propôs uma distribuição de atualização contínua que ele usa no próprio notebook. Argumentou que assim os programas estariam sempre na última versão e que nunca seria preciso reinstalar. Ele se ofereceu para cuidar das atualizações, mas avisou que só poderia ir ao telecentro uma vez por mês.

Dona Ivone, que dá aulas de informática básica para idosos no local, trouxe um pendrive que ganhou em um evento alguns anos atrás, com uma distribuição que ela achou bonita e fácil. Não sabia dizer qual era a versão nem se ainda recebia atualizações; sabia apenas que "funcionava bem" no computador de casa.

Caio, técnico em manutenção, sugeriu uma derivada pouco conhecida, que encontrou em um vídeo, feita por uma única pessoa e que prometia deixar as máquinas "voando". O site do projeto não informava calendário de versões, e a última notícia publicada tinha mais de um ano.

Jussara não entende de informática, mas administra a associação há muito tempo e sabe fazer perguntas. Reuniu os três e perguntou, para cada proposta: quem mantém esse sistema? Até quando ele recebe correções? Se o voluntário que instalou não puder mais vir, outra pessoa consegue cuidar das máquinas? Há material em português para os monitores consultarem? Os alunos idosos vão encontrar a tela do mesmo jeito toda semana?

As respostas mudaram o rumo da conversa. A proposta de Wesley esbarrou na frequência: uma distribuição de atualização contínua atualizada uma vez por mês, em doze máquinas, por um único voluntário, acumularia mudanças e exigiria atenção justamente quando ninguém qualificado estivesse presente; além disso, a aparência e o comportamento dos programas poderiam mudar entre uma aula e outra, o que atrapalharia os alunos de Dona Ivone. O pendrive de Dona Ivone, ao ser iniciado em uma das máquinas, revelou no arquivo `/etc/os-release` uma versão cuja manutenção, conferida na página oficial do projeto, já havia terminado. E a derivada de Caio não permitia responder a nenhuma das perguntas sobre continuidade.

O grupo decidiu, então, inverter o caminho: em vez de partir das preferências de cada um, listou as necessidades do telecentro — estabilidade por vários anos, facilidade para os monitores, documentação em português, funcionamento razoável em máquinas modestas — e passou a procurar, entre as distribuições de famílias consolidadas, uma versão de suporte de longo prazo com ambiente gráfico leve. Wesley ficou encarregado de preparar uma lista com três candidatas e as respectivas datas de fim de manutenção, consultadas nas páginas oficiais.

Questões para reflexão:

1. Quais conceitos desta aula estão por trás de cada uma das cinco perguntas feitas por Jussara?
2. Por que o modelo de atualização contínua era inadequado para o telecentro, embora funcione bem no notebook de Wesley?
3. Que riscos a associação correria se instalasse a distribuição do pendrive de Dona Ivone sem verificar a versão?
4. Que informações faltavam no site da derivada sugerida por Caio para que ela pudesse ser considerada? Onde essas informações costumam estar em projetos consolidados?
5. Se você fosse Wesley, que critérios usaria para montar a lista de três candidatas? O que mais perguntaria à coordenadora antes de decidir?
