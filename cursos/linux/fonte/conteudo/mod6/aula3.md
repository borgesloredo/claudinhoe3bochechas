# Compactação, empacotamento e backup

## Objetivos de aprendizagem

- Diferenciar empacotamento de compactação e reconhecer os formatos de arquivo mais comuns no Linux.
- Criar, listar e extrair pacotes com o `tar`, com e sem compactação.
- Utilizar `gzip`, `bzip2`, `xz`, `zip` e `unzip`, escolhendo a ferramenta adequada a cada situação.
- Sincronizar diretórios com o `rsync`, empregando com segurança as opções `-a`, `--delete` e `--dry-run`.
- Planejar uma estratégia de *backup* com base na regra 3-2-1, estimando o espaço necessário com `du` e `df`.
- Verificar a integridade de cópias com `sha256sum` e testar a restauração dos dados.

## Introdução

Nas duas primeiras aulas deste módulo, cuidamos de quem pode mexer nos arquivos. Agora vamos cuidar dos próprios arquivos: como juntar muitos deles em um só, como fazê-los ocupar menos espaço e, principalmente, como garantir que não se percam. Permissões bem configuradas protegem contra a curiosidade e contra o erro alheio, mas nada podem contra um disco que queima, um notebook furtado no ônibus, um café derramado sobre o teclado ou um `rm` digitado com pressa.

Existem dois tipos de pessoas, diz uma velha brincadeira da informática: as que fazem *backup* e as que ainda não perderam dados. Todo técnico já ouviu a pergunta aflita de alguém que perdeu as fotos da família, a monografia quase pronta ou o controle financeiro da empresa: "dá para recuperar?". Às vezes dá, com sorte e custo alto. Com uma cópia de segurança recente, a resposta é sempre "sim, em alguns minutos".

Nesta aula você conhecerá três famílias de ferramentas. A primeira é o `tar`, que empacota: transforma uma árvore de pastas em um arquivo único, preservando nomes, datas, donos e permissões. A segunda é a dos compactadores, como `gzip`, `bzip2`, `xz` e `zip`, que reduzem o tamanho dos arquivos. A terceira é o `rsync`, que sincroniza pastas copiando apenas o que mudou. Com elas, montaremos um roteiro completo de *backup* da pasta pessoal para um HD externo.

Mais importante do que os comandos, porém, é o raciocínio. Um *backup* não é um arquivo `.tar.gz` esquecido em algum canto: é um hábito sustentado por um plano, com três perguntas respondidas de antemão: o que copiar, para onde e com que frequência. E com uma quarta, que quase todo mundo esquece: como saber se a cópia funciona.

## Empacotar e compactar: duas operações diferentes

No Windows, o costume é tratar as duas operações como uma só: clica-se em "compactar" e surge um arquivo `.zip` que contém várias pastas e ocupa menos espaço. Na tradição Unix, que o Linux herdou, são duas tarefas distintas, feitas por ferramentas distintas, que trabalham em conjunto [@shotts2019]:

- **Empacotar** (ou arquivar) é reunir vários arquivos e diretórios em um único arquivo, guardando a estrutura de pastas e os atributos de cada item: nome, data, dono, grupo e permissões. O tamanho não diminui; na verdade, aumenta um pouco, por causa das informações de controle. A ferramenta é o `tar`.
- **Compactar** (ou comprimir) é reescrever os dados de forma mais econômica, eliminando redundâncias, de modo que ocupem menos espaço e possam ser reconstituídos exatamente como eram. As ferramentas clássicas, `gzip`, `bzip2` e `xz`, compactam **um arquivo por vez**.

A combinação é natural: primeiro o `tar` empacota a pasta em um arquivo único; depois um compactador reduz esse arquivo. O resultado é o famoso `.tar.gz`, e a dupla extensão conta a história: um pacote `tar` compactado com `gzip`. Essa separação de papéis é um exemplo da filosofia de ferramentas pequenas e combináveis que estudaremos na Aula 5.

A figura a seguir compara as duas operações.

::: figura tipo=comparativo | titulo=Empacotar e compactar são operações distintas
Empacotar (tar) | reúne muitos arquivos em um só; preserva a estrutura de pastas; guarda dono, grupo, permissões e datas; não reduz o tamanho
Compactar (gzip, bzip2, xz) | reduz o tamanho dos dados; atua sobre um arquivo por vez; não perde informação; exige descompactar para usar
Empacotar e compactar (tar.gz, zip) | um único arquivo; menor que o original; prático para enviar e guardar; padrão em cópias de segurança
:::

Por que empacotar, se seria possível simplesmente copiar a pasta? Há pelo menos quatro motivos. Um arquivo único é mais fácil de enviar por e-mail, de publicar para *download* e de conferir. O pacote guarda as permissões e os donos, que se perderiam ao copiar a pasta para um *pendrive* formatado para Windows, como vimos na aula anterior. Milhares de arquivos pequenos são copiados muito mais devagar do que um único arquivo grande com o mesmo conteúdo. E um pacote com data no nome registra o estado da pasta em um momento determinado, que é exatamente o que se espera de uma cópia de segurança.

::: saiba Compactação sem perdas e com perdas
Os compactadores desta aula fazem compactação **sem perdas**: ao descompactar, obtém-se uma cópia idêntica, bit a bit, ao original. Formatos como JPEG (fotos), MP3 (áudio) e MP4 (vídeo) usam compactação **com perdas**: descartam detalhes pouco perceptíveis para reduzir muito o tamanho. Por já estarem compactados, esses arquivos quase não diminuem quando passam pelo `gzip` ou pelo `zip`. Não estranhe, portanto, se o pacote da sua pasta de fotos sair praticamente do tamanho da própria pasta. Arquivos de texto, planilhas em formato de texto e *logs*, ao contrário, costumam encolher bastante.
:::

## O `tar`: empacotando arquivos

O nome `tar` vem de *tape archiver*, arquivador em fita: o programa nasceu para gravar arquivos em fitas magnéticas, o meio de *backup* da época. As fitas saíram de cena na maioria dos lugares, mas o formato sobreviveu e se tornou o padrão de troca de arquivos no mundo Unix; o código-fonte dos programas livres, por exemplo, é tradicionalmente distribuído em pacotes `tar` compactados, apelidados de *tarballs* [@tar_manual].

### A lógica das opções

O `tar` tem dezenas de opções, mas o uso cotidiano se resolve com poucas letras. Toda chamada combina **uma operação** com alguns **modificadores**:

- operações: `-c` (*create*, criar), `-t` (*list*, listar o conteúdo) e `-x` (*extract*, extrair);
- modificadores: `-f ARQUIVO` (o nome do pacote a criar ou a ler), `-v` (*verbose*, mostrar os itens processados), `-z`, `-j` e `-J` (compactação com `gzip`, `bzip2` e `xz`, respectivamente) e `-C DIRETÓRIO` (mudar para o diretório indicado antes de agir).

As letras costumam ser agrupadas: `-cvf` é o mesmo que `-c -v -f`. Como o `-f` precisa ser seguido imediatamente pelo nome do pacote, ele fica sempre **por último** no grupo. Você também encontrará a forma antiga, sem hífen (`tar cvf`), que funciona do mesmo modo. O quadro a seguir resume as opções essenciais.

::: quadro titulo=Opções essenciais do tar | fonte=@tar_manual
| Opção | Nome | Função |
|---|---|---|
| `-c` | create | cria um pacote novo |
| `-t` | list | lista o conteúdo de um pacote |
| `-x` | extract | extrai o conteúdo de um pacote |
| `-f` | file | indica o arquivo do pacote |
| `-v` | verbose | mostra cada item processado |
| `-z` | gzip | compacta ou descompacta com gzip |
| `-j` | bzip2 | compacta ou descompacta com bzip2 |
| `-J` | xz | compacta ou descompacta com xz |
| `-C` | directory | muda para o diretório indicado antes de agir |
:::

### Criar um pacote

Imagine que a pasta `~/Documentos/projeto` contenha os arquivos de um trabalho. Para empacotá-la:

```
$ cd ~/Documentos
$ tar -cvf projeto.tar projeto
projeto/
projeto/relatorio.odt
projeto/dados/
projeto/dados/alunos.csv
projeto/dados/notas.csv
projeto/imagens/
projeto/imagens/grafico.png
$ ls -lh projeto.tar
-rw-r--r-- 1 maria maria 420K dez  4 14:02 projeto.tar
```

Leia o comando assim: "crie (`-c`), mostrando o que faz (`-v`), o arquivo (`-f`) `projeto.tar`, com o conteúdo de `projeto`". O primeiro nome depois do `-f` é o pacote; todos os seguintes são o que entra nele, e pode-se indicar vários arquivos e pastas. A pasta original permanece intacta: o `tar` copia, não move.

::: atencao A ordem dos nomes importa
O erro clássico com o `tar` é inverter os nomes ou esquecer o do pacote. Em `tar -cf projeto relatorio.odt`, o `tar` criará um pacote chamado `projeto` contendo o relatório; se digitar `tar -cf relatorio.odt notas.csv` querendo empacotar os dois arquivos, você **sobrescreverá o relatório** com um pacote que contém apenas as notas. Regra para não errar: logo depois do `-f` vem sempre o nome do pacote, terminado em `.tar` (ou `.tar.gz`, e assim por diante).
:::

### Listar antes de extrair

Antes de extrair um pacote, especialmente um que veio de outra pessoa, liste o conteúdo:

```
$ tar -tvf projeto.tar
drwxr-xr-x maria/maria       0 2026-12-01 10:15 projeto/
-rw-r--r-- maria/maria   18230 2026-12-03 16:42 projeto/relatorio.odt
drwxr-xr-x maria/maria       0 2026-12-01 10:20 projeto/dados/
-rw-r--r-- maria/maria    2140 2026-12-02 09:10 projeto/dados/alunos.csv
...
```

Com o `-v`, a listagem lembra a do `ls -l`: permissões, dono e grupo, tamanho, data e caminho. Essa conferência responde a duas perguntas importantes. A primeira: o pacote contém o que eu espero? A segunda: tudo está dentro de uma pasta única, ou os arquivos serão despejados soltos no diretório atual? Pacotes do segundo tipo, mal organizados, espalham dezenas de arquivos no meio dos seus; listar antes evita a surpresa, e a opção `-C`, vista a seguir, resolve o problema.

### Extrair

```
$ mkdir ~/restauracao
$ tar -xvf projeto.tar -C ~/restauracao
projeto/
projeto/relatorio.odt
...
$ ls ~/restauracao
projeto
```

Sem o `-C`, o conteúdo é extraído no diretório atual. Com ele, o `tar` muda antes para o diretório indicado, que precisa existir. Dois comportamentos merecem atenção. Primeiro: a extração **sobrescreve sem perguntar** arquivos de mesmo nome que já existam no destino; por isso é prudente extrair em uma pasta vazia e só depois mover o que interessa. Segundo: é possível extrair apenas parte do pacote, indicando o caminho exatamente como aparece na listagem:

```
$ tar -xvf projeto.tar projeto/dados/notas.csv
projeto/dados/notas.csv
```

Esse recurso é valioso em restaurações: quase nunca se perde tudo; em geral, quer-se de volta um arquivo ou uma pasta.

### Caminhos relativos e o aviso da barra inicial

O `tar` guarda os caminhos como você os informou. Compare:

```
$ tar -cf a.tar projeto
$ tar -cf b.tar /home/maria/Documentos/projeto
tar: Removendo `/' inicial dos nomes dos membros
```

No primeiro pacote, os itens são gravados como `projeto/...`. No segundo, como `home/maria/Documentos/projeto/...`: o `tar` retira a barra inicial e avisa. O aviso não é um erro, e sim uma proteção: se os caminhos absolutos fossem mantidos, a extração gravaria por cima dos arquivos originais, onde quer que você estivesse. Sem a barra, tudo é recriado a partir do diretório em que a extração é feita [@tar_manual].

Para ter caminhos curtos e previsíveis dentro do pacote, use o `-C` também na criação: ele faz o `tar` "ir" ao diretório antes de empacotar.

```
$ tar -cf /tmp/projeto.tar -C /home/maria/Documentos projeto
```

O pacote é criado em `/tmp`, e os itens são gravados como `projeto/...`, não importa de onde o comando tenha sido executado.

### Empacotar e compactar em um só passo

Acrescentando `-z`, `-j` ou `-J`, o `tar` aciona o compactador correspondente:

```
$ tar -czvf projeto.tar.gz projeto
$ tar -cjvf projeto.tar.bz2 projeto
$ tar -cJvf projeto.tar.xz projeto
$ ls -lh projeto.tar*
-rw-r--r-- 1 maria maria 420K dez  4 14:02 projeto.tar
-rw-r--r-- 1 maria maria 118K dez  4 14:05 projeto.tar.bz2
-rw-r--r-- 1 maria maria 126K dez  4 14:05 projeto.tar.gz
-rw-r--r-- 1 maria maria 109K dez  4 14:06 projeto.tar.xz
```

Os tamanhos do exemplo são apenas ilustrativos: o ganho depende inteiramente do tipo de conteúdo. As extensões seguem uma convenção que convém respeitar, porque é por ela que as pessoas (e alguns programas) reconhecem o formato: `.tar.gz` (ou a forma curta `.tgz`), `.tar.bz2` e `.tar.xz`. O Linux não exige extensões, mas um pacote sem a extensão correta engana quem o recebe; na dúvida sobre o formato real de um arquivo, pergunte ao comando `file`, visto no Módulo 5.

Para listar e extrair pacotes compactados, o GNU tar, usado nas distribuições Linux, **reconhece sozinho** o tipo de compactação. Assim, você não precisa lembrar a letra do compactador [@tar_manual]:

```
$ tar -tf projeto.tar.xz
$ tar -xf projeto.tar.gz -C ~/restauracao
```

Na criação, a opção `-a` (*auto-compress*) faz algo parecido: escolhe o compactador pela extensão do nome que você deu, como em `tar -caf projeto.tar.xz projeto`.

A figura a seguir mostra as três operações básicas lado a lado.

::: figura tipo=terminal | titulo=As três operações básicas do tar com compactação gzip
$ tar -czf documentos.tar.gz Documentos
$ tar -tzf documentos.tar.gz
Documentos/
Documentos/carta.odt
Documentos/orcamento.ods
Documentos/projeto/
Documentos/projeto/relatorio.odt
$ mkdir /tmp/teste
$ tar -xzf documentos.tar.gz -C /tmp/teste
$ ls /tmp/teste
Documentos
:::

### Excluir itens e outras opções úteis

Nem tudo precisa entrar no pacote. A opção `--exclude` deixa de fora o que corresponder ao padrão informado e pode ser repetida:

```
$ tar -czf maria.tar.gz --exclude='.cache' --exclude='*.iso' -C /home maria
```

O comando empacota `/home/maria` sem a pasta de *cache* dos programas e sem imagens ISO, que são grandes e podem ser baixadas de novo. As aspas simples impedem que o *shell* expanda o asterisco antes de entregá-lo ao `tar`.

Outras opções que você encontrará: `-p` preserva as permissões na extração exatamente como estão no pacote (para o `root`, esse já é o comportamento padrão); `--same-owner` restaura os donos originais, o que só o `root` pode fazer; e `-r` acrescenta arquivos a um pacote **não compactado**. Quando um usuário comum extrai um pacote, os arquivos passam a pertencer a ele, o que em geral é o desejado; para restaurar um *backup* de sistema com os donos originais, a extração deve ser feita com `sudo`.

::: exemplo Pacote com data no nome
Uma convenção simples transforma pacotes em histórico: incluir a data no nome, no formato ano-mês-dia, que mantém a ordem cronológica quando os arquivos são listados em ordem alfabética.

```
$ tar -czf documentos-2026-12-04.tar.gz -C ~ Documentos
$ ls ~/Backups
documentos-2026-11-20.tar.gz
documentos-2026-11-27.tar.gz
documentos-2026-12-04.tar.gz
```

Para não digitar a data, pode-se pedir ao *shell* que a insira com a construção `$(date +%F)`, que será explicada na Aula 5:

```
$ tar -czf documentos-$(date +%F).tar.gz -C ~ Documentos
```
:::

## Compactadores: `gzip`, `bzip2`, `xz` e `zip`

### `gzip`: o padrão de fato

O `gzip` é o compactador mais difundido do mundo Unix: rápido, presente em qualquer instalação e suficiente para a maioria dos casos. O uso direto surpreende quem vem de outros sistemas:

```
$ ls -lh relatorio.txt
-rw-r--r-- 1 maria maria 2,4M dez  4 14:20 relatorio.txt
$ gzip relatorio.txt
$ ls -lh relatorio.txt*
-rw-r--r-- 1 maria maria 610K dez  4 14:20 relatorio.txt.gz
```

O arquivo original **foi substituído** pela versão compactada, com a extensão `.gz`. Para descompactar, usa-se `gunzip relatorio.txt.gz` (ou `gzip -d`), que faz o caminho inverso e remove o `.gz`. Para manter o original, acrescente `-k` (*keep*): `gzip -k relatorio.txt`. Outras opções úteis [@manpages]:

- `-l` mostra o tamanho compactado, o original e a taxa obtida;
- `-1` a `-9` regulam o esforço: `-1` é o mais rápido e compacta menos; `-9` é o mais lento e compacta mais; o padrão fica no meio;
- `-r` percorre diretórios, mas compactando **cada arquivo separadamente**; não cria um pacote. Para uma pasta, use o `tar`.

Arquivos de texto compactados com `gzip` podem ser lidos sem descompactar, com versões adaptadas dos comandos do Módulo 5: `zcat`, `zless` e `zgrep`. Isso é muito usado com *logs* antigos, que o sistema guarda compactados em `/var/log`:

```
$ zless /var/log/dpkg.log.2.gz
$ zgrep "install " /var/log/dpkg.log.2.gz
```

### `bzip2` e `xz`: mais compactação, mais tempo

O `bzip2` e o `xz` funcionam do mesmo jeito que o `gzip`, com as mesmas opções principais (`-k`, `-d`, `-1` a `-9`, `-v`), e têm os seus comandos de descompactação, `bunzip2` e `unxz`. A diferença está no equilíbrio entre tamanho e tempo. De modo geral, o `bzip2` tende a gerar arquivos menores que o `gzip`, gastando mais tempo; e o `xz` tende a gerar arquivos ainda menores, exigindo mais tempo e memória na compactação, embora descompacte com rapidez [@barrett2024]. Por isso o `xz` é muito usado onde se compacta uma vez e se baixa muitas vezes, como na distribuição de programas.

```
$ xz -k -v relatorio.txt
relatorio.txt (1/1)
  100 %     498,2 KiB / 2.400,0 KiB = 0,208
$ xz -l relatorio.txt.xz
```

O resultado concreto depende sempre dos dados; não há um "melhor" compactador universal. Você também poderá encontrar arquivos `.zst`, do compactador `zstd`, mais recente, que busca boa compactação com alta velocidade e que o `tar` também sabe usar (opção `--zstd`). O quadro a seguir compara as ferramentas quanto ao uso.

::: quadro titulo=Comparação de uso dos compactadores | fonte=@barrett2024
| Ferramenta | Extensão | Com o tar | Característica de uso |
|---|---|---|---|
| `gzip` | `.gz` | `-z` | rápido e universal; escolha padrão no dia a dia |
| `bzip2` | `.bz2` | `-j` | compacta mais que o gzip, com mais tempo |
| `xz` | `.xz` | `-J` | compacta ainda mais; lento para compactar |
| `zip` | `.zip` | não se aplica | empacota e compacta; ideal para trocar com Windows |
:::

### `zip` e `unzip`: a ponte com outros sistemas

O formato ZIP empacota e compacta ao mesmo tempo e é aberto nativamente pelo Windows, pelo macOS e por celulares. No Linux, é a escolha certa quando o destinatário não usa Linux: o contador que vai receber os documentos, a professora que vai abrir o trabalho, o cliente. Os comandos são `zip` e `unzip` (se não estiverem instalados, pertencem aos pacotes de mesmo nome; a instalação é assunto do Módulo 7).

```
$ zip -r projeto.zip projeto
  adding: projeto/ (stored 0%)
  adding: projeto/relatorio.odt (deflated 3%)
  adding: projeto/dados/ (stored 0%)
  adding: projeto/dados/alunos.csv (deflated 71%)
...
$ unzip -l projeto.zip
$ unzip projeto.zip -d ~/restauracao
```

Três observações. A ordem dos argumentos é como a do `tar`: primeiro o pacote, depois o conteúdo. A opção `-r` é **obrigatória** para pastas; sem ela, o `zip` guarda só o nome do diretório, vazio, um engano muito comum. E, ao contrário do `gzip`, o `zip` não apaga os originais. No `unzip`, `-l` lista o conteúdo e `-d` indica o diretório de destino. Repare, na saída do exemplo, como o arquivo CSV, que é texto puro, encolheu muito mais do que o documento `.odt`, que internamente já é compactado.

O formato ZIP não foi pensado para os atributos do Unix e, no uso comum, não guarda os donos e grupos dos arquivos. Para cópias de segurança de um sistema Linux, o `tar` é mais indicado; para intercâmbio, o `zip` [@sobell2017]. O `zip` oferece ainda proteção por senha (opção `-e`), mas a proteção tradicional do formato é considerada fraca e não deve ser tratada como garantia de sigilo para dados sensíveis.

::: exemplo Qual ferramenta usar?
- Enviar a pasta de um trabalho para uma colega que usa Windows: `zip -r trabalho.zip trabalho`.
- Guardar uma cópia da pasta `Documentos` no HD externo, preservando permissões: `tar -czf documentos-2026-12-04.tar.gz -C ~ Documentos`.
- Liberar espaço ocupado por um arquivo de *log* grande que você quer manter: `gzip arquivo.log`.
- Arquivar em definitivo um projeto encerrado, com o menor tamanho possível e sem pressa: `tar -cJf projeto-2025.tar.xz projeto-2025`.
- Abrir um arquivo `.tar.bz2` baixado da internet: `tar -tf arquivo.tar.bz2`, para conferir, e depois `tar -xf arquivo.tar.bz2`.
:::

## O `rsync`: sincronizar em vez de recopiar

### A ideia

Suponha que a sua pasta pessoal tenha 80 GB e que você a copie para um HD externo toda sexta-feira. Com o `cp -r` ou com um novo pacote `tar`, serão 80 GB gravados toda semana, embora só algumas centenas de megabytes tenham mudado. O `rsync` resolve esse desperdício: ele compara a origem com o destino e transfere **apenas as diferenças**. A primeira execução copia tudo; as seguintes levam segundos ou poucos minutos [@nemeth2018].

O `rsync` funciona entre duas pastas do mesmo computador, entre o computador e um disco externo e também pela rede, entre duas máquinas. Em muitas instalações ele já está presente; se não estiver, é fornecido pelo pacote `rsync`.

### Sintaxe e opções principais

A forma geral é `rsync OPÇÕES ORIGEM DESTINO`. O uso mais comum:

```
$ rsync -av ~/Documentos/ /media/maria/BACKUP/Documentos/
sending incremental file list
./
carta.odt
orcamento.ods
projeto/
projeto/relatorio.odt
projeto/dados/
projeto/dados/alunos.csv

sent 21.480 bytes  received 142 bytes  43.244,00 bytes/sec
total size is 20.970  speedup is 0,97
```

A opção `-a` (*archive*) é um atalho para um conjunto de opções que, juntas, produzem uma cópia fiel: percorre as subpastas e preserva *links* simbólicos, permissões, datas, dono e grupo (estes dois últimos, na medida em que o usuário e o sistema de arquivos de destino permitirem). A opção `-v` lista o que foi transferido. Se você repetir o comando sem ter mudado nada, a lista virá vazia: não havia o que copiar.

Outras opções frequentes:

- `-h` mostra tamanhos em unidades legíveis;
- `--progress` exibe o andamento de cada arquivo, útil com arquivos grandes;
- `-n` ou `--dry-run` faz uma **simulação**: mostra o que seria feito, sem fazer nada;
- `--delete` apaga do destino o que não existe mais na origem;
- `--exclude='PADRÃO'` deixa itens de fora, como no `tar`.

### A barra no final da origem

O detalhe que mais confunde no `rsync` é a barra no final do caminho de **origem**. Ela muda o significado do comando:

- `rsync -av ~/Documentos/ /media/maria/BACKUP/Documentos/` copia **o conteúdo** de `Documentos` para dentro da pasta de destino;
- `rsync -av ~/Documentos /media/maria/BACKUP/Documentos/` copia **a pasta** `Documentos` para dentro do destino, criando `/media/maria/BACKUP/Documentos/Documentos`.

Com a barra, leia "o que há dentro de"; sem a barra, "a pasta em si". No destino, a barra final não altera o resultado. Como o preenchimento automático com a tecla Tab acrescenta a barra por conta própria, vale conferir o comando antes de executá-lo [@barrett2024].

### `--delete` e `--dry-run`: espelho com rede de proteção

Por padrão, o `rsync` só acrescenta e atualiza: se você apagar um arquivo na origem, ele continuará no destino. Com o tempo, o destino acumula tudo o que já existiu. Com `--delete`, o destino passa a ser um **espelho** da origem: o que sumiu da origem some do destino.

Um espelho é útil, mas a opção exige respeito. Se a origem estiver errada ou vazia, por um caminho digitado incorretamente ou por uma pasta que não foi montada, o `rsync` obedecerá e apagará o conteúdo do destino. Daí a regra: **todo comando com `--delete` deve ser ensaiado antes com `--dry-run`**.

```
$ rsync -avn --delete ~/Documentos/ /media/maria/BACKUP/Documentos/
sending incremental file list
deleting rascunho-antigo.odt
projeto/relatorio.odt

sent 412 bytes  received 31 bytes  886,00 bytes/sec
total size is 20.970  speedup is 47,34 (DRY RUN)
```

A simulação informa que um arquivo seria apagado do destino (`deleting`) e outro seria atualizado. O aviso `(DRY RUN)` no final confirma que nada foi alterado. Estando de acordo, repita o comando sem o `n`.

::: atencao Espelho não é histórico
Um espelho feito com `--delete` reproduz fielmente os seus erros. Se você apagar um arquivo por engano na segunda-feira e sincronizar na sexta, o arquivo desaparecerá também da cópia. O mesmo vale para um arquivo corrompido ou cifrado por um programa malicioso: a versão ruim substituirá a boa. Por isso, um espelho único não é uma estratégia completa de *backup*; ele precisa ser complementado por cópias que guardem versões anteriores, como veremos na próxima seção.
:::

### Noções de uso remoto

O `rsync` copia também entre computadores, usando o SSH como transporte. Basta escrever um dos lados no formato `usuário@máquina:caminho`:

```
$ rsync -avz ~/Documentos/ maria@192.168.0.10:/backup/maria/Documentos/
```

O comando envia a pasta para o computador de endereço 192.168.0.10, entrando nele com a conta `maria`. A opção `-z` compacta os dados durante a transmissão, o que ajuda em conexões lentas. Para funcionar, o outro computador precisa aceitar conexões SSH e ter o `rsync` instalado. O acesso remoto por SSH será estudado no Módulo 8; por ora, basta saber que o mesmo comando que copia para o HD externo serve para copiar para um servidor no escritório ou para um computador na casa de um parente.

## Estratégia de *backup*

Com as ferramentas na mão, falta o plano. Um *backup* é uma cópia dos dados guardada **separadamente** dos originais, que permite restaurá-los depois de uma perda. A palavra "separadamente" é essencial: uma cópia na mesma pasta, ou em outra partição do mesmo disco, protege contra um apagamento acidental, mas não contra a falha do disco, o furto do computador ou um incêndio.

### Contra o que estamos nos protegendo

Vale listar os riscos, porque cada um pede uma defesa diferente:

- **erro humano**: apagar ou sobrescrever o arquivo errado, de longe a causa mais comum;
- **falha de equipamento**: discos e *pendrives* têm vida útil e falham sem aviso;
- **furto, perda e acidentes**: o notebook levado no assalto, a queda, a enchente, a descarga elétrica;
- **programas maliciosos**: em especial os que cifram os arquivos e exigem resgate (*ransomware*);
- **falhas de programas e atualizações malsucedidas**, que corrompem dados.

A Cartilha de Segurança para Internet do CERT.br trata o *backup* como medida básica de proteção e recomenda, entre outros cuidados, fazer cópias de forma regular e, de preferência, automática, proteger as mídias contra acesso indevido e manter ao menos uma cópia desconectada do computador [@certbr].

### O que copiar

Em um computador pessoal, o que é insubstituível está quase todo no **diretório pessoal**: documentos, fotos, projetos, e também as configurações dos programas, guardadas nos arquivos ocultos. O sistema operacional e os programas podem ser reinstalados; os seus dados, não. Para quem administra a máquina, vale acrescentar o diretório `/etc`, com as configurações do sistema, e uma lista dos programas instalados. Em servidores, entram ainda os dados dos serviços, que costumam ficar em `/var` e `/srv` [@hertzog2022].

Também vale decidir o que **não** copiar: *caches* de navegadores e de programas, a lixeira, arquivos temporários e arquivos grandes que podem ser obtidos de novo, como imagens ISO. Excluí-los reduz o tempo e o espaço do *backup*.

### A regra 3-2-1

Uma regra prática amplamente adotada resume o que é uma proteção razoável:

- **3** cópias dos dados: o original e mais duas;
- em **2** tipos de mídia ou dispositivos diferentes, por exemplo, o disco do computador e um HD externo;
- com **1** cópia fora do local: na casa de um parente, no cofre da empresa, em um serviço de armazenamento em nuvem.

A lógica é não depender de um único ponto de falha. O HD externo guardado na mesma mochila do notebook é perdido junto com ele; a cópia em nuvem não ajuda se a conta for invadida e não houver outra. A figura a seguir ilustra a regra.

::: figura tipo=camadas | titulo=A regra 3-2-1 de cópias de segurança
Cópia 1 (original): os dados em uso, no disco do computador
Cópia 2 (mídia local diferente): HD externo ou outro computador, atualizado com frequência e desconectado após o uso
Cópia 3 (fora do local): armazenamento em nuvem ou disco guardado em outro endereço, protegido por senha forte ou criptografia
:::

### Completo, incremental e diferencial

Quanto ao conteúdo de cada execução, os *backups* se classificam em três tipos [@nemeth2018]:

- **Completo**: copia tudo. É o mais simples de restaurar e o que mais consome tempo e espaço.
- **Incremental**: copia apenas o que mudou desde o **último backup de qualquer tipo**. É rápido e pequeno, mas a restauração exige o último completo e todos os incrementais seguintes, na ordem.
- **Diferencial**: copia o que mudou desde o **último backup completo**. Cresce a cada dia, mas a restauração exige apenas o completo e o diferencial mais recente.

Um esquema caseiro eficaz combina as ferramentas desta aula: um espelho com `rsync`, atualizado com frequência (o trabalho de cada execução é incremental, pois só as diferenças são transferidas), e, uma vez por mês, um pacote `tar` completo, com data no nome, guardando as versões de então. O espelho protege contra a perda do computador; os pacotes mensais protegem contra o erro que o espelho reproduziria. Quando o espaço acabar, apagam-se os pacotes mais antigos, mantendo, por exemplo, os dos últimos seis meses.

A tabela a seguir sugere uma periodicidade inicial para um usuário doméstico ou um pequeno escritório; ajuste-a respondendo com franqueza à pergunta "quantos dias de trabalho eu aceito perder?".

::: tabela titulo=Sugestão de periodicidade de cópias para uso doméstico ou pequeno escritório
| Cópia | Ferramenta | Frequência | Retenção sugerida |
|---|---|---|---|
| Espelho no HD externo | `rsync -a --delete` | semanal ou diária | sempre a versão atual |
| Pacote completo datado | `tar -czf` | mensal | últimos 6 meses |
| Cópia fora do local | nuvem ou segundo HD | mensal | últimos 3 meses |
| Teste de restauração | `tar -x` em pasta de teste | trimestral | registrar a data do teste |
:::

### Sincronização em nuvem não é *backup*

Serviços que sincronizam uma pasta com a nuvem são práticos, mas se comportam como espelhos: um arquivo apagado ou danificado no computador é apagado ou danificado também na nuvem. Alguns oferecem lixeira e histórico de versões por tempo limitado, o que ajuda, mas não substitui uma cópia independente. O mesmo raciocínio vale para arranjos de discos espelhados em servidores: protegem contra a falha de um disco, não contra um `rm` equivocado.

::: saiba Dados de terceiros pedem cuidado redobrado
Se o seu *backup* contém dados pessoais de clientes, alunos ou pacientes, a cópia precisa da mesma proteção do original: um HD externo com o cadastro de clientes, esquecido em uma gaveta destrancada, é um vazamento à espera de acontecer. A Lei Geral de Proteção de Dados Pessoais exige de quem trata dados pessoais medidas de segurança contra acessos não autorizados e contra a perda acidental [@brasil2018]. Na prática: guarde as mídias em local controlado, prefira discos e pacotes criptografados e descarte mídias antigas apagando-as de forma segura.
:::

## *Backup* da pasta pessoal para um HD externo: roteiro

Vamos transformar a estratégia em procedimento, do planejamento à verificação.

### Planejar o espaço com `du` e `df`

Você conheceu o `du` e o `df` no Módulo 5. Agora eles têm uma missão concreta: descobrir quanto há para copiar e se cabe no destino.

```
$ du -sh ~
61G     /home/maria
$ du -h --max-depth=1 ~ | sort -h | tail -n 6
1,2G    /home/maria/.cache
3,8G    /home/maria/Documentos
9,5G    /home/maria/Downloads
14G     /home/maria/Vídeos
28G     /home/maria/Imagens
61G     /home/maria
```

O primeiro comando dá o total. O segundo lista o tamanho de cada pasta do primeiro nível, ordena do menor para o maior e mostra as seis últimas linhas (a barra vertical, que encadeia os comandos, é o assunto da Aula 5). Com isso, sabe-se onde está o volume e o que pode ser excluído: no exemplo, `.cache` e talvez `Downloads`.

Conecte o HD externo. No ambiente gráfico, ele é montado automaticamente em `/media/USUÁRIO/RÓTULO`, como visto no Módulo 5. Confira o espaço livre:

```
$ df -h /media/maria/BACKUP
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/sdb1       932G  210G  722G  23% /media/maria/BACKUP
```

Há 722 GB livres para 61 GB de dados: cabe com folga, inclusive com vários pacotes mensais. Uma regra prática é que o disco de *backup* tenha pelo menos o dobro do tamanho dos dados, para acomodar versões.

::: atencao Confirme que o HD está montado antes de copiar
Se o HD externo não estiver montado e você mandar copiar para `/media/maria/BACKUP`, duas coisas ruins podem acontecer. Na melhor hipótese, o comando falha porque a pasta não existe. Na pior, a pasta existe (por ter sido criada manualmente ou por uma execução anterior) e os dados são gravados **no disco interno**, que lota; você acredita ter um *backup*, mas ele está no mesmo disco dos originais. O `df -h /media/maria/BACKUP` responde à dúvida: a coluna "Montado em" deve mostrar o caminho do HD, e não `/`.
:::

### O sistema de arquivos do HD externo

HDs externos costumam vir de fábrica formatados para Windows. Como vimos na aula anterior, esses sistemas de arquivos não guardam donos e permissões do Linux. Há duas saídas. A primeira é formatar o disco com um sistema de arquivos do Linux, como o ext4, se ele for usado só com Linux; nesse caso, o `rsync -a` preserva tudo. A segunda, quando o disco precisa continuar legível em outros sistemas, é guardar nele **pacotes `tar`**: as permissões ficam registradas dentro do pacote, não importa onde ele esteja armazenado. Em discos sem suporte a permissões, o espelho com `rsync` ainda protege o conteúdo dos arquivos, mas exibirá avisos ao tentar gravar donos e permissões; nesse caso, as opções `-rtv` (recursivo, preservando datas) no lugar de `-av` evitam os avisos.

### O espelho semanal

```
$ rsync -avhn --delete --exclude='.cache' \
    /home/maria/ /media/maria/BACKUP/espelho-maria/
$ rsync -avh --delete --exclude='.cache' \
    /home/maria/ /media/maria/BACKUP/espelho-maria/
```

A barra invertida no fim da linha apenas continua o comando na linha seguinte. O primeiro comando é o ensaio, com `n`; o segundo, a execução. Na primeira vez, a cópia demora, pois tudo é novidade; nas seguintes, só as diferenças são gravadas.

### O pacote mensal

```
$ mkdir -p /media/maria/BACKUP/pacotes
$ tar -czf /media/maria/BACKUP/pacotes/maria-2026-12-04.tar.gz \
    --exclude='maria/.cache' -C /home maria
$ ls -lh /media/maria/BACKUP/pacotes
```

A figura a seguir mostra como fica a organização do HD depois de alguns meses.

::: figura tipo=arvore | titulo=Organização sugerida do HD externo de backup
/media/maria/BACKUP
  espelho-maria  # cópia atual, feita com rsync
    Documentos
    Imagens
    Vídeos
  pacotes  # cópias completas datadas, feitas com tar
    maria-2026-10-02.tar.gz
    maria-2026-11-06.tar.gz
    maria-2026-12-04.tar.gz
    SHA256SUMS  # somas de verificação dos pacotes
  LEIA-ME.txt  # como restaurar e data do último teste
:::

Terminada a cópia, **ejete o disco** pelo gerenciador de arquivos (ou desmonte-o) antes de desconectar o cabo, para garantir que tudo foi gravado, e guarde-o longe do computador. Um HD de *backup* permanentemente conectado está exposto aos mesmos acidentes e programas maliciosos que o computador.

## Verificação, restauração e agendamento

### Somas de verificação com `sha256sum`

Como saber se um pacote de 40 GB foi gravado sem erros, ou se continua íntegro depois de um ano na gaveta? Com uma **soma de verificação** (*checksum*): um cálculo que resume o conteúdo do arquivo em uma sequência de tamanho fixo. Qualquer alteração no arquivo, mesmo de um único bit, produz um resultado completamente diferente. O comando `sha256sum` usa o algoritmo SHA-256 [@coreutils_manual]:

```
$ cd /media/maria/BACKUP/pacotes
$ sha256sum maria-2026-12-04.tar.gz
9f2c7a1e...c41d8b07  maria-2026-12-04.tar.gz
$ sha256sum maria-*.tar.gz > SHA256SUMS
```

A saída traz a soma (64 caracteres hexadecimais, abreviados aqui) e o nome do arquivo. O último comando grava as somas de todos os pacotes no arquivo `SHA256SUMS` (o sinal `>`, que redireciona a saída para um arquivo, será detalhado na Aula 5). Meses depois, a conferência é feita com a opção `-c`:

```
$ sha256sum -c SHA256SUMS
maria-2026-10-02.tar.gz: SUCESSO
maria-2026-11-06.tar.gz: SUCESSO
maria-2026-12-04.tar.gz: SUCESSO
```

Se algum arquivo estivesse corrompido, a linha terminaria em `FALHOU`, e o comando avisaria ao final. É o mesmo mecanismo usado para conferir imagens ISO baixadas da internet, que você encontrou no Módulo 3. Para pacotes compactados há ainda um teste rápido de consistência interna, que percorre o pacote inteiro sem extrair nada:

```
$ tar -tzf maria-2026-12-04.tar.gz > /dev/null && echo "pacote legível"
pacote legível
```

### O teste de restauração

Um *backup* que nunca foi restaurado é apenas uma esperança. O teste de restauração é a única prova de que a cópia serve, e é nele que aparecem os problemas reais: o pacote truncado porque o disco encheu, a pasta que ficou de fora por um `--exclude` mal escrito, a senha de criptografia que ninguém lembra. O teste é simples [@nemeth2018]:

```
$ mkdir /tmp/teste-restauracao
$ tar -xzf /media/maria/BACKUP/pacotes/maria-2026-12-04.tar.gz \
    -C /tmp/teste-restauracao maria/Documentos
$ diff -r ~/Documentos /tmp/teste-restauracao/maria/Documentos
$ rm -r /tmp/teste-restauracao
```

Extrai-se uma parte do pacote para uma pasta temporária e compara-se com o original usando `diff -r`, que percorre as duas árvores e lista as diferenças (o `diff` será apresentado na próxima aula). Nenhuma saída significa conteúdo idêntico; diferenças em arquivos alterados depois do *backup* são esperadas. Abra também dois ou três arquivos restaurados, para ver se funcionam. Anote a data do teste no `LEIA-ME.txt` do disco e repita-o periodicamente.

::: exemplo Restaurando um arquivo apagado por engano
Maria apagou a planilha `orcamento.ods` e só percebeu dias depois. O espelho semanal já tinha sido atualizado com `--delete`, de modo que a planilha sumiu também de lá. Resta o pacote do mês:

```
$ cd /media/maria/BACKUP/pacotes
$ tar -tzf maria-2026-12-04.tar.gz | grep orcamento
maria/Documentos/orcamento.ods
$ tar -xzf maria-2026-12-04.tar.gz -C /tmp maria/Documentos/orcamento.ods
$ cp -i /tmp/maria/Documentos/orcamento.ods ~/Documentos/
```

Primeiro ela localizou o caminho exato dentro do pacote, combinando a listagem com o `grep`; depois extraiu somente aquele arquivo para `/tmp`; por fim, copiou-o de volta com `cp -i`, que pede confirmação antes de sobrescrever. O episódio ilustra por que o espelho e os pacotes datados se complementam.
:::

### Agendamento: situando o `cron`

O melhor *backup* é o que acontece sem depender da memória de ninguém. No Linux, a ferramenta tradicional para executar tarefas em horários definidos é o `cron`. Cada usuário tem uma tabela de agendamentos, editada com `crontab -e`, em que cada linha indica quando e o que executar. A linha abaixo, por exemplo, executaria o espelho toda sexta-feira, às 18h30:

```
30 18 * * 5 rsync -a --delete /home/maria/ /media/maria/BACKUP/espelho-maria/
```

Os cinco primeiros campos indicam minuto, hora, dia do mês, mês e dia da semana; o asterisco significa "todos". Não se preocupe em dominar a sintaxe agora: o `cron` será estudado no Módulo 8, junto com os *scripts* de *shell*, e lá você escreverá um *script* de *backup* completo, que verifica se o HD está montado antes de copiar. Guarde apenas a ideia: os comandos desta aula podem e devem ser automatizados, e a automação precisa incluir alguma forma de aviso quando a cópia falha.

## Atividades de aprendizagem

### Atividade prática

**Cenário.** Você vai praticar empacotamento, compactação e sincronização em uma área de testes e, ao final, executar um ciclo completo de *backup* e restauração. Se tiver um *pendrive* ou HD externo, use-o como destino; se não tiver, simule o disco com a pasta `~/hd-externo`. Tempo estimado: 1 hora e 30 minutos.

**Passo 1. Preparar os dados de teste.**

```
$ mkdir -p ~/lab-backup/projeto/dados ~/lab-backup/projeto/textos
$ cd ~/lab-backup
$ cp /etc/services projeto/dados/servicos.txt
$ cp /etc/passwd projeto/dados/contas.txt
$ man tar > projeto/textos/manual-tar.txt
$ man rsync > projeto/textos/manual-rsync.txt
$ du -sh projeto
```

**Passo 2. Empacotar e listar.** Crie o pacote sem compactação, liste o conteúdo e compare o tamanho do pacote com o da pasta.

```
$ tar -cvf projeto.tar projeto
$ tar -tvf projeto.tar
$ ls -lh projeto.tar
```

**Passo 3. Comparar compactadores.** Crie as três versões compactadas e monte, nas suas anotações, uma tabela com o tamanho de cada uma. Use o comando `time` na frente de cada linha se quiser observar também a duração.

```
$ tar -czf projeto.tar.gz projeto
$ tar -cjf projeto.tar.bz2 projeto
$ tar -cJf projeto.tar.xz projeto
$ zip -r projeto.zip projeto
$ ls -lh projeto.*
```

**Passo 4. Compactar um arquivo isolado.** Observe o comportamento do `gzip` com e sem `-k` e leia o arquivo compactado sem descompactá-lo.

```
$ cp projeto/textos/manual-tar.txt .
$ gzip -k manual-tar.txt
$ gzip -l manual-tar.txt.gz
$ zcat manual-tar.txt.gz | head -n 5
$ rm manual-tar.txt
$ gunzip manual-tar.txt.gz
$ ls
```

**Passo 5. Extrair com segurança.** Extraia o pacote em uma pasta vazia e, depois, extraia apenas um arquivo.

```
$ mkdir restaurado
$ tar -xzf projeto.tar.gz -C restaurado
$ diff -r projeto restaurado/projeto
$ mkdir so-um
$ tar -xzf projeto.tar.gz -C so-um projeto/dados/contas.txt
$ ls -R so-um
```

**Passo 6. Sincronizar com `rsync`.** Faça a primeira sincronização, repita-a e observe que nada é transferido na segunda vez.

```
$ mkdir -p ~/hd-externo
$ rsync -av ~/lab-backup/projeto/ ~/hd-externo/espelho/
$ rsync -av ~/lab-backup/projeto/ ~/hd-externo/espelho/
```

**Passo 7. Alterar, simular e espelhar.** Modifique a origem, ensaie com `--dry-run` e só então execute.

```
$ echo "linha nova" >> projeto/textos/manual-tar.txt
$ touch projeto/novo.txt
$ rm projeto/dados/contas.txt
$ rsync -avn --delete ~/lab-backup/projeto/ ~/hd-externo/espelho/
$ rsync -av --delete ~/lab-backup/projeto/ ~/hd-externo/espelho/
```

Anote o que a simulação anunciou e confira se a execução fez exatamente aquilo.

**Passo 8. Pacote datado e soma de verificação.**

```
$ mkdir -p ~/hd-externo/pacotes
$ tar -czf ~/hd-externo/pacotes/projeto-$(date +%F).tar.gz projeto
$ cd ~/hd-externo/pacotes
$ sha256sum *.tar.gz > SHA256SUMS
$ sha256sum -c SHA256SUMS
```

**Passo 9. Simular o desastre e restaurar.** Apague a pasta original, restaure-a a partir do espelho e confira.

```
$ rm -r ~/lab-backup/projeto
$ rsync -av ~/hd-externo/espelho/ ~/lab-backup/projeto/
$ ls -R ~/lab-backup/projeto
```

O arquivo `contas.txt`, apagado no Passo 7, voltou? Por quê? Em qual das suas cópias ele ainda existe? Recupere-o a partir dela.

**Passo 10. Planejar o seu backup real.** Execute `du -sh ~` e `du -h --max-depth=1 ~`, verifique com `df -h` o espaço do seu disco externo (se houver) e escreva um plano de uma página: o que copiar, o que excluir, para onde, com que frequência e quando testar a restauração.

**Produto da atividade.** A tabela comparativa do Passo 3, as respostas do Passo 9 e o plano do Passo 10.

### Exercícios de fixação

**Questão 1.** Explique a diferença entre empacotar e compactar e indique o que significa a dupla extensão de um arquivo `fotos.tar.gz`.

**Questão 2.** Qual comando lista o conteúdo do pacote `site.tar.gz` sem extraí-lo?
a) `tar -czf site.tar.gz`
b) `tar -xzf site.tar.gz`
c) `tar -tzf site.tar.gz`
d) `gzip -l site.tar.gz`
e) `unzip -l site.tar.gz`

**Questão 3.** Um colega executou `gzip relatorio.csv` e se assustou porque o arquivo "sumiu". O que aconteceu, como ele recupera o arquivo original e que opção deveria ter usado para manter os dois?

**Questão 4.** Qual é a diferença entre os comandos `rsync -av ~/Fotos/ /media/maria/BACKUP/Fotos/` e `rsync -av ~/Fotos /media/maria/BACKUP/Fotos/`?

**Questão 5.** Sobre a opção `--delete` do `rsync`, assinale a alternativa correta.
a) Apaga da origem os arquivos já copiados, liberando espaço.
b) Apaga do destino os arquivos que não existem mais na origem, e deve ser ensaiada com `--dry-run`.
c) Apaga os arquivos duplicados dentro da origem.
d) Apaga o destino inteiro antes de iniciar a cópia.
e) Só funciona em cópias remotas, feitas por SSH.

**Questão 6.** Descreva a regra 3-2-1 e proponha uma forma concreta de aplicá-la aos arquivos de um microempreendedor individual que trabalha com um único notebook.

**Questão 7.** Por que um espelho atualizado com `rsync --delete` não substitui cópias datadas? Dê um exemplo de situação em que só a cópia datada resolveria.

**Questão 8.** Você recebeu o arquivo `dados.tar.xz` e o arquivo `SHA256SUMS` correspondente. Escreva os comandos para: verificar a integridade do pacote; listar o conteúdo; e extraí-lo na pasta `/tmp/analise`.

### Pesquisa complementar orientada

1. No manual do GNU tar, leia o tutorial introdutório (as três operações mais usadas) e a parte sobre exclusão de arquivos. Produza uma "cola" de uma página com dez comandos `tar` comentados, incluindo pelo menos dois com `--exclude` e um com `-C`.
2. Na Cartilha de Segurança para Internet do CERT.br, localize o material dedicado a *backup*. Liste as recomendações apresentadas e classifique cada uma em: "já pratico", "posso adotar agora" ou "preciso planejar". Entregue a lista com um parágrafo de conclusão.
3. Consulte a página de manual do `rsync` (`man rsync`) e explique, com as suas palavras, quais opções estão reunidas na opção `-a`. Em seguida, descreva para que serve a opção `--link-dest` e como ela poderia ser usada para guardar várias versões de um *backup* gastando pouco espaço.

## Resumo da aula

Empacotar e compactar são operações distintas. O `tar` reúne arquivos e diretórios em um pacote único, preservando estrutura, datas, donos e permissões; os compactadores `gzip`, `bzip2` e `xz` reduzem o tamanho de um arquivo por vez. Combinados, produzem os formatos `.tar.gz`, `.tar.bz2` e `.tar.xz`. O `zip` faz as duas coisas e é a melhor escolha para trocar arquivos com outros sistemas operacionais. O `rsync` sincroniza diretórios transferindo apenas as diferenças, localmente ou pela rede.

As ferramentas servem a uma estratégia. Um *backup* é uma cópia separada dos originais, feita com regularidade e testada. A regra 3-2-1 (três cópias, duas mídias, uma fora do local) evita pontos únicos de falha; a combinação de um espelho frequente com pacotes completos datados protege tanto contra a perda do equipamento quanto contra o erro humano. Somas de verificação atestam a integridade das cópias, e só o teste de restauração prova que elas funcionam.

Pontos-chave:

- `tar -czf pacote.tar.gz pasta` cria; `tar -tf pacote` lista; `tar -xf pacote -C destino` extrai.
- O nome do pacote vem sempre logo depois do `-f`; liste antes de extrair e extraia em pasta vazia.
- `gzip`, `bzip2` e `xz` substituem o arquivo original, a menos que se use `-k`.
- Use `zip -r` para intercâmbio com Windows e `tar` para cópias que preservem permissões.
- No `rsync`, a barra no fim da origem significa "o conteúdo de"; `-a` preserva atributos.
- Sempre ensaie o `--delete` com `--dry-run`; espelho não guarda versões anteriores.
- Planeje o espaço com `du -sh` e `df -h` e confirme que o disco de destino está montado.
- `sha256sum` gera e confere somas de verificação (`-c`).
- Teste a restauração periodicamente e automatize as cópias (o `cron` será visto no Módulo 8).

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Pessoas e empresas citadas não existem.*

**Contexto.** Jussara Nogueira é fotógrafa e microempreendedora individual em Belém, no Pará. Trabalha com ensaios de família, aniversários e formaturas. Todo o seu acervo está em um notebook com Ubuntu: cerca de 400 GB de fotografias dos últimos seis anos, os contratos, a planilha de controle financeiro e a lista de clientes, com nomes, telefones e endereços. Jussara se considera cuidadosa: tem um HD externo de 1 TB, que fica sempre conectado ao notebook, sobre a mesa, e para o qual arrasta as pastas dos trabalhos "quando lembra".

**Problema.** Em uma tarde de chuva forte, uma oscilação na rede elétrica do bairro desligou o notebook e o HD externo de uma vez. O notebook voltou a ligar, mas o sistema acusou erros de leitura no disco interno, e a pasta de um casamento fotografado no sábado anterior, ainda não entregue, estava ilegível. Jussara foi ao HD externo e descobriu três coisas, uma pior que a outra. A última cópia das fotos tinha sido feita havia quase quatro meses. A planilha financeira e a lista de clientes nunca tinham sido copiadas, pois ficavam em outra pasta. E o HD externo, atingido pela mesma oscilação, também apresentava falhas em parte dos arquivos.

Uma empresa de recuperação de dados conseguiu resgatar a maior parte das fotos do casamento, a um custo equivalente a vários ensaios. A planilha foi reconstruída à mão, a partir de extratos bancários e de mensagens trocadas com clientes. Alguns ensaios antigos, que clientes costumavam pedir de novo, perderam-se em definitivo.

**Análise.** Um amigo, técnico de informática, ajudou Jussara a entender o ocorrido. O primeiro problema era a **dependência da memória**: uma cópia feita "quando se lembra" fica sempre desatualizada no momento em que é necessária. O segundo era a **cobertura**: ninguém havia listado o que precisava ser copiado, e justamente os arquivos menores e mais difíceis de refazer ficaram de fora. O terceiro era a **falta de separação**: o HD permanentemente conectado, na mesma mesa e na mesma tomada, estava exposto aos mesmos riscos do notebook, da descarga elétrica ao furto. O quarto era a **ausência de verificação**: Jussara nunca havia tentado abrir os arquivos do HD, e não sabia há quanto tempo parte deles já estava danificada.

O novo plano seguiu a regra 3-2-1. Toda noite de trabalho, antes de desligar o notebook, Jussara conecta o HD externo e executa um espelho com `rsync` da pasta pessoal inteira, e não mais de pastas escolhidas; terminada a cópia, ejeta o disco e o guarda em um armário. Uma vez por mês, gera um pacote `tar` com os documentos administrativos (contratos, planilhas, lista de clientes), com data no nome, e o envia a um serviço de armazenamento em nuvem protegido por senha forte e verificação em duas etapas. Um segundo HD, atualizado mensalmente, fica na casa da mãe dela. A cada entrega de trabalho, as fotos finais seguem também para a nuvem. E, no primeiro dia útil de cada trimestre, ela restaura uma pasta escolhida ao acaso e abre algumas fotos, anotando a data em um arquivo de texto no próprio HD.

O amigo sugeriu ainda duas medidas de proteção física: ligar o notebook a um filtro de linha de boa qualidade ou a um *nobreak* e nunca manter os dois discos de *backup* conectados ao mesmo tempo. Como a lista de clientes contém dados pessoais, Jussara passou a guardá-la apenas em pacotes protegidos e definiu um prazo para descartar os dados de clientes antigos.

**Questões para reflexão**

1. Jussara tinha um HD externo e fazia cópias. Por que, ainda assim, não se pode dizer que ela tinha um *backup* adequado? Relacione a resposta com a regra 3-2-1.
2. O plano novo usa espelho diário com `rsync` e pacotes mensais com `tar`. Que tipo de perda cada um deles previne? O que aconteceria se ela usasse apenas o espelho?
3. Calcule, de forma aproximada, o espaço necessário no HD externo para manter o espelho de 400 GB e seis pacotes mensais dos documentos administrativos, supondo que estes somem 2 GB. O HD de 1 TB é suficiente? Que comandos ela usaria para acompanhar o espaço?
4. Que cuidados adicionais se impõem pelo fato de o *backup* conter dados pessoais dos clientes?
5. Escreva o comando de espelho que Jussara deveria executar, incluindo o ensaio prévio, considerando que o HD é montado em `/media/jussara/ACERVO`.
