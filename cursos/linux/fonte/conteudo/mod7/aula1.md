# Pacotes, repositórios e o APT

## Objetivos de aprendizagem

- Explicar o que é um pacote de software e identificar as partes de um arquivo `.deb`.
- Descrever o papel das dependências e reconhecer os tipos de relação entre pacotes.
- Comparar o modelo de repositórios com o hábito de baixar instaladores de sites.
- Diferenciar o APT do `dpkg` e situar `apt`, `apt-get`, `apt-cache`, `aptitude` e as lojas gráficas.
- Ler os arquivos de fontes do APT nos formatos de uma linha e deb822, reconhecendo suítes e componentes.
- Explicar, em linhas gerais, como assinaturas digitais protegem a instalação de programas.

## Introdução

Pense em como você instala um aplicativo no celular. Você não sai procurando o instalador em sites desconhecidos: abre a loja do aparelho, pesquisa pelo nome, toca em instalar e pronto. A loja cuida de baixar o arquivo certo para o seu modelo, confere se ele não foi adulterado e, mais tarde, avisa quando há uma versão nova. Muito antes de os celulares popularizarem essa ideia, as distribuições Linux já trabalhavam assim. A diferença é que, no Linux, a "loja" não cuida só dos aplicativos: ela cuida do sistema inteiro, do núcleo ao editor de textos, e tudo pode ser feito com um único comando no terminal.

Nos módulos anteriores você já usou esse mecanismo sem que ele fosse o assunto principal. Quando o instalador do Debian ou do Ubuntu copiou o sistema para o disco, no Módulo 3, ele estava instalando centenas de pacotes. Quando você abriu a loja de aplicativos do ambiente gráfico, no Módulo 4, estava usando uma interface amigável para o mesmo sistema de pacotes. E, quando um comando como `tree` não estava disponível no Módulo 5, a mensagem do terminal sugeria algo como `sudo apt install tree`. Chegou a hora de entender o que acontece por trás dessa linha.

Esta primeira aula é conceitual de propósito. Antes de instalar e remover programas (assunto da próxima aula), você precisa de um mapa mental claro: o que é um pacote, por que os pacotes dependem uns dos outros, de onde eles vêm, quem os baixa, quem os instala e como o sistema sabe que o que chegou pela rede é legítimo. Quem domina esse mapa lê as mensagens do APT como quem lê uma placa de trânsito; quem não o domina copia comandos da internet e torce para dar certo.

Ao longo do texto, os exemplos consideram o Debian e o Ubuntu, as duas distribuições de referência deste curso. O que você aprender vale também para as derivadas, como o Linux Mint. As famílias que usam outros gerenciadores, como o Fedora, ficam para a última aula do módulo. Mantenha um terminal aberto: quase todos os comandos desta aula apenas consultam informações e não alteram nada no sistema, de modo que você pode experimentá-los sem receio.

## O que é um pacote de software

Um programa de computador raramente é um único arquivo. O editor de textos que você usa tem o executável principal, bibliotecas, ícones, traduções para vários idiomas, páginas de manual, arquivos de configuração, entradas de menu. Para funcionar, cada um desses arquivos precisa estar no lugar certo da árvore de diretórios que você estudou no Módulo 5: executáveis em `/usr/bin`, bibliotecas em `/usr/lib`, configurações em `/etc`, documentação em `/usr/share/doc`, seguindo o padrão de hierarquia do sistema de arquivos [@fhs2015]. Copiar tudo isso à mão, programa por programa, seria lento e sujeito a erros, e remover depois seria ainda pior: quem lembraria de todos os arquivos espalhados?

O **pacote** é a resposta a esse problema. Um pacote é um arquivo único que reúne tudo o que um programa (ou parte dele) precisa para ser instalado, junto com as informações necessárias para que o sistema saiba o que fazer com aquele conteúdo. Nas distribuições da família Debian, os pacotes têm a extensão `.deb`. [@!hertzog2022] descrevem o pacote Debian como a unidade básica de trabalho do administrador: não se instala "um arquivo", instala-se um pacote, e é o pacote que o sistema registra, atualiza e remove.

A vantagem é enorme. Como o sistema guarda um banco de dados com todos os pacotes instalados e a lista de arquivos de cada um, ele consegue responder a perguntas que em outros modelos são difíceis: que programas estão instalados? A que programa pertence este arquivo? Que versão está em uso? O que será apagado se eu remover isto? Você aprenderá a fazer essas perguntas ao sistema nas próximas aulas.

### A anatomia de um arquivo .deb

Por dentro, um arquivo `.deb` é um pequeno contêiner com três partes. Vale a pena conhecê-las, porque cada uma explica um comportamento que você verá no dia a dia.

A primeira parte são os **arquivos do programa**, guardados em um arquivo empacotado e compactado (um `tar`, formato que você conheceu no Módulo 6). Dentro dele, os arquivos já estão organizados com os caminhos de destino: `./usr/bin/tree`, `./usr/share/man/man1/tree.1.gz` e assim por diante. Instalar o pacote é, em essência, extrair esse conteúdo a partir da raiz do sistema.

A segunda parte são os **metadados**, isto é, informações sobre o pacote: nome, versão, arquitetura do processador, tamanho, descrição, responsável pela manutenção e, principalmente, as relações com outros pacotes. Esses dados ficam em um arquivo chamado `control`. É dos metadados que o sistema tira a resposta para "do que este programa precisa para funcionar?".

A terceira parte são os **scripts de manutenção**, pequenos programas que o sistema executa em momentos definidos da vida do pacote. Os nomes são padronizados: `preinst` roda antes da instalação, `postinst` depois dela, `prerm` antes da remoção e `postrm` depois da remoção. É um script desses que, por exemplo, cria um usuário de sistema para um serviço, inicia o serviço recém-instalado ou atualiza o índice de páginas de manual [@hertzog2022]. Esses scripts rodam com privilégios de administrador. Guarde esse detalhe: ele é uma das razões pelas quais só se deve instalar pacotes de origem confiável.

A figura a seguir resume essa estrutura em camadas.

::: figura tipo=camadas | titulo=Partes de um pacote .deb | fonte=@hertzog2022
Metadados (control): nome, versão, arquitetura, descrição e relações com outros pacotes
Scripts de manutenção: preinst, postinst, prerm e postrm, executados como administrador
Arquivos do programa: executáveis, bibliotecas, documentação e configurações, já com os caminhos de destino
:::

### Como ler o nome de um pacote

O nome de um arquivo `.deb` segue uma convenção que economiza tempo de quem sabe lê-la. Veja um exemplo:

```
tree_2.2.1-1_amd64.deb
```

Os campos são separados por sublinhados. O primeiro é o **nome do pacote** (`tree`). O segundo é a **versão** (`2.2.1-1`), que por sua vez tem duas partes separadas pelo último hífen: a versão do programa original, definida por quem o desenvolve (`2.2.1`), e a revisão do empacotamento feita pela distribuição (`1`). Quando a distribuição corrige uma falha sem mudar a versão do programa, é esse último número que aumenta. O terceiro campo é a **arquitetura**: `amd64` indica processadores de 64 bits da linha usada na maioria dos computadores pessoais; `arm64` aparece em placas como a Raspberry Pi e em alguns notebooks; `all` indica pacotes que servem a qualquer arquitetura, como documentação, ícones e programas em linguagens interpretadas.

::: saiba Versões que parecem estranhas
Você encontrará versões como `1:7.4.7-1` ou `24.2.7-0ubuntu0.24.04.1`. O número seguido de dois-pontos no início é a *época* (*epoch*), um recurso usado quando o esquema de numeração do programa muda e é preciso garantir que a versão nova seja considerada mais recente que a antiga. Sufixos como `ubuntu` indicam alterações feitas pela distribuição, e `deb13u1` indica uma atualização publicada para uma versão estável do Debian. Você não precisa decorar essas regras: o sistema de pacotes sabe comparar versões. Basta reconhecer que tudo o que vem depois do último hífen diz respeito ao empacotamento, e não ao programa original.
:::

### Tipos de pacotes que você vai encontrar

Nem todo pacote contém um programa que aparece no menu. Ao navegar pelas listas, você verá alguns padrões de nome que ajudam a entender o que cada pacote entrega:

- **pacotes de aplicativos**, como `gimp` ou `vlc`, que trazem o programa em si;
- **pacotes de bibliotecas**, geralmente com nome iniciado por `lib` (por exemplo, `libpng16-16`), que contêm código compartilhado por vários programas;
- **pacotes de dados e de documentação**, com sufixos como `-data`, `-common` e `-doc`, que separam arquivos grandes ou independentes de arquitetura;
- **pacotes de desenvolvimento**, com sufixo `-dev`, necessários apenas para quem compila programas;
- **metapacotes**, que quase não têm arquivos próprios e existem para puxar um conjunto de outros pacotes. É o caso de `ubuntu-desktop` ou `task-gnome-desktop`, que representam um ambiente gráfico inteiro, e de `linux-image-amd64`, que aponta sempre para o núcleo mais recente da distribuição.

Há ainda uma distinção que convém conhecer desde já: **pacotes binários** e **pacotes-fonte**. O `.deb` é um pacote binário, pronto para instalar, com o programa já compilado para uma arquitetura. O pacote-fonte reúne o código-fonte original e as instruções que a distribuição usou para construir os binários. O usuário comum trabalha quase só com pacotes binários; os pacotes-fonte interessam a quem quer estudar, modificar ou recompilar um programa, o que é um direito garantido pelas licenças de software livre que você estudou no Módulo 1.

::: exemplo Espiando dentro de um pacote sem instalá-lo
O comando `apt download` baixa o arquivo `.deb` para o diretório atual, sem instalar e sem precisar de `sudo`. Com `dpkg --info` você lê os metadados, e com `dpkg --contents` (ou `dpkg -c`) lista os arquivos.

```
$ cd ~/Downloads
$ apt download tree
$ ls tree*
tree_2.2.1-1_amd64.deb
$ dpkg --info tree_2.2.1-1_amd64.deb
 Package: tree
 Version: 2.2.1-1
 Architecture: amd64
 Installed-Size: 115
 Depends: libc6 (>= 2.38)
 Section: utils
 Description: displays an indented directory tree, in color
$ dpkg -c tree_2.2.1-1_amd64.deb
-rwxr-xr-x root/root   ...  ./usr/bin/tree
-rw-r--r-- root/root   ...  ./usr/share/man/man1/tree.1.gz
```

A saída foi resumida. Os números de versão e de tamanho mudam de uma distribuição para outra; o que importa é reconhecer os campos. Repare no campo `Depends`: o `tree` precisa da biblioteca `libc6`. Esse é o assunto da próxima seção.
:::

## Dependências: por que um pacote puxa outros

Programas reaproveitam código. Quase todos os programas escritos em C usam a biblioteca padrão da linguagem; quase todo programa gráfico usa uma biblioteca de interface; todo programa que abre imagens PNG usa uma biblioteca que entende esse formato. Em vez de cada programa carregar a sua própria cópia de tudo, o Linux adota **bibliotecas compartilhadas**: o código fica em um único lugar do disco e é carregado na memória uma só vez, servindo a todos os programas que precisam dele [@tanenbaum2016]. Isso economiza espaço e memória e, o que é ainda mais importante, permite corrigir uma falha de segurança em um só lugar: atualizada a biblioteca, todos os programas que a usam ficam corrigidos.

O preço dessa economia é que um programa passa a **depender** de outros pacotes. Dizemos que o pacote A depende do pacote B quando A não funciona sem que B esteja instalado. E B pode depender de C, que depende de D, formando uma cadeia. Um aplicativo gráfico grande pode exigir dezenas de pacotes que você nunca pediu pelo nome.

Antes de existirem ferramentas como o APT, resolver essa cadeia era trabalho manual: instalava-se um pacote, o sistema reclamava da falta de outro, buscava-se esse outro, que reclamava de um terceiro. A experiência era tão desgastante que ganhou um apelido, "inferno das dependências". Os gerenciadores de pacotes de alto nível surgiram justamente para automatizar esse trabalho: você pede um programa e a ferramenta calcula, baixa e instala tudo o que ele precisa, na ordem correta [@nemeth2018].

### Os tipos de relação entre pacotes

O arquivo `control` de um pacote pode declarar vários tipos de relação. Os mais importantes para o dia a dia estão no quadro a seguir.

::: quadro titulo=Relações entre pacotes declaradas nos metadados | fonte=@hertzog2022
| Campo | Significado | Como o APT trata |
|---|---|---|
| `Depends` | exigência: sem o outro pacote, este não funciona | instala sempre |
| `Recommends` | o outro pacote é usado na maioria das instalações | instala por padrão |
| `Suggests` | o outro pacote amplia as funções deste | apenas informa |
| `Conflicts` | os dois pacotes não podem coexistir | remove um para instalar o outro |
| `Provides` | este pacote oferece a função de outro nome | aceita como substituto |
:::

A diferença entre `Depends`, `Recommends` e `Suggests` tem efeito prático. Dependências são obrigatórias. Recomendações são instaladas por padrão porque a experiência normal de uso conta com elas, mas podem ser dispensadas por quem quer uma instalação enxuta, como veremos na próxima aula. Sugestões apenas aparecem na tela, como uma dica.

As relações também podem trazer **restrições de versão**. Uma linha como `Depends: libc6 (>= 2.38)` quer dizer: "preciso da `libc6` na versão 2.38 ou mais nova". É por isso que, às vezes, instalar um programa provoca a atualização de uma biblioteca que já estava no sistema.

O campo `Provides` está ligado ao conceito de **pacote virtual**. Alguns nomes não correspondem a um pacote real, e sim a uma função. Por exemplo, vários programas diferentes podem cumprir a função de servidor de correio eletrônico; um pacote que precise de "algum servidor de correio" depende de um nome virtual, e qualquer pacote que declare prover esse nome satisfaz a dependência.

::: exemplo Consultando as dependências de um programa
O comando `apt depends` mostra as relações de um pacote sem instalar nada. Experimente com o reprodutor de vídeo VLC:

```
$ apt depends vlc
vlc
  Depende: vlc-bin
  Depende: vlc-plugin-base
  Depende: vlc-plugin-qt
  Depende: vlc-plugin-video-output
  Recomenda: vlc-l10n
  Recomenda: vlc-plugin-notify
  Recomenda: vlc-plugin-samba
```

A saída foi resumida e varia conforme a versão. Note que o pacote `vlc` é pequeno: o trabalho real está nos pacotes de que ele depende. O caminho inverso também existe: `apt rdepends vlc-bin` lista os pacotes que dependem de `vlc-bin`.
:::

### O que pode dar errado com dependências

Na maior parte do tempo, você nem percebe as dependências: o APT resolve tudo em silêncio. Os problemas aparecem em três situações típicas, que retomaremos com soluções na Aula 4.

A primeira é a **dependência não satisfeita**: o pacote pede algo que não existe em nenhum dos repositórios configurados, ou existe em versão incompatível. Isso é raro com os repositórios oficiais e comum quando se misturam pacotes de outras origens ou de outras versões da distribuição.

A segunda é o **conflito**: dois pacotes que não podem estar instalados ao mesmo tempo. O APT propõe remover um para instalar o outro, e cabe a você ler a proposta com atenção antes de aceitar.

A terceira é o **pacote quebrado**: uma instalação interrompida no meio (por queda de energia, por exemplo) deixa o pacote extraído, mas não configurado. O sistema registra esse estado intermediário e oferece comandos para concluir o trabalho.

::: atencao
Quando o APT propuser remover muitos pacotes para instalar um só, pare. Esse é o sinal clássico de conflito de dependências, quase sempre provocado por um repositório inadequado ou por um pacote baixado de fora. Responder "sim" sem ler pode desinstalar o ambiente gráfico inteiro. Na dúvida, responda "não", copie a mensagem e investigue.
:::

## Por que não se baixa instalador de site

Quem vem do Windows traz um hábito arraigado: para instalar um programa, abre o navegador, procura o nome, entra em um site, baixa um arquivo executável e clica duas vezes nele. Esse modelo funciona, mas tem custos que passam despercebidos de tão habituais.

O primeiro custo é a **segurança**. O usuário precisa decidir, sozinho, se o site é o verdadeiro. Resultados patrocinados em buscadores, páginas falsas que imitam as oficiais e instaladores "empacotados" com programas indesejados são armadilhas conhecidas; a cartilha do CERT.br recomenda obter programas apenas de fontes confiáveis exatamente por causa desses riscos [@certbr]. O segundo custo é a **atualização**: cada programa instalado desse jeito tem o seu próprio mecanismo para avisar de versões novas, ou não tem nenhum, e o resultado é um computador cheio de programas desatualizados. O terceiro custo é a **remoção**: cada instalador decide onde espalha os seus arquivos, e a desinstalação nem sempre limpa tudo.

O modelo das distribuições Linux inverte a lógica. Em vez de cada desenvolvedor distribuir o seu instalador, a **distribuição** reúne milhares de programas, compila cada um para as arquiteturas que suporta, testa o conjunto para que as peças funcionem juntas, assina digitalmente o resultado e o publica em servidores próprios. O usuário configura o sistema para confiar nesses servidores e, daí em diante, pede os programas pelo nome. O Projeto Debian, por exemplo, mantém dezenas de milhares de pacotes prontos para uso [@debian_sobre].

A figura a seguir compara os dois modelos.

::: figura tipo=comparativo | titulo=Instalador baixado de site e pacote de repositório
Instalador de site | Usuário procura o site certo; Autenticidade depende do usuário; Cada programa atualiza por conta própria; Remoção nem sempre limpa tudo; Bibliotecas duplicadas
Pacote de repositório | Usuário pede o programa pelo nome; Assinatura conferida automaticamente; Um comando atualiza o sistema inteiro; Remoção registrada arquivo a arquivo; Bibliotecas compartilhadas
:::

Esse modelo tem consequências práticas que você deve incorporar como hábito:

- **Procure primeiro no repositório.** Antes de abrir o navegador, pergunte ao sistema se o programa existe nos repositórios oficiais. Na imensa maioria dos casos, existe.
- **Um só comando atualiza tudo.** Do núcleo ao jogo de paciência, tudo o que veio dos repositórios é atualizado em conjunto.
- **A versão pode não ser a última.** Distribuições estáveis congelam as versões dos programas e aplicam apenas correções. Você troca novidade por previsibilidade. Quando a versão mais recente é indispensável, há alternativas seguras, que veremos nas Aulas 4 e 5.
- **Desconfie de instruções que mandam baixar e executar algo como root.** Elas existem e às vezes são legítimas, mas pulam todas as proteções do modelo.

::: saiba E os programas que não estão nos repositórios?
Alguns programas, em especial os proprietários, não podem ser redistribuídos pelas distribuições ou preferem ter canal próprio. Nesses casos, o fabricante costuma oferecer um arquivo `.deb` avulso, um repositório próprio para o APT ou um pacote em formato universal (Snap ou Flatpak). Todas essas opções serão estudadas neste módulo, com os cuidados que cada uma exige. A regra de ouro permanece: baixar somente do site oficial do fabricante, nunca de sites de "downloads" genéricos.
:::

## Repositórios e espelhos

Um **repositório** é um servidor (ou um diretório em um servidor) que guarda pacotes organizados de modo padronizado, acompanhados de arquivos de índice que descrevem o que existe ali. O índice é a peça central: é um arquivo de texto com a ficha de cada pacote (nome, versão, dependências, descrição, tamanho e os códigos de verificação do arquivo). O APT nunca "navega" pelo repositório; ele baixa os índices, guarda uma cópia local e trabalha sobre ela.

### Como um repositório é organizado

A organização interna de um repositório Debian tem duas áreas principais. Você não precisa navegar por elas, mas conhecer os nomes ajuda a entender os arquivos de configuração e as mensagens de erro. A figura a seguir mostra uma versão simplificada dessa estrutura.

::: figura tipo=arvore | titulo=Estrutura simplificada de um repositório Debian | fonte=@debian_reference
debian
  dists  # índices, um diretório por suíte
    trixie
      InRelease  # índice geral assinado
      main  # componente
        binary-amd64  # lista de pacotes para amd64
      contrib
      non-free
      non-free-firmware
    trixie-updates
  pool  # os arquivos .deb de verdade
    main
      t
        tree
:::

Em `dists` ficam os índices, separados por **suíte**. Suíte é o nome que identifica uma versão da distribuição: pode ser o codinome (como `trixie` no Debian 13) ou o nome da fase (`stable`, `testing`). Em `pool` ficam os arquivos `.deb`, agrupados pela inicial do nome. Como os índices apontam para os arquivos do `pool`, um mesmo arquivo pode servir a mais de uma suíte sem ser duplicado.

Cada versão da distribuição costuma ter mais de uma suíte associada. No Debian estável, por exemplo, além da suíte principal existem a de **atualizações de segurança** (com sufixo `-security`), a de **atualizações da versão estável** (`-updates`) e a de **backports** (`-backports`), que traz versões mais novas de alguns programas recompiladas para a versão estável [@debian_releases]. O Ubuntu adota esquema parecido, com os sufixos `-security`, `-updates` e `-backports` aplicados ao codinome da versão.

::: atencao
Prefira codinomes (`trixie`) a nomes de fase (`stable`) nos arquivos de configuração. Quando uma nova versão do Debian é lançada, o nome `stable` passa a apontar para ela de um dia para o outro, e um sistema configurado com `stable` tentaria fazer, sem aviso, a atualização para a versão seguinte. Com o codinome, a mudança de versão só acontece quando você decide.
:::

### Componentes: as "prateleiras" do repositório

Dentro de cada suíte, os pacotes são separados em **componentes**, de acordo com a licença e com o nível de suporte oferecido. Essa separação permite que você escolha com que tipo de software quer trabalhar. O quadro a seguir compara os componentes das duas distribuições de referência.

::: quadro titulo=Componentes dos repositórios do Debian e do Ubuntu | fonte=@debian_reference
| Distribuição | Componente | O que contém |
|---|---|---|
| Debian | `main` | software livre que compõe a distribuição oficial |
| Debian | `contrib` | software livre que depende de software não livre |
| Debian | `non-free` | software que não atende às diretrizes de software livre |
| Debian | `non-free-firmware` | firmware não livre exigido por certos dispositivos |
| Ubuntu | `main` | software livre mantido pela Canonical |
| Ubuntu | `restricted` | drivers proprietários de dispositivos |
| Ubuntu | `universe` | software livre mantido pela comunidade |
| Ubuntu | `multiverse` | software com restrições de licença |
:::

No Debian, só o componente `main` faz parte oficialmente da distribuição, em coerência com o compromisso do projeto com o software livre [@debian_contrato]. O componente `non-free-firmware` foi separado do `non-free` a partir do Debian 12, para que os instaladores pudessem oferecer os firmwares necessários a placas de rede sem fio e de vídeo, tema que você viu no Módulo 3, sem obrigar ninguém a habilitar todo o restante do software não livre. No Ubuntu, a divisão combina dois critérios: a licença (livre ou não) e quem dá manutenção (a empresa ou a comunidade).

### Espelhos

Um único servidor não daria conta de atender usuários do mundo inteiro. Por isso os repositórios são replicados em **espelhos** (*mirrors*): servidores mantidos por universidades, provedores e empresas que copiam periodicamente o conteúdo do repositório principal. Usar um espelho geograficamente próximo costuma tornar os *downloads* mais rápidos. Há espelhos no Brasil para as duas distribuições; os endereços `ftp.br.debian.org` e `br.archive.ubuntu.com` são exemplos de nomes que encaminham para servidores no país.

Hoje é comum que a instalação venha configurada com um endereço genérico, como `deb.debian.org`, que redireciona automaticamente para um servidor próximo por meio de uma rede de distribuição de conteúdo. Para o iniciante, isso significa que raramente é necessário escolher um espelho à mão.

Uma dúvida natural: se qualquer instituição pode manter um espelho, como saber que o espelho não alterou os pacotes? A resposta está nas assinaturas digitais, que veremos ao final da aula. Adiantando: a confiança não está no servidor, e sim na assinatura da distribuição, que o espelho não tem como falsificar.

::: exemplo Descobrindo de onde vem um pacote
O comando `apt policy` (equivalente ao antigo `apt-cache policy`) mostra a versão instalada de um pacote, a versão candidata à instalação e o repositório de origem.

```
$ apt policy bash
bash:
  Instalado: 5.2.37-2+b5
  Candidato: 5.2.37-2+b5
  Tabela de versão:
 *** 5.2.37-2+b5 500
        500 http://deb.debian.org/debian trixie/main amd64 Packages
        100 /var/lib/dpkg/status
```

Leia de baixo para cima: o pacote `bash` está disponível no repositório `deb.debian.org`, suíte `trixie`, componente `main`, arquitetura `amd64`. O número 500 é a prioridade dessa origem, assunto que será situado na Aula 4. A linha com `/var/lib/dpkg/status` indica a versão já instalada.
:::

## O APT e sua relação com o dpkg

Chegamos às ferramentas. No universo Debian, o gerenciamento de pacotes é feito em dois níveis, e entender a divisão de trabalho entre eles evita muita confusão.

No nível mais baixo está o **`dpkg`** (*Debian package*). Ele é o programa que realmente instala, configura e remove pacotes: abre o arquivo `.deb`, extrai os arquivos para os lugares certos, executa os scripts de manutenção e registra tudo no banco de dados de pacotes instalados, que fica em `/var/lib/dpkg`. O `dpkg` é competente, mas limitado de propósito: trabalha apenas com arquivos `.deb` que já estão no disco, não sabe o que é um repositório e não resolve dependências. Se você pedir a ele para instalar um pacote cujas dependências estão faltando, ele avisa do problema e deixa o pacote sem configurar.

No nível mais alto está o **APT** (*Advanced Package Tool*, ferramenta avançada de pacotes). O APT conhece os repositórios, mantém os índices, calcula a solução de dependências, baixa os arquivos necessários, confere as assinaturas e, por fim, chama o `dpkg` para fazer a instalação na ordem correta [@hertzog2022]. Em outras palavras: o APT é o estrategista, e o `dpkg` é o executor. A figura a seguir mostra o caminho completo de um pedido de instalação.

::: figura tipo=fluxo | titulo=O caminho de um pedido de instalação | fonte=@hertzog2022
Pedido: o usuário digita sudo apt install seguido do nome do programa
Consulta: o APT lê os índices locais e calcula as dependências
Confirmação: o APT mostra o que fará e aguarda a resposta do usuário
Download: os arquivos .deb são baixados do repositório para o cache
Verificação: os códigos de verificação de cada arquivo são conferidos
Instalação: o dpkg extrai os arquivos e executa os scripts de manutenção
Registro: o banco de dados de pacotes e os logs são atualizados
:::

Essa mesma divisão em dois níveis existe em outras famílias de distribuições. No mundo Red Hat, por exemplo, o `rpm` faz o papel do `dpkg` e o `dnf` faz o papel do APT. Você verá essas equivalências na Aula 5.

### apt, apt-get, apt-cache e aptitude

APT é o nome do sistema; os comandos que você digita são interfaces para ele. Existem várias, por razões históricas, e é comum o iniciante ficar confuso ao ver tutoriais que usam comandos diferentes para a mesma tarefa.

Os comandos mais antigos são o **`apt-get`**, que instala, atualiza e remove, e o **`apt-cache`**, que pesquisa e consulta informações. Eles existem há décadas, têm comportamento muito estável e continuam presentes em todas as distribuições da família.

O comando **`apt`** é mais recente e foi criado para o uso interativo, isto é, para a pessoa que está digitando no terminal. Ele reúne em um só lugar as funções mais usadas de `apt-get` e de `apt-cache`, mostra barra de progresso, usa cores e traz padrões mais convenientes. A página de manual do `apt` o apresenta como a interface recomendada para o usuário final e avisa que o seu comportamento pode mudar entre versões, o que o torna menos indicado para uso dentro de scripts [@debian_apt]. Daí vem a recomendação prática que seguiremos neste curso: **no terminal, use `apt`; em scripts, use `apt-get`**.

O **`aptitude`** é uma terceira interface, com um modo de tela cheia em texto (navegável por menus) e um resolvedor de dependências que propõe soluções alternativas quando há conflitos. Não vem instalado por padrão nas versões atuais, mas ainda é apreciado por administradores experientes.

::: quadro titulo=Interfaces do sistema de pacotes e quando usar cada uma | fonte=@debian_apt
| Ferramenta | Tipo | Quando usar |
|---|---|---|
| `apt` | linha de comando, interativa | uso diário no terminal |
| `apt-get` e `apt-cache` | linha de comando, estável | scripts e tutoriais antigos |
| `aptitude` | texto, com tela de menus | resolver conflitos difíceis |
| `dpkg` | linha de comando, baixo nível | investigar e reparar pacotes |
| Lojas gráficas | interface gráfica | instalar aplicativos com o mouse |
:::

::: saiba O aviso que aparece quando se usa apt em script
Se você redirecionar a saída do `apt` para um arquivo ou para um *pipe*, ele emite um alerta dizendo que não tem uma interface de linha de comando estável e que deve ser usado com cuidado em scripts. Não é um erro: é só o lembrete de que, para automação, o `apt-get` é a escolha adequada. Quando você escrever os seus primeiros scripts de shell, no Módulo 8, lembre-se desta observação.
:::

### As lojas gráficas

No ambiente gráfico, você encontra programas como o **GNOME Software** (que aparece no menu com o nome "Programas"), a **Central de Aplicativos** do Ubuntu, o **Discover** do KDE Plasma e o **Synaptic**. Todos são interfaces para os mesmos mecanismos. O Synaptic é o mais próximo do APT: mostra pacote por pacote, com todas as bibliotecas. As lojas modernas escondem os pacotes de biblioteca e mostram apenas aplicativos, com capturas de tela e avaliações, e muitas vezes misturam na mesma vitrine pacotes `.deb` e pacotes em formatos universais (Snap e Flatpak), tema da Aula 5.

Qual usar? Para instalar um aplicativo eventual, a loja gráfica é perfeitamente adequada. O terminal passa a compensar quando você quer precisão (saber exatamente o que será instalado ou removido), velocidade, repetição (instalar a mesma lista de programas em várias máquinas), ou quando está diante de um servidor sem interface gráfica. Há ainda uma razão didática: as mensagens de erro do terminal são completas, e é com elas que se aprende a diagnosticar.

::: atencao
Não use duas ferramentas de pacotes ao mesmo tempo. O sistema de pacotes trabalha com uma trava (*lock*) para impedir que dois programas alterem o banco de dados simultaneamente. Se a loja gráfica estiver instalando algo ou buscando atualizações em segundo plano, o `apt` no terminal responderá que não conseguiu obter a trava. Espere a outra operação terminar; não apague arquivos de trava. Esse erro será tratado em detalhe na Aula 4.
:::

## Onde o APT guarda a lista de repositórios

O APT precisa saber em quais repositórios deve buscar pacotes. Essa informação fica em arquivos de texto dentro de `/etc/apt`, e você pode lê-los com os comandos de visualização do Módulo 5. A figura a seguir mostra os principais itens desse diretório.

::: figura tipo=arvore | titulo=Principais itens do diretório /etc/apt
etc
  apt
    sources.list  # lista clássica de repositórios
    sources.list.d  # um arquivo por repositório
      debian.sources  # formato deb822 (exemplo)
    keyrings  # chaves de repositórios adicionados
    trusted.gpg.d  # chaves no esquema antigo
    apt.conf.d  # opções de configuração do APT
    preferences.d  # prioridades de pacotes
:::

Historicamente, tudo ficava em um único arquivo, `/etc/apt/sources.list`. Com o tempo, passou-se a usar também o diretório `/etc/apt/sources.list.d/`, no qual cada repositório adicional ganha o seu próprio arquivo. A vantagem é organizacional: para desativar um repositório, basta remover ou renomear o arquivo correspondente, sem risco de estragar as demais linhas.

Existem hoje **dois formatos** para descrever um repositório, e você precisa reconhecer ambos, porque vai encontrá-los em tutoriais, em máquinas mais antigas e em instalações novas.

### O formato clássico, de uma linha

No formato tradicional, cada repositório ocupa uma linha em um arquivo com extensão `.list`. Veja um exemplo para o Debian 13:

```
deb http://deb.debian.org/debian trixie main non-free-firmware
deb http://deb.debian.org/debian trixie-updates main non-free-firmware
deb http://security.debian.org/debian-security trixie-security main
```

Cada linha tem quatro partes, separadas por espaços:

1. o **tipo**: `deb` para pacotes binários ou `deb-src` para pacotes-fonte;
2. o **endereço** (URI) do repositório;
3. a **suíte**: o codinome da versão, com ou sem sufixo;
4. um ou mais **componentes**.

Opções adicionais podem aparecer entre colchetes logo após o tipo, como `[signed-by=/caminho/da/chave]`, que você estudará na Aula 4. Linhas iniciadas por `#` são comentários, como em quase todos os arquivos de configuração do Linux.

### O formato deb822

O formato mais novo leva o nome de **deb822** e usa arquivos com extensão `.sources`. Em vez de uma linha comprida, cada repositório é descrito por um bloco de campos no estilo "Nome: valor", com blocos separados por uma linha em branco. O mesmo exemplo anterior fica assim:

```
Types: deb
URIs: http://deb.debian.org/debian
Suites: trixie trixie-updates
Components: main non-free-firmware
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg

Types: deb
URIs: http://security.debian.org/debian-security
Suites: trixie-security
Components: main
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg
```

Compare com o formato clássico e você reconhecerá as mesmas quatro informações (tipo, endereço, suíte e componentes), agora com rótulos. O campo `Signed-By` indica o arquivo com a chave pública usada para verificar aquele repositório; o nome exato do arquivo de chaves pode variar conforme a versão da distribuição. As vantagens do deb822 são a legibilidade, a possibilidade de listar várias suítes em um só bloco e a facilidade de desativar um repositório acrescentando o campo `Enabled: no`, sem apagar nada.

Qual dos dois formatos você encontrará na sua máquina? Depende da distribuição, da versão e de como o sistema foi instalado ou atualizado. No Ubuntu, a partir da versão 24.04, os repositórios oficiais passaram a ser descritos no arquivo `/etc/apt/sources.list.d/ubuntu.sources`, em formato deb822, e o antigo `sources.list` ficou apenas com um comentário explicativo [@ubuntu_docs]. No Debian, o formato deb822 é o recomendado nas versões atuais: a documentação do projeto indica o arquivo `/etc/apt/sources.list.d/debian.sources` e informa que o APT do Debian 13 traz o comando `apt modernize-sources` para converter arquivos antigos para o novo formato [@m7_debian_sourceslist]. Sistemas que vieram de atualizações sucessivas podem continuar com o `sources.list` clássico, que segue funcionando. Os dois formatos podem coexistir na mesma máquina, e o APT lê todos os arquivos `.list` e `.sources` que encontrar.

::: exemplo Lendo as fontes configuradas no seu sistema
Como o local e o formato variam, o procedimento seguro é olhar os dois lugares:

```
$ cat /etc/apt/sources.list
$ ls /etc/apt/sources.list.d/
$ cat /etc/apt/sources.list.d/*.sources
```

Se o primeiro comando disser que o arquivo não existe ou mostrar só comentários, o seu sistema usa arquivos `.sources`. Em um Ubuntu recente, a saída do último comando será parecida com esta:

```
Types: deb
URIs: http://archive.ubuntu.com/ubuntu/
Suites: resolute resolute-updates resolute-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

Identifique na sua máquina: qual é o endereço do repositório? Qual é o codinome da versão? Quais componentes estão habilitados? Anote as respostas; você usará essas informações na atividade prática.
:::

Nesta aula, você apenas lê esses arquivos. Editá-los exige `sudo`, cópia de segurança e atenção redobrada, como você aprendeu ao estudar editores de texto no Módulo 6. Um erro de digitação em um arquivo de fontes faz o APT recusar-se a trabalhar até que a linha seja corrigida. A alteração das fontes, com os cuidados necessários, é assunto da Aula 4.

## Índices e cache: o que o APT guarda no seu disco

O APT trabalha sobre cópias locais de informações que vêm da rede. Saber onde elas ficam ajuda a entender três comportamentos que intrigam os iniciantes: por que uma pesquisa funciona sem internet, por que um pacote "não é encontrado" em um sistema recém-instalado e por que o diretório `/var` cresce com o tempo.

O primeiro conjunto de dados são os **índices de pacotes**, guardados em `/var/lib/apt/lists/`. São as cópias dos arquivos de índice de cada repositório configurado. Quando você pesquisa um programa ou pede para instalá-lo, o APT consulta esses arquivos locais, e não o servidor. Por isso os índices precisam ser renovados periodicamente com o comando `apt update`, que será o primeiro comando da próxima aula. Um índice desatualizado descreve um repositório que já mudou: o APT tenta baixar um arquivo que não está mais lá e recebe um erro de "não encontrado".

O segundo conjunto é o **cache de pacotes**, em `/var/cache/apt/archives/`. É para lá que vão os arquivos `.deb` baixados, antes de serem entregues ao `dpkg`. Conforme a versão e a configuração do APT, esses arquivos podem ser apagados logo após a instalação ou permanecer no disco, ocupando espaço; na Aula 3 você aprenderá os comandos de limpeza.

O terceiro é o **banco de dados do `dpkg`**, em `/var/lib/dpkg/`. O arquivo `status` registra todos os pacotes conhecidos pelo sistema e o estado de cada um, e o subdiretório `info` guarda, para cada pacote instalado, a lista de arquivos e os scripts de manutenção. Esse banco de dados é a memória do sistema de pacotes. Ele é formado por arquivos de texto, que você pode ler, mas nunca deve editar à mão.

::: tabela titulo=Diretórios usados pelo sistema de pacotes
| Caminho | Conteúdo | Quem atualiza |
|---|---|---|
| `/etc/apt/` | configuração e lista de repositórios | o administrador |
| `/var/lib/apt/lists/` | índices baixados dos repositórios | `apt update` |
| `/var/cache/apt/archives/` | arquivos `.deb` baixados | `apt install` e `apt upgrade` |
| `/var/lib/dpkg/` | banco de dados de pacotes instalados | `dpkg` |
| `/var/log/apt/` | histórico das operações | o APT |
:::

A localização desses dados segue a lógica do padrão de hierarquia de diretórios: `/etc` para configuração, `/var/lib` para dados de estado que os programas mantêm, `/var/cache` para dados que podem ser apagados e obtidos de novo, e `/var/log` para registros. É um bom exemplo de como a organização que você estudou no Módulo 5 aparece na prática.

Você pode ver um resumo do que o APT conhece com o comando `apt-cache stats`, que informa quantos pacotes estão descritos nos índices locais. O número impressiona e dá a medida do trabalho de curadoria feito por uma distribuição.

## Segurança: assinaturas, chaves e o SecureApt

Voltemos à pergunta deixada em aberto: se os pacotes passam por espelhos mantidos por terceiros e viajam pela internet, o que garante que o arquivo instalado é exatamente aquele que a distribuição publicou? A garantia vem de um mecanismo de assinaturas digitais conhecido na documentação do Debian como SecureApt [@debian_secureapt].

Dois conceitos sustentam o mecanismo. O primeiro é o **resumo criptográfico** (*hash*): um cálculo que transforma qualquer arquivo em uma sequência curta de caracteres, de tal modo que qualquer alteração no arquivo, por menor que seja, produz um resumo completamente diferente. Você usou essa ideia no Módulo 6, ao conferir arquivos com `sha256sum`. O segundo é a **assinatura digital** com par de chaves: a distribuição mantém em segredo uma chave privada, com a qual assina arquivos, e divulga a chave pública correspondente, com a qual qualquer pessoa pode verificar que a assinatura é autêntica. Só quem tem a chave privada consegue produzir uma assinatura válida.

Com esses dois conceitos, forma-se uma **cadeia de confiança** em três elos:

1. A distribuição assina, com a sua chave privada, o arquivo de índice geral da suíte, chamado `Release` (ou `InRelease`, quando a assinatura vem embutida no próprio arquivo).
2. O arquivo `Release` contém os resumos criptográficos dos arquivos de índice de pacotes de cada componente.
3. Cada índice de pacotes contém os resumos criptográficos de todos os arquivos `.deb`.

Quando você executa `apt update`, o APT baixa o arquivo `Release`, verifica a assinatura usando as chaves públicas instaladas no seu sistema e confere se os índices baixados batem com os resumos anunciados. Quando você instala um pacote, o APT confere se o `.deb` baixado bate com o resumo registrado no índice. Se um espelho mal-intencionado, ou alguém no meio do caminho, alterar um único byte de um pacote, o resumo não confere e a instalação é recusada. Se alterar também o índice para disfarçar, o resumo do índice deixa de bater com o `Release`. E o `Release` não pode ser alterado sem invalidar a assinatura.

Repare na elegância da solução: não é preciso assinar individualmente cada um dos milhares de pacotes, nem confiar nos espelhos. Basta confiar em uma chave.

### Onde ficam as chaves

As chaves públicas da própria distribuição chegam ao sistema já na instalação, dentro de um pacote (no Debian, `debian-archive-keyring`; no Ubuntu, `ubuntu-keyring`), e ficam em `/usr/share/keyrings/`. Chaves de repositórios adicionados pelo administrador devem ficar em `/etc/apt/keyrings/`, e cada repositório deve indicar, pela opção `signed-by`, qual chave vale para ele. O diretório `/etc/apt/trusted.gpg.d/` pertence a um esquema mais antigo, em que qualquer chave ali colocada valia para todos os repositórios, o que é menos seguro. Os detalhes práticos desse assunto, incluindo o motivo pelo qual o antigo comando `apt-key` foi abandonado, ficam para a Aula 4.

### O que você verá quando algo estiver errado

Quando a verificação falha, o APT não fica em silêncio. Durante o `apt update`, podem aparecer avisos dizendo que uma assinatura não pôde ser verificada porque a chave pública não está disponível, ou que um repositório não está assinado. O comportamento padrão é proteger você: repositórios sem assinatura válida são ignorados, e o APT se recusa a instalar pacotes que não consegue autenticar.

::: atencao
Diante de um aviso de assinatura inválida ou de chave ausente, nunca "resolva" o problema com opções que desligam a verificação, como `--allow-unauthenticated`, ou com a marcação `trusted=yes` em um repositório. Essas opções existem para situações muito específicas de laboratório. Em uma máquina de uso real, desligar a verificação equivale a aceitar qualquer arquivo que qualquer pessoa consiga colocar no caminho entre o servidor e você. O correto é descobrir por que a verificação falhou; a Aula 4 mostra como.
:::

Dois esclarecimentos completam o quadro. Primeiro: a assinatura garante **origem e integridade**, isto é, que o pacote veio de quem diz ter vindo e não foi alterado. Ela não garante que o programa seja bom ou isento de falhas; essa parte depende do trabalho de revisão e de correção da distribuição e, no caso de repositórios de terceiros, da reputação de quem os mantém. Segundo: como a proteção está na assinatura, e não no canal, os repositórios podem ser servidos tanto por HTTP quanto por HTTPS. O uso de HTTPS acrescenta privacidade (quem observa a rede não vê quais pacotes você baixa) e é cada vez mais comum, mas a autenticidade dos pacotes já está assegurada pela cadeia de assinaturas [@debian_secureapt].

Por fim, um princípio que atravessará todo o módulo: adicionar um repositório ao sistema é um ato de confiança profundo. Como os scripts de manutenção dos pacotes rodam como root, quem controla um repositório configurado na sua máquina pode, em tese, executar qualquer coisa nela na próxima atualização. É a mesma lógica do privilégio mínimo que você estudou no Módulo 6, aplicada à origem dos programas: quanto menos fontes externas, menor a superfície de risco.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** produzir um "raio X" do sistema de pacotes da sua máquina, usando apenas comandos de consulta. Nenhum passo desta atividade altera o sistema, e nenhum exige `sudo`. Tempo estimado: 1 hora e 30 minutos. Registre as respostas em um arquivo `~/curso/mod7/raio-x.txt`.

1. Prepare o diretório de trabalho e o arquivo de anotações: `mkdir -p ~/curso/mod7` e `cd ~/curso/mod7`. Abra o arquivo `raio-x.txt` no editor de sua preferência (o `nano`, por exemplo) em outra janela de terminal, para ir anotando.
2. Identifique a distribuição e a versão com `cat /etc/os-release`. Anote o nome, o número da versão e o codinome (campo `VERSION_CODENAME`).
3. Descubra como as fontes do APT estão configuradas: execute `cat /etc/apt/sources.list` e `ls -l /etc/apt/sources.list.d/`. Anote se o seu sistema usa o formato de uma linha, o formato deb822 ou ambos.
4. Leia o arquivo de fontes principal e monte, no seu arquivo de anotações, um quadro com quatro colunas: tipo, endereço, suíte e componentes. Preencha uma linha para cada repositório configurado.
5. Para cada suíte anotada, escreva ao lado a sua função (versão principal, atualizações de segurança, atualizações da versão estável ou *backports*), com base no que estudou nesta aula.
6. Verifique se existe algum repositório que não pertence à distribuição (de um navegador, por exemplo). Se existir, anote o nome do arquivo e o endereço.
7. Liste as chaves disponíveis com `ls /usr/share/keyrings/` e `ls /etc/apt/keyrings/ /etc/apt/trusted.gpg.d/`. Alguns desses diretórios podem estar vazios ou não existir; anote o que encontrar.
8. Veja o tamanho dos dados locais do APT com `du -sh /var/lib/apt/lists /var/cache/apt/archives`. Se o comando reclamar de permissão em algum subdiretório, ignore o aviso e anote os totais exibidos.
9. Execute `apt-cache stats` e anote o total de nomes de pacotes conhecidos.
10. Conte quantos pacotes estão instalados com `dpkg-query -f '${binary:Package}\n' -W | wc -l`. Compare com o número do passo anterior: que fração do que está disponível você tem instalada?
11. Escolha três programas que você usa (por exemplo, `bash`, `firefox-esr` ou `firefox`, e `libreoffice-writer`) e, para cada um, execute `apt policy NOME`. Anote a versão instalada, a versão candidata e o repositório de origem.
12. Execute `apt depends` para um desses programas e anote quantos pacotes aparecem como "Depende", quantos como "Recomenda" e quantos como "Sugere".
13. Baixe um pacote pequeno sem instalar: `apt download cowsay`. Confirme com `ls -l` que o arquivo está no diretório atual e identifique, no nome do arquivo, o nome do pacote, a versão e a arquitetura.
14. Leia os metadados com `dpkg --info cowsay_*.deb` e liste o conteúdo com `dpkg -c cowsay_*.deb`. Anote em quais diretórios o pacote instalaria arquivos e relacione cada diretório com a função que ele tem na hierarquia estudada no Módulo 5.
15. Finalize o arquivo com um parágrafo de conclusão, respondendo: de onde vêm os programas da minha máquina e o que garante que eles são autênticos?

Guarde o arquivo `raio-x.txt`. Ele servirá de ponto de partida para as atividades das próximas aulas.

### Exercícios de fixação

**Questão 1.** Explique, com suas palavras, a diferença entre os arquivos do programa, os metadados e os scripts de manutenção de um pacote `.deb`.

**Questão 2.** No nome de arquivo `nano_8.4-1_amd64.deb`, o que representa cada um dos três campos separados por sublinhado?

**Questão 3.** Sobre as relações entre pacotes, assinale a alternativa correta.
a) Pacotes listados em `Suggests` são sempre instalados automaticamente.
b) Pacotes listados em `Depends` são opcionais e servem apenas como dica.
c) Pacotes listados em `Recommends` são instalados por padrão, mas podem ser dispensados.
d) O campo `Conflicts` indica que dois pacotes devem ser instalados juntos.
e) O campo `Provides` indica que o pacote está corrompido.

**Questão 4.** Qual é a divisão de trabalho entre o APT e o `dpkg`? Cite uma tarefa que só o APT realiza e uma que é executada pelo `dpkg`.

**Questão 5.** Considere a linha `deb http://deb.debian.org/debian trixie-updates main contrib`. Identifique o tipo, o endereço, a suíte e os componentes.

**Questão 6.** Por que se recomenda usar `apt` no terminal e `apt-get` em scripts?

**Questão 7.** Um colega afirma: "Não uso espelhos porque não confio em servidores de terceiros; alguém pode trocar os pacotes". Com base na cadeia de confiança do SecureApt, explique por que essa preocupação não se sustenta.

**Questão 8.** Em qual diretório ficam os índices de pacotes baixados dos repositórios?
a) `/etc/apt/`
b) `/var/lib/apt/lists/`
c) `/var/cache/apt/archives/`
d) `/usr/share/keyrings/`
e) `/var/log/apt/`

### Pesquisa complementar orientada

1. Acesse a página de manual `apt(8)` no site de manuais do Debian (manpages.debian.org) ou execute `man apt` no terminal. Localize o trecho que explica a diferença entre o `apt` e as ferramentas `apt-get` e `apt-cache`. Produza um resumo de até dez linhas, com suas palavras.
2. Consulte a página "SourcesList" do Wiki do Debian (wiki.debian.org) e a documentação oficial do Ubuntu (help.ubuntu.com) sobre repositórios. Monte um quadro comparando os componentes das duas distribuições e indicando, para cada um, se o software é livre e quem o mantém.
3. Leia a página "SecureApt" do Wiki do Debian. Desenhe, em uma folha ou em um editor de diagramas, a cadeia que vai da chave da distribuição até o arquivo `.deb`, indicando em cada elo o que é verificado.

## Resumo da aula

Nesta aula você construiu o mapa conceitual do gerenciamento de pacotes. Viu que um pacote `.deb` reúne os arquivos de um programa, os metadados que o descrevem e os scripts de manutenção executados na instalação e na remoção. Entendeu que os programas compartilham bibliotecas e por isso dependem uns dos outros, e que os metadados declaram essas relações com precisão suficiente para que uma ferramenta as resolva automaticamente.

Você também comparou dois modelos de distribuição de software. No modelo dos repositórios, a distribuição reúne, testa, assina e publica os programas, e o usuário os pede pelo nome; o resultado é um sistema em que tudo se instala, se atualiza e se remove de modo uniforme. Conheceu a organização dos repositórios em suítes e componentes, o papel dos espelhos e os dois formatos de arquivos de fontes, o clássico de uma linha e o deb822.

Por fim, você distinguiu as ferramentas: o `dpkg`, que instala arquivos `.deb` e mantém o banco de dados local, e o APT, que conhece repositórios, resolve dependências e verifica assinaturas. E compreendeu que a segurança do modelo repousa em uma cadeia de confiança que começa em uma chave e termina em cada arquivo baixado.

Pontos-chave:

- Pacote é a unidade de instalação: arquivos, metadados e scripts de manutenção em um único `.deb`.
- Dependências obrigatórias (`Depends`) são sempre instaladas; recomendações vêm por padrão; sugestões são apenas informadas.
- Repositórios são organizados em suítes (versões) e componentes (categorias de licença e suporte); espelhos são cópias deles.
- O APT planeja, baixa e verifica; o `dpkg` instala e registra.
- No terminal, use `apt`; em scripts, `apt-get`; as lojas gráficas são interfaces para os mesmos mecanismos.
- As fontes ficam em `/etc/apt/sources.list` e em `/etc/apt/sources.list.d/`, nos formatos de uma linha (`.list`) ou deb822 (`.sources`).
- A cadeia de assinaturas garante origem e integridade dos pacotes, independentemente do espelho usado; nunca desligue essa verificação.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de organizações são inventados.*

**Contexto.** A Escola Municipal Professora Tereza Albuquerque, em uma cidade do interior do Ceará, recebeu doze computadores usados, doados por um banco da região. As máquinas vieram sem sistema operacional. O professor de matemática Reginaldo Farias, que cuida do laboratório de informática por conta própria, instalou o Debian em todas, com ajuda de um ex-aluno. Durante dois meses, o laboratório funcionou bem com os programas que vieram na instalação: navegador, suíte de escritório e alguns jogos educativos.

**Problema.** A professora de ciências, Ivone Sampaio, pediu um programa de simulação de planetário para as aulas do sexto ano. Reginaldo, acostumado ao modelo do Windows que usava em casa, pesquisou o nome do programa em um buscador, entrou no primeiro resultado e baixou um arquivo compactado em um site de "downloads gratuitos". Dentro havia um arquivo `.deb` e um texto com instruções: adicionar uma linha ao arquivo de fontes do APT com a marcação `trusted=yes` e instalar o pacote. Ele seguiu os passos em uma das máquinas. O programa abriu, mas, dias depois, aquela máquina passou a exibir janelas de propaganda no navegador, e o comando de atualização começou a mostrar avisos sobre um repositório desconhecido. Preocupado, Reginaldo pediu ajuda a Jussara Menezes, técnica da secretaria de educação.

**Análise.** Jussara começou pelo diagnóstico, sem alterar nada. Leu os arquivos em `/etc/apt/sources.list.d/` e encontrou um arquivo que não pertencia à distribuição, apontando para um servidor sem relação com o projeto do planetário, com a verificação de assinaturas desligada. Explicou a Reginaldo o que isso significava: a partir daquele momento, a máquina aceitaria como legítimo qualquer pacote que aquele servidor oferecesse, e os scripts de manutenção desses pacotes rodariam como root. Não havia como saber, com segurança, tudo o que tinha sido alterado.

Em seguida, ela mostrou o caminho que deveria ter sido o primeiro. Em outra máquina do laboratório, pesquisou o programa nos índices locais do APT e verificou que o simulador de planetário existia no componente `main` do próprio Debian, mantido e assinado pelo projeto. A versão era um pouco anterior à do site do desenvolvedor, mas atendia plenamente às aulas. Com `apt policy`, mostrou a origem do pacote; com `apt depends`, a lista de bibliotecas que seriam instaladas junto.

Para a máquina afetada, Jussara recomendou a reinstalação do sistema, por não ser possível confiar no estado dela, e a troca das senhas usadas ali. Para o laboratório, propôs três regras simples, que Reginaldo afixou na parede: procurar primeiro no repositório oficial; não adicionar fontes de terceiros sem consultar a secretaria; e jamais desligar a verificação de assinaturas. Propôs ainda que apenas a conta de Reginaldo tivesse direito de usar `sudo`, retomando o princípio do privilégio mínimo.

**Desfecho.** O simulador foi instalado nas doze máquinas a partir do repositório oficial, em menos de uma hora. A professora Ivone deu a aula sobre as fases da Lua na semana seguinte. Reginaldo passou a manter um caderno com o registro de tudo o que instala no laboratório.

**Questões para reflexão**

1. Em que momento exato o professor Reginaldo abriu mão das proteções do modelo de repositórios? Que elementos da instrução recebida deveriam ter servido de alerta?
2. Por que a técnica recomendou reinstalar o sistema da máquina afetada, em vez de apenas remover o pacote e o arquivo de fontes estranho?
3. A versão do programa no repositório oficial era anterior à do site do desenvolvedor. Em que situações essa diferença justificaria buscar outra origem, e que cuidados seriam necessários?
4. Que relação existe entre as três regras afixadas no laboratório e o princípio do privilégio mínimo estudado no Módulo 6?
5. Se você fosse responsável por esse laboratório, que rotina adotaria para registrar e revisar os programas instalados?
