# A estrutura de diretórios do Linux

## Objetivos de aprendizagem

- Explicar o princípio "tudo é arquivo" e o que ele significa na prática para quem usa o Linux.
- Descrever a árvore única de diretórios que começa na raiz (`/`) e compará-la com o modelo de letras de unidade do Windows.
- Identificar a finalidade dos principais diretórios definidos pelo padrão FHS e reconhecer a fusão do `/usr` nas distribuições atuais.
- Distinguir os tipos de arquivo existentes no Linux: regular, diretório, link, dispositivo, socket e pipe.
- Escrever e interpretar caminhos absolutos e relativos, usando corretamente `.`, `..` e `~`.
- Aplicar boas práticas de nomes de arquivo e compreender, em nível conceitual, o que são montagem, arquivos de dispositivo e inodes.

## Introdução

Nos módulos anteriores você escolheu uma distribuição, instalou o sistema e aprendeu a se virar no ambiente gráfico: abrir programas, navegar pelas pastas com o gerenciador de arquivos, configurar a impressora. Até aqui, o Linux se comportou de modo parecido com qualquer outro sistema que você já tenha usado. A partir deste módulo, vamos olhar para dentro. E o primeiro lugar para olhar é o modo como o Linux organiza tudo o que guarda: programas, configurações, documentos, registros de funcionamento e até os próprios equipamentos ligados ao computador.

Pense em uma prefeitura. Para funcionar, ela precisa que cada coisa tenha um lugar certo: os processos ficam no protocolo, os contratos no setor de licitações, as fichas dos servidores no departamento pessoal, o material de limpeza no almoxarifado. Quem conhece essa organização encontra qualquer documento em minutos; quem não conhece fica rodando de sala em sala. O Linux também tem a sua "planta do prédio", e ela é surpreendentemente parecida de uma distribuição para outra. Aprender essa planta é o que separa quem apenas usa o sistema de quem o entende.

Se você vem do Windows, algumas coisas vão parecer estranhas no começo. Não existe `C:`, nem `D:`. O pendrive não vira uma letra. Os programas não ficam cada um em sua pasta dentro de "Arquivos de Programas". Maiúsculas e minúsculas fazem diferença no nome dos arquivos. Nada disso é capricho: são decisões de projeto herdadas do Unix, com mais de cinquenta anos de uso, e cada uma delas tem um motivo que você vai conhecer nesta aula.

Esta é uma aula mais conceitual do que as próximas. Vamos usar o gerenciador de arquivos que você já conhece do Módulo 4 e, aqui e ali, mostrar alguns comandos de terminal apenas para ilustrar. Não se preocupe em dominá-los agora: o terminal será apresentado com calma na próxima aula, e os comandos de navegação serão estudados em profundidade na terceira. Por enquanto, o objetivo é construir o mapa mental. Com o mapa na cabeça, os comandos deixam de ser fórmulas decoradas e passam a fazer sentido.

## Tudo é arquivo: a ideia que organiza o sistema

### O que essa frase quer dizer

Você vai ouvir muitas vezes, em livros e em conversas com quem trabalha com Linux, a frase "no Linux, tudo é arquivo". Ela resume uma das decisões mais importantes dos criadores do Unix: em vez de inventar um mecanismo diferente para cada tipo de recurso do computador, o sistema apresenta quase tudo por meio de uma mesma interface, a de arquivo. Um documento de texto é um arquivo, claro. Mas um diretório também é um tipo de arquivo. O disco rígido aparece como um arquivo. O teclado, a tela do terminal e a placa de som aparecem como arquivos. Informações sobre o processador e a memória, fornecidas pelo kernel no momento em que você pergunta, aparecem como arquivos [@tanenbaum2016].

Na prática, isso significa que as mesmas operações básicas — abrir, ler, escrever, fechar — servem para lidar com coisas muito diferentes. O programa que sabe ler um arquivo de texto sabe, sem nenhuma alteração, ler as informações do processador, porque elas são oferecidas no mesmo formato. Um programa que sabe gravar em um arquivo sabe enviar dados para um dispositivo, porque o dispositivo é representado por um arquivo [@silberschatz2015].

A frase é, na verdade, uma simplificação. Nem tudo no sistema é um arquivo guardado em disco; o mais exato seria dizer que quase tudo é acessado por meio de um nome na árvore de diretórios e se comporta como um arquivo. Para os nossos propósitos, a simplificação funciona muito bem, e é por isso que ela se tornou um lema.

### Por que isso importa para você

À primeira vista, pode parecer um detalhe interessante apenas para programadores. Não é. Essa ideia tem três consequências diretas no seu dia a dia com o Linux.

A primeira é que **configurar o sistema é editar arquivos de texto**. Não existe, no Linux, um grande banco de dados central de configurações como o Registro do Windows. As configurações do sistema ficam em arquivos de texto legíveis, quase todos dentro do diretório `/etc`. Para mudar o nome da máquina, a lista de usuários ou o comportamento de um serviço, altera-se um arquivo. Isso torna possível copiar uma configuração de um computador para outro, guardar uma cópia de segurança antes de mexer e comparar a versão antiga com a nova.

A segunda é que **consultar o estado do sistema é ler arquivos**. Quer saber qual é o processador da máquina? Leia `/proc/cpuinfo`. Quanta memória está livre? Leia `/proc/meminfo`. Os programas gráficos de monitoramento que você viu no Módulo 4 fazem exatamente isso por baixo dos panos.

A terceira é que **poucas ferramentas resolvem muitos problemas**. Como tudo tem a mesma "cara", os comandos que você vai aprender nas próximas aulas — para listar, copiar, visualizar e buscar — servem para documentos pessoais, para arquivos de configuração e para informações do kernel. Você aprende uma vez e usa em todo lugar [@shotts2019].

::: exemplo Lendo informações do kernel como se fossem um arquivo
O comando `cat` mostra o conteúdo de um arquivo de texto (você vai estudá-lo na última aula deste módulo). Veja o que acontece quando ele é usado no "arquivo" `/proc/version`:

```
$ cat /proc/version
Linux version 6.12.48+deb13-amd64 (debian-kernel@lists.debian.org) ...
```

Esse arquivo não existe no disco. O kernel monta a resposta no instante em que alguém tenta lê-lo. Para quem lê, porém, não há diferença: é um arquivo de texto como qualquer outro. O número de versão que aparece na sua máquina será diferente do mostrado aqui, pois depende do kernel instalado.
:::

::: saiba De onde vem essa ideia
O princípio nasceu com o Unix, nos Laboratórios Bell, no início da década de 1970, e foi mantido por todos os sistemas que seguiram essa tradição, entre eles o Linux, os BSDs e o macOS. A história desses sistemas foi contada no Módulo 1. Aqui, interessa perceber que o modo de organizar arquivos que você está aprendendo não é uma particularidade de uma distribuição: é uma herança compartilhada por toda a família Unix, o que torna esse conhecimento durável e reaproveitável.
:::

### Erro comum: achar que "arquivo" é só o que está no disco

Um engano frequente de quem começa é tentar "abrir" tudo o que encontra na árvore de diretórios com um editor de texto, ou imaginar que todo arquivo ocupa espaço em disco. Arquivos de dispositivo, por exemplo, não guardam dados: são portas de comunicação com o equipamento. Abrir um deles com um editor não mostra nada de útil e, no caso de dispositivos de disco, gravar neles sem saber o que se está fazendo pode destruir dados. Mais adiante nesta aula você vai aprender a reconhecer cada tipo de arquivo e a saber em quais se pode mexer com tranquilidade.

## Uma árvore única: a raiz e a diferença em relação ao Windows

### A raiz e os galhos

No Linux, todos os arquivos e diretórios do sistema pertencem a uma única estrutura hierárquica, em forma de árvore invertida. No topo está o **diretório raiz**, representado por uma barra: `/`. Dentro dele ficam os diretórios de primeiro nível, como `/home`, `/etc` e `/usr`. Dentro de cada um, outros diretórios e arquivos, e assim por diante. Qualquer arquivo do sistema pode ser localizado descrevendo o percurso da raiz até ele, e esse percurso é o que chamamos de **caminho** [@fhs2015].

Um detalhe de vocabulário: no ambiente gráfico, costuma-se dizer "pasta"; na linha de comando e na documentação técnica, diz-se **diretório**. As duas palavras se referem à mesma coisa. Nesta apostila usaremos "diretório" quando o assunto for o sistema e "pasta" quando estivermos falando do gerenciador de arquivos gráfico.

A figura a seguir mostra os primeiros níveis da árvore de um sistema Debian ou Ubuntu típico, com o diretório pessoal da usuária `maria`, que usaremos como exemplo ao longo de todo o módulo.

::: figura tipo=arvore | titulo=Visão simplificada da árvore de diretórios de um sistema Linux | fonte=@fhs2015
/  # diretório raiz
  boot  # arquivos de inicialização
  dev  # arquivos de dispositivo
  etc  # configurações do sistema
  home  # diretórios pessoais
    maria
      Documentos
      Downloads
      Imagens
  media  # mídias removíveis
  root  # pasta pessoal do administrador
  tmp  # arquivos temporários
  usr  # programas e bibliotecas
  var  # dados variáveis
:::

Observe que a barra tem dois papéis. Sozinha, no início, ela é o nome do diretório raiz. No meio de um caminho, ela é apenas o separador entre um diretório e o que está dentro dele. Assim, em `/home/maria/Documentos`, a primeira barra é a raiz; as outras duas separam `home` de `maria` e `maria` de `Documentos`. Note também que a barra do Linux é a barra comum (`/`), e não a barra invertida (`\`) usada nos caminhos do Windows.

### Onde foram parar o C: e o D:?

No Windows, cada unidade de armazenamento recebe uma letra, e cada letra é o topo de uma árvore separada. O disco principal é `C:`, uma segunda partição pode ser `D:`, o pendrive vira `E:` ou `F:`, conforme a ordem em que é conectado. Existem, portanto, várias árvores, uma por unidade.

No Linux existe **uma única árvore**, não importa quantos discos, partições ou pendrives estejam ligados ao computador. Cada unidade de armazenamento é "encaixada" em algum diretório da árvore, num procedimento chamado **montagem**, que estudaremos mais adiante nesta aula. O diretório onde ela é encaixada passa a mostrar o conteúdo daquela unidade. Para quem usa, tudo é uma continuação natural da mesma árvore: você não precisa saber se `/home` está no mesmo disco que `/` ou em outro para trabalhar com os seus arquivos [@ward2021].

Essa escolha tem uma vantagem prática importante. Como o caminho não depende da unidade física, é possível mudar onde os dados estão guardados sem mudar o endereço deles. Se o disco de uma pequena empresa ficar cheio, o administrador pode instalar um segundo disco e montá-lo em `/home`. Para os usuários e para os programas, os arquivos continuam exatamente no mesmo caminho de antes.

A figura a seguir resume as principais diferenças entre os dois modelos.

::: figura tipo=comparativo | titulo=Organização de arquivos no Windows e no Linux
Windows | Uma árvore por unidade (C, D, E); Separador é a barra invertida; Nomes não diferenciam maiúsculas; Pendrive recebe uma letra; Programas em pastas próprias
Linux | Uma única árvore a partir de /; Separador é a barra comum; Nomes diferenciam maiúsculas; Pendrive é montado em um diretório; Arquivos separados por função
:::

### Organização por função, e não por programa

O último item da figura merece uma explicação, porque é uma das maiores mudanças de mentalidade para quem migra. No Windows, um programa instalado costuma ficar inteiro em uma pasta própria: executável, bibliotecas, ajuda e arquivos de configuração, tudo junto. No Linux, a tradição é outra: os arquivos são distribuídos pela árvore conforme a **função** que desempenham. Os executáveis de todos os programas ficam juntos em um diretório; as bibliotecas, em outro; as configurações, em outro; a documentação, em outro [@nemeth2018].

Tome como exemplo um navegador de internet instalado pelo gerenciador de pacotes. O executável vai para `/usr/bin`, as bibliotecas e os componentes internos para `/usr/lib`, os ícones e a documentação para `/usr/share`, as configurações gerais para `/etc`, e as preferências e o histórico de cada usuário para um diretório oculto dentro da pasta pessoal de cada um. Parece bagunça, mas é o contrário: como cada tipo de arquivo tem lugar certo, é fácil fazer cópia de segurança só das configurações, compartilhar bibliotecas entre programas e saber onde procurar quando algo dá errado. Quem cuida de saber quais arquivos pertencem a qual programa é o gerenciador de pacotes, assunto do Módulo 7.

::: atencao
Por causa dessa organização, **não se desinstala um programa no Linux apagando uma pasta**. Os arquivos estão espalhados pela árvore, e apagar um pedaço deixa o sistema em estado inconsistente. A remoção correta é feita pelo gerenciador de pacotes, como você verá no Módulo 7. Também não se "instala" um programa copiando arquivos avulsos para os diretórios do sistema.
:::

## O padrão FHS e os diretórios de primeiro nível

### O que é o FHS

Se cada distribuição organizasse os diretórios a seu modo, seria impossível escrever um livro, um manual ou um programa que funcionasse em todas elas. Para evitar isso existe o *Filesystem Hierarchy Standard* (FHS), o padrão de hierarquia do sistema de arquivos. Trata-se de um documento, hoje mantido pela Linux Foundation, que define quais diretórios devem existir, para que serve cada um e que tipo de arquivo deve ser colocado em cada lugar. A versão em vigor é a 3.0 [@fhs2015].

O FHS não é uma lei, e sim um acordo. As principais distribuições o seguem de perto, com pequenas variações. É por isso que o conhecimento desta aula vale para Debian, Ubuntu, Fedora, openSUSE e praticamente qualquer outra distribuição que você venha a usar.

O padrão organiza os arquivos segundo duas distinções que ajudam a entender a lógica do conjunto:

- **Compartilháveis ou não compartilháveis**: arquivos compartilháveis poderiam ser usados por várias máquinas de uma rede (os programas, por exemplo); os não compartilháveis são específicos de um computador (as configurações daquela máquina).
- **Estáticos ou variáveis**: arquivos estáticos só mudam quando o administrador intervém ou quando o sistema é atualizado (programas, bibliotecas, documentação); os variáveis mudam durante o funcionamento normal (registros de eventos, filas de impressão, bancos de dados).

Saber disso ajuda a explicar, por exemplo, por que os programas ficam em `/usr` (estático) e os registros em `/var` (variável): assim é possível tratar cada parte de forma diferente em cópias de segurança, em particionamento e em proteção contra gravação.

O quadro a seguir apresenta um resumo dos diretórios de primeiro nível. Em seguida, cada grupo será comentado em detalhe.

::: quadro titulo=Diretórios de primeiro nível e sua finalidade | fonte=@fhs2015
| Diretório | Finalidade | Exemplo de conteúdo |
|---|---|---|
| `/bin` | comandos essenciais para todos os usuários | `ls`, `cp`, `cat` |
| `/sbin` | comandos essenciais de administração | `fsck`, `reboot` |
| `/lib` | bibliotecas essenciais e módulos do kernel | `/lib/modules` |
| `/etc` | configurações da máquina | `/etc/hostname` |
| `/home` | diretórios pessoais dos usuários | `/home/maria` |
| `/root` | diretório pessoal do administrador | arquivos do root |
| `/var` | dados que mudam com o uso | `/var/log` |
| `/tmp` | arquivos temporários | arquivos de sessão |
| `/usr` | programas, bibliotecas e dados somente leitura | `/usr/bin`, `/usr/share` |
| `/opt` | programas adicionais de terceiros | `/opt/nomedoprograma` |
| `/boot` | arquivos do carregador de inicialização | kernel, GRUB |
| `/dev` | arquivos de dispositivo | `/dev/sda`, `/dev/null` |
| `/proc` | informações do kernel e dos processos | `/proc/cpuinfo` |
| `/sys` | informações de dispositivos e do kernel | `/sys/class` |
| `/run` | dados de execução desde a inicialização | arquivos de PID |
| `/media` | ponto de montagem de mídias removíveis | pendrives |
| `/mnt` | ponto de montagem temporário | montagens manuais |
| `/srv` | dados de serviços oferecidos pela máquina | sites, arquivos |
:::

### Programas e bibliotecas essenciais: /bin, /sbin e /lib

O diretório `/bin` (de *binaries*, binários) guarda os comandos essenciais que qualquer usuário pode executar: listar arquivos, copiar, mover, mostrar conteúdo. O `/sbin` (de *system binaries*) guarda comandos essenciais voltados à administração do sistema, como os que verificam discos, configuram a rede em baixo nível ou desligam a máquina. Em geral, os comandos de `/sbin` exigem privilégios de administrador para ter efeito.

O diretório `/lib` contém as **bibliotecas** compartilhadas de que esses comandos precisam para funcionar. Uma biblioteca é um conjunto de código pronto que vários programas usam, o equivalente aproximado aos arquivos `.dll` do Windows; no Linux, elas costumam ter nomes terminados em `.so` (de *shared object*). É também dentro de `/lib`, no subdiretório `/lib/modules`, que ficam os módulos do kernel, as peças que permitem ao sistema reconhecer equipamentos, como você viu no Módulo 3. Em sistemas de 64 bits, é comum existir ainda o `/lib64`, com a mesma finalidade.

Historicamente, a separação entre "essenciais" (em `/bin`, `/sbin` e `/lib`) e "demais programas" (em `/usr`) existia porque o `/usr` podia estar em outro disco, montado só depois que o sistema já estivesse parcialmente no ar. Os comandos necessários para chegar a esse ponto precisavam estar na partição raiz. Guarde essa informação, pois ela explica a fusão do `/usr`, que veremos logo adiante.

### Configurações: /etc

O `/etc` é o diretório das configurações do sistema, válidas para aquela máquina específica. O nome vem de *et cetera*: nos primeiros tempos do Unix, era o lugar do que não se encaixava em outro canto, e com o tempo especializou-se em configuração. O FHS determina que ali fiquem arquivos de configuração estáticos, e não programas executáveis [@fhs2015].

Alguns exemplos que você encontrará em qualquer sistema: `/etc/hostname` guarda o nome da máquina; `/etc/passwd` lista as contas de usuário (assunto do Módulo 6); `/etc/fstab` descreve quais partições são montadas na inicialização; `/etc/apt` reúne as configurações do gerenciador de pacotes em sistemas da família Debian (Módulo 7). Programas maiores costumam ter um subdiretório próprio, como `/etc/cups` para o sistema de impressão.

Quase tudo em `/etc` é texto puro, que pode ser lido por qualquer usuário, mas só pode ser alterado pelo administrador. Essa é uma boa notícia para o seu aprendizado: você pode abrir e ler esses arquivos à vontade, sem risco de estragar nada, e aprender muito com os comentários que eles trazem.

::: exemplo Descobrindo o nome da máquina em um arquivo de configuração
O nome do computador, que aparece no *prompt* do terminal e na rede, fica em um arquivo de uma única linha:

```
$ cat /etc/hostname
notebook
```

Não existe mágica: o sistema lê esse arquivo durante a inicialização. Do mesmo modo, a identificação da distribuição instalada fica em `/etc/os-release`, um arquivo de texto que você pode abrir até pelo editor gráfico.
:::

### Os lugares das pessoas: /home e /root

O `/home` contém os **diretórios pessoais** dos usuários comuns. Cada conta tem ali um diretório com o seu nome: o da usuária `maria` é `/home/maria`. É o equivalente a `C:\Users\maria` no Windows. Dentro dele ficam os documentos, as imagens, os downloads e também as configurações pessoais de cada programa, guardadas em arquivos e diretórios ocultos, como você viu ao estudar o backup de configurações no Módulo 4.

O diretório pessoal é o território do usuário: é o único lugar da árvore, além dos diretórios temporários, onde uma conta comum pode criar, alterar e apagar arquivos livremente. Fora dali, o usuário comum, em regra, só lê. Essa separação é uma das bases da segurança do Linux: um descuido seu, ou um programa mal-intencionado executado com a sua conta, alcança os seus arquivos, mas não os arquivos do sistema nem os de outros usuários. O funcionamento detalhado dessas permissões é assunto do Módulo 6.

Já o `/root` é o diretório pessoal do usuário **root**, o administrador do sistema. Ele fica fora do `/home` de propósito: se o `/home` estiver em outra partição e essa partição apresentar defeito, o administrador ainda consegue entrar no sistema e ter o seu diretório disponível para fazer os reparos.

::: atencao
Não confunda três coisas que têm nomes parecidos: o **diretório raiz** (`/`), topo da árvore; o diretório **`/root`**, pasta pessoal do administrador; e o **usuário root**, a conta de administrador. Em português, "raiz" e "root" são a mesma palavra traduzida, e por isso a confusão é comum em conversas e em tutoriais. Quando alguém disser "coloque na raiz", normalmente está falando de `/`; "entre como root" refere-se à conta.
:::

### Dados que mudam: /var e /tmp

O `/var` (de *variable*) guarda os dados que o sistema produz e modifica durante o funcionamento. Os subdiretórios mais importantes para um iniciante são:

- `/var/log`: os **registros** (*logs*), arquivos em que o sistema e os serviços anotam o que acontece. É o primeiro lugar a consultar quando algo não funciona.
- `/var/cache`: dados guardados para acelerar operações, que podem ser recriados se forem apagados, como os pacotes baixados pelo APT.
- `/var/lib`: informações de estado que os programas precisam preservar entre uma execução e outra, como o banco de dados de pacotes instalados.
- `/var/spool`: filas de tarefas aguardando processamento, como trabalhos de impressão.
- `/var/tmp`: arquivos temporários que devem ser preservados entre reinicializações.

Como o `/var` cresce com o uso, é um dos candidatos clássicos a encher o disco. Um serviço com problema, que escreve mensagens de erro sem parar, pode gerar registros gigantescos. Voltaremos a isso no estudo de caso desta aula.

O `/tmp` é o lugar dos arquivos temporários, que os programas criam durante o uso e que não precisam sobreviver. Qualquer usuário pode gravar ali. O FHS avisa que os programas não devem presumir que arquivos em `/tmp` sejam preservados entre uma execução e outra, e muitas distribuições limpam esse diretório a cada inicialização ou periodicamente; em algumas, ele fica na memória RAM, e não no disco [@fhs2015].

::: atencao
Nunca guarde trabalho importante em `/tmp`. É comum o iniciante salvar ali "só por enquanto" um arquivo baixado ou um documento em andamento e descobrir, depois de reiniciar o computador, que ele desapareceu. Para arquivos seus, use sempre o diretório pessoal.
:::

### A maior parte do sistema: /usr, /opt e /srv

O `/usr` é, em geral, o maior diretório de uma instalação. Ele reúne praticamente todos os programas, as bibliotecas e os dados que vêm com a distribuição e que não mudam no uso diário. Apesar da aparência, o nome não significa "usuário" no sentido de pasta pessoal; hoje costuma ser lido como "recursos do sistema para os usuários". Seus principais subdiretórios são:

- `/usr/bin`: a grande maioria dos comandos e programas do sistema.
- `/usr/sbin`: programas de administração não essenciais à inicialização.
- `/usr/lib`: bibliotecas e componentes internos dos programas.
- `/usr/share`: dados independentes de arquitetura, como ícones, fontes, traduções e documentação. A documentação dos pacotes fica em `/usr/share/doc` e as páginas de manual em `/usr/share/man`, que você usará na última aula do módulo.
- `/usr/local`: área reservada ao administrador para instalar programas por conta própria, fora do controle do gerenciador de pacotes. Tem a mesma estrutura interna (`/usr/local/bin`, `/usr/local/lib` etc.) e não é tocada pelas atualizações da distribuição.

O `/opt` (de *optional*) destina-se a pacotes de software adicionais, normalmente programas de terceiros distribuídos fora dos repositórios, que preferem manter todos os seus arquivos juntos em um subdiretório próprio, num estilo mais parecido com o do Windows. Alguns navegadores e aplicativos comerciais instalam-se dessa forma.

O `/srv` (de *service*) foi pensado para os dados que a máquina oferece a outras por meio de serviços, como os arquivos de um site ou de um servidor de arquivos. Em um computador pessoal, ele normalmente está vazio. Vale saber, porém, que nem todo programa segue essa recomendação: muitos servidores web, por tradição, guardam os sites em `/var/www`.

### A fusão do /usr

Agora você tem condições de entender uma mudança importante das distribuições atuais. Como vimos, a divisão entre `/bin` e `/usr/bin` (e entre `/sbin` e `/usr/sbin`, `/lib` e `/usr/lib`) existia para permitir que o `/usr` ficasse em outro disco. Com o tempo, essa necessidade desapareceu, e manter dois lugares para a mesma coisa só gerava dúvidas sobre onde cada comando deveria ficar.

A solução adotada pelas principais distribuições foi a **fusão do `/usr`** (em inglês, *merged /usr* ou *usrmerge*): todo o conteúdo passou a ficar em `/usr`, e os diretórios `/bin`, `/sbin` e `/lib` da raiz tornaram-se apenas **links simbólicos**, espécies de atalhos, que apontam para `/usr/bin`, `/usr/sbin` e `/usr/lib`. O Debian e o Ubuntu atuais, assim como o Fedora, funcionam dessa maneira [@ward2021].

Você pode conferir isso no seu sistema. Na saída a seguir, a seta indica que `/bin` não é um diretório de verdade, e sim um link para `usr/bin`:

```
$ ls -ld /bin /sbin /lib
lrwxrwxrwx 1 root root 7 mar 10 09:12 /bin -> usr/bin
lrwxrwxrwx 1 root root 7 mar 10 09:12 /lib -> usr/lib
lrwxrwxrwx 1 root root 8 mar 10 09:12 /sbin -> usr/sbin
```

Para o uso cotidiano, nada muda: os caminhos antigos continuam funcionando, justamente por causa dos links. O comando `ls` pode ser chamado tanto por `/bin/ls` quanto por `/usr/bin/ls`, pois os dois caminhos levam ao mesmo arquivo. Mas é bom saber da fusão para não estranhar quando um livro mais antigo disser que determinado comando "fica em `/bin`" e você o encontrar em `/usr/bin`.

### Inicialização: /boot

O `/boot` guarda o que é necessário para o computador iniciar o sistema: a imagem do kernel (arquivos cujo nome começa por `vmlinuz`), o disco de RAM inicial (arquivos `initrd.img`) e os arquivos do carregador de inicialização GRUB, que você conheceu no Módulo 3. Em máquinas com UEFI, a partição EFI costuma ser montada em `/boot/efi`.

É um diretório para olhar, não para mexer. Apagar um arquivo dali pode impedir o sistema de ligar. A manutenção do `/boot`, como a remoção de kernels antigos, é feita pelo gerenciador de pacotes.

### Diretórios virtuais: /dev, /proc, /sys e /run

Estes quatro diretórios têm algo em comum: o conteúdo deles não está gravado no disco. Ele é criado pelo kernel e pelo sistema na memória, a cada inicialização, e some quando a máquina é desligada. São a expressão mais clara do princípio "tudo é arquivo".

O `/dev` (de *devices*) contém os **arquivos de dispositivo**, que representam os equipamentos reais e alguns dispositivos virtuais. Dedicaremos uma seção a ele mais adiante.

O `/proc` é uma janela para dentro do kernel. Ali aparecem arquivos com informações sobre o processador (`/proc/cpuinfo`), a memória (`/proc/meminfo`), os sistemas de arquivos montados (`/proc/mounts`) e um diretório numerado para cada **processo** — cada programa em execução — com os dados daquele processo. Processos serão estudados no Módulo 8.

O `/sys` é um parente mais novo e mais organizado do `/proc`, voltado a expor os dispositivos e os subsistemas do kernel de forma estruturada. É por meio dele que o sistema ajusta, por exemplo, o brilho da tela de um notebook. O FHS trata `/proc` e `/sys` em um anexo específico para o Linux, pois eles não existem do mesmo modo em outros sistemas da família Unix [@fhs2015].

O `/run` guarda informações de execução válidas desde a última inicialização: quais serviços estão ativos, arquivos de trava, pontos de comunicação entre programas. Ele foi introduzido justamente na versão 3.0 do padrão, em substituição ao antigo `/var/run`, que hoje costuma ser um link para `/run`.

::: saiba Por que esses arquivos têm tamanho zero
Se você listar os arquivos de `/proc` com detalhes, verá que quase todos aparecem com tamanho 0, embora tenham conteúdo quando lidos. Isso acontece porque eles não são armazenados em lugar nenhum: o texto é gerado pelo kernel no momento da leitura, e o sistema não tem como saber de antemão quantos caracteres a resposta terá. É mais um lembrete de que "arquivo", no Linux, é uma forma de acesso, e não necessariamente algo gravado em disco [@ward2021].
:::

### Pontos de montagem: /media e /mnt

Os dois últimos diretórios do quadro servem para "encaixar" outras unidades na árvore. O `/media` é o local das mídias removíveis: pendrives, HDs externos, cartões de memória. Em sistemas Debian e Ubuntu com ambiente gráfico, quando a usuária `maria` conecta um pendrive com o rótulo `TRABALHOS`, o conteúdo dele normalmente aparece em `/media/maria/TRABALHOS`. Em outras distribuições, o local pode ser `/run/media/maria/TRABALHOS`; a lógica é a mesma.

O `/mnt` é um ponto de montagem temporário, reservado ao administrador para montar manualmente algum sistema de arquivos durante uma manutenção, como o disco de outro computador que precisa ser recuperado.

### Diretórios que você pode encontrar e que não estão no padrão

Ao listar a raiz do seu sistema, talvez apareçam nomes que não constam do quadro. Alguns exemplos comuns: `/lost+found`, criado por certos sistemas de arquivos para guardar fragmentos recuperados depois de uma verificação de disco; `/snap`, usado pelo sistema de pacotes Snap no Ubuntu (Módulo 7); e arquivos de troca como `/swap.img` ou `/swapfile`. Nenhum deles deve ser apagado. O que **não** deve acontecer é você mesmo criar diretórios novos diretamente na raiz para guardar coisas suas: o lugar dos seus arquivos é o seu diretório pessoal.

## Tipos de arquivo

### Sete tipos, e nenhum deles depende da extensão

No Windows, estamos acostumados a identificar um arquivo pela extensão: `.docx` é um documento, `.exe` é um programa. No Linux, a extensão é apenas parte do nome, uma convenção útil para as pessoas e para alguns programas, mas o sistema não depende dela. Um arquivo de texto pode se chamar `notas`, sem extensão alguma, e continuar sendo um arquivo de texto. Um programa executável quase nunca tem extensão.

Quando se fala em **tipo de arquivo** no Linux, a referência é outra: trata-se da natureza do objeto do ponto de vista do sistema. Existem sete tipos, e cada um é identificado por um caractere na primeira coluna da listagem detalhada produzida pelo comando `ls -l`, que estudaremos na terceira aula [@coreutils_manual]. O quadro a seguir os resume.

::: quadro titulo=Tipos de arquivo no Linux e sua identificação na listagem detalhada | fonte=@coreutils_manual
| Símbolo | Tipo | O que é | Exemplo |
|---|---|---|---|
| `-` | arquivo regular | dados comuns: texto, imagem, programa | `/etc/hostname` |
| `d` | diretório | lista de nomes de outros arquivos | `/home` |
| `l` | link simbólico | nome que aponta para outro caminho | `/bin` |
| `b` | dispositivo de bloco | acesso a discos e partições | `/dev/sda` |
| `c` | dispositivo de caractere | acesso a terminais, teclado, som | `/dev/tty` |
| `s` | socket | canal de comunicação entre programas | arquivos em `/run` |
| `p` | pipe nomeado | canal de mão única entre programas | criado sob demanda |
:::

### Arquivos regulares e diretórios

O **arquivo regular** é o que todo mundo entende por arquivo: uma sequência de dados com um nome. Pode ser um texto, uma planilha, uma foto, uma música ou um programa executável. Para o sistema, todos são a mesma coisa, apenas bytes; quem dá significado ao conteúdo é o programa que o abre.

O **diretório** é um arquivo especial cujo conteúdo é uma lista: os nomes dos arquivos que ele "contém" e a indicação de onde encontrar cada um. Guarde esta ideia, pois ela será importante quando falarmos de inodes: o diretório não guarda os arquivos dentro de si, como uma caixa; ele guarda uma relação de nomes, como um índice.

### Links

Um **link simbólico** (*symbolic link* ou *symlink*) é um arquivo cujo conteúdo é o caminho de outro arquivo ou diretório. Quando um programa tenta abrir o link, o sistema o redireciona automaticamente para o destino. É parecido com um atalho do Windows, com a diferença de que funciona para qualquer programa, e não só no ambiente gráfico. Você já viu três exemplos nesta aula: `/bin`, `/sbin` e `/lib` em sistemas com a fusão do `/usr`.

Existe também o **link físico** (*hard link*), que não é um tipo de arquivo à parte, e sim um segundo nome para o mesmo arquivo. A diferença entre os dois e a forma de criá-los com o comando `ln` serão estudadas na quarta aula deste módulo.

### Dispositivos, sockets e pipes

Os **arquivos de dispositivo** são a forma como o kernel dá acesso aos equipamentos. Dividem-se em dois grupos. Os **dispositivos de bloco** transferem dados em blocos de tamanho fixo e permitem acessar qualquer posição diretamente; é o caso de discos, partições e pendrives. Os **dispositivos de caractere** transferem dados como um fluxo contínuo, um caractere após o outro; é o caso de terminais, teclados, mouses e placas de som [@tanenbaum2016].

Os **sockets** e os **pipes nomeados** (também chamados de FIFO) são canais de comunicação entre programas que estão rodando na mesma máquina. Por meio de um socket, por exemplo, os aplicativos gráficos conversam com o serviço que desenha as janelas na tela. Como iniciante, você não vai criar nem manipular esses arquivos; basta reconhecê-los quando aparecerem em uma listagem e saber que não são documentos.

::: exemplo Reconhecendo tipos pela primeira letra
Observe a listagem a seguir, que reúne objetos de tipos diferentes. Concentre-se apenas no primeiro caractere de cada linha.

```
$ ls -ld /etc/hostname /home /bin /dev/sda /dev/tty
-rw-r--r-- 1 root root      9 mar 10 09:20 /etc/hostname
drwxr-xr-x 3 root root   4096 mar 10 09:25 /home
lrwxrwxrwx 1 root root      7 mar 10 09:12 /bin -> usr/bin
brw-rw---- 1 root disk   8, 0 dez  3 08:01 /dev/sda
crw-rw-rw- 1 root tty    5, 0 dez  3 08:01 /dev/tty
```

Pela ordem: um arquivo regular (`-`), um diretório (`d`), um link simbólico (`l`), um dispositivo de bloco (`b`, o primeiro disco) e um dispositivo de caractere (`c`, o terminal). As demais colunas serão explicadas na terceira aula.
:::

## Caminhos absolutos e relativos

### O endereço completo: caminho absoluto

Um **caminho absoluto** descreve a localização de um arquivo a partir da raiz. Ele sempre começa com `/` e não depende de onde você está. O caminho `/home/maria/Documentos/curriculo.odt` identifica o mesmo arquivo para qualquer usuário, em qualquer momento, a partir de qualquer ponto da árvore. É como um endereço postal completo, com estado, cidade, bairro, rua e número: serve para um carteiro que venha de qualquer lugar do país.

### O endereço a partir de onde se está: caminho relativo

No terminal, você está sempre "dentro" de algum diretório, chamado **diretório de trabalho** ou diretório atual. Um **caminho relativo** descreve a localização de um arquivo a partir desse ponto, e por isso não começa com barra. Se o diretório atual for `/home/maria`, o caminho relativo `Documentos/curriculo.odt` indica o mesmo arquivo do exemplo anterior. É como dizer "segunda porta à esquerda": a instrução só faz sentido para quem está no corredor certo [@shotts2019].

A regra para distinguir os dois é simples e não tem exceção: **se começa com `/`, é absoluto; se não começa, é relativo**. (Um caminho iniciado por `~` também é tratado como absoluto, como veremos a seguir, pois o til é substituído por um caminho que começa com barra.)

Qual dos dois usar? Os caminhos relativos são mais curtos e práticos quando se trabalha dentro de uma mesma área, como uma pasta de projeto. Os absolutos são mais seguros quando não pode haver dúvida sobre o alvo: em instruções escritas para outra pessoa, em arquivos de configuração e em comandos que apagam ou sobrescrevem dados.

### Três nomes especiais: ponto, dois-pontos e til

Para escrever caminhos relativos com eficiência, o Linux oferece três abreviações que você usará o tempo todo.

- **`.` (um ponto)** representa o próprio diretório atual. Parece inútil, mas serve para dizer "aqui" de forma explícita, por exemplo ao copiar um arquivo de outro lugar para o diretório em que você está.
- **`..` (dois pontos seguidos)** representa o **diretório pai**, isto é, o que fica um nível acima do atual. Se você está em `/home/maria/Documentos`, então `..` é `/home/maria`. Os dois-pontos podem ser encadeados: `../..` sobe dois níveis.
- **`~` (til)** representa o diretório pessoal do usuário que está digitando. Para a usuária `maria`, `~` equivale a `/home/maria`, e `~/Documentos` equivale a `/home/maria/Documentos`. Quem faz essa substituição é o *shell*, o programa que interpreta os comandos, antes mesmo de executá-los [@bash_manual].

Os nomes `.` e `..` não são um truque do terminal: eles existem de verdade como entradas dentro de cada diretório, criadas automaticamente pelo sistema. Na raiz, que não tem pai, `..` aponta para a própria raiz.

::: exemplo Lendo caminhos relativos passo a passo
Suponha a estrutura mostrada na figura a seguir e imagine que o diretório atual é `/home/maria/Documentos/escola`.

- `notas.ods` → arquivo dentro do diretório atual: `/home/maria/Documentos/escola/notas.ods`.
- `./notas.ods` → o mesmo arquivo; o `./` apenas explicita "aqui".
- `../trabalho/relatorio.odt` → sobe um nível (para `Documentos`) e desce em `trabalho`: `/home/maria/Documentos/trabalho/relatorio.odt`.
- `../../Imagens` → sobe dois níveis (para `/home/maria`) e desce em `Imagens`: `/home/maria/Imagens`.
- `~/Downloads` → `/home/maria/Downloads`, não importa onde você esteja.

O método para ler qualquer caminho relativo é sempre o mesmo: parta do diretório atual e ande um passo para cada trecho entre barras, subindo quando encontrar `..`.
:::

::: figura tipo=arvore | titulo=Estrutura usada no exemplo de caminhos relativos
/home/maria
  Documentos
    escola  # diretório atual no exemplo
      notas.ods
      horario.pdf
    trabalho
      relatorio.odt
  Downloads
  Imagens
:::

### Erros comuns com caminhos

O erro mais frequente é esquecer a barra inicial e transformar, sem querer, um caminho absoluto em relativo. Quem digita `etc/hostname` estando em `/home/maria` está pedindo o arquivo `/home/maria/etc/hostname`, que não existe, e recebe a mensagem "Arquivo ou diretório inexistente". O arquivo existe; o caminho é que foi dado em relação ao lugar errado.

O erro inverso também acontece: colocar uma barra a mais e pedir `/Documentos` em vez de `Documentos`. Com a barra, o sistema procura um diretório `Documentos` diretamente na raiz. Sempre que aparecer a mensagem de arquivo inexistente, a primeira coisa a conferir é: em que diretório estou, e o caminho que escrevi começa onde eu imagino?

## Nomes de arquivo: regras, arquivos ocultos e boas práticas

### O que o sistema permite

As regras do Linux para nomes de arquivo são bem liberais. Um nome pode ter até 255 bytes nos sistemas de arquivos mais usados, e pode conter praticamente qualquer caractere: letras, números, espaços, acentos, pontos, símbolos. Só dois caracteres são proibidos: a barra (`/`), porque é o separador de diretórios, e o caractere nulo, que os programas usam internamente para marcar o fim de um texto [@ward2021].

O fato de quase tudo ser permitido não significa que tudo seja recomendável, como veremos em seguida.

### Maiúsculas e minúsculas são diferentes

O Linux é **sensível à capitalização** (*case-sensitive*): letras maiúsculas e minúsculas são caracteres distintos. Os nomes `Relatorio.odt`, `relatorio.odt` e `RELATORIO.ODT` identificam três arquivos diferentes, que podem conviver no mesmo diretório. O mesmo vale para diretórios — `Documentos` não é `documentos` — e para os próprios comandos: `ls` existe, `LS` não.

Para quem vem do Windows, onde `Relatorio.odt` e `relatorio.odt` são tratados como o mesmo nome, isso causa dois tipos de problema. O primeiro é digitar o nome com a capitalização errada e receber "Arquivo ou diretório inexistente". O segundo, mais traiçoeiro, é acabar com dois arquivos quase iguais (`Orcamento.ods` e `orcamento.ods`) e atualizar ora um, ora outro.

::: atencao
Arquivos cujos nomes só diferem por maiúsculas e minúsculas viram um problema quando são copiados para um pendrive formatado em FAT32 ou exFAT, ou enviados a alguém que usa Windows: esses sistemas não aceitam os dois nomes no mesmo diretório, e um dos arquivos pode ser sobrescrito ou recusado. A forma mais simples de evitar o risco é adotar um padrão — por exemplo, nomes sempre em minúsculas — e segui-lo sempre.
:::

### Arquivos ocultos

No Linux, um arquivo ou diretório é **oculto** quando o seu nome começa com um ponto, como `.bashrc` ou `.config`. Não há um atributo especial, como no Windows: é só uma convenção de nome que os programas de listagem respeitam, deixando de exibir esses itens a menos que se peça.

Os arquivos ocultos existem para não poluir a visão do dia a dia. O seu diretório pessoal contém dezenas de arquivos e diretórios de configuração dos programas que você usa — preferências do navegador, histórico de comandos, temas — e seria incômodo vê-los misturados aos seus documentos. Por começarem com ponto, eles também são chamados, no jargão, de *dotfiles*.

Para vê-los no gerenciador de arquivos do GNOME e na maioria dos outros, use o atalho Ctrl+H, como você aprendeu no Módulo 4. No terminal, usa-se a opção `-a` do comando `ls`, que será vista na terceira aula.

Dois avisos. Primeiro: oculto não quer dizer protegido nem secreto. Qualquer pessoa com acesso à sua conta enxerga esses arquivos com um atalho de teclado. Segundo: cuidado ao renomear. Se você mudar o nome de `orcamento.ods` para `.orcamento.ods`, o arquivo "some" da listagem, e muita gente pensa tê-lo apagado.

### Boas práticas para nomear arquivos

Um nome ruim funciona no ambiente gráfico e dá trabalho em todo o resto: no terminal, em *scripts*, em cópias para outros sistemas, em envio por e-mail. As recomendações a seguir são fruto da experiência de gerações de administradores e são adotadas pelos principais manuais de linha de comando [@shotts2019 @sobell2017].

- **Evite espaços.** O terminal usa o espaço para separar as partes de um comando; um nome com espaços exige aspas ou caracteres de escape. Prefira o sublinhado ou o hífen: `relatorio_mensal.odt` ou `relatorio-mensal.odt`.
- **Evite acentos e cedilha em nomes que vão circular.** Dentro do seu sistema eles funcionam bem, mas podem virar símbolos estranhos ao passar por sistemas configurados com outra codificação de caracteres.
- **Evite símbolos que têm significado especial no terminal**, como `*`, `?`, `&`, `$`, `!`, `#`, `(`, `)`, `;`, `|`, `<`, `>` e aspas. Você entenderá o papel de vários deles nas próximas aulas.
- **Não comece nomes com hífen.** Um arquivo chamado `-relatorio.txt` é confundido com uma opção de comando.
- **Prefira minúsculas** e seja coerente.
- **Use datas no formato ano-mês-dia** (`2026-12-04`), com zeros à esquerda. Assim, a ordem alfabética coincide com a ordem cronológica.
- **Mantenha a extensão**, mesmo que o sistema não precise dela: ela ajuda as pessoas e os programas gráficos a reconhecer o conteúdo.
- **Seja descritivo e conciso.** `ata_reuniao_pais_2026-03-14.odt` diz tudo; `documento final (2) novo.odt` não diz nada.

::: exemplo Renomeando uma pasta de documentos de um MEI
Veja como ficam os nomes de alguns arquivos de um microempreendedor individual antes e depois de aplicar as boas práticas:

- `Nota Fiscal Março.pdf` → `nota_fiscal_2026-03.pdf`
- `ORÇAMENTO cliente João (versão final).ods` → `orcamento_joao_v3.ods`
- `DAS 1.pdf`, `DAS 2.pdf`, `DAS 10.pdf` → `das_2026-01.pdf`, `das_2026-02.pdf`, `das_2026-10.pdf`
- `foto loja!!.jpg` → `foto_fachada_loja.jpg`

Além de mais fáceis de digitar, os novos nomes ficam em ordem correta na listagem: com `DAS 1`, `DAS 10`, `DAS 2`, a ordem alfabética embaralha os meses; com `das_2026-01`, `das_2026-02`, `das_2026-10`, ela coincide com o calendário.
:::

## Montagem e arquivos de dispositivo em /dev

### Como um disco passa a fazer parte da árvore

Já dissemos que, no Linux, as unidades de armazenamento não recebem letras: elas são encaixadas na árvore. Vamos agora ver como isso acontece, em nível conceitual. Os procedimentos práticos de particionamento foram tratados no Módulo 3.

Um disco ou uma partição, por si só, é apenas um espaço para guardar bytes. Para guardar arquivos, esse espaço precisa ser organizado por um **sistema de arquivos**, como o ext4, o mais comum nas instalações Linux, ou o FAT32 e o exFAT, comuns em pendrives. Aqui cabe um alerta de vocabulário: a expressão "sistema de arquivos" é usada em dois sentidos. Um é este, o formato que organiza os dados dentro de uma partição. O outro é a árvore de diretórios como um todo, que é o tema desta aula. O contexto sempre deixa claro de qual dos dois se fala.

**Montar** (*mount*) é a operação de associar o sistema de arquivos de uma partição a um diretório da árvore, chamado **ponto de montagem**. A partir desse momento, quem entra naquele diretório enxerga o conteúdo da partição. **Desmontar** (*umount*) é desfazer a associação, depois de garantir que todos os dados pendentes foram gravados [@nemeth2018].

A figura a seguir descreve o que acontece quando você conecta um pendrive em um computador com ambiente gráfico.

::: figura tipo=fluxo | titulo=Do pendrive conectado ao arquivo acessível na árvore
Conexão: o pendrive é ligado à porta USB
Detecção: o kernel reconhece o equipamento e carrega o driver
Arquivo de dispositivo: surge um nome em /dev, como /dev/sdb1
Montagem: o ambiente gráfico monta a partição em um diretório de /media
Uso: os arquivos aparecem no caminho /media/maria/NOME
Desmontagem: ao ejetar, os dados pendentes são gravados e o vínculo é desfeito
:::

Na inicialização do sistema ocorre o mesmo processo, só que para as partições internas: a partição principal é montada em `/`, e as demais, se existirem, em seus pontos de montagem (`/home`, `/boot/efi` etc.), conforme descrito no arquivo `/etc/fstab`.

::: atencao
Sempre **ejete** ou "remova com segurança" um pendrive antes de puxá-lo da porta USB. Por desempenho, o sistema pode manter dados na memória por alguns instantes antes de gravá-los de fato. A desmontagem obriga a gravação de tudo o que estava pendente. Retirar o dispositivo sem desmontar é a causa mais comum de arquivos corrompidos em pendrives, e isso vale para qualquer sistema operacional.
:::

### O que há em /dev

Os nomes dos arquivos de dispositivo seguem convenções que vale a pena conhecer, porque aparecem em mensagens do sistema, em programas de particionamento e em tutoriais [@ward2021].

- **Discos SATA, SSDs SATA e pendrives USB** aparecem como `/dev/sda`, `/dev/sdb`, `/dev/sdc`, na ordem em que são detectados. As partições de cada disco recebem um número: `/dev/sda1`, `/dev/sda2`.
- **SSDs do tipo NVMe** aparecem como `/dev/nvme0n1`, e suas partições como `/dev/nvme0n1p1`, `/dev/nvme0n1p2`.
- **Terminais** aparecem como `/dev/tty` e seus numerados, e os terminais das janelas gráficas, em `/dev/pts`.

Além dos equipamentos reais, o `/dev` contém alguns **dispositivos virtuais** muito usados:

- `/dev/null`: o "buraco negro" do sistema. Tudo o que é enviado para ele é descartado. Serve para silenciar a saída de comandos, como você verá no Módulo 6.
- `/dev/zero`: fornece zeros indefinidamente a quem o lê.
- `/dev/random` e `/dev/urandom`: fornecem números aleatórios, usados, por exemplo, na geração de senhas e chaves.

::: saiba O nome do disco pode mudar
Como as letras de `/dev/sda`, `/dev/sdb` etc. são atribuídas na ordem de detecção, o mesmo HD externo pode ser `/dev/sdb` hoje e `/dev/sdc` amanhã, se houver outro dispositivo conectado antes. Por isso, os sistemas atuais costumam identificar as partições no `/etc/fstab` por um código único chamado UUID, e não pelo nome em `/dev`. Antes de qualquer operação delicada em disco, confirme sempre qual é o dispositivo certo; essa conferência foi enfatizada no Módulo 3, quando falamos da gravação de pendrives de instalação.
:::

A maior parte dos arquivos de `/dev` só pode ser gravada pelo administrador, e é bom que seja assim. Escrever diretamente em `/dev/sda` é escrever no disco bruto, por baixo do sistema de arquivos, e isso destrói o que estiver gravado. Para um usuário iniciante, a regra é simples: conhecer os nomes para saber interpretá-los, e nunca gravar em um arquivo de dispositivo de disco fora de um procedimento bem compreendido.

## Inodes: onde o sistema guarda as informações de cada arquivo

### Nome de um lado, dados do outro

Para encerrar a parte conceitual, vamos espiar um nível abaixo. Quando você vê um arquivo no gerenciador de arquivos, tem a impressão de que nome, conteúdo e propriedades formam uma coisa só. Nos sistemas de arquivos tradicionais do Linux, eles são guardados em três lugares distintos:

- o **nome** fica no diretório, que, como vimos, é uma lista de nomes;
- as **informações sobre o arquivo** — os metadados — ficam em uma estrutura chamada **inode** (de *index node*, nó-índice);
- o **conteúdo** fica nos blocos de dados do disco.

O inode registra tudo o que o sistema precisa saber sobre o arquivo, com exceção do nome: o tipo, o tamanho, o dono e o grupo, as permissões, as datas de acesso e de modificação, a quantidade de nomes que apontam para ele e a localização dos blocos onde está o conteúdo. Cada inode tem um número, único dentro daquele sistema de arquivos. O diretório, por sua vez, guarda apenas pares "nome → número de inode" [@tanenbaum2016 @silberschatz2015].

A figura a seguir representa esse encadeamento.

::: figura tipo=camadas | titulo=Do nome ao conteúdo de um arquivo
Diretório: lista que associa cada nome a um número de inode
Inode: tipo, tamanho, dono, permissões, datas e localização dos blocos
Blocos de dados: o conteúdo do arquivo gravado no disco
:::

Uma boa comparação é a de uma biblioteca. A ficha do catálogo traz o título do livro e o número da estante: é a entrada do diretório. A etiqueta de registro traz as informações de controle do exemplar: é o inode. As páginas do livro são os blocos de dados. Mudar o título na ficha não altera uma vírgula do livro.

### O que isso explica

Esse desenho, que parece um detalhe interno, explica vários comportamentos que você vai observar na prática:

- **Renomear ou mover um arquivo dentro da mesma partição é instantâneo**, mesmo que ele tenha vários gigabytes. Só a entrada do diretório é alterada; o conteúdo não sai do lugar.
- **Um arquivo pode ter mais de um nome.** Basta que duas entradas de diretório apontem para o mesmo número de inode. É exatamente isso o link físico, que você criará na quarta aula.
- **Apagar um arquivo é remover um nome.** O conteúdo só é liberado quando o último nome desaparece e nenhum programa está com o arquivo aberto. É por isso que a operação de apagar se chama, internamente, "desvincular".
- **O disco pode "encher" tendo espaço livre.** A quantidade de inodes de um sistema de arquivos ext4 é definida quando ele é criado. Se uma partição acumular milhões de arquivos minúsculos, os inodes podem acabar antes do espaço, e o sistema passa a recusar a criação de novos arquivos com a mensagem de que não há espaço disponível.

::: exemplo Vendo o número do inode
A opção `-i` do comando `ls` mostra o número do inode antes de cada nome. O comando `df -i` mostra quantos inodes cada sistema de arquivos tem e quantos estão em uso.

```
$ ls -i /etc/hostname
1310788 /etc/hostname
$ df -i /
Sist. Arq.      Inodes   IUsado    ILivr  IUso% Montado em
/dev/sda2     15269888   412560 14857328     3% /
```

No exemplo, o arquivo `/etc/hostname` corresponde ao inode de número 1310788, e a partição raiz usa apenas 3% dos inodes disponíveis. Os números da sua máquina serão outros.
:::

Você não precisa pensar em inodes no dia a dia. Mas esse conceito será o alicerce para entender os links, na quarta aula, e as permissões e a propriedade de arquivos, no Módulo 6.

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você vai percorrer a árvore de diretórios do seu próprio sistema, primeiro pelo gerenciador de arquivos e depois com alguns comandos de consulta. Nada do que será feito altera o sistema: todos os passos são de leitura. Reserve cerca de uma hora e meia e tenha à mão um caderno ou um arquivo de texto para anotar as respostas. Se você ainda não se sente à vontade com o terminal, apenas digite os comandos exatamente como estão escritos; eles serão explicados nas próximas aulas.

**Passo 1 – Visite a raiz pelo gerenciador de arquivos.** Abra o gerenciador de arquivos do seu ambiente gráfico. Procure, no painel lateral, a opção "Outros locais" ou "Computador" e entre no sistema de arquivos raiz. Outra forma, que funciona na maioria dos gerenciadores, é pressionar Ctrl+L e digitar `/` na barra de endereço. Anote os nomes de todos os diretórios que aparecem e marque quais constam do quadro de diretórios de primeiro nível desta aula e quais não constam.

**Passo 2 – Identifique os links da fusão do /usr.** Ainda na raiz, observe os ícones de `bin`, `sbin` e `lib`. A maioria dos gerenciadores marca os links simbólicos com uma pequena seta. Clique com o botão direito em `bin`, abra as propriedades e anote o destino do link.

**Passo 3 – Leia arquivos de configuração.** Entre em `/etc` e abra, com um duplo clique, os arquivos `hostname` e `os-release`. Anote o nome da sua máquina e o nome e a versão da distribuição conforme registrados ali. Tente apagar a palavra de um deles e salvar: observe que o editor informa que você não tem permissão. Feche sem salvar.

**Passo 4 – Explore a sua pasta pessoal com os ocultos visíveis.** Vá para a sua pasta pessoal e pressione Ctrl+H. Anote cinco nomes de arquivos ou diretórios ocultos e tente deduzir a qual programa cada um pertence. Pressione Ctrl+H novamente para ocultá-los.

**Passo 5 – Consulte os diretórios virtuais pelo terminal.** Abra o aplicativo Terminal e execute, um por vez, os comandos a seguir, pressionando Enter depois de cada um.

```
$ ls /
$ ls -ld /bin /sbin /lib
$ cat /proc/version
$ ls /dev
$ ls -l /dev/null /dev/sda
```

Se o seu disco principal for do tipo NVMe, o último comando informará que `/dev/sda` não existe; nesse caso, repita-o com `/dev/nvme0n1`. Anote o primeiro caractere de cada linha da saída do último comando e diga que tipo de arquivo ele indica.

**Passo 6 – Observe uma montagem acontecendo.** Com o terminal aberto, execute `ls /media` e, se houver um diretório com o seu nome de usuário, liste-o também. Conecte um pendrive, aguarde ele aparecer no gerenciador de arquivos e repita os comandos. Anote o caminho completo em que o pendrive foi montado. Ejete o pendrive pelo gerenciador de arquivos e repita os comandos mais uma vez. Descreva, em duas ou três linhas, o que mudou em cada momento.

**Passo 7 – Pratique caminhos.** Sem usar o computador, escreva no caderno o caminho absoluto correspondente a cada caminho relativo a seguir, supondo que o diretório atual seja `/home/maria/Downloads`: `foto.jpg`; `../Documentos`; `../../joao`; `./apostilas/linux.pdf`; `../..`; `~/Imagens/ferias`.

**Passo 8 – Faça um mapa.** Para concluir, desenhe em uma folha a árvore do seu sistema, com a raiz, todos os diretórios de primeiro nível e uma frase curta, com as suas palavras, sobre a função de cada um. Esse mapa será o seu material de consulta nas próximas aulas.

### Exercícios de fixação

**Questão 1.** Explique, com as suas palavras, o que significa dizer que "no Linux tudo é arquivo" e cite duas consequências práticas desse princípio para quem usa o sistema.

**Questão 2.** Em um sistema Debian ou Ubuntu atual, o resultado de `ls -ld /bin` mostra `/bin -> usr/bin`. Isso significa que:
a) o diretório `/bin` foi apagado por engano e precisa ser restaurado.
b) `/bin` é um link simbólico para `/usr/bin`, resultado da fusão do `/usr`.
c) os comandos essenciais deixaram de existir nas distribuições atuais.
d) `/bin` está em outra partição, montada em `/usr`.
e) o sistema está em modo de recuperação.

**Questão 3.** Associe cada situação ao diretório mais adequado segundo o FHS: (I) registros de eventos de um serviço; (II) arquivo de configuração da rede da máquina; (III) documentos pessoais de um usuário; (IV) executável de um programa instalado pela distribuição; (V) pendrive conectado pelo usuário no ambiente gráfico.

**Questão 4.** O diretório atual é `/home/maria/Documentos/escola`. O caminho relativo `../../Imagens/logo.png` corresponde a qual caminho absoluto?
a) `/home/Imagens/logo.png`
b) `/home/maria/Documentos/Imagens/logo.png`
c) `/home/maria/Imagens/logo.png`
d) `/Imagens/logo.png`
e) `/home/maria/Documentos/escola/Imagens/logo.png`

**Questão 5.** Um colega salvou a planilha em que trabalhava no diretório `/tmp` e, no dia seguinte, não a encontrou. Explique o que provavelmente aconteceu e onde ele deveria ter salvado o arquivo.

**Questão 6.** Qual das alternativas apresenta o nome de arquivo mais adequado às boas práticas estudadas?
a) `Relatório Final (2).odt`
b) `-relatorio.odt`
c) `relatorio*final.odt`
d) `relatorio_vendas_2026-11.odt`
e) `RELATORIO VENDAS NOV.ODT`

**Questão 7.** Diferencie os dois sentidos da expressão "sistema de arquivos" e explique o que é um ponto de montagem.

**Questão 8.** Por que renomear um arquivo de vários gigabytes dentro da mesma partição é uma operação praticamente instantânea? Use o conceito de inode na resposta.

### Pesquisa complementar orientada

1. Consulte o texto do *Filesystem Hierarchy Standard* 3.0, publicado pela Linux Foundation, e localize a seção que trata do diretório `/usr/local` e a que trata do `/opt`. Produza um quadro comparativo de até dez linhas indicando, para cada um, a finalidade, quem deve gravar ali e um exemplo de uso.
2. Na Referência Debian, publicada pelo projeto Debian em português, localize o capítulo que apresenta os conceitos básicos do sistema de arquivos. Escreva um resumo de quinze a vinte linhas sobre o que o texto diz a respeito da hierarquia de diretórios e compare com o que você encontrou no seu próprio sistema durante a atividade prática.
3. Na documentação oficial da distribuição que você instalou (Debian, Ubuntu ou outra), procure a orientação sobre onde são montados os dispositivos removíveis. Registre o caminho indicado, confirme-o na prática com um pendrive e anote se há diferença em relação ao descrito nesta aula.

## Resumo da aula

Nesta aula você construiu o mapa do território em que vai trabalhar daqui em diante. Viu que o Linux herda do Unix a ideia de apresentar quase tudo — documentos, diretórios, dispositivos, informações do kernel — por meio da interface de arquivo, o que permite configurar o sistema editando textos e consultá-lo com poucas ferramentas. Viu também que todos os arquivos pertencem a uma única árvore, que nasce na raiz (`/`), e que discos e pendrives são montados em diretórios dessa árvore, em vez de receberem letras.

Conheceu o FHS, o padrão que define a finalidade de cada diretório de primeiro nível, e a lógica que o orienta: separar o que é estático do que é variável, e organizar os arquivos por função, e não por programa. Aprendeu que, nas distribuições atuais, `/bin`, `/sbin` e `/lib` são links para dentro de `/usr`, e que `/dev`, `/proc`, `/sys` e `/run` são diretórios virtuais, mantidos na memória.

Por fim, estudou os tipos de arquivo, a diferença entre caminhos absolutos e relativos, as regras e as boas práticas de nomes e dois conceitos de base: a montagem e os inodes. Os pontos-chave são:

- O diretório raiz é `/`; não existem letras de unidade, e a barra comum é o separador de caminhos.
- Configurações ficam em `/etc`; dados pessoais, em `/home`; programas, em `/usr`; dados variáveis e registros, em `/var`; temporários, em `/tmp`.
- `/root` é a pasta pessoal do administrador, e não a raiz da árvore.
- Programas são instalados e removidos pelo gerenciador de pacotes, pois seus arquivos ficam distribuídos pela árvore.
- O tipo de um arquivo não depende da extensão; há arquivos regulares, diretórios, links simbólicos, dispositivos de bloco e de caractere, sockets e pipes.
- Caminho que começa com `/` é absoluto; os demais são relativos ao diretório atual. `.` é o diretório atual, `..` é o pai e `~` é o diretório pessoal.
- Maiúsculas e minúsculas são diferentes; nomes iniciados por ponto são ocultos; bons nomes evitam espaços, acentos e símbolos especiais.
- Montar é associar um sistema de arquivos a um diretório; antes de remover um pendrive, é preciso desmontá-lo.
- O nome de um arquivo fica no diretório; os metadados, no inode; o conteúdo, nos blocos de dados.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de instituições são inventados.*

A Escola Municipal Professora Dalva Nogueira, em uma cidade do interior de Minas Gerais, tem um laboratório com doze computadores e um pequeno servidor que guarda os arquivos da secretaria e os trabalhos dos alunos. Os equipamentos foram doados por uma empresa da região e, por decisão da Secretaria de Educação, receberam uma distribuição Linux da família Debian. Quem cuida de tudo é Reginaldo, auxiliar administrativo que tinha experiência apenas com Windows e assumiu a função depois de um treinamento de dois dias.

Numa segunda-feira, as professoras avisaram que não conseguiam salvar nada na pasta compartilhada. O servidor estava ligado, a rede funcionava, mas qualquer tentativa de gravar resultava em erro. Reginaldo abriu o monitor do sistema e viu que o disco estava com 100% de uso. Lembrou-se de que, no Windows, costumava resolver esse tipo de problema apagando "arquivos grandes que ninguém usa" e começou a procurar candidatos.

Navegando pela raiz, encontrou diretórios que nunca tinha visto. Reparou em três coisas. Primeiro, um diretório chamado `/proc`, que continha um arquivo `kcore` cujo tamanho exibido era gigantesco, muito maior do que o próprio disco. Segundo, um diretório `/dev` cheio de arquivos de nomes estranhos. Terceiro, uma pasta `/Backup_Secretaria`, criada diretamente na raiz por um técnico que havia prestado serviço no ano anterior, e uma pasta `/var/log` com vários arquivos enormes. Reginaldo decidiu começar pelo "arquivo gigante" de `/proc`. O sistema recusou a remoção. Em seguida tentou apagar itens de `/dev`, e o sistema recusou de novo, pois ele estava usando uma conta comum. Irritado, pensou em repetir tudo como administrador.

Antes disso, por sorte, telefonou para Jussara, técnica do núcleo de tecnologia da Secretaria. Ela pediu que ele não apagasse mais nada e fez algumas perguntas. Explicou que o `/proc` não ocupa espaço em disco: seus arquivos são gerados pelo kernel na memória, e aquele tamanho enorme era apenas uma representação da memória do sistema. Explicou também que os itens de `/dev` são arquivos de dispositivo, que tampouco ocupam espaço, e que apagá-los como administrador poderia deixar o servidor sem acesso aos próprios discos até a próxima reinicialização.

Orientado por ela, Reginaldo verificou o tamanho dos diretórios de verdade. Descobriu que `/var/log` tinha crescido sem controle: o serviço de impressão, mal configurado, registrava a mesma mensagem de erro milhares de vezes por hora havia meses. A pasta `/Backup_Secretaria`, por sua vez, continha cópias antigas e duplicadas de documentos, feitas manualmente e nunca mais revisadas. Jussara observou ainda que, no momento da instalação, todo o sistema havia sido colocado em uma única partição, de modo que o crescimento dos registros acabou tomando o espaço destinado aos arquivos das professoras.

A solução foi feita em etapas. O serviço de impressão foi corrigido, para estancar a origem do problema. Os registros antigos foram compactados e removidos pelas ferramentas próprias do sistema. As cópias da pasta criada na raiz foram conferidas com a secretária da escola, e o que ainda tinha valor foi transferido para um HD externo. Por fim, Jussara e Reginaldo planejaram, para as férias, a instalação de um segundo disco, a ser montado em `/home`, separando os dados das pessoas dos dados do sistema.

Reginaldo colou na parede, ao lado do servidor, um mapa da árvore de diretórios desenhado à mão.

**Questões para reflexão**

1. Por que as tentativas de liberar espaço apagando arquivos de `/proc` e de `/dev` não fariam sentido, mesmo que o sistema as tivesse permitido?
2. Que características do diretório `/var` fazem dele um candidato frequente a encher o disco? Que tipo de acompanhamento poderia ter evitado o problema?
3. O técnico anterior criou a pasta `/Backup_Secretaria` diretamente na raiz. Que problemas essa escolha traz e qual seria um local mais adequado, à luz do FHS?
4. Como a montagem de um segundo disco em `/home` protege os arquivos dos usuários contra o crescimento dos registros do sistema? O que muda nos caminhos usados pelas professoras depois dessa alteração?
5. Que hábitos de trabalho do Windows Reginaldo tentou reproduzir no Linux, e o que este caso ensina sobre conhecer a estrutura do sistema antes de intervir nele?
