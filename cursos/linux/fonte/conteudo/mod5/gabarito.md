# Gabarito da avaliação do módulo

O quadro a seguir apresenta as respostas corretas e a aula a que cada questão se refere. Em seguida, cada resposta é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 5
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | c | Aula 1 |
| 2 | a | Aula 1 |
| 3 | e | Aula 1 |
| 4 | b | Aula 1 |
| 5 | d | Aula 2 |
| 6 | b | Aula 2 |
| 7 | e | Aula 2 |
| 8 | a | Aula 2 |
| 9 | d | Aula 3 |
| 10 | c | Aula 3 |
| 11 | a | Aula 3 |
| 12 | c | Aula 3 |
| 13 | e | Aula 4 |
| 14 | b | Aula 4 |
| 15 | d | Aula 4 |
| 16 | e | Aula 4 |
| 17 | b | Aula 5 |
| 18 | d | Aula 5 |
| 19 | a | Aula 5 |
| 20 | c | Aula 5 |
:::

**Questão 1 – alternativa c.** No Linux não há letras de unidade: todos os arquivos pertencem a uma única árvore, que nasce no diretório raiz, e discos, partições e pendrives são associados a diretórios dessa árvore por meio da montagem. As demais alternativas descrevem o modelo do Windows (letras e barra invertida), contrariam a organização por função (os arquivos de um programa ficam distribuídos por `/usr`, `/etc` e outros) ou confundem a raiz (`/`) com o `/root`, que é a pasta pessoal do administrador.

**Questão 2 – alternativa a.** O FHS destina o `/etc` às configurações específicas da máquina, o `/var/log` aos registros e o `/home` aos diretórios pessoais. O `/tmp` e o `/run` guardam dados temporários, o `/proc` é um diretório virtual mantido pelo kernel, e o `/root`, o `/srv`, o `/media`, o `/boot` e o `/opt` têm outras finalidades, estudadas na Aula 1.

**Questão 3 – alternativa e.** A letra `l` no início da linha identifica um link simbólico, e a seta mostra o destino. Nas distribuições atuais, `/bin`, `/sbin` e `/lib` são links para os diretórios de mesmo nome dentro de `/usr`, resultado da fusão do `/usr`. Trata-se do funcionamento normal do sistema, e não de defeito; um link simbólico não duplica o conteúdo.

**Questão 4 – alternativa b.** Partindo de `/home/maria/Documentos/escola`, o primeiro `..` leva a `/home/maria/Documentos` e o segundo, a `/home/maria`. Descendo em `Downloads`, chega-se a `/home/maria/Downloads/edital.pdf`. O método é sempre o mesmo: partir do diretório atual e andar um passo para cada trecho entre barras.

**Questão 5 – alternativa d.** O emulador de terminal é o programa que oferece a janela de texto; o shell é o interpretador que roda dentro dela, lê a linha, interpreta-a e inicia os programas. O Bash é um shell, e não um terminal, e os consoles virtuais existem independentemente do ambiente gráfico.

**Questão 6 – alternativa b.** As opções curtas têm um hífen e uma letra e podem ser agrupadas: `-lh` reúne `-l` e `-h`. As opções longas têm dois hifens e uma palavra, como `--all`. O que não começa com hífen e indica sobre o que o comando deve agir, como `/var/log`, é argumento.

**Questão 7 – alternativa e.** O Tab completa nomes de comandos, de arquivos e de diretórios para qualquer usuário. Quando nada é completado nem listado, é porque nada combina com o que foi digitado naquele local. Por isso o Tab serve também de verificação: o silêncio dele revela um caminho errado antes do Enter.

**Questão 8 – alternativa a.** Ao receber um nome de comando sem barra, o shell procura o executável apenas nos diretórios listados na variável `PATH`, na ordem. Como `/opt/relatorios/bin` não faz parte da lista, o programa não é encontrado, embora exista. Ele pode ser executado pelo caminho completo. O diretório atual, aliás, não faz parte do `PATH`.

**Questão 9 – alternativa d.** A sequência é: `/var/log`; depois `/var`, com `cd ..`; depois de volta a `/var/log`, pois `cd -` retorna ao diretório anterior; e, por fim, `/home/maria`, pois `cd` sem argumentos leva ao diretório pessoal.

**Questão 10 – alternativa c.** O primeiro caractere (`-`) indica arquivo regular; o número 1 é a quantidade de links físicos; em seguida vêm o dono e o grupo, o tamanho em bytes, a data e a hora da última modificação e o nome. A data exibida é a de modificação, e não a de criação, e arquivos ocultos são identificados pelo ponto no início do nome.

**Questão 11 – alternativa a.** O ponto de interrogação combina com exatamente um caractere, qualquer que seja. Entre "ata" e ".txt" há um único caractere em `ata1.txt`, `ata2.txt` e `ataA.txt`. O arquivo `ata10.txt` tem dois caracteres nessa posição, e `ata1.pdf` não termina em `.txt`.

**Questão 12 – alternativa c.** O `df -h` mostra o espaço total, usado e disponível de cada sistema de arquivos montado, permitindo identificar qual está cheio. O `du -sh ~/*` mede cada item da pasta pessoal, revelando quem ocupa o espaço. O `ls -l` não serve para isso, pois mostra apenas o tamanho da lista de nomes de um diretório, e não o do conteúdo.

**Questão 13 – alternativa e.** O shell expande as chaves antes de executar o comando, gerando `clientes/2026/contratos` e `clientes/2026/notas`. A opção `-p` faz o `mkdir` criar os diretórios intermediários que faltam. O `mkdir` cria diretórios, e não arquivos.

**Questão 14 – alternativa b.** Nem o `cp` nem o `mv` pedem confirmação por padrão: o arquivo de destino é substituído em silêncio. A opção `-i` torna a operação interativa, e `-n` impede a sobrescrita. O `mv` dispensa `-r` e é também o comando de renomear; o `cp` exige `-r` ou `-a` para diretórios.

**Questão 15 – alternativa d.** O link físico é outro nome para o mesmo inode: enquanto restar um nome, o conteúdo continua acessível. O link simbólico guarda apenas o caminho `lista.txt`; removido esse nome, ele passa a apontar para algo inexistente e fica quebrado. O `rm` não utiliza a lixeira.

**Questão 16 – alternativa e.** O espaço fez o shell entregar ao `rm` dois argumentos: `*`, expandido para todos os nomes não ocultos do diretório, e `.tmp`, um arquivo que não existe. O `rm` removeu os primeiros e reclamou apenas do segundo. O teste prévio do padrão com `ls` ou `echo` e o uso de `-i` teriam evitado a perda.

**Questão 17 – alternativa b.** Comandos internos não são programas em disco e, por isso, não têm, em geral, `--help` próprio nem página de manual individual; a ajuda deles é dada pelo comando `help` do Bash. O `which` nem sequer encontra o `cd`, pois ele não é um arquivo.

**Questão 18 – alternativa d.** A opção `-f` faz o `tail` permanecer em execução e exibir cada nova linha acrescentada ao arquivo, até ser interrompido com Ctrl+C. Os demais comandos mostram o estado do arquivo em um instante e terminam.

**Questão 19 – alternativa a.** O `find` recebe o ponto de partida (`~`), o teste de tipo (`-type f` para arquivos regulares) e o teste de tamanho (`-size +100M`, maior que 100 MiB). O sinal de menos significaria "menor que", e `-type d` restringiria a busca a diretórios. O `locate` busca apenas por nome, e o `grep` procura texto dentro de arquivos.

**Questão 20 – alternativa c.** O cifrão ancora o padrão no fim da linha; `-i` ignora a diferença entre maiúsculas e minúsculas; `-c` faz o `grep` exibir a contagem das linhas que combinam, em vez das próprias linhas. O `grep` apenas lê os arquivos: nunca os altera.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** Significa que o sistema apresenta quase todos os seus recursos — documentos, diretórios, dispositivos, informações do kernel — por meio da mesma interface de arquivo, acessível por um nome na árvore de diretórios. Consequências práticas: a configuração do sistema é feita em arquivos de texto, concentrados em `/etc`; o estado do sistema pode ser consultado pela leitura de arquivos, como os de `/proc`; e as mesmas ferramentas servem para lidar com coisas muito diferentes. Duas dessas consequências bastam como resposta.

**Questão 2.** Alternativa b. A seta indica um link simbólico. Com a fusão do `/usr`, o conteúdo passou a ficar em `/usr/bin`, e `/bin` foi mantido como link para que os caminhos antigos continuem funcionando.

**Questão 3.** (I) `/var/log`; (II) `/etc`; (III) `/home`, no diretório pessoal do usuário; (IV) `/usr/bin`; (V) `/media` (em Debian e Ubuntu, em um subdiretório com o nome do usuário).

**Questão 4.** Alternativa c. De `/home/maria/Documentos/escola`, dois níveis acima é `/home/maria`; descendo em `Imagens`, obtém-se `/home/maria/Imagens/logo.png`.

**Questão 5.** O `/tmp` destina-se a arquivos temporários, e o sistema pode limpá-lo a cada inicialização ou periodicamente; em algumas distribuições, ele fica na memória e é esvaziado ao desligar. A planilha foi removida nessa limpeza. O lugar correto para o trabalho do usuário é o diretório pessoal, por exemplo `~/Documentos`.

**Questão 6.** Alternativa d. O nome usa minúsculas, sublinhado no lugar de espaços, nenhum acento ou símbolo especial, data no formato ano-mês e extensão. As demais alternativas têm espaços, acentos, parênteses, hífen inicial ou asterisco.

**Questão 7.** Em um sentido, "sistema de arquivos" é o formato que organiza os dados dentro de uma partição, como ext4 ou FAT32. No outro, é a árvore de diretórios como um todo. Ponto de montagem é o diretório da árvore ao qual o sistema de arquivos de uma partição é associado; a partir da montagem, o conteúdo da partição aparece dentro desse diretório.

**Questão 8.** Porque o nome do arquivo fica na entrada do diretório, separado dos metadados (no inode) e do conteúdo (nos blocos de dados). Renomear altera apenas a entrada do diretório, que continua apontando para o mesmo inode; nenhum bloco de dados é copiado ou movido, independentemente do tamanho do arquivo.

## Aula 2

**Questão 1.** O emulador de terminal é o programa que fornece a janela de texto, recebendo o que é digitado e exibindo as respostas. O shell é o programa que roda dentro do terminal e interpreta os comandos. Quem interpreta a linha digitada é o shell.

**Questão 2.** O usuário é `root`, o administrador; a máquina chama-se `servidor`; o diretório atual é `/etc`; e a cerquilha (`#`) indica que o shell tem privilégios de administrador, exigindo atenção redobrada.

**Questão 3.** Comando: `ls`. Opções curtas, agrupadas: `-l` e `-h`. Opção longa: `--all`. Argumento: `/var/log`.

**Questão 4.** Alternativa c. Sem o espaço, o shell entende `ls-la` como o nome de um programa, que não existe.

**Questão 5.** Alternativa e. Ctrl+C interrompe o programa em execução. Ctrl+D indica fim de entrada, Ctrl+L limpa a tela, Ctrl+A leva ao início da linha e Ctrl+R busca no histórico.

**Questão 6.** O shell divide a linha e toma `date` como nome do comando. Como o nome não contém barra e não é comando interno, apelido nem função, o shell consulta a variável `PATH`, que contém uma lista de diretórios separados por dois-pontos, e procura em cada um, na ordem, um arquivo executável chamado `date`. Ao encontrá-lo (em `/usr/bin`), executa-o. Se não o encontrasse em nenhum, responderia "comando não encontrado".

**Questão 7.** O `which` apenas procura arquivos executáveis nos diretórios do `PATH`. O `cd` é um comando interno do shell: não existe como arquivo em disco e, por isso, o `which` nada mostra. O `type` conhece todas as categorias de comando e informa que `cd` é um comando interno. Isso revela que o `cd` é executado pelo próprio shell, pois altera uma característica dele, o diretório de trabalho.

**Questão 8.** Entre outros: verificar a fonte, a data e a distribuição a que o texto se refere; ler o comando inteiro e identificar cada parte; pesquisar o que não se conhece, com `type` e com a ajuda do comando; colar primeiro em um editor de texto, para ver o que foi realmente copiado; desconfiar de pedidos de privilégio de administrador sem justificativa; e testar em máquina virtual. Três desses cuidados bastam.

## Aula 3

**Questão 1.** Após `cd ..`, ela está em `/var`. Após `cd ../etc`, sobe para a raiz e desce em `etc`: está em `/etc`. Após `cd ~/Imagens`, está em `/home/maria/Imagens`. Após `cd -`, volta ao diretório anterior: `/etc`. Resposta: `/etc`.

**Questão 2.** Alternativa c. O `cd` sem argumentos leva ao diretório pessoal do usuário.

**Questão 3.** O primeiro caractere, `d`, indica que o item é um diretório. O número 3 é a quantidade de links (nomes) que apontam para ele. As duas ocorrências de `maria` são o usuário dono e o grupo. O número 4096 é o tamanho, em bytes, ocupado pela lista de nomes que constitui o diretório; ele não soma o tamanho dos arquivos contidos, que deve ser obtido com `du -sh projetos`.

**Questão 4.** Alternativa b. `-l` dá o formato longo, `-t` ordena por data de modificação com os mais recentes primeiro, e `-r` inverte a ordem, deixando o mais recente por último.

**Questão 5.** `foto*` seleciona os cinco arquivos. `foto?.jpg` seleciona `foto1.jpg`, `foto2.jpg` e `fotoB.jpg`. `foto[0-9]*.jpg` seleciona `foto1.jpg`, `foto2.jpg` e `foto12.jpg`. `foto[!0-9].*` seleciona apenas `fotoB.jpg`, o único em que o caractere após "foto" não é um dígito.

**Questão 6.** `du -sh ~` informa quanto espaço o diretório pessoal ocupa, somando todo o seu conteúdo. `df -h ~` informa o tamanho total, o espaço usado e o disponível do sistema de arquivos (a partição) em que o diretório pessoal está. O primeiro responde "quanto eu ocupo?"; o segundo, "quanto ainda cabe?".

**Questão 7.** O shell separa os argumentos nos espaços e entregou ao `cd` duas palavras, `Meus` e `Documentos`; o `cd` aceita um só destino. Formas corretas: `cd "Meus Documentos"`, `cd 'Meus Documentos'` ou `cd Meus\ Documentos`. O Tab insere a proteção automaticamente.

**Questão 8.** Quem interpreta o asterisco é o shell, que, antes de executar o comando, substitui o padrão pela lista de nomes que combinam com ele. O `ls` recebe os nomes prontos e nunca vê o asterisco. A demonstração: `echo *.txt` exibe a lista de arquivos, embora o `echo` apenas imprima os argumentos que recebe e nada saiba sobre arquivos.

## Aula 4

**Questão 1.** O `mkdir` cria apenas o último diretório do caminho e exige que os anteriores existam; como `relatorios` ou `relatorios/2026` não existiam, houve erro. A opção `-p` cria os diretórios intermediários: `mkdir -p relatorios/2026/dezembro`.

**Questão 2.** Na primeira execução, `projeto_copia` não existia e foi criado como cópia de `projeto`. Na segunda, `projeto_copia` já existia como diretório, e, pela regra do `cp`, a origem foi copiada para dentro dele, surgindo `projeto_copia/projeto`. O comportamento do `cp` depende de o destino existir ou não.

**Questão 3.** Alternativa c. A opção `-a` faz a cópia recursiva preservando datas, permissões e demais atributos e mantendo os links simbólicos como links.

**Questão 4.** Porque o nome de um arquivo é apenas uma entrada de diretório que aponta para um inode. Renomear é trocar essa entrada por outra no mesmo diretório; mover, dentro do mesmo sistema de arquivos, é criá-la em outro diretório e removê-la do original. Nos dois casos, o inode e o conteúdo permanecem intocados; trata-se, portanto, da mesma operação.

**Questão 5.** Alternativa d. O `rm` não usa lixeira, não pede confirmação por padrão, apaga arquivos e, com `-r`, diretórios com todo o conteúdo, e não pode ser desfeito.

**Questão 6.** O link físico `contrato_hl.odt` continua dando acesso ao conteúdo, pois é outro nome do mesmo inode, e o conteúdo só é liberado quando o último nome é removido. O link simbólico `contrato_sl.odt` fica quebrado, pois guarda apenas o caminho `contrato.odt`, que deixou de existir.

**Questão 7.** O shell dividiu a linha em dois argumentos: `*`, que expandiu para todos os nomes não ocultos do diretório, e `.tmp`. O `rm` apagou todos os arquivos e exibiu erro apenas para `.tmp`, inexistente. Teria evitado o problema: testar o padrão com `ls *.tmp` ou `echo rm * .tmp` antes, e usar `rm -i`.

**Questão 8.** Resposta pessoal, baseada na lista da aula. Exemplos: conferir o diretório atual com `pwd` evita agir no lugar errado; testar padrões com `ls` ou `echo` evita selecionar arquivos indevidos; usar `-i` evita sobrescritas e remoções não intencionais; usar `-v` permite perceber imediatamente um resultado inesperado; fazer cópia com `cp -a` antes de reorganizar torna o erro reversível; preferir `rmdir` evita apagar diretórios que não estavam vazios; manter backups protege contra tudo o que os demais hábitos não evitarem.

## Aula 5

**Questão 1.** O `ls` é um programa em disco, que reconhece a opção `--help`. O `cd` é um comando interno do Bash, não um programa separado, e a sua ajuda é fornecida pelo próprio shell, com o comando `help cd`. O `type` permite saber de antemão qual é o caso.

**Questão 2.** Alternativa c. A seção 5 do manual trata de formatos de arquivo e de arquivos de configuração. Sem o número, o `man` mostraria a página da seção 1, sobre o comando `passwd`.

**Questão 3.** `rmdir` deve ser digitado literalmente. `[OPÇÃO]...` indica que as opções são facultativas e podem ser várias. `DIRETÓRIO...` não está entre colchetes: ao menos um diretório é obrigatório, e as reticências indicam que podem ser informados vários.

**Questão 4.** (I) `less`, pois permite rolar e buscar em um arquivo longo; (II) `cat`, suficiente para um arquivo que cabe na tela; (III) `tail`, pois as mensagens mais recentes de um registro estão no fim; (IV) `tail -f`, que exibe as novas linhas à medida que são gravadas; (V) `wc -l`, que conta as linhas.

**Questão 5.** Alternativa b. `-type f` seleciona arquivos regulares, `-name "*.odt"` (entre aspas) seleciona pela extensão e `-mtime -7` seleciona os modificados há menos de sete dias.

**Questão 6.** Sem aspas, o shell tenta expandir o padrão antes de executar o `find`. Se houver, no diretório atual, arquivos que combinem com ele, o `find` recebe esses nomes no lugar do padrão, o que causa erro ou uma busca restrita àqueles nomes, com resultado incompleto. Com aspas, o padrão chega intacto ao `find`, que o aplica a cada arquivo de cada diretório percorrido.

**Questão 7.** Uma solução possível para cada item. Item (a): `grep -c 'tarde$' alunos.txt`. Item (b): `grep -n Carvalho alunos.txt`. Item (c): `grep -E ';8A;|;9A;' alunos.txt`, ou, de forma equivalente, `grep ';[89]A;' alunos.txt`.

**Questão 8.** Em expressões regulares, o asterisco não significa "qualquer coisa", como nos curingas do shell, e sim "zero ou mais repetições do item anterior". O padrão `erro*disco` combina com "err", seguido de zero ou mais letras "o", seguido imediatamente de "disco" — por exemplo, "errodisco" ou "errdisco". Para "qualquer sequência de caracteres", usa-se o ponto seguido de asterisco: `grep 'erro.*disco' registro.txt`.
