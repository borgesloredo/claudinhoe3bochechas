# Comandos de manipulação de arquivos e diretórios

## Objetivos de aprendizagem

- Criar diretórios e arquivos vazios com `mkdir` e `touch`, inclusive estruturas completas com um único comando.
- Copiar, mover e renomear arquivos e diretórios com `cp` e `mv`, escolhendo as opções adequadas a cada situação.
- Remover arquivos e diretórios com `rm` e `rmdir`, compreendendo os riscos das opções `-r` e `-f` e a diferença em relação à lixeira do ambiente gráfico.
- Criar links simbólicos e links físicos com `ln` e explicar a diferença entre eles.
- Realizar operações em lote com curingas e chaves, testando os padrões antes de executá-las.
- Adotar hábitos de segurança que previnem a perda acidental de dados na linha de comando.

## Introdução

Até agora, você apenas olhou. Percorreu a árvore de diretórios, listou conteúdos, mediu tamanhos, identificou tipos de arquivo — tudo sem alterar um único byte. Foi de propósito: antes de mexer, é preciso saber onde se está e o que se tem diante de si. Nesta aula, você começa a agir. Vai criar diretórios, copiar e mover arquivos, renomear, criar atalhos e, por fim, apagar.

Tudo o que faremos aqui você já sabe fazer com o mouse, no gerenciador de arquivos. Por que, então, aprender de novo no terminal? Porque os comandos fazem em uma linha o que o mouse faz em dezenas de gestos. Criar uma estrutura de doze pastas para um projeto, mover todas as planilhas de um ano para um diretório de arquivo, fazer uma cópia de segurança de uma pasta inteira preservando datas — são tarefas de segundos. E porque, em um servidor acessado remotamente, não haverá mouse.

Há, porém, uma diferença de comportamento que você precisa incorporar desde o primeiro minuto. O ambiente gráfico foi projetado para proteger o usuário de si mesmo: pergunta antes de substituir um arquivo, manda para a lixeira em vez de apagar, oferece o "desfazer". A linha de comando parte do princípio oposto: ela supõe que você sabe o que está pedindo e executa, sem perguntar e sem volta. Não existe Ctrl+Z para um arquivo apagado com `rm`. Isso não é motivo para medo, e sim para método. Marceneiros trabalham todos os dias com serras capazes de cortar um dedo, e a imensa maioria conserva os dez, porque segue sempre os mesmos procedimentos.

Por isso, esta aula tem duas camadas. Na primeira, você aprende o que cada comando faz. Na segunda, igualmente importante, aprende os hábitos que tornam o trabalho seguro: conferir onde está, testar o padrão antes de usá-lo, pedir confirmação quando o comando é destrutivo. Faça todas as práticas em um diretório de treino, dentro da sua pasta pessoal, como indicaremos. Ali, você pode errar à vontade.

## Criando diretórios e arquivos: mkdir e touch

### Preparando o terreno: um diretório de treino

Antes de qualquer coisa, vamos criar um lugar seguro para praticar. Todos os exemplos desta aula partem de um diretório chamado `treino`, dentro do seu diretório pessoal. Os dois comandos usados serão explicados logo a seguir; por ora, execute-os:

```
$ mkdir ~/treino
$ cd ~/treino
$ pwd
/home/maria/treino
```

Confira o *prompt*: ele deve mostrar `~/treino`. Ao longo da aula, sempre que for executar um comando que altera ou apaga arquivos, olhe para o *prompt* e confirme que está nesse diretório. Trabalhar em uma área separada tem duas vantagens: os seus documentos de verdade ficam fora do alcance de um erro de digitação, e, ao final, basta remover o diretório de treino para deixar tudo como estava.

::: atencao
Nenhum comando desta aula exige privilégios de administrador. Tudo é feito dentro do seu diretório pessoal, com a sua conta comum. Se algum comando responder "Permissão negada", é sinal de que você está no lugar errado, e não de que falta `sudo`. Volte para `~/treino` e confira o caminho.
:::

### mkdir: criar diretórios

O comando `mkdir` (*make directory*) cria um ou mais diretórios. Os argumentos são os nomes, ou caminhos, dos diretórios a criar:

```
$ mkdir documentos
$ mkdir fotos planilhas
$ ls
documentos  fotos  planilhas
```

O primeiro comando cria um diretório; o segundo, dois de uma vez. Como sempre, o caminho pode ser relativo, como nos exemplos, ou absoluto, como em `mkdir /home/maria/treino/musicas`.

Duas mensagens de erro são comuns. A primeira aparece quando o nome já existe:

```
$ mkdir fotos
mkdir: não foi possível criar o diretório “fotos”: Arquivo existe
```

A segunda aparece quando se tenta criar um diretório dentro de outro que ainda não existe:

```
$ mkdir projetos/2026/relatorios
mkdir: não foi possível criar o diretório “projetos/2026/relatorios”:
Arquivo ou diretório inexistente
```

O `mkdir` cria apenas o último elemento do caminho, e os diretórios `projetos` e `projetos/2026` não existem. A solução é a opção `-p` (*parents*), que cria todos os diretórios intermediários necessários. Com ela, o comando também deixa de reclamar se o diretório já existir, o que a torna muito útil em *scripts* [@coreutils_manual].

```
$ mkdir -p projetos/2026/relatorios
$ ls -R projetos
projetos:
2026

projetos/2026:
relatorios

projetos/2026/relatorios:
```

A opção `-v` (*verbose*, detalhado) faz o comando informar cada diretório criado. Essa opção existe em quase todos os comandos desta aula e é uma boa aliada de quem está aprendendo: o comando deixa de ser silencioso e conta o que fez.

### Estruturas inteiras com chaves

Na aula anterior, você viu que as chaves fazem o shell gerar uma palavra para cada alternativa. Combinadas com `mkdir -p`, elas criam estruturas completas em uma linha. Teste primeiro com `echo`, para ver o que o shell vai entregar ao comando:

```
$ echo associacao/{atas,financeiro,fotos,oficios}
associacao/atas associacao/financeiro associacao/fotos associacao/oficios
$ mkdir -pv associacao/{atas,financeiro,fotos,oficios}
mkdir: foi criado o diretório 'associacao'
mkdir: foi criado o diretório 'associacao/atas'
mkdir: foi criado o diretório 'associacao/financeiro'
mkdir: foi criado o diretório 'associacao/fotos'
mkdir: foi criado o diretório 'associacao/oficios'
```

::: exemplo Doze pastas mensais em um comando
O tesoureiro de uma associação de moradores quer uma pasta para cada mês de 2026 dentro de `financeiro`. Com o mouse, seriam doze operações de "nova pasta" e doze nomes digitados. No terminal:

```
$ mkdir -p associacao/financeiro/2026-{01..12}
$ ls associacao/financeiro
2026-01  2026-03  2026-05  2026-07  2026-09  2026-11
2026-02  2026-04  2026-06  2026-08  2026-10  2026-12
```

A sequência `{01..12}` gera os números de 01 a 12, com o zero à esquerda, porque os extremos foram escritos com dois dígitos. Com os nomes no formato ano-mês, a ordem alfabética coincide com a cronológica, como recomendamos na primeira aula.
:::

### touch: criar arquivos vazios e atualizar datas

O comando `touch` tem duas funções. Se o arquivo indicado **não existe**, ele é criado, vazio. Se **já existe**, o conteúdo fica intacto e apenas as datas de acesso e de modificação são atualizadas para o momento atual — daí o nome: o arquivo é apenas "tocado" [@coreutils_manual].

```
$ touch notas.txt
$ ls -l notas.txt
-rw-r--r-- 1 maria maria 0 dez  4 10:20 notas.txt
$ touch ata_{janeiro,fevereiro,marco}.txt
$ ls
associacao         ata_janeiro.txt  documentos  notas.txt  projetos
ata_fevereiro.txt  ata_marco.txt    fotos       planilhas
```

Observe o tamanho zero na listagem. Arquivos vazios são úteis para testar comandos, como faremos nesta aula, e para criar arquivos que serão preenchidos depois. Como o `touch` nunca apaga o conteúdo de um arquivo existente, é um comando seguro.

Você criará arquivos com conteúdo de outras formas ao longo do curso: com editores de texto no terminal e com redirecionamentos, ambos assuntos do Módulo 6.

## Copiando: cp

### A forma básica

O comando `cp` (*copy*) copia arquivos e diretórios. Sua sintaxe tem duas formas principais [@coreutils_manual]:

```
cp [opções] origem destino
cp [opções] origem1 origem2 ... diretório_de_destino
```

Na primeira, um arquivo é copiado. Na segunda, vários arquivos são copiados para dentro de um diretório. Em ambas, a regra para não errar é: **o último argumento é sempre o destino**; todos os anteriores são origens.

O comportamento da primeira forma depende do que é o destino, e esse é um ponto que confunde os iniciantes. O quadro a seguir cobre os três casos.

::: quadro titulo=Comportamento do cp conforme o destino
| Comando | Se o destino... | Resultado |
|---|---|---|
| `cp a.txt b.txt` | não existe | cria `b.txt`, cópia de `a.txt` |
| `cp a.txt b.txt` | é um arquivo existente | o conteúdo de `b.txt` é substituído |
| `cp a.txt docs` | é um diretório existente | cria `docs/a.txt` |
| `cp a.txt docs/c.txt` | é um caminho com novo nome | cria a cópia em `docs` com o nome `c.txt` |
:::

Veja na prática:

```
$ cp notas.txt notas_copia.txt
$ cp notas.txt documentos
$ cp notas.txt documentos/notas_antigas.txt
$ ls documentos
notas_antigas.txt  notas.txt
```

O primeiro comando cria uma cópia com outro nome no mesmo diretório. O segundo, como `documentos` é um diretório, cria dentro dele uma cópia com o mesmo nome. O terceiro copia e renomeia ao mesmo tempo.

Para copiar vários arquivos de uma vez, liste as origens e termine com o diretório de destino. Os curingas e as chaves, como você já sabe, geram essa lista:

```
$ cp ata_janeiro.txt ata_fevereiro.txt associacao/atas
$ cp ata_*.txt associacao/atas
$ cp /etc/hostname /etc/os-release .
```

O último exemplo usa o ponto como destino: copia dois arquivos do sistema para "aqui", o diretório atual. É um uso muito frequente do nome especial `.` que você conheceu na primeira aula.

### Copiando diretórios: -r

Ao tentar copiar um diretório com o `cp` simples, o comando se recusa:

```
$ cp associacao associacao_backup
cp: -r não especificado; omitindo o diretório 'associacao'
```

Para copiar um diretório com todo o seu conteúdo — arquivos, subdiretórios e o que houver dentro deles —, é necessária a opção `-r` (ou `-R`, de *recursive*):

```
$ cp -r associacao associacao_backup
```

Aqui também o resultado depende de o destino existir. Se `associacao_backup` **não existe**, ele é criado como cópia de `associacao`. Se **já existe** e é um diretório, a cópia é colocada **dentro** dele, resultando em `associacao_backup/associacao`. Executar duas vezes o mesmo comando, portanto, produz resultados diferentes. Se, depois de uma cópia, a estrutura parecer estranha, com um diretório dentro de outro de mesmo nome, a causa provavelmente é essa.

### As opções que protegem e informam

O quadro a seguir reúne as opções mais importantes do `cp`.

::: quadro titulo=Principais opções do comando cp | fonte=@coreutils_manual
| Opção | Significado | Efeito |
|---|---|---|
| `-r` | *recursive* | copia diretórios com todo o conteúdo |
| `-i` | *interactive* | pergunta antes de sobrescrever um arquivo |
| `-n` | *no-clobber* | nunca sobrescreve arquivos existentes |
| `-u` | *update* | copia apenas se a origem for mais nova ou o destino não existir |
| `-v` | *verbose* | informa cada arquivo copiado |
| `-p` | *preserve* | preserva datas, dono e permissões |
| `-a` | *archive* | cópia fiel: recursiva, preserva atributos e links |
:::

**`-i`: perguntar antes de sobrescrever.** Por padrão, se o arquivo de destino já existe, o `cp` substitui o conteúdo dele **sem avisar**. Não há mensagem, não há lixeira. A opção `-i` faz o comando perguntar em cada caso:

```
$ cp -i notas.txt notas_copia.txt
cp: sobrescrever 'notas_copia.txt'? n
```

Responda com `s` (ou `y`) para confirmar, ou com `n` para pular aquele arquivo.

**`-v`: ver o que está acontecendo.** Com `-v`, o comando imprime uma linha para cada arquivo copiado, no formato `'origem' -> 'destino'`. É a melhor forma de conferir se uma cópia em lote fez o que você esperava.

**`-u`: copiar só o que mudou.** A opção `-u` compara as datas de modificação: o arquivo só é copiado se não existir no destino ou se a origem for mais recente. Serve para atualizar uma cópia feita anteriormente sem recopiar tudo, o que economiza tempo com pastas grandes.

**`-a`: a cópia fiel.** Em uma cópia comum, os arquivos novos recebem a data do momento da cópia e passam a pertencer a quem copiou. Para uma cópia de segurança, isso é indesejável: perde-se a informação de quando cada documento foi realmente modificado. A opção `-a` (*archive*) faz uma cópia recursiva que preserva datas, permissões e demais atributos, e copia os links simbólicos como links, em vez de copiar aquilo para onde apontam [@coreutils_manual]. É a opção indicada sempre que o objetivo for duplicar um diretório "como ele é".

::: exemplo Cópia de segurança antes de mexer
Antes de reorganizar a pasta da associação, Maria faz uma cópia de segurança com a data no nome, usando o comando `date` da segunda aula para conferir o dia:

```
$ date +%Y-%m-%d
2026-12-04
$ cp -av associacao associacao_2026-12-04
'associacao' -> 'associacao_2026-12-04'
'associacao/atas' -> 'associacao_2026-12-04/atas'
'associacao/fotos' -> 'associacao_2026-12-04/fotos'
...
$ ls -l associacao/atas associacao_2026-12-04/atas
```

Na listagem final, as datas de modificação dos arquivos são idênticas nos dois diretórios, graças ao `-a`. Fazer uma cópia antes de uma operação arriscada é o hábito de segurança mais simples e mais eficaz que existe. Estratégias completas de backup serão estudadas no Módulo 6.
:::

::: atencao
O `cp` sobrescreve arquivos de destino sem pedir confirmação. O caso mais traiçoeiro é a troca da ordem dos argumentos: quem pretende atualizar a cópia de segurança com a versão nova e digita os nomes invertidos acaba substituindo o trabalho recente pela versão antiga. Antes de pressionar Enter, releia: origem primeiro, destino por último. Na dúvida, use `-i`.
:::

## Movendo e renomeando: mv

### Um comando, duas funções

O comando `mv` (*move*) move arquivos e diretórios de um lugar para outro. E é também o comando usado para **renomear**: no Linux, não existe um comando separado para trocar o nome de um arquivo, porque renomear é mover para um novo nome dentro do mesmo diretório. Você viu o motivo na primeira aula, ao estudar os inodes: o nome é apenas uma entrada no diretório, e trocar o nome ou mudar a entrada de diretório é a mesma operação.

A sintaxe é idêntica à do `cp`, e vale a mesma regra: o último argumento é o destino.

```
$ mv notas.txt anotacoes.txt
$ mv anotacoes.txt documentos
$ mv documentos/anotacoes.txt documentos/lembretes.txt
$ mv ata_janeiro.txt ata_fevereiro.txt ata_marco.txt associacao/atas
```

O primeiro comando renomeia: `notas.txt` passa a se chamar `anotacoes.txt`. O segundo move o arquivo para dentro do diretório `documentos`, mantendo o nome. O terceiro renomeia um arquivo que está em outro diretório, sem sair de onde se está. O quarto move três arquivos de uma vez.

Como no `cp`, o significado depende do destino: se é um diretório existente, a origem é movida para dentro dele; se não existe, a origem passa a ter aquele nome.

### Diretórios, partições e opções

O `mv` tem diferenças importantes em relação ao `cp`.

**Não precisa de `-r`.** Mover ou renomear um diretório é igual a mover um arquivo: `mv fotos imagens` renomeia o diretório `fotos` para `imagens`, com tudo o que há dentro.

**É instantâneo dentro da mesma partição.** Como só a entrada de diretório é alterada, mover um arquivo de vários gigabytes para outro diretório do mesmo sistema de arquivos leva uma fração de segundo. Quando o destino está em **outro** sistema de arquivos — um pendrive, por exemplo —, o `mv` precisa copiar os dados para lá e, em seguida, apagar o original; aí o tempo depende do tamanho [@shotts2019].

**Também sobrescreve sem avisar.** Se já houver um arquivo com o nome de destino, ele é substituído, e o conteúdo antigo se perde. As opções de proteção são as mesmas do `cp`: `-i` pergunta antes de sobrescrever, `-n` nunca sobrescreve, `-u` só move se a origem for mais nova, e `-v` informa o que foi feito. No exemplo a seguir, supõe-se que já exista um arquivo `orcamento.ods` no diretório de destino.

```
$ mv -iv planilhas/orcamento.ods documentos
mv: sobrescrever 'documentos/orcamento.ods'? n
```

::: exemplo O erro clássico de renomear por cima
Maria tem dois arquivos, `relatorio_v1.odt` e `relatorio_v2.odt`, e decide que a versão 2 será a definitiva. Em vez de pensar, digita:

```
$ mv relatorio_v1.odt relatorio_final.odt
$ mv relatorio_v2.odt relatorio_final.odt
```

O segundo comando substituiu, sem aviso, o `relatorio_final.odt` criado pelo primeiro. Neste caso, perdeu-se a versão 1, que talvez ainda fosse útil para consulta. Se a ordem tivesse sido a inversa, teria se perdido a versão mais recente. Com `mv -i`, o shell teria perguntado antes da segunda operação. A lição: ao renomear ou mover para um nome que pode já existir, use `-i` ou confira antes com `ls`.
:::

Para renomear muitos arquivos de uma vez segundo uma regra — trocar a extensão de cem arquivos, por exemplo —, o `mv` sozinho não basta, pois ele aceita apenas um destino. Essas tarefas são resolvidas com pequenos laços de repetição do shell, que você conhecerá no Módulo 8, ou com programas específicos de renomeação.

## Removendo: rm e rmdir

### rm não é a lixeira

Chegamos ao comando que exige mais respeito. O `rm` (*remove*) apaga arquivos. E é fundamental entender, antes de tudo, a diferença entre ele e o gesto de apagar no ambiente gráfico. A figura a seguir resume essa diferença.

::: figura tipo=comparativo | titulo=Apagar pelo gerenciador de arquivos e apagar com rm
Gerenciador de arquivos | Move o arquivo para a lixeira; O arquivo continua no disco; Pode ser restaurado com um clique; O espaço só é liberado ao esvaziar; Pede confirmação em ações definitivas
Comando rm | Remove o nome do arquivo imediatamente; O espaço é liberado para reuso; Não há comando para desfazer; Não pede confirmação por padrão; Age sobre tudo o que o padrão selecionar
:::

Quando você apaga um arquivo no gerenciador de arquivos, ele é apenas movido para um diretório oculto da sua pasta pessoal, que faz o papel de lixeira (nos ambientes atuais, `~/.local/share/Trash`). Nada é destruído até que você esvazie a lixeira. O `rm` não conhece lixeira nenhuma: ele remove a entrada do diretório, e o sistema marca o espaço como disponível. Os dados podem até permanecer fisicamente no disco por algum tempo, mas não há ferramenta simples e confiável para recuperá-los, e o sistema pode reutilizar aquele espaço a qualquer momento [@nemeth2018].

O uso básico é direto:

```
$ rm notas_copia.txt
$ rm hostname os-release
```

Nenhuma pergunta, nenhuma mensagem. Os arquivos deixaram de existir.

### As opções do rm

::: quadro titulo=Principais opções do comando rm | fonte=@coreutils_manual
| Opção | Efeito | Observação |
|---|---|---|
| `-i` | pede confirmação para cada arquivo | a mais segura para aprender |
| `-I` | pede uma única confirmação em remoções grandes | mais de três arquivos ou remoção recursiva |
| `-v` | informa cada item removido | útil para conferir |
| `-r` | remove diretórios e todo o seu conteúdo | exige máxima atenção |
| `-f` | não pergunta e ignora arquivos inexistentes | anula as confirmações |
| `-d` | remove diretórios vazios | equivale ao `rmdir` |
:::

**`-i`: confirmação individual.** O `rm` pergunta antes de apagar cada arquivo. Use-a sempre que houver curingas no comando, pelo menos enquanto estiver aprendendo.

```
$ rm -i documentos/*.txt
rm: remover arquivo comum vazio 'documentos/lembretes.txt'? s
rm: remover arquivo comum vazio 'documentos/notas_antigas.txt'? n
```

**`-I`: confirmação única.** Para remoções grandes, responder dezenas de perguntas é impraticável, e a tendência é responder "sim" sem ler. A opção `-I` (i maiúsculo) é um meio-termo: pergunta uma única vez quando a remoção envolve mais de três arquivos ou é recursiva.

**`-r`: remoção recursiva.** Sem essa opção, o `rm` se recusa a apagar diretórios e responde "É um diretório". Com `-r`, ele apaga o diretório e, antes, tudo o que há dentro: arquivos, subdiretórios, arquivos ocultos, sem limite de profundidade.

**`-f`: forçar.** A opção `-f` (*force*) suprime as perguntas e as mensagens de erro para arquivos inexistentes. Se houver `-i` e `-f` no mesmo comando, vale a que aparecer por último.

A combinação `rm -rf` — recursivo e sem perguntas — é o comando mais perigoso que um usuário pode digitar: ele apaga, em silêncio, tudo o que estiver sob os caminhos indicados e ao alcance das permissões de quem o executa. Na sua conta comum, isso significa todos os seus arquivos pessoais; na conta do administrador, o sistema inteiro. Voltaremos a ele na seção sobre erros clássicos.

::: atencao
Nunca use `rm -rf` por hábito. Para apagar um diretório seu, `rm -r` já basta; se o comando fizer alguma pergunta, leia-a antes de responder — a pergunta é uma informação, e não um incômodo. Reserve o `-f` para os casos em que você sabe exatamente por que ele é necessário. E desconfie de qualquer tutorial que mande executar `rm -rf` com `sudo` sem explicar o que será apagado.
:::

### rmdir: remover somente diretórios vazios

O comando `rmdir` remove diretórios, com uma condição: eles precisam estar **vazios**. Caso contrário, o comando se recusa.

```
$ rmdir planilhas
$ rmdir associacao
rmdir: falhou em remover 'associacao': Diretório não vazio
```

Essa limitação é justamente a sua virtude. O `rmdir` é a forma segura de apagar um diretório que você acredita estar vazio: se houver algo esquecido lá dentro, inclusive arquivos ocultos, ele avisa em vez de destruir. Dê preferência a ele sempre que a intenção for remover um diretório vazio, e reserve o `rm -r` para quando a intenção for, de fato, apagar o diretório com o conteúdo.

### A lixeira a partir do terminal

É possível enviar arquivos para a lixeira do ambiente gráfico sem sair do terminal. Em sistemas com o GNOME e em outros que usam as mesmas bibliotecas, o comando `gio trash arquivo` move o arquivo para a lixeira, de onde pode ser restaurado pelo gerenciador de arquivos. Existem também pacotes dedicados, que oferecem comandos próprios de lixeira. São alternativas úteis para o trabalho no computador pessoal. Em servidores, porém, não há lixeira: lá, o que protege contra a perda é o método e o backup.

::: saiba Por que o rm não tem lixeira
O comportamento do `rm` vem de uma tradição em que os comandos são ferramentas simples, que fazem uma única coisa e não fazem perguntas, para poderem ser combinados e usados em programas automáticos. Um comando que parasse para pedir confirmação travaria um *script* executado de madrugada, sem ninguém diante da tela. A proteção contra erros, nessa filosofia, é responsabilidade de quem opera — e de uma boa política de cópias de segurança [@shotts2019].
:::

## Links: vários caminhos para o mesmo conteúdo

### Dois tipos de link

Na primeira aula, você conheceu os links simbólicos ao estudar a fusão do `/usr` e viu que o nome de um arquivo é apenas uma entrada de diretório que aponta para um inode. Com esses dois conceitos, fica fácil entender os dois tipos de link que o comando `ln` (*link*) cria.

Um **link físico** (*hard link*) é um novo nome para um arquivo existente. As duas entradas de diretório apontam para o mesmo inode e, portanto, para o mesmo conteúdo. Não há "original" e "cópia": os dois nomes têm exatamente o mesmo valor. Alterar o conteúdo por um deles é alterá-lo pelo outro, e o conteúdo só é liberado quando o último nome é removido.

Um **link simbólico** (*symbolic link* ou *symlink*) é um pequeno arquivo, com inode próprio, cujo conteúdo é o caminho de outro arquivo ou diretório. Ele funciona como uma placa de sinalização: quem chega ao link é encaminhado ao destino. Se o destino for apagado ou mudar de lugar, a placa continua lá, apontando para o vazio — é o chamado link quebrado [@ward2021].

A figura a seguir compara os dois.

::: figura tipo=comparativo | titulo=Link físico e link simbólico
Link físico | Outro nome para o mesmo inode; Indistinguível do nome original; Continua válido se o outro nome for apagado; Só dentro do mesmo sistema de arquivos; Não se aplica a diretórios
Link simbólico | Arquivo próprio que guarda um caminho; Aparece com l e seta no ls -l; Quebra se o destino for removido; Pode apontar para outra partição; Aplica-se a arquivos e diretórios
:::

### Criando links com ln

A sintaxe do `ln` segue a mesma ordem do `cp`: primeiro o que já existe, depois o nome novo [@coreutils_manual].

```
ln    arquivo_existente  novo_nome      (link físico)
ln -s destino            nome_do_link   (link simbólico)
```

Vamos criar um de cada tipo no diretório de treino e observar a diferença. O comando `echo` com o sinal de maior, usado na primeira linha, grava um texto em um arquivo; esse recurso, o redirecionamento, será estudado no Módulo 6.

```
$ echo "Regimento interno da associação" > regimento.txt
$ ln regimento.txt regimento_fisico.txt
$ ln -s regimento.txt regimento_simbolico.txt
$ ls -li regimento*
2360501 -rw-r--r-- 2 maria maria 34 dez  4 11:02 regimento_fisico.txt
2360517 lrwxrwxrwx 1 maria maria 13 dez  4 11:03 regimento_simbolico.txt
 -> regimento.txt
2360501 -rw-r--r-- 2 maria maria 34 dez  4 11:02 regimento.txt
```

Leia a listagem com atenção, pois ela confirma tudo o que foi dito:

- `regimento.txt` e `regimento_fisico.txt` têm o **mesmo número de inode** (primeira coluna, obtida com a opção `-i`). São dois nomes para um único arquivo.
- O **contador de links** desses dois, logo após as permissões, passou de 1 para 2: o sistema sabe que há dois nomes apontando para aquele inode.
- `regimento_simbolico.txt` tem **outro inode**, tipo `l`, e a seta indica o destino. Seu tamanho, 13, é o número de caracteres do caminho `regimento.txt`.

Agora, o teste decisivo: o que acontece quando o nome original é apagado?

```
$ rm regimento.txt
$ cat regimento_fisico.txt
Regimento interno da associação
$ cat regimento_simbolico.txt
cat: regimento_simbolico.txt: Arquivo ou diretório inexistente
```

O link físico continua funcionando: o conteúdo ainda tem um nome, e o contador de links voltou a 1. O link simbólico quebrou: ele aponta para um caminho que não existe mais. Na maioria dos terminais, links quebrados aparecem em vermelho na saída do `ls`.

### Para que servem, na prática

Os **links simbólicos** são os mais usados no dia a dia. Alguns usos típicos:

- **Atalhos para diretórios distantes.** Um link `~/atual` que aponta para `~/projetos/2026/feira_de_ciencias/versao_final` poupa digitação e pode ser redirecionado quando o projeto do momento mudar.
- **Nomes estáveis para coisas que mudam.** É a técnica usada pelo próprio sistema: um nome fixo aponta para a versão vigente de um programa ou de um arquivo de configuração, e uma atualização troca apenas o destino do link.
- **Um mesmo arquivo em dois lugares**, sem duplicar o conteúdo nem correr o risco de as cópias divergirem.

Os **links físicos** são menos visíveis, mas importantes em ferramentas de cópia de segurança, que os utilizam para manter vários retratos de uma pasta sem gastar espaço com os arquivos que não mudaram.

Para **remover um link**, de qualquer tipo, usa-se o `rm` sobre o nome do link. Apenas o link desaparece; no caso do simbólico, o destino permanece intacto.

::: exemplo Um atalho para a pasta do projeto atual
Maria trabalha todos os dias em um diretório de caminho longo e cria um link simbólico para ele no seu diretório pessoal, usando o caminho absoluto do destino:

```
$ ln -s /home/maria/treino/associacao/financeiro/2026-12 ~/mes_atual
$ ls -l ~/mes_atual
lrwxrwxrwx 1 maria maria 48 dez  4 11:20 /home/maria/mes_atual ->
 /home/maria/treino/associacao/financeiro/2026-12
$ cd ~/mes_atual
$ pwd
/home/maria/mes_atual
```

O `cd` entra no link como se fosse um diretório comum. Em janeiro, bastará remover o link com `rm ~/mes_atual` e criá-lo de novo, apontando para a pasta do novo mês. O diretório de destino não é afetado pela remoção do link.
:::

::: atencao
O erro mais comum com links simbólicos é criá-los com um caminho relativo errado. O caminho gravado em um link simbólico relativo é interpretado **a partir do diretório em que o link está**, e não a partir do diretório em que você estava quando executou o `ln`. Quem está em `~/treino` e executa `ln -s regimento.txt ~/regimento_link` cria, na pasta pessoal, um link que procura `regimento.txt` na própria pasta pessoal — e está quebrado. Enquanto não tiver prática, use caminhos absolutos como destino dos links simbólicos e confira o resultado com `ls -l`.
:::

## Operações em lote com curingas

Você já sabe que o shell expande os curingas antes de executar qualquer comando. Isso transforma `cp`, `mv` e `rm` em ferramentas de trabalho em lote. A técnica é sempre a mesma, e convém segui-la como um ritual, representado na figura a seguir.

::: figura tipo=fluxo | titulo=Roteiro seguro para operações em lote
Localizar: confirmar o diretório atual com pwd
Visualizar: listar o conteúdo com ls para saber o que existe
Testar: conferir o padrão com echo ou ls antes de usar
Proteger: fazer uma cópia se a operação for destrutiva
Executar: rodar o comando com -i ou -v
Conferir: listar de novo e verificar o resultado
:::

Para praticar, crie um conjunto de arquivos de teste. As chaves geram os nomes e o `touch` cria os arquivos:

```
$ mkdir ~/treino/lote
$ cd ~/treino/lote
$ touch foto_{01..06}.jpg nota_{jan,fev,mar}.pdf rascunho{1..3}.txt
$ touch planilha_2025.ods planilha_2026.ods
$ ls
foto_01.jpg  foto_04.jpg  nota_fev.pdf  planilha_2025.ods  rascunho2.txt
foto_02.jpg  foto_05.jpg  nota_jan.pdf  planilha_2026.ods  rascunho3.txt
foto_03.jpg  foto_06.jpg  nota_mar.pdf  rascunho1.txt
```

**Mover por tipo.** Vamos separar os arquivos em subdiretórios, conforme a extensão:

```
$ mkdir fotos notas planilhas
$ echo *.jpg
foto_01.jpg foto_02.jpg foto_03.jpg foto_04.jpg foto_05.jpg foto_06.jpg
$ mv -v *.jpg fotos
renomeado 'foto_01.jpg' -> 'fotos/foto_01.jpg'
...
$ mv *.pdf notas
$ mv *.ods planilhas
```

**Copiar um subconjunto.** Só as três primeiras fotos, para uma pasta de seleção:

```
$ mkdir selecao
$ cp -v fotos/foto_0[1-3].jpg selecao
'fotos/foto_01.jpg' -> 'selecao/foto_01.jpg'
'fotos/foto_02.jpg' -> 'selecao/foto_02.jpg'
'fotos/foto_03.jpg' -> 'selecao/foto_03.jpg'
```

**Remover com confirmação.** Os rascunhos podem ser apagados. O padrão é testado e, em seguida, usado com `-i`:

```
$ ls rascunho?.txt
rascunho1.txt  rascunho2.txt  rascunho3.txt
$ rm -i rascunho?.txt
rm: remover arquivo comum vazio 'rascunho1.txt'? s
rm: remover arquivo comum vazio 'rascunho2.txt'? s
rm: remover arquivo comum vazio 'rascunho3.txt'? s
```

Um truque útil: depois de conferir o padrão com `ls`, pressione a seta para cima para recuperar a linha, vá ao início com Ctrl+A e troque `ls` por `rm -i`. Assim, o padrão executado é exatamente o que foi testado, sem redigitação.

Lembre-se de dois limites dos curingas, vistos na aula anterior: o asterisco não seleciona arquivos ocultos, e, se nenhum nome combinar, o padrão é entregue ao comando como está, gerando uma mensagem de arquivo inexistente.

## Exemplo resolvido: organizando uma pasta de projeto

Vamos reunir tudo em um caso completo. A professora Maria coordena a feira de ciências da escola e, ao longo de três meses, foi salvando tudo o que recebia em uma única pasta. O resultado é o que se vê a seguir. Para acompanhar, recrie a situação no seu diretório de treino:

```
$ mkdir ~/treino/feira
$ cd ~/treino/feira
$ touch "Regulamento FINAL.odt" regulamento_v1.odt regulamento_v2.odt
$ touch inscricoes_6ano.ods inscricoes_7ano.ods inscricoes_8ano.ods
$ touch IMG_{2041..2046}.jpg cartaz.png cartaz_rascunho.png
$ touch orcamento.ods "Cópia de orcamento.ods" lista.txt temp.tmp ~lock.tmp
$ ls
 cartaz.png                IMG_2045.jpg          orcamento.ods
 cartaz_rascunho.png       IMG_2046.jpg         'Regulamento FINAL.odt'
'Cópia de orcamento.ods'   inscricoes_6ano.ods   regulamento_v1.odt
 IMG_2041.jpg              inscricoes_7ano.ods   regulamento_v2.odt
 IMG_2042.jpg              inscricoes_8ano.ods   temp.tmp
 IMG_2043.jpg              lista.txt
 IMG_2044.jpg             '~lock.tmp'
```

São dezenove arquivos misturados, com nomes inconsistentes, duplicatas e restos temporários. O objetivo é chegar à estrutura da figura a seguir.

::: figura tipo=arvore | titulo=Estrutura final da pasta do projeto da feira de ciências
feira_ciencias_2026
  documentos  # regulamento e listas
    antigos  # versões anteriores
  inscricoes  # uma planilha por ano
  financeiro  # orçamento
  divulgacao  # cartaz
  fotos  # registros do evento
:::

**Etapa 1 – Cópia de segurança.** Antes de mexer, uma cópia fiel da pasta inteira, feita a partir do diretório pai.

```
$ cd ~/treino
$ cp -a feira feira_backup
$ ls feira_backup | wc -l
19
```

O `wc -l` conta as linhas da saída do `ls`, confirmando que a cópia tem os dezenove arquivos; o comando `wc` será apresentado na próxima aula.

**Etapa 2 – Renomear a pasta e criar a estrutura.** O nome da pasta ganha o ano, e a estrutura é criada de uma vez, com um único `mkdir -p`.

```
$ mv feira feira_ciencias_2026
$ cd feira_ciencias_2026
$ mkdir -p documentos/antigos inscricoes financeiro divulgacao fotos
```

**Etapa 3 – Mover em lote, um tipo por vez.** Cada padrão é conferido com `ls` antes de ser usado com `mv`.

```
$ ls IMG_*.jpg
IMG_2041.jpg  IMG_2042.jpg  IMG_2043.jpg  IMG_2044.jpg  IMG_2045.jpg
IMG_2046.jpg
$ mv IMG_*.jpg fotos
$ mv inscricoes_*.ods inscricoes
$ mv cartaz*.png divulgacao
$ mv orcamento.ods financeiro
```

Repare no segundo comando `mv`: há um diretório chamado `inscricoes` e arquivos cujo nome começa com `inscricoes_`. O sublinhado no padrão garante que só os arquivos sejam selecionados; com `inscricoes*`, o shell incluiria o próprio diretório na lista, e o `mv` reclamaria de tentar mover um diretório para dentro de si mesmo.

**Etapa 4 – Tratar os nomes problemáticos.** O arquivo com espaços e maiúsculas é renomeado, com a ajuda do Tab para escrever o nome antigo. As versões anteriores vão para `antigos`.

```
$ mv Regulamento\ FINAL.odt documentos/regulamento_feira_2026.odt
$ mv regulamento_v?.odt documentos/antigos
$ mv lista.txt documentos/lista_materiais.txt
```

**Etapa 5 – Verificar e eliminar duplicatas e temporários.** Restam três arquivos. Antes de apagar a "cópia" do orçamento, convém ter certeza de que é mesmo uma duplicata; o `ls -l` permite comparar tamanhos e datas. Os temporários são removidos com confirmação. Note o uso de `./` no último: como o til tem significado especial no início de uma palavra, indicar o caminho evita qualquer interpretação indevida.

```
$ ls -l
total 20
-rw-r--r-- 1 maria maria    0 dez  4 11:40 'Cópia de orcamento.ods'
drwxr-xr-x 2 maria maria 4096 dez  4 11:46  divulgacao
...
-rw-r--r-- 1 maria maria    0 dez  4 11:40  temp.tmp
-rw-r--r-- 1 maria maria    0 dez  4 11:40 '~lock.tmp'
$ ls -l "Cópia de orcamento.ods" financeiro/orcamento.ods
$ rm -i "Cópia de orcamento.ods" temp.tmp ./~lock.tmp
```

**Etapa 6 – Criar um atalho e conferir.** Um link simbólico na pasta pessoal dá acesso rápido ao projeto. Por fim, o `tree` (ou `ls -R`) mostra o resultado.

```
$ ln -s ~/treino/feira_ciencias_2026 ~/feira
$ tree
.
├── divulgacao
│   ├── cartaz.png
│   └── cartaz_rascunho.png
├── documentos
│   ├── antigos
│   │   ├── regulamento_v1.odt
│   │   └── regulamento_v2.odt
│   ├── lista_materiais.txt
│   └── regulamento_feira_2026.odt
├── financeiro
│   └── orcamento.ods
├── fotos
│   ├── IMG_2041.jpg
...
```

**Etapa 7 – Decidir o destino da cópia de segurança.** Conferido o resultado, a cópia `feira_backup` pode ser removida. Aqui, sim, usa-se `rm -r`, com caminho explícito e depois de confirmar o diretório atual:

```
$ cd ~/treino
$ pwd
/home/maria/treino
$ rm -rI feira_backup
rm: remover 1 argumento recursivamente? s
```

Em menos de vinte comandos, uma pasta caótica virou uma estrutura organizada. Mais importante que os comandos em si é o método: cópia antes de começar, um tipo de arquivo por vez, padrão conferido antes de cada operação, verificação ao final.

## Erros clássicos e hábitos de segurança

### Os acidentes que todo administrador conhece

Os acidentes com comandos de manipulação repetem-se há décadas, sempre com as mesmas causas. Conhecê-los é a melhor vacina [@nemeth2018 @shotts2019].

**O espaço fora do lugar.** A intenção era apagar os arquivos de cópia de segurança terminados em `.bak`. O que foi digitado:

```
$ rm * .bak
rm: não foi possível remover '.bak': Arquivo ou diretório inexistente
```

Com o espaço, o comando recebeu dois argumentos: `*`, que o shell expandiu para todos os arquivos do diretório, e `.bak`, um arquivo que não existe. A mensagem de erro refere-se apenas ao segundo; o primeiro foi executado, e todos os arquivos do diretório foram apagados. O mesmo tipo de erro ocorre em caminhos: `rm -r ~/projetos /antigos` apaga a pasta `projetos` inteira e tenta apagar um diretório `/antigos` na raiz, quando a intenção era `~/projetos/antigos`.

**A variável vazia.** Em *scripts* e em comandos copiados da internet, é comum o caminho estar guardado em uma variável, como em `rm -rf $PASTA/*`. Se, por um erro de digitação ou de lógica, a variável estiver vazia, o shell a substitui por nada, e o comando se torna `rm -rf /*`: apagar tudo a partir da raiz. Executado por um usuário comum, destrói todos os arquivos pessoais ao alcance da conta; executado como administrador, destrói o sistema. O `rm` do GNU recusa-se, por padrão, a agir recursivamente sobre o diretório raiz escrito como `/`, mas essa proteção não cobre o padrão `/*`, que o shell expande para a lista dos diretórios de primeiro nível antes de o `rm` ser executado [@coreutils_manual]. Você aprenderá a proteger *scripts* contra esse erro no Módulo 8; por ora, a lição é: nunca execute um `rm -rf` que contenha uma variável sem ter certeza do valor dela — e o `echo` serve exatamente para verificar isso.

**O diretório errado.** O comando estava correto, mas foi executado no lugar errado. Quem digita `rm -r *` pensando estar em `~/treino/temporarios` e está, na verdade, em `~/Documentos`, perde os documentos. Por isso insistimos: olhe o *prompt*, execute `pwd`.

**O histórico traiçoeiro.** Recuperar comandos com a seta para cima é ótimo, até o dia em que se pressiona Enter rápido demais sobre um `rm` antigo, em outro diretório. Leia sempre a linha recuperada antes de confirmar.

**A sobrescrita silenciosa.** Como vimos, `cp` e `mv` substituem arquivos de destino sem aviso. Os casos típicos são a troca da ordem entre origem e destino e o uso de `mv` com vários arquivos esquecendo o diretório de destino: em `mv relatorio_a.odt relatorio_b.odt`, se a intenção era mover os dois para uma pasta que faltou digitar, o segundo arquivo é substituído pelo primeiro.

::: exemplo Verificando uma variável antes de apagar
Um tutorial sugere limpar os arquivos temporários de um programa com `rm -rf $DIR_TEMP/*`. Antes de executar, Maria verifica o que o shell fará:

```
$ echo $DIR_TEMP

$ echo rm -rf $DIR_TEMP/*
rm -rf /bin /boot /dev /etc /home /lib /lib64 /media /mnt /opt /proc ...
```

A variável não está definida na sessão dela: o primeiro `echo` imprime uma linha vazia. O segundo `echo`, colocado antes do comando, mostra a linha que seria executada: uma remoção de todos os diretórios da raiz. Colocar `echo` na frente de um comando destrutivo é a forma mais simples de vê-lo "a seco", sem executá-lo.
:::

### Os hábitos que protegem

Nenhuma das regras a seguir é complicada. O que as torna eficazes é serem seguidas sempre, inclusive quando se está com pressa — que é justamente quando os acidentes acontecem.

1. **Saiba onde está.** Antes de alterar ou apagar, leia o *prompt* e, na dúvida, execute `pwd`.
2. **Veja antes de agir.** Liste o diretório com `ls`. Teste todo padrão com curingas usando `ls` ou `echo` antes de entregá-lo a `rm`, `mv` ou `cp`.
3. **Peça confirmação.** Use `-i` em `cp`, `mv` e `rm` sempre que houver risco de sobrescrever ou apagar algo importante, e `-I` nas remoções grandes.
4. **Use `-v` para conferir.** Ver a lista do que foi copiado, movido ou removido revela surpresas na hora, e não na semana seguinte.
5. **Prefira `rmdir` para diretórios vazios** e `rm -r` sem `-f` para os demais.
6. **Use o Tab.** Um caminho completado pelo shell existe e está escrito corretamente.
7. **Copie antes de mexer.** Um `cp -a` do diretório, antes de uma reorganização, custa segundos.
8. **Mova em vez de apagar.** Na dúvida sobre a utilidade de um arquivo, mova-o para um diretório de "a revisar" e apague-o semanas depois.
9. **Mantenha cópias de segurança de verdade.** Nenhum cuidado elimina todos os erros; o que torna um erro reversível é o backup, tema do Módulo 6.
10. **Como administrador, redobre tudo.** Com o *prompt* em `#`, não há barreira de permissão entre um erro de digitação e os arquivos do sistema.

::: saiba Apelidos de proteção e por que não confiar neles
Algumas distribuições e alguns administradores configuram apelidos para que `rm`, `cp` e `mv` sejam sempre executados com `-i`. É uma proteção razoável, mas tem um efeito colateral: quem se acostuma com ela passa a contar com a pergunta e, um dia, diante de uma máquina sem esses apelidos, apaga o que não devia. É mais seguro adquirir o hábito de digitar a opção de proteção quando ela é necessária. Para saber se há um apelido em vigor, use o comando `type`, que você conheceu na segunda aula: `type rm`.
:::

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você vai construir, organizar e desmontar uma estrutura de diretórios, aplicando o método de trabalho seguro. Reserve cerca de uma hora e meia. Trabalhe exclusivamente dentro de `~/treino` e confira o *prompt* antes de cada comando de remoção. Anote, para cada passo, os comandos que usou.

**Passo 1 – Estrutura de um pequeno negócio.** Dentro de `~/treino`, crie, com um único comando `mkdir`, a seguinte estrutura para uma loja fictícia: um diretório `loja` contendo `clientes`, `fornecedores`, `fiscal` e `marketing`; dentro de `fiscal`, um diretório para cada trimestre de 2026 (`2026-T1` a `2026-T4`). Teste a linha com `echo` antes de executar e confira o resultado com `tree loja` ou `ls -R loja`.

**Passo 2 – Arquivos de teste.** Entre em `loja` e crie, com `touch` e chaves: doze notas fiscais com nomes de `nf_2026-01.pdf` a `nf_2026-12.pdf`; cinco fotos de produtos, de `produto_1.jpg` a `produto_5.jpg`; os arquivos `clientes.ods`, `fornecedores.ods`, `logo.png`, `Lista de Preços.ods` e `anotacoes.tmp`.

**Passo 3 – Distribuição em lote.** Mova as notas fiscais para os trimestres corretos (janeiro a março em `T1`, e assim por diante), usando colchetes ou chaves nos padrões. Mova as fotos e o logotipo para `marketing` e as planilhas de clientes e de fornecedores para os respectivos diretórios. Use `-v` em todos os comandos e teste cada padrão antes.

**Passo 4 – Renomeação.** Renomeie `Lista de Preços.ods` para um nome que siga as boas práticas e mova-o para `marketing`. Faça isso em um único comando.

**Passo 5 – Cópia fiel e cópia de atualização.** Volte para `~/treino` e faça uma cópia de `loja` chamada `loja_backup`, com `cp -a`. Compare as datas dos arquivos nas duas pastas com `ls -l`. Em seguida, crie um arquivo novo em `loja/clientes` e execute `cp -ruv loja/. loja_backup`. Quantos arquivos foram copiados desta vez? Explique o papel da opção `-u`.

**Passo 6 – Sobrescrita controlada.** Crie dois arquivos, `tabela_a.ods` e `tabela_b.ods`. Execute `cp -i tabela_a.ods tabela_b.ods` e responda `n`. Repita com `mv -n tabela_a.ods tabela_b.ods` e verifique, com `ls`, se algo mudou. Explique a diferença de comportamento entre `-i` e `-n`.

**Passo 7 – Links.** Crie, em `~/treino`, um link simbólico chamado `fiscal_atual` que aponte para o diretório do quarto trimestre, usando caminho absoluto, e um link físico de `loja/clientes/clientes.ods` chamado `clientes_link.ods`. Execute `ls -li` e identifique, na saída, o tipo, o inode e o contador de links de cada um. Renomeie o diretório `2026-T4` para `2026-T4-fechado` e verifique o que aconteceu com o link simbólico. Depois, desfaça a renomeação.

**Passo 8 – Remoção cuidadosa.** Remova o arquivo `anotacoes.tmp` com `rm -i`. Tente remover o diretório `loja/fornecedores` com `rmdir` e observe a mensagem. Esvazie-o, movendo a planilha para outro diretório, e tente de novo. Remova os dois links criados no passo anterior e confirme que os destinos continuam existindo.

**Passo 9 – Simulação de acidente.** Crie o diretório `~/treino/acidente`, entre nele e crie dez arquivos quaisquer, três deles terminados em `.bak`. Execute `echo rm * .bak` (com o `echo` na frente e com o espaço indevido) e analise a linha exibida. Explique, por escrito, o que teria acontecido sem o `echo`. Depois execute a versão correta, `rm -i *.bak`.

**Passo 10 – Limpeza final.** Volte ao seu diretório pessoal, confirme com `pwd` e remova o diretório de treino com `rm -rI ~/treino`, a menos que queira conservá-lo para as atividades da próxima aula. Se tiver criado links na sua pasta pessoal durante a aula, como `~/feira` ou `~/mes_atual`, remova-os também.

### Exercícios de fixação

**Questão 1.** O comando `mkdir relatorios/2026/dezembro` falhou com a mensagem "Arquivo ou diretório inexistente". Explique a causa e indique a opção que resolve o problema.

**Questão 2.** Maria executou `cp -r projeto projeto_copia` duas vezes seguidas. Descreva o resultado de cada execução e explique por que são diferentes.

**Questão 3.** Qual opção do comando `cp` é a mais indicada para fazer uma cópia de um diretório que preserve as datas de modificação, as permissões e os links simbólicos?
a) `-i`
b) `-u`
c) `-a`
d) `-n`
e) `-v`

**Questão 4.** Explique por que, no Linux, o mesmo comando (`mv`) serve para mover e para renomear arquivos. Relacione a resposta ao conceito de inode.

**Questão 5.** Sobre o comando `rm`, é correto afirmar que:
a) envia os arquivos para a lixeira do ambiente gráfico.
b) pede confirmação antes de apagar cada arquivo, por padrão.
c) remove diretórios vazios, mas não arquivos.
d) com a opção `-r`, remove um diretório e todo o seu conteúdo.
e) pode ser desfeito com o atalho Ctrl+Z.

**Questão 6.** Um arquivo `contrato.odt` tem um link físico `contrato_hl.odt` e um link simbólico `contrato_sl.odt`. O que acontece com cada link se o nome `contrato.odt` for removido com `rm`? Justifique.

**Questão 7.** Um usuário pretendia apagar os arquivos temporários de um diretório e digitou `rm * .tmp`. Explique o que o shell fez com essa linha e qual foi o resultado. Que procedimento teria evitado o problema?

**Questão 8.** Liste cinco hábitos de segurança para o uso de `cp`, `mv` e `rm` e explique, em uma frase cada, que tipo de acidente cada um previne.

### Pesquisa complementar orientada

1. No Manual do GNU Coreutils, localize a seção sobre o comando `rm` e leia a descrição das opções `--preserve-root` e `--one-file-system`. Escreva um texto de dez a quinze linhas explicando o que cada uma faz, contra que tipo de acidente protege e quais são os seus limites.
2. No mesmo manual, localize a seção sobre o comando `cp` e identifique o que exatamente a opção `-a` reúne. Produza um quadro comparando `cp -r`, `cp -rp` e `cp -a` quanto ao tratamento de datas, de permissões e de links simbólicos, e confirme as suas conclusões com um teste prático no diretório de treino.
3. Na documentação oficial do ambiente de desktop que você utiliza (por exemplo, a ajuda do GNOME), procure as orientações sobre exclusão de arquivos e uso da lixeira. Registre como restaurar um arquivo, como esvaziar a lixeira e como excluir definitivamente um item, e compare esses comportamentos com o do comando `rm`.

## Resumo da aula

Nesta aula você passou da observação à ação. Aprendeu a criar diretórios com `mkdir`, inclusive estruturas inteiras com `-p` e chaves, e arquivos vazios com `touch`. Aprendeu a copiar com `cp`, a mover e a renomear com `mv`, e viu que, em ambos, o último argumento é o destino e que arquivos existentes são sobrescritos sem aviso, a menos que se usem as opções de proteção.

Conheceu o `rm`, que apaga sem lixeira e sem volta, as opções que pedem confirmação e os riscos da combinação de `-r` com `-f`, além do `rmdir`, que só remove diretórios vazios. Com o `ln`, criou links físicos, que são nomes adicionais para o mesmo inode, e links simbólicos, que guardam o caminho de um destino.

Por fim, aplicou tudo em operações em lote e em um exemplo completo de organização de uma pasta de projeto, e estudou os acidentes clássicos e os hábitos que os previnem. Os pontos-chave são:

- `mkdir -p` cria os diretórios intermediários; com chaves, cria estruturas completas em uma linha.
- `touch` cria arquivos vazios ou atualiza as datas de arquivos existentes, sem alterar o conteúdo.
- Em `cp` e `mv`, o último argumento é o destino; se for um diretório existente, as origens vão para dentro dele.
- `cp -r` copia diretórios; `cp -a` faz a cópia fiel, preservando atributos; `-i` pergunta, `-n` não sobrescreve, `-u` só atualiza, `-v` informa.
- `mv` move e renomeia; não precisa de `-r` e é instantâneo dentro do mesmo sistema de arquivos.
- `rm` não usa lixeira; `-i` e `-I` pedem confirmação; `-r` remove diretórios com o conteúdo; `-f` suprime perguntas.
- `rmdir` só remove diretórios vazios e, por isso, é a forma segura de fazê-lo.
- `ln` cria links físicos; `ln -s` cria links simbólicos, que quebram se o destino for removido.
- Um espaço indevido ou uma variável vazia transformam um `rm` inofensivo em um desastre; teste com `echo` e `ls`.
- Método seguro: saber onde está, ver antes de agir, pedir confirmação, copiar antes de mexer e manter backups.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de empresas são inventados.*

A Gráfica Rápida Ipê é uma microempresa de Campo Grande, em Mato Grosso do Sul, com quatro pessoas. Os arquivos de arte dos clientes — cartões de visita, banners, convites — ficam em um computador com Linux que funciona como servidor de arquivos, organizado pelo dono, Edmilson, em uma estrutura simples: um diretório `clientes`, com uma pasta por cliente, e um diretório `modelos`, com as artes-base. Toda sexta-feira, a pasta `clientes` é copiada para um HD externo.

Rafael, o designer mais novo da equipe, havia feito um curso de Linux e passou a cuidar da organização do servidor pelo terminal, o que agilizou bastante o trabalho. Numa quinta-feira de dezembro, véspera da entrega de um grande pedido de calendários, ele decidiu fazer uma limpeza: os programas de edição deixavam, em cada pasta de cliente, arquivos de recuperação automática terminados em `.autosave`, e havia centenas deles.

Com pressa, Rafael entrou no diretório `clientes` e digitou um comando para apagar recursivamente esses arquivos. Na digitação, deixou escapar um espaço entre o asterisco e a extensão, e usou as opções `-r` e `-f` juntas, como via em tutoriais. O *prompt* voltou em dois segundos, sem nenhuma mensagem. Quando listou o diretório para conferir, estava vazio. As pastas de todos os clientes tinham desaparecido.

Rafael teve o mérito de não piorar a situação. Não tentou "consertar" com outros comandos, não gravou mais nada no disco e chamou Edmilson imediatamente. Juntos, avaliaram o prejuízo. O HD externo tinha a cópia da sexta-feira anterior: seis dias de trabalho estavam fora dela, incluindo a arte final dos calendários. Parte desse material pôde ser reconstituída: os arquivos enviados aos clientes para aprovação estavam nos e-mails; a designer Cláudia tinha, no próprio computador, cópias de dois trabalhos; e o cliente dos calendários havia recebido uma prova em PDF, a partir da qual a arte foi refeita em uma noite de trabalho. Três pedidos menores tiveram de ser recomeçados do zero, com pedidos de desculpas e prazos renegociados.

Na segunda-feira, a equipe se reuniu para entender o que tinha acontecido, e não para procurar culpados. Reconstituíram o comando pelo histórico do shell e identificaram uma cadeia de falhas, e não uma só. O espaço indevido transformou "os arquivos terminados em .autosave" em "todos os itens do diretório, e mais um arquivo de nome .autosave". A opção `-f`, desnecessária, eliminou a única chance de o comando parar para perguntar. O padrão não havia sido testado antes. Não havia cópia do dia. E a limpeza, que não tinha urgência nenhuma, foi feita na véspera de uma entrega importante.

Decidiram mudar algumas coisas. A cópia para o HD externo passou a ser diária, e uma segunda cópia semanal passou a ser guardada na casa de Edmilson. Rafael escreveu, para uso de todos, um procedimento de limpeza: listar os arquivos com o padrão; conferir a lista; só então remover, com confirmação. Os arquivos temporários passaram a ser movidos para um diretório `a_remover`, esvaziado no fim de cada mês. E ficou combinado que nenhuma manutenção seria feita em véspera de entrega.

**Questões para reflexão**

1. Reconstitua, com as suas palavras, o que o shell fez com o comando digitado por Rafael. Por que a ausência de mensagens não significava que tudo havia corrido bem?
2. O texto afirma que houve "uma cadeia de falhas, e não uma só". Identifique cada elo dessa cadeia e indique qual hábito de segurança teria rompido cada um.
3. Por que foi importante que Rafael parasse de usar o disco e pedisse ajuda imediatamente, em vez de tentar resolver sozinho?
4. Avalie as medidas adotadas pela gráfica depois do incidente. Quais atacam a causa do erro e quais reduzem as consequências de um erro futuro? Por que os dois tipos são necessários?
5. A equipe optou por analisar o incidente sem buscar culpados. Que vantagens essa postura traz para a segurança dos dados em uma pequena empresa?
