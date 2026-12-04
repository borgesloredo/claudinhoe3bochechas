# Comandos de navegação

## Objetivos de aprendizagem

- Localizar-se e deslocar-se na árvore de diretórios com `pwd` e com todas as formas do comando `cd`.
- Listar o conteúdo de diretórios com `ls`, combinando suas principais opções, e interpretar cada coluna da listagem detalhada.
- Visualizar a estrutura de diretórios com `tree` e identificar o tipo e os metadados de um arquivo com `file` e `stat`.
- Medir o espaço ocupado por arquivos e diretórios com `du` e o espaço disponível nos sistemas de arquivos com `df`.
- Selecionar conjuntos de arquivos com curingas (`*`, `?`, `[]`) e gerar listas de nomes com chaves (`{}`).
- Empregar aspas e a barra invertida para lidar com espaços e caracteres especiais em nomes de arquivo.

## Introdução

Você já tem o mapa e já sabe falar com o shell. Na primeira aula deste módulo, conheceu a árvore de diretórios e aprendeu a descrever a posição de um arquivo com caminhos absolutos e relativos. Na segunda, aprendeu a ler o *prompt*, a montar um comando com opções e argumentos e a usar o Tab e o histórico. Agora vamos juntar as duas coisas: nesta aula você vai andar pela árvore usando o teclado.

Navegar é a habilidade mais básica da linha de comando e a que mais se usa. Um administrador experiente digita `cd` e `ls` centenas de vezes por dia, quase sem perceber, do mesmo modo que um motorista troca de marcha sem pensar. Para chegar a esse ponto, é preciso praticar. Por isso, esta é uma aula para ser feita com o terminal aberto: leia um trecho, execute os exemplos, observe o resultado, experimente variações.

A comparação com o gerenciador de arquivos gráfico ajuda no começo. Lá, você sempre vê em que pasta está (o nome aparece na barra superior), enxerga o conteúdo dela e dá duplo clique para entrar em outra. No terminal, são três comandos para essas três coisas: `pwd` diz onde você está, `ls` mostra o que há ali e `cd` leva você a outro lugar. A diferença é que nada é mostrado sem que você peça. Isso parece uma desvantagem, mas tem um lado bom: você escolhe exatamente o que quer ver e como, e em pouco tempo estará obtendo informações que o gerenciador gráfico não dá, ou dá com muito mais cliques.

Uma boa notícia antes de começar: todos os comandos desta aula são de consulta. Eles mostram, medem e descrevem, mas não criam, não alteram e não apagam nada. Você pode percorrer o sistema inteiro com eles sem nenhum risco. Onde a sua conta não tiver permissão para olhar, o sistema simplesmente avisará. A criação, a cópia e a remoção de arquivos ficam para a próxima aula.

## Onde estou e para onde vou: pwd e cd

### pwd: o diretório de trabalho

Todo shell em execução tem um **diretório de trabalho** (ou diretório atual): o ponto da árvore em que ele "está". É a partir dele que os caminhos relativos são interpretados. Ao abrir o terminal, o diretório de trabalho é o seu diretório pessoal.

O comando `pwd` (*print working directory*, "exibir o diretório de trabalho") mostra o caminho absoluto desse diretório:

```
$ pwd
/home/maria
```

O *prompt* já indica o diretório atual, mas de forma abreviada, com o til. O `pwd` dá o caminho completo e sem ambiguidade. Use-o sempre que estiver em dúvida, e principalmente antes de qualquer comando que dependa do lugar em que você está. "Onde estou?" é a pergunta que evita a maioria dos erros no terminal.

### cd: mudando de diretório

O comando `cd` (*change directory*, "mudar de diretório") altera o diretório de trabalho. Recebe como argumento o caminho do diretório de destino, absoluto ou relativo:

```
$ cd /usr/share
$ pwd
/usr/share
$ cd doc
$ pwd
/usr/share/doc
```

No primeiro `cd`, o caminho é absoluto: funciona de qualquer lugar. No segundo, é relativo: `doc` é procurado dentro do diretório atual, `/usr/share`. Repare que o `cd` não exibe nada quando dá certo. Esse silêncio é um traço da tradição Unix: um comando que cumpriu a tarefa e não tem nada a informar não diz nada. No terminal, a ausência de mensagem é boa notícia [@shotts2019]. A confirmação aparece no *prompt*, que passa a mostrar o novo diretório.

Você viu, na aula anterior, que `cd` é um comando interno do shell, e não um programa em disco. Agora dá para entender o motivo: o diretório de trabalho é uma característica do próprio shell, e só ele pode alterá-la [@bash_manual].

### Todas as formas do cd

O `cd` tem alguns atalhos que tornam a navegação muito mais ágil. O quadro a seguir reúne todas as formas que você precisa conhecer.

::: quadro titulo=Formas de uso do comando cd | fonte=@bash_manual
| Comando | Para onde leva |
|---|---|
| `cd` | diretório pessoal do usuário |
| `cd ~` | diretório pessoal do usuário |
| `cd ~/Documentos` | subdiretório do diretório pessoal |
| `cd ..` | diretório pai (um nível acima) |
| `cd ../..` | dois níveis acima |
| `cd -` | diretório em que você estava antes |
| `cd /` | diretório raiz |
| `cd /caminho/absoluto` | o diretório indicado, de qualquer lugar |
| `cd caminho/relativo` | o diretório indicado, a partir do atual |
:::

**`cd` sem argumentos** leva de volta ao diretório pessoal, de onde quer que você esteja. É o "voltar para casa". O mesmo efeito tem `cd ~`, e, como o til pode iniciar um caminho, `cd ~/Documentos` leva diretamente a um subdiretório da sua pasta pessoal sem que você precise passar por ela.

**`cd ..`** sobe um nível, para o diretório pai. Pode ser combinado: `cd ../..` sobe dois níveis, e `cd ../Imagens` sobe um nível e desce no diretório `Imagens`, que é "irmão" do atual. Lembre-se do espaço entre `cd` e os dois-pontos: `cd..` é um erro.

**`cd -`** (com hífen) é o equivalente ao botão "voltar" do controle remoto: retorna ao diretório em que você estava imediatamente antes e exibe o caminho dele. Executado de novo, leva de volta. É ideal para alternar entre dois diretórios distantes na árvore.

::: exemplo Um passeio completo com cd
Acompanhe a sequência e confira o *prompt* a cada passo. Para deixar isso visível, este exemplo mostra o *prompt* inteiro.

```
maria@notebook:~$ cd /var/log
maria@notebook:/var/log$ cd ..
maria@notebook:/var$ cd ../etc
maria@notebook:/etc$ cd ~/Documentos
maria@notebook:~/Documentos$ cd -
/etc
maria@notebook:/etc$ cd -
/home/maria/Documentos
maria@notebook:~/Documentos$ cd
maria@notebook:~$
```

Do diretório pessoal, Maria vai a `/var/log` por caminho absoluto; sobe para `/var`; sobe mais um nível e desce em `etc`, chegando a `/etc`; salta para `~/Documentos`; alterna duas vezes com `cd -` entre `/etc` e `Documentos`; e, por fim, volta para casa com `cd` puro.
:::

### Quando o cd reclama

As mensagens de erro do `cd` são poucas e claras. Vale conhecer as três mais comuns.

```
$ cd documentos
bash: cd: documentos: Arquivo ou diretório inexistente
$ cd /etc/hostname
bash: cd: /etc/hostname: Não é um diretório
$ cd /root
bash: cd: /root: Permissão negada
```

Na primeira, o diretório não existe com esse nome naquele lugar. A causa, aqui, é a letra minúscula: o diretório se chama `Documentos`. Outras causas frequentes são estar em um diretório diferente do que se imagina (confira com `pwd`) e ter esquecido, ou colocado a mais, a barra inicial. Na segunda mensagem, o destino existe, mas é um arquivo; só se entra em diretórios. Na terceira, o diretório existe, mas a sua conta não tem permissão para entrar nele: `/root` é a pasta pessoal do administrador. As permissões são assunto do Módulo 6.

::: atencao
Use o Tab também com o `cd`. Digite `cd Doc` e pressione Tab: se o shell completar para `cd Documentos/`, o diretório existe e está escrito corretamente. Se não completar, não adianta pressionar Enter: algo está errado no caminho. Esse hábito elimina a maior parte das mensagens de "Arquivo ou diretório inexistente".
:::

## Listando o conteúdo com ls

### O ls básico

O comando `ls` (de *list*) lista o conteúdo de diretórios. É, provavelmente, o comando mais usado do Linux. Sem argumentos, lista o diretório atual; com um ou mais caminhos como argumento, lista os diretórios indicados, sem que você precise ir até eles:

```
$ ls
'Área de trabalho'   Downloads   Modelos   Público
 Documentos          Imagens     Música    Vídeos
$ ls /usr
bin  games  include  lib  lib64  libexec  local  sbin  share  src
```

Por padrão, a saída vem em ordem alfabética, organizada em colunas, sem os arquivos ocultos e apenas com os nomes. Dois detalhes do primeiro exemplo merecem comentário.

O primeiro são as **cores**. No Debian e no Ubuntu, o `ls` é um apelido para `ls --color=auto`, como você descobriu com o `type`. As cores indicam o tipo de cada item: na configuração padrão, diretórios aparecem em azul, links simbólicos em ciano, arquivos executáveis em verde e arquivos comuns na cor normal do texto. O valor `auto` significa que as cores só são usadas quando a saída vai para a tela.

O segundo são as **aspas** em `'Área de trabalho'`. O nome do diretório não contém aspas; o `ls` as acrescenta na exibição para avisar que aquele nome tem um espaço e precisará de cuidado especial se for digitado em um comando. Falaremos disso no final da aula.

### As opções que você vai usar todos os dias

O `ls` tem dezenas de opções [@coreutils_manual]. Um punhado delas cobre quase todas as necessidades, e o quadro a seguir as apresenta.

::: quadro titulo=Principais opções do comando ls | fonte=@coreutils_manual
| Opção | Forma longa | Efeito |
|---|---|---|
| `-l` | não tem | formato longo, uma linha detalhada por item |
| `-a` | `--all` | inclui os ocultos, além de `.` e `..` |
| `-A` | `--almost-all` | inclui os ocultos, sem `.` e `..` |
| `-h` | `--human-readable` | tamanhos em K, M e G (usada com `-l`) |
| `-t` | não tem | ordena pela data de modificação, mais recentes primeiro |
| `-S` | não tem | ordena pelo tamanho, maiores primeiro |
| `-r` | `--reverse` | inverte a ordem da listagem |
| `-R` | `--recursive` | lista também o conteúdo dos subdiretórios |
| `-d` | `--directory` | mostra o próprio diretório, e não o seu conteúdo |
| `-1` | não tem | um nome por linha |
:::

**`-a` e os ocultos.** A opção `-a` mostra tudo, inclusive os arquivos cujo nome começa com ponto. Experimente no seu diretório pessoal e você verá surgirem os arquivos de configuração de que falamos na primeira aula, além das duas entradas especiais `.` e `..`:

```
$ ls -a
.              .bashrc    Documentos  Modelos   Vídeos
..             .cache     Downloads   Música
.bash_history  .config    Imagens     .profile
.bash_logout   .local     ...
```

**`-t` e `-r`: ordenando.** Por padrão, a ordem é alfabética. Com `-t`, os itens modificados mais recentemente vêm primeiro. A opção `-r` inverte qualquer ordenação. A combinação `-ltr` é uma das preferidas dos administradores: lista em formato longo, por data, com o mais recente **por último** — ou seja, logo acima do *prompt*, onde os seus olhos já estão. É a resposta imediata para a pergunta "qual foi o arquivo que acabei de baixar?".

**`-R`: descendo pelos subdiretórios.** A opção `-R` (maiúscula) faz o `ls` listar o diretório indicado e, em seguida, cada subdiretório, e os subdiretórios destes, até o fim. É útil em estruturas pequenas; em diretórios grandes, despeja milhares de linhas. Se isso acontecer, lembre-se do Ctrl+C.

**`-d`: o diretório em si.** Quando o argumento do `ls` é um diretório, o comando mostra o que há dentro dele. Às vezes, o que se quer são as informações do próprio diretório. Compare:

```
$ ls -l /boot
total 98564
-rw-r--r-- 1 root root   283456 nov 12 14:03 config-6.12.48+deb13-amd64
drwxr-xr-x 5 root root     4096 nov 20 08:01 grub
...
$ ls -ld /boot
drwxr-xr-x 4 root root 4096 nov 20 08:02 /boot
```

Sem `-d`, vê-se o conteúdo de `/boot`. Com `-d`, vê-se uma única linha, referente ao diretório `/boot`. Você já usou essa opção na primeira aula, ao verificar os links `/bin`, `/sbin` e `/lib`.

::: atencao
Cuidado para não confundir `-r` com `-R`. Em letra minúscula, inverte a ordem; em maiúscula, lista recursivamente. Essa diferença entre minúscula e maiúscula se repete em muitos comandos, e, em alguns deles, as consequências são mais sérias do que uma listagem longa demais.
:::

### Lendo cada coluna do ls -l

A opção `-l` produz o **formato longo**: uma linha por item, com todas as informações essenciais sobre ele. Aprender a ler essa linha é um dos objetivos centrais desta aula, pois ela aparecerá em praticamente todos os módulos seguintes. Veja um exemplo:

```
$ ls -l Documentos
total 1056
-rw-r--r-- 1 maria maria   15360 dez  2 17:40 ata_reuniao.odt
lrwxrwxrwx 1 maria maria      24 nov 30 09:15 atual -> projetos/site_escola
drwxr-xr-x 3 maria maria    4096 nov 28 10:33 projetos
-rw-r--r-- 1 maria maria 1048576 jun 12  2025 relatorio_2025.pdf
```

A primeira linha, `total 1056`, informa o espaço em disco ocupado pelos itens listados, em blocos (por padrão, de 1 KiB), sem contar o conteúdo dos subdiretórios. Cada uma das demais linhas tem sete campos, descritos na figura a seguir, tomando como exemplo a linha do arquivo `ata_reuniao.odt`.

::: figura tipo=fluxo | titulo=Os sete campos de uma linha do ls -l | fonte=@coreutils_manual
-rw-r--r--: tipo do arquivo (primeiro caractere) e permissões (os nove seguintes)
1: número de links físicos, isto é, de nomes que apontam para o arquivo
maria: usuário dono do arquivo
maria: grupo ao qual o arquivo pertence
15360: tamanho em bytes
dez 2 17h40: data e hora da última modificação do conteúdo
ata_reuniao.odt: nome do arquivo
:::

Vamos a cada campo.

**Tipo e permissões.** O primeiro caractere indica o tipo do arquivo, conforme o quadro que você estudou na primeira aula: `-` para arquivo regular, `d` para diretório, `l` para link simbólico, e assim por diante. Os nove caracteres seguintes descrevem as permissões: o que o dono, o grupo e os demais usuários podem fazer com o arquivo. Por enquanto, basta saber que `r` significa leitura, `w` escrita e `x` execução, e que o traço indica uma permissão ausente. A leitura completa desse campo e a forma de alterá-lo são o tema de uma aula inteira do Módulo 6.

**Número de links.** Indica quantos nomes existem para aquele arquivo, conceito ligado aos inodes que você conheceu na primeira aula. Para arquivos comuns, quase sempre é 1. Para diretórios, o número é maior, porque cada diretório é referenciado também pelo `.` dentro de si e pelo `..` de cada subdiretório.

**Dono e grupo.** Todo arquivo pertence a um usuário e a um grupo. No seu diretório pessoal, ambos costumam ter o seu nome de usuário, pois o Debian e o Ubuntu criam um grupo particular para cada conta. Nos diretórios do sistema, você verá `root` nos dois campos. Usuários e grupos serão estudados no Módulo 6.

**Tamanho.** Para arquivos regulares, é o tamanho do conteúdo, em bytes. Para diretórios, o número (tipicamente 4096) é o espaço ocupado pela lista de nomes, e **não** a soma do que há dentro; para saber quanto um diretório ocupa com todo o seu conteúdo, usa-se o `du`, que veremos adiante. Para links simbólicos, é o número de caracteres do caminho de destino.

**Data e hora.** É o momento da última modificação do conteúdo. Para itens modificados recentemente, o `ls` mostra dia, mês e hora; para os mais antigos (em regra, há mais de seis meses), mostra dia, mês e ano, como na linha do `relatorio_2025.pdf`.

**Nome.** Nos links simbólicos, o nome é seguido de uma seta e do destino: `atual -> projetos/site_escola`.

Números como 1048576 são difíceis de ler. A opção `-h` (*human-readable*), combinada com `-l`, converte os tamanhos para unidades convenientes, com os sufixos K, M e G:

```
$ ls -lh Documentos
total 1,1M
-rw-r--r-- 1 maria maria  15K dez  2 17:40 ata_reuniao.odt
lrwxrwxrwx 1 maria maria   24 nov 30 09:15 atual -> projetos/site_escola
drwxr-xr-x 3 maria maria 4,0K nov 28 10:33 projetos
-rw-r--r-- 1 maria maria 1,0M jun 12  2025 relatorio_2025.pdf
```

::: saiba K, M e G: potências de 1.024
Por padrão, as ferramentas GNU, como `ls`, `du` e `df`, usam com a opção `-h` unidades baseadas em potências de 1.024: 1K corresponde a 1.024 bytes, 1M a 1.024 K, e assim por diante. Os fabricantes de discos, por sua vez, costumam usar potências de 1.000. É por isso que um disco vendido como "500 GB" aparece no sistema com um número menor. Não há espaço faltando: são duas formas de contar a mesma quantidade de bytes. A opção `--si` faz os comandos usarem potências de 1.000 [@coreutils_manual].
:::

### Combinando opções

O poder do `ls` está nas combinações. A figura a seguir mostra uma das mais completas: formato longo, com ocultos, com tamanhos legíveis.

::: figura tipo=terminal | titulo=Listagem detalhada do diretório pessoal com ls -lah
$ ls -lah
total 76K
drwx------ 16 maria maria 4,0K dez  4 09:02 .
drwxr-xr-x  3 root  root  4,0K nov 20 08:01 ..
-rw-------  1 maria maria 2,3K dez  3 22:47 .bash_history
-rw-r--r--  1 maria maria  220 nov 20 08:01 .bash_logout
-rw-r--r--  1 maria maria 3,5K nov 20 08:01 .bashrc
drwx------ 12 maria maria 4,0K dez  2 08:15 .config
drwxr-xr-x  4 maria maria 4,0K dez  2 17:40 Documentos
drwxr-xr-x  2 maria maria 4,0K dez  3 21:12 Downloads
drwxr-xr-x  2 maria maria 4,0K nov 28 10:33 Imagens
-rw-r--r--  1 maria maria  807 nov 20 08:01 .profile
:::

Observe as duas primeiras linhas da listagem: `.` é o próprio diretório `/home/maria`, pertencente a `maria`; `..` é o diretório pai, `/home`, pertencente a `root`. Os nomes especiais que você aprendeu na primeira aula aparecem aqui como entradas reais.

::: exemplo Perguntas do dia a dia respondidas com ls
"Quais são os arquivos mais recentes da pasta Downloads?"

```
$ ls -lt ~/Downloads
```

"Qual é o maior arquivo deste diretório?"

```
$ ls -lhS
```

"Quero os mais antigos primeiro, para decidir o que arquivar."

```
$ ls -ltr
```

"Há arquivos ocultos aqui, além dos normais?"

```
$ ls -A
```

"De quem é o diretório `/var/log` e quando foi modificado pela última vez?"

```
$ ls -ld /var/log
```

Em todos os casos, a pergunta em português se transforma quase diretamente em opções. Com a prática, você deixará de consultar o quadro.
:::

Mais três opções úteis para conhecer: `-F` acrescenta um símbolo ao final de cada nome para indicar o tipo (barra para diretórios, asterisco para executáveis, arroba para links), o que ajuda em terminais sem cores; `--group-directories-first` lista primeiro os diretórios e depois os arquivos, como fazem os gerenciadores gráficos; e `-i` mostra o número do inode, como você viu na primeira aula.

## Enxergando a estrutura e identificando arquivos: tree, file e stat

### tree: a árvore desenhada

O `ls -R` mostra o conteúdo dos subdiretórios, mas em forma de listas sucessivas, difíceis de visualizar. O comando `tree` apresenta a mesma informação como um desenho da árvore, com linhas que indicam a hierarquia:

```
$ tree Documentos
Documentos
├── ata_reuniao.odt
├── atual -> projetos/site_escola
├── projetos
│   └── site_escola
│       ├── index.html
│       └── imagens
│           └── logo.png
└── relatorio_2025.pdf

4 directories, 4 files
```

As opções mais úteis são `-L n`, que limita a profundidade a *n* níveis (indispensável em diretórios grandes), `-d`, que mostra apenas os diretórios, e `-a`, que inclui os ocultos. Por exemplo, `tree -d -L 1 /` desenha apenas o primeiro nível da raiz — o mesmo mapa que você fez à mão na atividade da primeira aula.

O `tree` não faz parte da instalação padrão do Debian nem do Ubuntu. Se o shell responder que o comando não foi encontrado, ele pode ser instalado pelo pacote de mesmo nome; a instalação de pacotes é o tema do Módulo 7, onde o `tree` servirá justamente de primeiro exemplo. Enquanto isso, o `ls -R` cumpre a função.

### file: que tipo de conteúdo é este?

Você aprendeu que, no Linux, a extensão não determina o tipo de um arquivo. Então, como saber o que há dentro de um arquivo sem extensão, ou com uma extensão suspeita? O comando `file` examina o conteúdo e informa do que se trata:

```
$ file Documentos/ata_reuniao.odt
Documentos/ata_reuniao.odt: OpenDocument Text
$ file Imagens/logo.png
Imagens/logo.png: PNG image data, 640 x 480, 8-bit/color RGBA, ...
$ file /etc/hostname
/etc/hostname: ASCII text
$ file /usr/bin/ls
/usr/bin/ls: ELF 64-bit LSB pie executable, x86-64, ...
$ file Documentos
Documentos: directory
```

O `file` reconhece o tipo procurando, no início do arquivo, sequências características de cada formato, registradas em um banco de dados que acompanha o programa [@manpages]. A saída é em inglês. Na prática, o comando responde a duas perguntas importantes: "com que programa devo abrir isto?" e "este arquivo é o que diz ser?".

::: exemplo Desconfiando de um anexo
Maria recebeu por e-mail um arquivo chamado `boleto.pdf` e, antes de abri-lo, verificou:

```
$ file Downloads/boleto.pdf
Downloads/boleto.pdf: POSIX shell script, ASCII text executable
```

O arquivo tem extensão `.pdf`, mas o conteúdo é um *script* de shell, isto é, uma lista de comandos. Não é um boleto. Um documento PDF verdadeiro seria identificado como `PDF document`. Maria apagou o arquivo e avisou os colegas. O `file` não substitui outras medidas de segurança, mas é uma verificação simples e rápida, que não abre nem executa o arquivo examinado.
:::

### stat: a ficha completa de um arquivo

O `ls -l` mostra um resumo das informações de um arquivo. O comando `stat` mostra a ficha completa, isto é, praticamente tudo o que está registrado no inode:

```
$ stat Documentos/ata_reuniao.odt
  Arquivo: Documentos/ata_reuniao.odt
  Tamanho: 15360      Blocos: 32        bloco de E/S: 4096  arquivo comum
Dispositivo: 8,2      Inode: 2360412    Links: 1
Acesso: (0644/-rw-r--r--)  Uid: ( 1000/   maria)   Gid: ( 1000/   maria)
Acesso: 2026-12-03 09:14:02.118820443 -0300
Modificação: 2026-12-02 17:40:11.502118356 -0300
Alteração: 2026-12-02 17:40:11.502118356 -0300
Criação: 2026-11-25 08:05:47.201884512 -0300
```

Além do tamanho, do número do inode, do dono e das permissões, o `stat` revela que o sistema guarda mais de uma data para cada arquivo:

- **Acesso** (*atime*): a última vez em que o conteúdo foi lido. Por desempenho, os sistemas atuais nem sempre atualizam essa data a cada leitura.
- **Modificação** (*mtime*): a última vez em que o conteúdo foi alterado. É a data mostrada pelo `ls -l`.
- **Alteração** (*ctime*): a última vez em que os metadados mudaram — por exemplo, as permissões, o dono ou o nome. Não é a data de criação, embora a letra "c" induza a esse engano.
- **Criação** (*birth*): o momento em que o arquivo foi criado, quando o sistema de arquivos registra essa informação.

No dia a dia, o `ls -l` basta. O `stat` é a ferramenta para quando é preciso investigar: saber exatamente quando um arquivo foi alterado, confirmar se dois nomes correspondem ao mesmo inode ou verificar permissões em formato numérico.

## Medindo o espaço: du e df

### Duas perguntas diferentes

"Quanto espaço esta pasta ocupa?" e "Quanto espaço ainda tenho no disco?" são perguntas distintas, respondidas por comandos distintos. O `du` (*disk usage*, uso de disco) mede o espaço ocupado por arquivos e diretórios. O `df` (*disk free*, disco livre) informa o espaço total, usado e disponível em cada sistema de arquivos montado. A figura a seguir resume a diferença.

::: figura tipo=comparativo | titulo=Diferenças entre os comandos du e df
du | Mede arquivos e diretórios; Percorre a árvore somando tamanhos; Responde quem está ocupando espaço; Pode demorar em diretórios grandes; Uso típico é du -sh pasta
df | Mede sistemas de arquivos montados; Consulta os totais de cada partição; Responde quanto espaço resta; Resposta imediata; Uso típico é df -h
:::

### du: quanto ocupa

Sem opções, o `du` percorre o diretório indicado (ou o atual) e imprime uma linha para cada subdiretório, com o tamanho em blocos de 1 KiB — uma saída longa e pouco legível. Na prática, ele é quase sempre usado com duas opções: `-h`, que você já conhece, e `-s` (*summarize*), que mostra apenas o total [@coreutils_manual].

```
$ du -sh Documentos
1,2M    Documentos
$ du -sh ~
4,7G    /home/maria
```

Para descobrir **onde** está o espaço, o que interessa é o tamanho de cada item de um diretório, sem descer aos detalhes. Há duas formas equivalentes de pedir isso: limitar a profundidade com `--max-depth=1` ou usar o asterisco, um curinga que estudaremos a seguir, para que o `du -sh` seja aplicado a cada item do diretório atual.

```
$ cd ~
$ du -sh *
4,0K    Área de trabalho
1,2M    Documentos
3,1G    Downloads
212M    Imagens
4,0K    Modelos
1,3G    Música
4,0K    Público
48M     Vídeos
```

Em poucos segundos, fica claro que a pasta `Downloads` é a grande consumidora de espaço. É exatamente o tipo de informação que o `ls -l` não dá, pois ele mostra 4,0K para todo diretório, independentemente do conteúdo.

Dois esclarecimentos. O `du` informa o espaço efetivamente ocupado **em disco**, que é contado em blocos inteiros; por isso, um arquivo de 10 bytes aparece ocupando 4,0K, o tamanho de um bloco. E o `du` só consegue medir o que a sua conta tem permissão de ler: ao ser executado em diretórios do sistema por um usuário comum, ele exibe várias mensagens de "Permissão negada" e um total incompleto.

### df: quanto resta

O `df` mostra uma linha para cada sistema de arquivos montado. A opção `-h` é praticamente obrigatória:

```
$ df -h
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
udev            3,8G     0  3,8G   0% /dev
tmpfs           783M  1,6M  781M   1% /run
/dev/sda2       234G   61G  162G  28% /
tmpfs           3,9G   24M  3,9G   1% /dev/shm
/dev/sda1       511M  5,9M  506M   2% /boot/efi
tmpfs           783M   96K  783M   1% /run/user/1000
/dev/sdb1        29G   12G   17G  42% /media/maria/TRABALHOS
```

As colunas são: o dispositivo (ou sistema de arquivos), o tamanho total, o espaço usado, o disponível, a porcentagem de uso e o ponto de montagem. Com o que você aprendeu na primeira aula, a saída deixa de ser enigmática:

- `/dev/sda2`, montado em `/`, é a partição principal do sistema: tem 234G, dos quais 28% estão em uso. É a linha mais importante.
- `/dev/sda1`, montado em `/boot/efi`, é a partição EFI.
- `/dev/sdb1`, montado em `/media/maria/TRABALHOS`, é um pendrive.
- As linhas `udev` e `tmpfs` são sistemas de arquivos mantidos na memória, que sustentam diretórios virtuais como `/dev` e `/run`. Não ocupam espaço em disco e podem ser ignoradas nesta leitura.

Para ver apenas o sistema de arquivos em que está um determinado diretório, passe-o como argumento. `df -h .` responde à pergunta "quanto espaço há no disco em que estou trabalhando agora?", e `df -h ~` faz o mesmo para o seu diretório pessoal.

::: saiba Por que usado mais disponível não dá o total
Se você somar as colunas "Usado" e "Disp." da partição raiz, o resultado será um pouco menor que "Tam.". A diferença não é erro: os sistemas de arquivos da família ext reservam, por padrão, uma pequena fração do espaço para uso exclusivo do administrador. Essa reserva garante que, mesmo com o disco "cheio" para os usuários comuns, o sistema e o root ainda consigam gravar o necessário para funcionar e para que o problema seja corrigido [@nemeth2018].
:::

::: exemplo Diagnóstico rápido de disco cheio
O computador avisa que o espaço está acabando. O roteiro tem duas etapas: primeiro o `df`, para saber qual sistema de arquivos está cheio; depois o `du`, para descobrir quem o está ocupando.

```
$ df -h /
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/sda2       234G  219G  3,2G  99% /
$ du -sh ~/* | sort -h
```

O segundo comando usa a barra vertical para entregar a saída do `du` ao comando `sort`, que a ordena por tamanho. Esse recurso de encadear comandos será estudado no Módulo 6; por ora, encare a linha como uma receita. O resultado é a lista dos itens da pasta pessoal, do menor para o maior, com o culpado na última linha.
:::

## Curingas: selecionando vários arquivos de uma vez

### O que é globbing

Até aqui, cada argumento indicava um único arquivo ou diretório. Muitas vezes, porém, queremos agir sobre um conjunto: todas as fotos, todos os relatórios de 2026, todos os arquivos cujo nome começa com determinada palavra. Para isso existem os **curingas** (*wildcards*), caracteres especiais que representam partes variáveis de um nome. O mecanismo é conhecido em inglês como *globbing* e, na documentação do Bash, como expansão de nomes de arquivo [@bash_manual].

O ponto mais importante para entender os curingas é este: **quem os interpreta é o shell, e não o comando**. Quando você digita `ls *.pdf`, o shell, antes de executar o `ls`, procura no diretório atual todos os nomes que combinam com o padrão e substitui o padrão pela lista encontrada. O `ls` nunca vê o asterisco: ele recebe os nomes já prontos, como se você os tivesse digitado um a um. A figura a seguir mostra essa sequência.

::: figura tipo=fluxo | titulo=Como o shell trata um curinga antes de executar o comando | fonte=@bash_manual
Digitação: você escreve ls *.pdf e pressiona Enter
Busca: o shell procura no diretório os nomes que combinam com o padrão
Substituição: o padrão é trocado pela lista de nomes encontrados
Execução: o shell executa ls ata.pdf boleto.pdf edital.pdf
Saída: o ls lista os três arquivos que recebeu
:::

Duas consequências decorrem daí. Primeira: os curingas funcionam com **qualquer** comando, pois é o shell que faz o trabalho — o que você aprender aqui valerá para copiar, mover e apagar, na próxima aula. Segunda: você pode sempre **testar** um padrão com o `echo` antes de usá-lo em um comando definitivo. O `echo` apenas imprime os argumentos que recebeu; logo, `echo *.pdf` mostra exatamente a lista de nomes que qualquer outro comando receberia.

### Os curingas um por um

O quadro a seguir apresenta os padrões disponíveis.

::: quadro titulo=Curingas do shell e expansão de chaves | fonte=@bash_manual
| Padrão | Combina com | Exemplo | Resultado possível |
|---|---|---|---|
| `*` | qualquer sequência de caracteres, inclusive nenhuma | `*.pdf` | `ata.pdf`, `edital.pdf` |
| `?` | exatamente um caractere qualquer | `foto?.jpg` | `foto1.jpg`, `fotoA.jpg` |
| `[abc]` | um caractere dentre os listados | `[ae]*.txt` | `ata.txt`, `edital.txt` |
| `[a-z]` | um caractere dentro da faixa | `turma[1-3].ods` | `turma1.ods`, `turma3.ods` |
| `[!abc]` | um caractere que não esteja na lista | `[!0-9]*` | nomes que não começam com dígito |
| `{a,b}` | cada alternativa da lista, gerando um nome para cada | `nota.{odt,pdf}` | `nota.odt nota.pdf` |
:::

Para os exemplos, suponha um diretório com os seguintes arquivos:

```
$ ls
ata_2025.odt  ata_2026.odt  ata_2026.pdf  foto1.jpg   foto2.jpg
foto10.jpg    fotoA.jpg     notas.txt     Notas.txt   planilha.ods
```

**O asterisco (`*`)** combina com qualquer sequência de caracteres, de qualquer comprimento, inclusive vazia. É o curinga mais usado.

```
$ ls *.jpg
foto10.jpg  foto1.jpg  foto2.jpg  fotoA.jpg
$ ls ata*
ata_2025.odt  ata_2026.odt  ata_2026.pdf
$ ls *2026*
ata_2026.odt  ata_2026.pdf
```

O primeiro padrão seleciona os nomes terminados em `.jpg`; o segundo, os iniciados por `ata`; o terceiro, os que contêm `2026` em qualquer posição.

**O ponto de interrogação (`?`)** combina com exatamente um caractere. Serve quando se quer controlar o comprimento do nome.

```
$ ls foto?.jpg
foto1.jpg  foto2.jpg  fotoA.jpg
$ ls foto??.jpg
foto10.jpg
```

Note que `foto?.jpg` não seleciona `foto10.jpg`: entre "foto" e ".jpg" há dois caracteres, e o padrão exige um só.

**Os colchetes (`[]`)** combinam com um único caractere, que deve ser um dos indicados. Aceitam listas (`[abc]`), faixas (`[0-9]`, `[a-z]`) e a negação, com um ponto de exclamação no início (`[!0-9]`).

```
$ ls foto[0-9].jpg
foto1.jpg  foto2.jpg
$ ls [Nn]otas.txt
notas.txt  Notas.txt
$ ls foto[!0-9].jpg
fotoA.jpg
```

O segundo exemplo mostra um uso clássico dos colchetes: contornar a diferença entre maiúsculas e minúsculas quando não se sabe como o nome foi escrito.

**As chaves (`{}`)** funcionam de modo diferente dos anteriores, embora sejam usadas com o mesmo fim. Elas não procuram arquivos: apenas **geram texto**, produzindo uma palavra para cada alternativa separada por vírgula, existam os arquivos ou não. Aceitam também sequências, com dois pontos seguidos entre os extremos.

```
$ echo ata_2026.{odt,pdf}
ata_2026.odt ata_2026.pdf
$ echo turma_{A,B,C}
turma_A turma_B turma_C
$ echo semana{1..5}
semana1 semana2 semana3 semana4 semana5
$ ls *.{odt,pdf}
ata_2025.odt  ata_2026.odt  ata_2026.pdf
```

No último exemplo, as chaves transformam o padrão em dois (`*.odt` e `*.pdf`), e só então o asterisco de cada um é expandido. Na próxima aula, você usará as chaves para criar vários diretórios com um único comando.

### Detalhes que evitam surpresas

**Os curingas não selecionam arquivos ocultos.** O padrão `*` não combina com nomes que começam com ponto. Para selecioná-los, o ponto precisa estar escrito no padrão, como em `.b*`. Essa regra é uma proteção: evita que um comando aplicado a "tudo" atinja, sem querer, os arquivos de configuração.

**Se nada combinar, o padrão é passado como está.** Quando nenhum nome corresponde ao padrão, o Bash, na configuração padrão, entrega o próprio texto do padrão ao comando, que então reclama de um arquivo com asterisco no nome:

```
$ ls *.mp3
ls: não foi possível acessar '*.mp3': Arquivo ou diretório inexistente
```

A mensagem parece estranha, mas agora você sabe lê-la: não existe nenhum arquivo terminado em `.mp3` no diretório atual.

**Curingas não são expressões regulares.** Na última aula deste módulo, você conhecerá as expressões regulares, usadas para buscar texto dentro de arquivos. Elas usam alguns dos mesmos símbolos, com significados diferentes. Os curingas do shell servem para combinar **nomes de arquivo**.

**Os curingas valem em qualquer parte do caminho.** `ls /etc/*.conf` lista os arquivos terminados em `.conf` dentro de `/etc`, e `ls /usr/share/doc/bash*` lista os diretórios de documentação cujo nome começa com `bash`.

::: atencao
Antes de usar um padrão com curingas em um comando que altera ou apaga arquivos, teste-o com `echo` ou com `ls`. Um espaço digitado no lugar errado muda completamente o significado: `*.txt` é "todos os terminados em .txt", mas `* .txt` são dois argumentos — "todos os arquivos" e "um arquivo chamado .txt". Com `ls`, o erro só gera uma listagem inesperada; com um comando de remoção, como você verá na próxima aula, o resultado pode ser a perda de todos os arquivos do diretório.
:::

::: exemplo Testando um padrão antes de usar
A coordenadora de uma escola quer selecionar as planilhas de notas das turmas do 6º ao 9º ano, cujos nomes seguem o modelo `notas_6A.ods`, `notas_6B.ods`, `notas_7A.ods`. Ela constrói o padrão por etapas, conferindo com `echo`:

```
$ echo notas_*
notas_6A.ods notas_6B.ods notas_7A.ods notas_9A.ods notas_antigas.zip
$ echo notas_[6-9]*
notas_6A.ods notas_6B.ods notas_7A.ods notas_9A.ods
$ echo notas_[6-9][AB].ods
notas_6A.ods notas_6B.ods notas_7A.ods notas_9A.ods
```

O primeiro padrão era amplo demais e incluía um arquivo `.zip`. O segundo já o exclui, e o terceiro descreve o modelo com exatidão: um dígito de 6 a 9, a letra A ou B e a extensão `.ods`. Só depois de ver a lista correta ela usa o padrão no comando que realmente interessa.
:::

## Aspas e caracteres especiais em nomes

### O problema dos espaços

Você já sabe que o shell usa o espaço para separar os argumentos de um comando. O que acontece, então, com um diretório chamado `Área de trabalho`, que o próprio sistema cria no seu diretório pessoal?

```
$ cd Área de trabalho
bash: cd: número excessivo de argumentos
```

O shell dividiu a linha em quatro palavras: o comando `cd` e três argumentos, `Área`, `de` e `trabalho`. Como o `cd` só aceita um destino, ele recusa. Para que um nome com espaços seja tratado como um único argumento, é preciso avisar o shell de que aqueles espaços fazem parte do nome. Há três formas de fazer isso, conhecidas em conjunto como *quoting* [@bash_manual].

**Aspas simples** (`'...'`): tudo o que está entre elas é tomado literalmente, sem nenhuma interpretação. É a forma mais forte de proteção.

**Aspas duplas** (`"..."`): protegem os espaços e a maioria dos caracteres especiais, mas ainda permitem que o cifrão funcione, isto é, que variáveis sejam substituídas pelo seu valor.

**Barra invertida** (`\`): protege apenas o caractere que vem imediatamente depois dela. É chamada de caractere de escape.

```
$ cd 'Área de trabalho'
$ cd "Área de trabalho"
$ cd Área\ de\ trabalho
```

As três linhas são equivalentes. A diferença entre os dois tipos de aspas aparece quando há um cifrão no texto:

```
$ echo 'Minha pasta é $HOME'
Minha pasta é $HOME
$ echo "Minha pasta é $HOME"
Minha pasta é /home/maria
```

O quadro a seguir resume o comportamento de cada forma.

::: quadro titulo=Formas de proteger caracteres especiais no shell | fonte=@bash_manual
| Forma | Protege espaços | Protege curingas | Substitui variáveis |
|---|---|---|---|
| sem proteção | não | não | sim |
| aspas duplas `"..."` | sim | sim | sim |
| aspas simples `'...'` | sim | sim | não |
| barra invertida `\` | sim, um caractere por vez | sim, um caractere por vez | não, se o cifrão for precedido por ela |
:::

### O Tab resolve quase tudo

Na prática, você raramente precisará digitar aspas ou barras invertidas para nomes existentes, porque o preenchimento automático faz isso por você. Digite `cd Á` e pressione Tab: o shell completa para `cd Área\ de\ trabalho/`, já com as barras invertidas nos lugares certos. Esse é mais um motivo para fazer do Tab um reflexo.

### Outros caracteres que pedem cuidado

O espaço não é o único caractere com significado especial para o shell. Parênteses, asterisco, interrogação, cifrão, e comercial, ponto e vírgula, cerquilha, exclamação e as próprias aspas também são interpretados por ele. Um arquivo chamado `relatorio (final).odt` ou `orçamento&custos.ods`, criado no ambiente gráfico, só pode ser indicado no terminal com proteção:

```
$ ls -l 'relatorio (final).odt'
$ ls -l relatorio\ \(final\).odt
```

É por isso que insistimos, na primeira aula, nas boas práticas de nomes: quem nomeia os arquivos sem espaços nem símbolos poupa trabalho a si mesmo.

Um caso particular são os nomes iniciados por hífen, que os comandos confundem com opções. Para um arquivo chamado `-rascunho.txt`, o comando `ls -l -rascunho.txt` falha com uma mensagem de opção inválida, e as aspas não resolvem, porque quem interpreta o hífen é o comando, e não o shell. Há duas soluções: indicar o caminho com `./`, para que o argumento não comece com hífen, ou usar dois hifens isolados, que, por convenção, marcam o fim das opções [@coreutils_manual].

```
$ ls -l ./-rascunho.txt
$ ls -l -- -rascunho.txt
```

::: atencao
Quando o nome de um arquivo estiver guardado em uma variável ou for digitado com espaços, use aspas duplas. Sem elas, um nome como `Notas Fiscais 2026` é dividido em três argumentos, e o comando pode agir sobre três arquivos diferentes — por exemplo, um diretório chamado `Notas` que exista por coincidência no mesmo lugar. Em comandos de consulta, o resultado é uma mensagem de erro; em comandos de remoção, pode ser a perda de dados.
:::

## Exercícios guiados de navegação na árvore do sistema

Esta seção reúne três percursos comentados. Execute-os no seu computador, na ordem, comparando o que aparece na sua tela com a explicação. As saídas exatas vão variar conforme a distribuição e o que estiver instalado; o que importa é a lógica de cada passo.

### Percurso 1: da pasta pessoal à raiz, e de volta

O objetivo é fixar a relação entre o *prompt*, o `pwd` e os caminhos relativos.

```
$ cd
$ pwd
/home/maria
$ cd ..
$ pwd
/home
$ ls
maria
$ cd ..
$ pwd
/
$ ls
bin   dev  home  lib64       media  opt   root  sbin  sys  usr
boot  etc  lib   lost+found  mnt    proc  run   srv   tmp  var
$ cd ..
$ pwd
/
$ cd -
/
$ cd ~
```

Partindo do diretório pessoal, cada `cd ..` sobe um nível: primeiro para `/home`, onde há um diretório para cada usuário da máquina, depois para a raiz. Na raiz, o `ls` mostra exatamente os diretórios que você estudou no quadro da primeira aula. O terceiro `cd ..` não produz erro nem efeito: a raiz não tem pai, e `..` aponta para ela mesma. O `cd ~` final devolve você ao ponto de partida.

### Percurso 2: investigando o diretório /etc

Agora, a ideia é usar as opções do `ls` e os curingas para explorar um diretório grande.

```
$ cd /etc
$ ls | less
$ ls -d */ | less
$ ls *.conf
$ ls -lt | head
$ ls -ld apt cups
$ file hostname os-release
$ du -sh . 
```

O diretório `/etc` tem centenas de itens, e a listagem não cabe na tela. O primeiro comando entrega a saída do `ls` ao `less`, um visualizador que permite rolar o texto com as setas e sair com a tecla `q`; esse uso da barra vertical é uma antecipação do Módulo 6, e o `less` será estudado na última aula deste módulo. O segundo comando combina `-d` com o padrão `*/`, que só combina com diretórios, para listar apenas os subdiretórios. O terceiro lista os arquivos terminados em `.conf`. O quarto mostra os itens modificados mais recentemente; o `head` limita a saída às dez primeiras linhas. O quinto exibe as informações dos diretórios `apt` e `cups`, e não o conteúdo deles. O sexto identifica o tipo de dois arquivos. O último mede o tamanho total de `/etc`; é normal que apareçam mensagens de "Permissão negada" para alguns subdiretórios restritos ao administrador.

Repare que o arquivo `os-release` aparece na listagem como link simbólico, e o `file` informa para onde ele aponta: mais um exemplo de organização por função, em que o arquivo verdadeiro fica em `/usr/lib` e o `/etc` contém apenas o link.

### Percurso 3: alternando entre dois lugares distantes

Por fim, um percurso que simula o trabalho real, em que se consulta a documentação enquanto se trabalha em outra pasta.

```
$ cd /usr/share/doc
$ ls -d bash*
bash  bash-completion
$ ls -lh bash
$ cd ~/Documentos
$ pwd
/home/maria/Documentos
$ cd -
/usr/share/doc
$ ls -d *[0-9]
$ cd -
/home/maria/Documentos
$ df -h .
$ cd
```

O diretório `/usr/share/doc` contém um subdiretório de documentação para cada pacote instalado. O padrão `bash*` localiza os que dizem respeito ao Bash. Depois de saltar para `~/Documentos`, o `cd -` leva de volta sem que seja preciso redigitar o caminho longo, e um novo `cd -` retorna. O padrão `*[0-9]` seleciona os diretórios cujo nome termina com um dígito. O `df -h .` informa o espaço disponível no sistema de arquivos em que está a pasta `Documentos`.

Se você conseguiu prever o resultado de cada linha antes de pressionar Enter, está pronto para a próxima aula.

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você vai fazer um levantamento do seu próprio sistema usando apenas comandos de navegação e de consulta. O produto final é um pequeno relatório, que pode ser escrito à mão ou em um documento de texto, com as respostas numeradas. Reserve cerca de uma hora e meia. Nenhum passo altera o sistema.

**Passo 1 – Ponto de partida.** Abra o terminal, execute `pwd` e anote o resultado. Execute `ls`, `ls -a` e `ls -A`. Quantos itens ocultos existem no seu diretório pessoal? Qual é a diferença entre as saídas de `-a` e de `-A`?

**Passo 2 – Leitura de colunas.** Execute `ls -l` no diretório pessoal. Escolha três linhas — de preferência, uma de diretório, uma de arquivo regular e, se houver, uma de link — e, para cada uma, escreva por extenso o significado dos sete campos. Em seguida, execute `ls -lh` e reescreva os tamanhos.

**Passo 3 – Ordenação.** Vá para a pasta `Downloads` (ou outra que tenha vários arquivos). Descubra, com as opções adequadas do `ls`: o arquivo modificado mais recentemente; o mais antigo; o maior; o menor. Anote os comandos usados.

**Passo 4 – Navegação com atalhos.** Sem usar caminhos absolutos, apenas com `cd ..`, `cd -`, `cd ~` e nomes de diretório, faça o seguinte trajeto, conferindo com `pwd` a cada passo: da pasta `Downloads` para a pasta `Documentos`; de `Documentos` para `/home`; de `/home` para a raiz; de volta para `/home` usando `cd -`; e, por fim, para o diretório pessoal. Anote cada comando.

**Passo 5 – Tipos e metadados.** Execute o comando `file` sobre cinco itens diferentes: um documento seu, uma imagem, o arquivo `/etc/passwd`, o programa `/usr/bin/bash` e o diretório `/tmp`. Anote as respostas. Depois execute `stat` em um documento seu e registre as datas de acesso, de modificação e de alteração. Abra o documento em um programa, feche-o sem salvar e execute `stat` de novo: alguma data mudou?

**Passo 6 – Espaço em disco.** Execute `df -h` e identifique: qual linha corresponde à partição raiz, qual o seu tamanho e qual a porcentagem de uso. Conecte um pendrive, repita o comando e localize a nova linha. Em seguida, no diretório pessoal, execute `du -sh *` e monte uma lista das três pastas que mais ocupam espaço.

**Passo 7 – Curingas com echo.** Vá para `/usr/bin` e, usando `echo` ou `ls` com curingas, descubra: quantos comandos começam com `z`; quais têm exatamente dois caracteres no nome; quais terminam em `grep`; quais começam com `ls`. Para contar, você pode executar o `ls` com a opção `-1` e contar as linhas, ou simplesmente contar os nomes exibidos.

**Passo 8 – Chaves.** Sem criar nenhum arquivo, use `echo` com chaves para gerar: os nomes `relatorio_jan.odt`, `relatorio_fev.odt` e `relatorio_mar.odt`; a sequência `aula1` até `aula5`; e as combinações `turmaA_manha`, `turmaA_tarde`, `turmaB_manha`, `turmaB_tarde` (dica: duas chaves podem ser usadas na mesma palavra).

**Passo 9 – Nomes com espaços.** Entre no diretório `Área de trabalho` (ou em outro diretório cujo nome tenha espaços) de três formas diferentes: com aspas, com barras invertidas e usando o Tab. Volte ao diretório pessoal após cada tentativa.

**Passo 10 – Síntese.** Se o `tree` estiver instalado, execute `tree -d -L 1 /` e `tree -L 2 ~` e compare com o mapa que você desenhou na primeira aula. Caso contrário, obtenha a mesma informação com `ls -d /*/` e `ls -R ~/Documentos`. Finalize o relatório com um parágrafo descrevendo qual comando desta aula você considerou mais útil e por quê.

### Exercícios de fixação

**Questão 1.** Maria está em `/var/log` e executa, na ordem: `cd ..`, `cd ../etc`, `cd ~/Imagens`, `cd -`. Em que diretório ela está ao final? Justifique, indicando o diretório após cada comando.

**Questão 2.** Qual é o efeito do comando `cd` executado sem nenhum argumento?
a) Exibe o diretório atual.
b) Leva ao diretório raiz.
c) Leva ao diretório pessoal do usuário.
d) Leva ao diretório anterior.
e) Produz uma mensagem de erro por falta de argumento.

**Questão 3.** Considere a linha `drwxr-xr-x 3 maria maria 4096 nov 28 10:33 projetos`, obtida com `ls -l`. Explique o que representam o primeiro caractere, o número 3, as duas ocorrências de `maria` e o número 4096. Por que 4096 não indica o tamanho do conteúdo de `projetos`?

**Questão 4.** Qual comando lista o conteúdo do diretório atual em formato longo, ordenado por data de modificação, com o item mais recente por último?
a) `ls -lS`
b) `ls -ltr`
c) `ls -lR`
d) `ls -la`
e) `ls -ld`

**Questão 5.** Em um diretório existem os arquivos `foto1.jpg`, `foto2.jpg`, `foto12.jpg`, `fotoB.jpg` e `foto3.png`. Indique quais deles são selecionados por cada padrão: `foto*`; `foto?.jpg`; `foto[0-9]*.jpg`; `foto[!0-9].*`.

**Questão 6.** Explique a diferença entre as perguntas respondidas por `du -sh ~` e por `df -h ~`.

**Questão 7.** O comando `cd Meus Documentos` resultou em erro. Explique a causa e apresente duas formas corretas de escrevê-lo.

**Questão 8.** Um colega afirma que "o `ls` é quem entende o asterisco". Com base no que você estudou, explique por que a afirmação está incorreta e como é possível demonstrar isso com o comando `echo`.

### Pesquisa complementar orientada

1. No Manual do GNU Coreutils, localize o capítulo sobre listagem de diretórios e a seção que descreve as opções de ordenação do `ls`. Identifique três opções de ordenação ou de formatação não tratadas nesta aula, teste-as e produza um quadro com a opção, o efeito e um exemplo de uso.
2. No Manual de Referência do GNU Bash, localize as seções sobre expansão de chaves (*Brace Expansion*) e sobre expansão de nomes de arquivo (*Filename Expansion*). Escreva um texto de dez a quinze linhas explicando, com exemplos seus, por que as chaves geram nomes mesmo que os arquivos não existam, enquanto o asterisco só produz nomes existentes.
3. Na Referência Debian, localize a parte que trata dos conceitos básicos de arquivos e de marcas de tempo (*timestamps*). Compare o que o texto diz sobre as datas de acesso, de modificação e de alteração com o que você observou no Passo 5 da atividade prática e registre as suas conclusões.

## Resumo da aula

Nesta aula você aprendeu a se movimentar pela árvore de diretórios e a extrair informações dela. Os três comandos fundamentais são `pwd`, que mostra o diretório de trabalho; `cd`, que o altera, com seus atalhos para o diretório pessoal, para o diretório pai e para o diretório anterior; e `ls`, que lista o conteúdo e, com as opções certas, revela ocultos, detalhes, tamanhos e ordenações.

Você aprendeu a ler os sete campos de uma linha do `ls -l`, viu a estrutura desenhada pelo `tree`, identificou conteúdos com o `file` e consultou a ficha completa de um arquivo com o `stat`. Aprendeu também a distinguir o `du`, que mede o que arquivos e diretórios ocupam, do `df`, que informa o espaço disponível em cada sistema de arquivos montado.

Por fim, conheceu os curingas, interpretados pelo shell antes da execução de qualquer comando, a expansão de chaves e as três formas de proteger espaços e caracteres especiais. Os pontos-chave são:

- `pwd` responde "onde estou?"; conferir o diretório atual evita a maior parte dos erros.
- `cd` sem argumentos leva ao diretório pessoal; `cd ..` sobe um nível; `cd -` volta ao diretório anterior.
- `ls -l` mostra tipo e permissões, links, dono, grupo, tamanho, data de modificação e nome; `-a` inclui ocultos; `-h` torna os tamanhos legíveis; `-t`, `-S` e `-r` controlam a ordem; `-R` é recursivo; `-d` mostra o próprio diretório.
- O tamanho de um diretório no `ls -l` não inclui o seu conteúdo; para isso existe o `du -sh`.
- `df -h` mostra o espaço total, usado e disponível de cada sistema de arquivos montado.
- `file` identifica o conteúdo independentemente da extensão; `stat` mostra todos os metadados.
- `*` combina com qualquer sequência; `?`, com um caractere; `[]`, com um caractere de um conjunto; `{}` gera uma lista de palavras.
- Quem expande os curingas é o shell; teste os padrões com `echo` antes de usá-los em comandos que alteram arquivos.
- Nomes com espaços ou símbolos exigem aspas simples, aspas duplas ou barra invertida; o Tab insere a proteção automaticamente.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de instituições são inventados.*

A Rádio Comunitária Serra Azul FM funciona em duas salas cedidas pela associação de moradores de um bairro de Petrópolis, no Rio de Janeiro. Toda a programação sai de um único computador, com uma distribuição Linux, que roda o programa de automação e guarda o acervo: músicas, vinhetas, gravações de programas e spots de apoiadores culturais. Quem mantém a máquina é Thaís, estudante do curso técnico em informática e voluntária da rádio aos sábados.

Numa sexta-feira, o programa de automação parou de gravar os programas ao vivo. A mensagem na tela dizia que não havia espaço em disco. O coordenador, seu Olavo, telefonou para Thaís e avisou que ia "apagar umas músicas antigas" para resolver. Ela pediu que ele esperasse e foi até a rádio.

Thaís começou pelo começo. Com `df -h`, viu que a partição raiz, a única do disco de 500 GB, estava com 100% de uso. Faltava saber onde estava o espaço. No diretório pessoal da conta da rádio, executou `du -sh *` e obteve um panorama: a pasta `Musicas` ocupava 96 GB; `Vinhetas`, 2 GB; `Programas`, 71 GB. A soma não chegava a 170 GB. As músicas, portanto, não eram o problema, e apagá-las teria prejudicado a programação sem resolver nada.

Como o restante não aparecia, ela se lembrou de que o asterisco não seleciona itens ocultos. Listou o diretório com `ls -la` e executou o `du -sh` sobre cada diretório oculto. Um deles, de nome iniciado por ponto e pertencente ao programa de automação, ocupava 290 GB. Entrou nele e, com `ls -lhS`, ordenou os arquivos por tamanho. No topo da lista havia dezenas de arquivos enormes, com nomes como `rec_tmp_0001.wav`. Com `ls -ltr`, constatou que eles vinham sendo criados havia oito meses, um por dia, sempre no mesmo horário. Com `file`, confirmou que eram áudio sem compressão.

A explicação apareceu ao conversar com os locutores. Oito meses antes, alguém havia ativado no programa a opção de gravar continuamente tudo o que ia ao ar, como registro. O programa gravava em um diretório temporário oculto, em formato sem compressão, e deveria converter e apagar os arquivos ao fim de cada dia, mas a conversão estava desativada. Ninguém via os arquivos, porque estavam em um diretório oculto, e ninguém acompanhava o espaço em disco.

Thaís não apagou nada de imediato. Listou os arquivos com um padrão de curingas, conferiu a lista com `echo` e mostrou o resultado a seu Olavo. Combinaram que as gravações dos últimos trinta dias seriam mantidas e copiadas para um HD externo, e que as anteriores poderiam ser removidas. Ela também corrigiu a configuração do programa, para que as gravações passassem a ser convertidas para um formato compactado.

Por fim, deixou afixado ao lado do computador um roteiro de três linhas para os voluntários: verificar o espaço com `df -h` toda segunda-feira; se o uso passar de 80%, executar `du -sh` nas pastas, incluindo as ocultas; e nunca apagar arquivos sem antes saber o que são e quem os criou.

**Questões para reflexão**

1. Por que a ordem dos comandos usada por Thaís — primeiro `df`, depois `du` — é a mais adequada para diagnosticar falta de espaço?
2. A soma das pastas visíveis não explicava o disco cheio. Que característica dos curingas e do `ls` fez com que os arquivos responsáveis passassem despercebidos, e como Thaís contornou essa limitação?
3. Que informações cada um dos comandos `ls -lhS`, `ls -ltr` e `file` acrescentou à investigação?
4. Se seu Olavo tivesse apagado as músicas antigas, o que teria acontecido a curto e a médio prazo? O que isso ensina sobre agir antes de diagnosticar?
5. Avalie o roteiro de três linhas deixado para os voluntários. Que outra rotina simples você acrescentaria?
