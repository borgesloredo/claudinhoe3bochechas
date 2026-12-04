# Redirecionamentos, pipes e filtros de texto

## Objetivos de aprendizagem

- Explicar os conceitos de entrada padrão, saída padrão e saída de erro e os seus números (0, 1 e 2).
- Redirecionar entradas, saídas e erros com `>`, `>>`, `<`, `2>`, `2>&1` e `&>`, e descartar saídas com `/dev/null`.
- Encadear comandos com *pipes* e com o comando `tee`, relacionando essa técnica à filosofia Unix de ferramentas pequenas.
- Utilizar os filtros `sort`, `uniq`, `cut`, `tr`, `wc`, `head`, `tail` e `grep` em *pipelines*, além do uso básico de `sed`, `awk` e `xargs`.
- Empregar a substituição de comando `$(...)` e os operadores de encadeamento `;`, `&&` e `||`.
- Construir um *pipeline* passo a passo para analisar dados reais e depurá-lo quando o resultado não for o esperado.

## Introdução

Ao longo deste módulo, alguns símbolos apareceram nos exemplos acompanhados da promessa "isso será explicado na Aula 5": o sinal `>` que gravou as somas de verificação em um arquivo, a barra vertical que ligou o `du` ao `sort`, o `tee` que criou um arquivo em `/etc/skel`, o `$(date +%F)` que pôs a data no nome de um pacote. Chegou a hora de pagar essas promessas. Esta aula trata das maneiras de **ligar** os comandos entre si e aos arquivos, e é ela que transforma a coleção de comandos isolados que você aprendeu em uma verdadeira linguagem.

A ideia central é simples e tem mais de cinquenta anos. Em vez de programas enormes que fazem de tudo, o Unix aposta em programas pequenos, que fazem bem uma única coisa: um ordena linhas, outro conta, outro recorta colunas, outro seleciona linhas que contenham certo texto. Sozinhos, parecem modestos. Encadeados, de modo que a saída de um se torne a entrada do seguinte, resolvem em uma linha problemas que exigiriam uma planilha, um programa escrito sob medida ou uma tarde de trabalho manual.

Pense em situações concretas. A secretaria de uma escola tem a lista de alunos exportada do sistema acadêmico em um arquivo CSV e quer saber quantos alunos há em cada turma. O técnico de um escritório precisa descobrir, em um arquivo de *log* com milhares de linhas, de quais endereços partiram tentativas de acesso malsucedidas. Você mesmo quer saber quais pastas ocupam mais espaço no seu diretório pessoal. Todos esses problemas têm a mesma forma: há um texto, e queremos selecionar, recortar, ordenar e contar pedaços dele.

Vamos por etapas. Primeiro, os três canais de comunicação que todo programa tem. Depois, como desviar esses canais para arquivos. Em seguida, como ligar um programa a outro. Por fim, a caixa de ferramentas dos filtros e o método para combiná-los sem se perder. Digite tudo: esta é a aula mais "mão na massa" do módulo.

## Entrada, saída e erro: os três fluxos padrão

Todo programa executado no terminal nasce com três canais de comunicação abertos, chamados **fluxos padrão** [@posix2018]:

- a **entrada padrão** (*standard input*, ou `stdin`), de onde o programa lê dados; por padrão, é o teclado;
- a **saída padrão** (*standard output*, ou `stdout`), onde o programa escreve os seus resultados; por padrão, é a tela do terminal;
- a **saída de erro padrão** (*standard error*, ou `stderr`), onde o programa escreve mensagens de erro e avisos; por padrão, também é a tela.

Internamente, o sistema identifica cada arquivo ou canal aberto por um programa com um número, o **descritor de arquivo**. Os três fluxos padrão têm números fixos: **0** para a entrada, **1** para a saída e **2** para o erro. Esses números aparecerão na sintaxe dos redirecionamentos, e por isso vale memorizá-los. A figura a seguir resume os três fluxos.

::: figura tipo=comparativo | titulo=Os três fluxos padrão de um programa
Entrada padrão (stdin) | descritor 0; de onde o programa lê; por padrão, o teclado; redirecionada com o sinal de menor
Saída padrão (stdout) | descritor 1; resultados normais; por padrão, a tela; redirecionada com o sinal de maior
Erro padrão (stderr) | descritor 2; mensagens de erro e avisos; por padrão, a tela; redirecionado com 2 e o sinal de maior
:::

Por que existem **duas** saídas, se ambas aparecem na tela? Porque resultados e erros são coisas de natureza diferente, e misturá-los traria problemas. Veja um comando que produz as duas coisas ao mesmo tempo:

```
$ ls /etc/hostname /etc/nada
ls: não foi possível acessar '/etc/nada': Arquivo ou diretório inexistente
/etc/hostname
```

Na tela, as duas linhas parecem iguais, mas a primeira saiu pelo canal de erro e a segunda, pelo canal de saída. Graças à separação, podemos gravar os resultados em um arquivo e continuar vendo os erros na tela; ou guardar os erros para análise e descartar o resto; ou enviar apenas os resultados para o próximo programa de uma cadeia, sem que mensagens de erro contaminem os dados [@shotts2019].

Um detalhe sobre a entrada: muitos comandos que você já conhece, quando executados sem indicar um arquivo, leem da entrada padrão. Experimente digitar `sort` sozinho e pressionar Enter: o cursor fica parado, esperando. Digite algumas palavras, uma por linha, e encerre com **Ctrl+D** (que sinaliza "fim da entrada", como visto no Módulo 5). O `sort` então devolve as palavras ordenadas. Esse comportamento, que parece apenas uma curiosidade, é o que permite encaixar os comandos uns nos outros.

O princípio de tratar teclado, tela, arquivos e dispositivos de maneira uniforme, como fluxos de bytes, é uma das marcas do desenho do Unix, e é o que torna o redirecionamento possível sem que os programas precisem saber de onde vêm ou para onde vão os dados [@tanenbaum2016].

## Redirecionando a saída e os erros

Redirecionar é dizer ao *shell*: "ligue este canal a um arquivo, em vez de ligá-lo à tela ou ao teclado". Quem faz a ligação é o *shell*, antes de iniciar o programa; o programa em si nem fica sabendo [@bash_manual].

### `>`: gravar a saída em um arquivo

O sinal de maior envia a saída padrão para um arquivo:

```
$ ls -l /etc > lista-etc.txt
$ head -n 3 lista-etc.txt
total 1104
-rw-r--r-- 1 root root    3040 mai 25  2025 adduser.conf
drwxr-xr-x 2 root root    4096 nov 28 10:02 alternatives
```

Nada apareceu na tela depois do primeiro comando: tudo o que o `ls` escreveria foi para o arquivo. Se o arquivo não existir, é criado; **se existir, é esvaziado e sobrescrito, sem aviso**.

::: atencao O sinal de maior apaga o conteúdo anterior
O *shell* esvazia o arquivo de destino **antes** de executar o comando. Duas consequências práticas. Primeira: um `>` apontado para o arquivo errado destrói o conteúdo dele, mesmo que o comando falhe em seguida. Segunda: nunca use o mesmo arquivo como entrada e como destino. Em `sort nomes.txt > nomes.txt`, o *shell* esvazia `nomes.txt` e só depois o `sort` tenta lê-lo, encontrando-o vazio; o resultado é a perda da lista. Grave em um arquivo novo e depois renomeie, ou use a opção própria do comando, como `sort -o nomes.txt nomes.txt`.
:::

Para se proteger de sobrescritas acidentais, o Bash oferece a opção `noclobber`: depois de `set -o noclobber`, o *shell* recusa-se a sobrescrever um arquivo existente com `>`. Quando a sobrescrita for intencional, usa-se o operador `>|`. A proteção é desligada com `set +o noclobber`.

### `>>`: acrescentar ao final

Dois sinais de maior acrescentam a saída **ao final** do arquivo, preservando o que já estava lá:

```
$ echo "Backup iniciado em $(date)" >> diario.log
$ echo "Backup concluído" >> diario.log
$ cat diario.log
Backup iniciado em sex 04 dez 2026 18:30:02 -03
Backup concluído
```

É o operador dos registros que crescem com o tempo: diários de execução, anotações, listas. Um uso clássico é acrescentar uma linha a um arquivo de configuração pessoal, como `echo "alias ll='ls -lh'" >> ~/.bashrc`. Cuidado apenas para não digitar um único `>` por engano, o que substituiria o arquivo inteiro por uma linha.

### `2>`: redirecionar os erros

Como o canal de erro tem o número 2, escreve-se `2>` para desviá-lo:

```
$ ls /etc/hostname /etc/nada > saida.txt 2> erros.txt
$ cat saida.txt
/etc/hostname
$ cat erros.txt
ls: não foi possível acessar '/etc/nada': Arquivo ou diretório inexistente
```

Cada canal foi para um arquivo. A forma `>` é, na verdade, uma abreviação de `1>`. Também existe `2>>`, que acrescenta os erros ao final de um arquivo. Entre o número e o sinal não pode haver espaço: `2 > erros.txt` seria interpretado como o argumento `2` seguido de um redirecionamento da saída comum.

### `/dev/null`: o destino de quem não interessa

O arquivo especial `/dev/null`, que você viu de passagem ao estudar o diretório `/dev` no Módulo 5, aceita qualquer coisa que se escreva nele e simplesmente a descarta. É usado para silenciar saídas indesejadas. O exemplo clássico é o `find` executado por um usuário comum, que se queixa de cada diretório em que não pode entrar:

```
$ find / -name "hosts" 2> /dev/null
/etc/hosts
/usr/share/doc/avahi-daemon/examples/hosts
```

Sem o `2> /dev/null`, as duas linhas úteis ficariam perdidas entre centenas de mensagens de "Permissão negada". Descartar os erros é legítimo quando você sabe quais são e por que não interessam; fazê-lo por hábito, para "limpar a tela", esconde justamente as mensagens que explicariam um problema.

### `2>&1` e `&>`: juntar saída e erro

Às vezes queremos tudo no mesmo arquivo, resultados e erros, na ordem em que ocorreram, por exemplo, para guardar o registro completo de uma operação demorada. A forma tradicional é:

```
$ rsync -av ~/Documentos/ /media/maria/BACKUP/Documentos/ > copia.log 2>&1
```

Leia `2>&1` como "envie o canal 2 para o mesmo lugar em que o canal 1 está apontando agora". O `&` antes do 1 indica que se trata de um descritor, e não de um arquivo chamado `1`. A **ordem importa**: os redirecionamentos são processados da esquerda para a direita. Em `> copia.log 2>&1`, primeiro a saída vai para o arquivo; depois o erro é mandado "para onde a saída está", isto é, o arquivo. Na ordem inversa, `2>&1 > copia.log`, o erro seria ligado ao destino da saída naquele momento, a tela, e só depois a saída iria para o arquivo: os erros continuariam aparecendo na tela.

O Bash oferece uma abreviação que evita essa armadilha: `&>` (e `&>>` para acrescentar).

```
$ rsync -av ~/Documentos/ /media/maria/BACKUP/Documentos/ &> copia.log
```

A forma abreviada é própria do Bash e de alguns outros *shells*; em *scripts* que precisam funcionar em qualquer *shell* do padrão POSIX, usa-se a forma tradicional [@bash_manual]. Para silenciar completamente um comando, combina-se com o `/dev/null`: `comando > /dev/null 2>&1`.

O quadro a seguir resume os operadores de redirecionamento de saída.

::: quadro titulo=Operadores de redirecionamento de saída e de erro | fonte=@bash_manual
| Operador | Efeito |
|---|---|
| `> arq` | grava a saída padrão em arq, sobrescrevendo |
| `>> arq` | acrescenta a saída padrão ao final de arq |
| `2> arq` | grava a saída de erro em arq |
| `2>> arq` | acrescenta a saída de erro ao final de arq |
| `> arq 2>&1` | grava saída e erro no mesmo arquivo |
| `&> arq` | forma abreviada do Bash para saída e erro juntos |
| `2> /dev/null` | descarta as mensagens de erro |
:::

::: exemplo Por que "sudo echo" não grava em /etc
Maria quer acrescentar uma linha ao `/etc/hosts` e tenta:

```
$ sudo echo "192.168.0.10 nas-escritorio" >> /etc/hosts
bash: /etc/hosts: Permissão negada
```

O erro surpreende, pois o comando tem `sudo`. A explicação está em quem faz o redirecionamento: o *shell* de Maria, com os privilégios de Maria, tenta abrir `/etc/hosts` para escrita **antes** de executar o `sudo`. O `sudo` eleva apenas o `echo`, que não precisa de privilégio algum. A solução é entregar a gravação a um programa que rode com privilégio, o `tee`, que veremos adiante:

```
$ echo "192.168.0.10 nas-escritorio" | sudo tee -a /etc/hosts
```

Para edições desse tipo, lembre-se também do `sudoedit`, estudado na aula anterior.
:::

## Redirecionando a entrada

### `<`: ler de um arquivo

O sinal de menor liga a entrada padrão de um comando a um arquivo:

```
$ wc -l < /etc/passwd
38
$ wc -l /etc/passwd
38 /etc/passwd
```

Os dois comandos contam as linhas, com uma diferença reveladora: no segundo, o `wc` recebeu o nome do arquivo como argumento e o exibe ao lado do número; no primeiro, o `wc` não sabe de que arquivo se trata, pois apenas recebeu dados pela entrada padrão, e mostra só o número. Como a maioria dos filtros aceita nomes de arquivo como argumento, o `<` é menos usado que o `>`, mas é indispensável para programas que só leem da entrada padrão, como o `tr`, que veremos adiante.

Entrada e saída podem ser redirecionadas no mesmo comando:

```
$ sort < nomes.txt > nomes-ordenados.txt
```

### Texto embutido: o *here-document*

Uma variação útil permite fornecer várias linhas de entrada diretamente no terminal ou em um *script*. Escreve-se `<<` seguido de uma palavra delimitadora; o *shell* lê as linhas seguintes até encontrar a palavra sozinha em uma linha [@newham2005]:

```
$ cat > lembrete.txt << EOF
Reunião de equipe: segunda-feira, 9h
Levar o relatório de backups
EOF
$ cat lembrete.txt
Reunião de equipe: segunda-feira, 9h
Levar o relatório de backups
```

O `cat` leu as duas linhas pela entrada padrão e as escreveu na saída, redirecionada para o arquivo. É uma maneira rápida de criar pequenos arquivos sem abrir um editor, muito usada em *scripts* de instalação.

## *Pipes*: ligando um comando ao outro

### A barra vertical

O *pipe* (cano, tubo), escrito com a barra vertical `|`, liga a **saída padrão** de um comando diretamente à **entrada padrão** do seguinte. Você já usou a forma mais simples no Módulo 5, ao paginar uma listagem longa:

```
$ ls -l /etc | less
```

Sem o *pipe*, seria preciso gravar a listagem em um arquivo temporário, abrir o arquivo com o `less` e depois apagá-lo. O *pipe* dispensa o intermediário. Os comandos podem ser encadeados à vontade; uma cadeia assim chama-se *pipeline*:

```
$ ls /etc | grep conf | wc -l
47
```

Da esquerda para a direita: o `ls` lista os nomes do `/etc`; o `grep` deixa passar apenas as linhas que contêm `conf`; o `wc -l` conta as linhas que sobraram. O resultado, que varia de sistema para sistema, é a quantidade de itens do `/etc` com `conf` no nome. Nenhum dos três programas foi feito para responder a essa pergunta; a combinação, sim.

Três fatos sobre os *pipes* evitam muita confusão:

- **Só a saída padrão atravessa o cano.** As mensagens de erro continuam indo para a tela, o que em geral é o desejado. Para enviar também os erros, usa-se `2>&1` antes da barra ou a abreviação `|&` do Bash.
- **Os comandos rodam ao mesmo tempo.** O *shell* inicia todos os programas do *pipeline* e os dados fluem entre eles à medida que são produzidos; não se espera o primeiro terminar para começar o segundo [@ward2021].
- ***Pipe* liga programa a programa; redirecionamento liga programa a arquivo.** Um engano comum de iniciante é escrever `ls > less`, que não pagina nada: cria um arquivo chamado `less` no diretório atual.

A figura a seguir representa o percurso dos dados em um *pipeline* de três estágios.

::: figura tipo=fluxo | titulo=Percurso dos dados em um pipeline de três comandos
ls /etc: produz a lista de nomes e a escreve na saída padrão
Primeiro pipe: a saída do ls torna-se a entrada do grep
grep conf: lê as linhas, deixa passar só as que contêm o texto procurado
Segundo pipe: a saída do grep torna-se a entrada do wc
wc -l: conta as linhas recebidas e escreve o total na tela
:::

### A filosofia Unix das ferramentas pequenas

O *pipe* não é só um recurso técnico: é a expressão de uma maneira de projetar programas que ficou conhecida como **filosofia Unix**. Ela costuma ser resumida em três orientações: escreva programas que façam uma única coisa e a façam bem; escreva programas que trabalhem em conjunto; e escreva programas que manipulem fluxos de texto, porque o texto é uma interface universal [@nemeth2018].

Um programa que segue essas orientações é chamado de **filtro**: lê texto pela entrada padrão, transforma-o de algum modo e escreve o resultado na saída padrão. Por não saber (nem precisar saber) de onde vêm os dados e para onde vão, um filtro pode ser encaixado em qualquer ponto de qualquer *pipeline*. É o mesmo raciocínio das peças de montar: o valor não está em cada peça, mas no encaixe padronizado.

Essa filosofia explica por que os comandos do Linux parecem, à primeira vista, tão espartanos: quando dão certo, não dizem nada; a saída vem sem títulos, molduras ou totais decorativos. Esse silêncio e essa sobriedade são deliberados: tudo o que um programa imprime pode virar entrada de outro, e enfeites atrapalhariam.

### `tee`: ver e gravar ao mesmo tempo

Às vezes queremos gravar a saída em um arquivo **e** vê-la na tela, ou gravá-la e ainda passá-la adiante no *pipeline*. O `tee`, cujo nome vem da conexão em "T" dos encanamentos, faz exatamente isso: copia a entrada padrão para um ou mais arquivos e também para a saída padrão [@coreutils_manual].

```
$ df -h | tee espaco.txt
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/nvme0n1p2  234G   86G  137G  39% /
...
$ ls /etc | tee lista.txt | wc -l
218
```

No primeiro comando, a tabela aparece na tela e fica gravada em `espaco.txt`. No segundo, a lista completa é gravada em `lista.txt` e segue para o `wc`, que mostra a contagem. Com a opção `-a`, o `tee` acrescenta ao final do arquivo, em vez de sobrescrevê-lo.

O `tee` é também a solução para o problema do exemplo anterior: como ele é um programa, pode ser executado com `sudo` e gravar onde o seu *shell* não pode. Quando não se quer ver o eco na tela, descarta-se a saída:

```
$ echo "192.168.0.10 nas-escritorio" | sudo tee -a /etc/hosts > /dev/null
```

Foi esse o recurso usado na atividade prática da Aula 1, ao criar o arquivo de boas-vindas em `/etc/skel`.

## Filtros de texto essenciais

Vamos à caixa de ferramentas. Para os exemplos, use o arquivo abaixo, `alunos.csv`, com dados fictícios de uma turma de curso livre. O formato CSV (*comma-separated values*) guarda uma tabela em texto puro, com um registro por linha e os campos separados por um delimitador; no Brasil, é comum que o delimitador seja o ponto e vírgula, pois é assim que as planilhas configuradas em português costumam exportar. Crie o arquivo com um dos editores da aula anterior.

```
$ cat alunos.csv
matricula;nome;turma;cidade;pontos
2026001;Ana Beatriz Souza;A;Recife;85
2026002;Bruno Carvalho;B;Olinda;62
2026003;Carla Menezes;A;Recife;91
2026004;Diego Fernandes;C;Jaboatão;48
2026005;Eduarda Lima;B;Recife;77
2026006;Felipe Araújo;A;Olinda;70
2026007;Gabriela Pinto;C;Recife;95
2026008;Henrique Dias;B;Paulista;55
2026009;Isabela Rocha;A;Recife;88
2026010;João Pedro Alves;C;Olinda;73
2026011;Karina Duarte;B;Recife;66
2026012;Lucas Teixeira;A;Paulista;59
```

A primeira linha é o cabeçalho, com os nomes dos campos; as outras doze são os registros.

### `head`, `tail` e `wc`: velhos conhecidos em novo papel

Você estudou esses três comandos no Módulo 5, aplicados a arquivos. Em *pipelines*, eles ganham funções novas: o `head` limita a quantidade de resultados, o `tail` pega os últimos ou pula o início, e o `wc -l` conta o que chegou ao fim da cadeia.

```
$ tail -n +2 alunos.csv | head -n 3
2026001;Ana Beatriz Souza;A;Recife;85
2026002;Bruno Carvalho;B;Olinda;62
2026003;Carla Menezes;A;Recife;91
$ tail -n +2 alunos.csv | wc -l
12
```

A forma `tail -n +2` significa "a partir da linha 2": é a maneira usual de **descartar o cabeçalho** antes de processar os dados. Guarde-a, pois será usada em quase todos os exemplos a seguir.

### `cut`: recortar colunas

O `cut` extrai partes de cada linha. No uso mais comum, indica-se o delimitador com `-d` e os campos desejados com `-f` [@coreutils_manual]:

```
$ cut -d';' -f2 alunos.csv | head -n 4
nome
Ana Beatriz Souza
Bruno Carvalho
Carla Menezes
$ cut -d';' -f2,5 alunos.csv | head -n 3
nome;pontos
Ana Beatriz Souza;85
Bruno Carvalho;62
```

O delimitador vai entre aspas simples porque o ponto e vírgula tem significado especial para o *shell*, como veremos no fim da aula. Em `-f`, vírgulas separam campos (`-f2,5`) e hífens indicam intervalos (`-f2-4`, ou `-f3-` para "do terceiro em diante"). O mesmo comando serve para o `/etc/passwd`, da Aula 1, cujo delimitador são os dois-pontos:

```
$ cut -d: -f1,7 /etc/passwd | tail -n 2
maria:/bin/bash
joao:/bin/bash
```

Com `-c`, o `cut` recorta por posição de caractere: `cut -c1-4` devolve os quatro primeiros caracteres de cada linha. Uma limitação a conhecer: o delimitador do `cut` é um único caractere, e ele não trata vários espaços seguidos como um só; para saídas alinhadas com espaços, como a do `ls -l`, o `awk`, visto adiante, é mais adequado.

### `sort`: ordenar

O `sort` ordena as linhas. Sem opções, a ordem é alfabética, considerando a linha inteira:

```
$ tail -n +2 alunos.csv | cut -d';' -f4 | sort
Jaboatão
Olinda
Olinda
Olinda
Paulista
Paulista
Recife
...
```

As opções mais importantes:

- `-n` ordena **numericamente**. Sem ela, a comparação é feita caractere a caractere, e `100` vem antes de `20`, porque `1` vem antes de `2`;
- `-r` inverte a ordem;
- `-t` define o delimitador de campos e `-k` indica o campo que serve de chave;
- `-u` elimina linhas repetidas;
- `-h` entende tamanhos com sufixos, como `2K` e `1G`, e é a companheira do `du -h`.

Para listar os alunos da maior para a menor pontuação, ordena-se pelo quinto campo, numericamente e em ordem inversa:

```
$ tail -n +2 alunos.csv | sort -t';' -k5 -nr | head -n 3
2026007;Gabriela Pinto;C;Recife;95
2026003;Carla Menezes;A;Recife;91
2026009;Isabela Rocha;A;Recife;88
```

Em três comandos, o pódio da turma. A ordem alfabética do `sort` segue as regras do idioma configurado no sistema, de modo que letras acentuadas e maiúsculas são tratadas como se espera em português.

### `uniq`: eliminar e contar repetições

O `uniq` remove linhas repetidas **consecutivas**. Essa palavra é essencial: o `uniq` compara cada linha apenas com a anterior. Por isso, ele quase sempre vem depois de um `sort`, que agrupa as linhas iguais.

```
$ tail -n +2 alunos.csv | cut -d';' -f4 | sort | uniq
Jaboatão
Olinda
Paulista
Recife
```

A opção mais valiosa é `-c`, que prefixa cada linha com o número de ocorrências. Combinada com um segundo `sort`, numérico e invertido, produz o padrão mais útil de toda a aula, a **contagem de ocorrências em ordem decrescente**:

```
$ tail -n +2 alunos.csv | cut -d';' -f4 | sort | uniq -c | sort -nr
      6 Recife
      3 Olinda
      2 Paulista
      1 Jaboatão
```

Leia a cadeia estágio por estágio: descartar o cabeçalho; recortar a coluna da cidade; ordenar, para juntar as iguais; contar cada grupo; ordenar pela contagem, da maior para a menor. Memorize a sequência `sort | uniq -c | sort -nr`: ela responde a qualquer pergunta do tipo "quantas vezes cada coisa aparece?", seja a coisa uma cidade, um endereço de rede em um *log* ou uma palavra em um texto [@shotts2019]. Outras opções: `uniq -d` mostra apenas as linhas que se repetem, útil para caçar duplicatas, e `uniq -u`, apenas as que não se repetem.

::: atencao uniq sem sort quase sempre é erro
Se as linhas iguais não estiverem juntas, o `uniq` não as reconhece como repetidas. Aplicado diretamente à coluna de cidades, sem ordenar, ele deixaria passar "Recife" várias vezes, porque entre uma ocorrência e outra há linhas diferentes. Quando a contagem de um `uniq -c` parecer estranha, com o mesmo item aparecendo em mais de uma linha, o diagnóstico é sempre o mesmo: faltou o `sort` antes.
:::

### `tr`: traduzir e apagar caracteres

O `tr` (*translate*) troca ou elimina caracteres. Ele só lê da entrada padrão: não aceita nome de arquivo, o que faz dele um filtro puro, sempre usado com *pipe* ou com `<`.

```
$ echo "relatorio final" | tr 'a-z' 'A-Z'
RELATORIO FINAL
$ tr ';' ',' < alunos.csv | head -n 2
matricula,nome,turma,cidade,pontos
2026001,Ana Beatriz Souza,A,Recife,85
$ echo "telefone: (81) 5550-0199" | tr -d '()-'
telefone: 81 55500199
$ echo "muitos     espaços    aqui" | tr -s ' '
muitos espaços aqui
```

Na ordem: converter minúsculas em maiúsculas; trocar o delimitador de ponto e vírgula por vírgula; apagar (`-d`) os caracteres listados; e espremer (`-s`, de *squeeze*) repetições de um caractere em uma só ocorrência. Esse último uso prepara saídas cheias de espaços para o `cut`.

Uma limitação importante para quem escreve em português: a versão do `tr` presente na maioria das distribuições trabalha byte a byte e não lida corretamente com letras acentuadas na codificação UTF-8, que ocupam mais de um byte. A conversão para maiúsculas, por exemplo, deixa `ç` e `ã` como estavam. Para textos com acentos, prefira o `sed` ou o `awk`.

### `grep` como filtro

O `grep`, estudado no Módulo 5 como ferramenta de busca em arquivos, é o filtro de **seleção de linhas** por excelência. Em um *pipeline*, ele deixa passar apenas as linhas que casam com o padrão (ou, com `-v`, apenas as que não casam).

```
$ grep ";Recife;" alunos.csv | wc -l
6
$ grep -v "^matricula" alunos.csv | grep ";A;" | cut -d';' -f2
Ana Beatriz Souza
Carla Menezes
Felipe Araújo
Isabela Rocha
Lucas Teixeira
$ ps aux | grep -i firefox
$ history | grep "rsync"
```

No primeiro comando, incluir os delimitadores no padrão (`;Recife;`) evita casar com a palavra em outro campo, por exemplo, em um sobrenome. No segundo, o primeiro `grep` remove o cabeçalho (linhas que **começam** com `matricula`) e o segundo seleciona a turma A. Os dois últimos mostram usos cotidianos: procurar um programa na lista de processos (Módulo 8) e reencontrar um comando no histórico.

::: saiba Os limites dos filtros com arquivos CSV
Os exemplos desta aula funcionam porque o arquivo é bem-comportado: nenhum campo contém o próprio delimitador. Arquivos CSV exportados de planilhas podem trazer campos entre aspas com ponto e vírgula ou vírgula no meio do texto, como em um endereço, e até quebras de linha dentro de um campo. Nesses casos, `cut` e `awk` simples contam os campos de forma errada. Antes de confiar em um resultado, examine uma amostra dos dados e confira se todas as linhas têm o mesmo número de campos; para arquivos mais complicados, use uma planilha ou ferramentas próprias para o formato.
:::

O quadro a seguir resume os filtros desta seção.

::: quadro titulo=Filtros de texto essenciais | fonte=@coreutils_manual
| Filtro | O que faz | Opções mais usadas |
|---|---|---|
| `head` e `tail` | primeiras ou últimas linhas | `-n N`, `tail -n +N` |
| `wc` | conta linhas, palavras, bytes | `-l`, `-w`, `-c` |
| `cut` | recorta campos ou colunas | `-d`, `-f`, `-c` |
| `sort` | ordena linhas | `-n`, `-r`, `-t`, `-k`, `-u`, `-h` |
| `uniq` | trata linhas repetidas vizinhas | `-c`, `-d`, `-u` |
| `tr` | troca ou apaga caracteres | `-d`, `-s` |
| `grep` | seleciona linhas por padrão | `-i`, `-v`, `-c`, `-E` |
:::

## `sed`, `awk` e `xargs`: três ferramentas para ir além

Os filtros anteriores resolvem a maior parte dos problemas do dia a dia. Há três ferramentas mais poderosas, cada uma tema de livros inteiros, das quais vale conhecer o uso básico.

### `sed`: substituição em fluxo

O `sed` (*stream editor*, editor de fluxo) aplica comandos de edição a cada linha que passa por ele. O uso que você encontrará em nove de cada dez casos é a **substituição**, com a mesma sintaxe que vimos no Vim [@sobell2017]:

```
$ echo "turma A, sala A" | sed 's/A/B/'
turma B, sala A
$ echo "turma A, sala A" | sed 's/A/B/g'
turma B, sala B
$ sed 's/;/ - /g' alunos.csv | head -n 2
matricula - nome - turma - cidade - pontos
2026001 - Ana Beatriz Souza - A - Recife - 85
```

O comando `s/antigo/novo/` troca a primeira ocorrência em cada linha; com o `g` no final, todas. O `sed` **não altera o arquivo**: lê, transforma e escreve o resultado na saída padrão, como todo filtro. Para guardar o resultado, redireciona-se para outro arquivo. Existe a opção `-i`, que edita o arquivo no próprio lugar; se for usá-la, prefira a forma `-i.bak`, que guarda uma cópia do original com a extensão indicada:

```
$ cp alunos.csv copia.csv
$ sed -i.bak 's/Paulista/Paulista-PE/' copia.csv
$ ls copia.csv*
copia.csv  copia.csv.bak
```

Quando o texto a substituir contém barras, como em caminhos de diretórios, pode-se usar outro caractere como separador: `sed 's#/home/maria#/home/ana#g'`. Dois outros usos básicos: `sed -n '2,5p' arquivo` imprime apenas as linhas de 2 a 5, e `sed '1d' arquivo` apaga a primeira linha, outra maneira de descartar um cabeçalho.

### `awk`: trabalhar com colunas

O `awk` é uma pequena linguagem de programação especializada em textos organizados em colunas. Para cada linha, ele separa os campos automaticamente e os oferece nas variáveis `$1`, `$2`, `$3` e assim por diante (`$0` é a linha inteira e `$NF`, o último campo). O uso básico é **imprimir colunas** [@sobell2017]:

```
$ ls -l /etc | awk '{print $9, $5}' | head -n 4

adduser.conf 3040
alternatives 4096
apparmor 4096
$ df -h | awk '{print $1, $5}'
```

Por padrão, o `awk` considera como separador qualquer sequência de espaços e tabulações, exatamente a situação em que o `cut` tem dificuldade. (A primeira linha da saída, vazia, corresponde à linha "total" do `ls -l`, que não tem nono campo.) Para outro delimitador, usa-se `-F`:

```
$ awk -F';' '{print $2, $5}' alunos.csv | head -n 3
nome pontos
Ana Beatriz Souza 85
Bruno Carvalho 62
```

O `awk` aceita ainda uma **condição** antes das chaves: a ação só é executada nas linhas em que a condição for verdadeira. A variável `NR` contém o número da linha atual.

```
$ awk -F';' 'NR > 1 && $5 >= 70 {print $2, $5}' alunos.csv
Ana Beatriz Souza 85
Carla Menezes 91
Eduarda Lima 77
Felipe Araújo 70
Gabriela Pinto 95
Isabela Rocha 88
João Pedro Alves 73
```

"Para as linhas depois da primeira em que o quinto campo for maior ou igual a 70, imprima o nome e os pontos": a lista dos sete aprovados, com uma comparação numérica que `grep` e `cut` não saberiam fazer. Um passo além, apenas para você ver até onde a ferramenta vai, é acumular valores e imprimir um resultado no final:

```
$ awk -F';' 'NR > 1 {soma += $5} END {print soma / (NR - 1)}' alunos.csv
72.4167
```

A média da turma, calculada no terminal. O formato exato do número pode variar conforme a versão do `awk` instalada.

### `xargs`: transformar linhas em argumentos

Alguns comandos não leem a entrada padrão: o `rm`, o `cp` e o `chmod`, por exemplo, esperam nomes de arquivo como **argumentos**. O `xargs` faz a ponte: lê itens da entrada padrão e monta com eles a linha de comando de outro programa [@barrett2024].

```
$ find ~/lab -name "*.tmp" | xargs ls -l
$ find ~/lab -name "*.tmp" -print0 | xargs -0 rm -v
```

O primeiro comando lista em detalhe todos os arquivos `.tmp` encontrados. O segundo os remove, e traz um cuidado importante: nomes de arquivo com espaços seriam quebrados em pedaços pelo `xargs` comum; o par `-print0` (no `find`) e `-0` (no `xargs`) usa um separador especial que torna a operação segura para qualquer nome. Neste curso, basta situar o `xargs`: saber que existe, reconhecê-lo em comandos alheios e lembrar que, para o `find`, a opção `-exec`, vista no Módulo 5, resolve o mesmo problema.

::: saiba Expressões regulares: a linguagem dos padrões
O `grep`, o `sed`, o `awk` e o Vim compartilham uma mesma linguagem para descrever padrões de texto, as **expressões regulares**, que você começou a conhecer no Módulo 5: `^` para início de linha, `$` para fim, `.` para qualquer caractere, `*` para repetição, colchetes para conjuntos. Investir nelas rende em todas essas ferramentas ao mesmo tempo. Um bom exercício é reler os exemplos desta aula identificando onde um padrão mais preciso evitaria resultados indevidos, como fizemos ao procurar `;Recife;` em vez de apenas `Recife` [@jargas2008].
:::

## Substituição de comando e encadeamento

### `$(...)`: usar a saída de um comando dentro de outro

O *pipe* entrega a saída de um comando à **entrada** de outro. A **substituição de comando** faz algo diferente: insere a saída de um comando **na própria linha de comando**, como se você a tivesse digitado. Escreve-se o comando entre `$(` e `)` [@bash_manual]:

```
$ echo "Hoje é $(date +%d/%m/%Y) e há $(who | wc -l) sessões abertas."
Hoje é 04/12/2026 e há 2 sessões abertas.
$ tar -czf documentos-$(date +%F).tar.gz -C ~ Documentos
$ ls documentos-*
documentos-2026-12-04.tar.gz
```

O *shell* executa primeiro o que está dentro dos parênteses, troca a expressão pelo resultado e só então executa a linha. No segundo exemplo, `date +%F` produz a data no formato ano-mês-dia, e o pacote já nasce com a data no nome; foi o recurso que usamos na Aula 3. O resultado também pode ser guardado em uma variável, técnica central dos *scripts* do Módulo 8:

```
$ total=$(tail -n +2 alunos.csv | wc -l)
$ echo "A turma tem $total alunos."
A turma tem 12 alunos.
```

Você encontrará, em materiais antigos, a mesma operação escrita com crases, como em `` `date` ``. Funciona, mas a forma `$(...)` é mais legível e pode ser aninhada sem malabarismos; prefira-a. Um cuidado: coloque a substituição entre aspas duplas quando o resultado puder conter espaços, como em `cd "$(dirname "$arquivo")"`, para que o *shell* não o divida em vários argumentos.

### `;`, `&&` e `||`: executar em sequência

Para escrever vários comandos em uma só linha, há três operadores, que diferem na **condição** para executar o comando seguinte. Para entendê-los, é preciso saber que todo comando, ao terminar, devolve ao *shell* um **código de saída**: zero significa sucesso; qualquer outro valor, falha. O código do último comando fica na variável especial `$?`:

```
$ ls /etc/hostname
/etc/hostname
$ echo $?
0
$ ls /etc/nada
ls: não foi possível acessar '/etc/nada': Arquivo ou diretório inexistente
$ echo $?
2
```

Os três operadores:

- **`;`** (ponto e vírgula) simplesmente separa os comandos: o segundo é executado depois do primeiro, **tenha ele dado certo ou não**.
- **`&&`** (E lógico) executa o segundo **somente se o primeiro teve sucesso**.
- **`||`** (OU lógico) executa o segundo **somente se o primeiro falhou**.

A figura a seguir compara os três.

::: figura tipo=comparativo | titulo=Operadores de encadeamento de comandos
Ponto e vírgula | executa o segundo sempre; ignora o resultado do primeiro; uso em sequências independentes
E lógico (dois e comerciais) | executa o segundo só se o primeiro deu certo; protege etapas dependentes; uso mais comum
OU lógico (duas barras verticais) | executa o segundo só se o primeiro falhou; serve para avisos e alternativas
:::

A diferença não é acadêmica. Compare:

```
$ cd /media/maria/BACKUP/antigos ; rm -r *
$ cd /media/maria/BACKUP/antigos && rm -r *
```

Na primeira linha, se o `cd` falhar (porque o HD não está montado, por exemplo), o `rm -r *` será executado **no diretório em que você estava**, talvez a sua pasta pessoal. Na segunda, o `rm` só roda se o `cd` tiver funcionado. Sempre que um comando depender do sucesso do anterior, use `&&` [@newham2005].

::: exemplo Encadeamentos úteis no cotidiano
- Criar uma pasta e entrar nela: `mkdir -p ~/projetos/site && cd ~/projetos/site`.
- Fazer o pacote e, só se der certo, gerar a soma de verificação: `tar -czf docs.tar.gz Documentos && sha256sum docs.tar.gz > docs.sha256`.
- Avisar quando algo falha: `ping -c 1 192.168.0.10 > /dev/null || echo "Servidor de arquivos sem resposta"`.
- Confirmar que o HD está montado antes de copiar: `df /media/maria/BACKUP > /dev/null 2>&1 && rsync -a ~/Documentos/ /media/maria/BACKUP/Documentos/`.
- Combinar os dois: `sha256sum -c SHA256SUMS && echo "Cópia íntegra" || echo "ATENÇÃO: cópia corrompida"`.

O último formato é prático para mensagens simples. Tenha em mente que, nele, o trecho depois de `||` também é executado se o comando do meio falhar; para lógicas mais elaboradas, a estrutura `if`, do Módulo 8, é a ferramenta certa.
:::

## Construindo e depurando *pipelines*

### O método: um estágio de cada vez

Ninguém escreve um *pipeline* de seis estágios de uma vez só, nem os administradores mais experientes. O método é sempre incremental [@shotts2019]:

1. **Olhe os dados.** Antes de tudo, examine uma amostra da entrada com `head`. Qual é o delimitador? Há cabeçalho? Em que campo está a informação?
2. **Acrescente um estágio e execute.** Confira se a saída é a esperada.
3. **Use a seta para cima** para recuperar a linha, acrescente o próximo estágio e execute de novo.
4. **Limite o volume enquanto testa**, com `head` no início da cadeia, se o arquivo for grande.
5. **Só no final** redirecione o resultado para um arquivo.

Quando o resultado estiver errado, o caminho é o inverso: **retire estágios do fim** até encontrar o ponto em que a saída ainda está correta; o defeito está no estágio seguinte. Para inspecionar um ponto intermediário sem desmontar a cadeia, intercale um `tee`:

```
$ comando1 | comando2 | tee /tmp/meio.txt | comando3 | comando4
```

O arquivo `/tmp/meio.txt` guardará exatamente o que o `comando3` recebeu.

### Exemplo resolvido: a lista de alunos

**Pergunta:** quantos alunos há em cada turma, e qual turma é a maior?

Passo 1, olhar os dados: `head -n 3 alunos.csv` mostra o cabeçalho e o delimitador `;`; a turma é o terceiro campo. Passo 2, tirar o cabeçalho:

```
$ tail -n +2 alunos.csv | head -n 2
2026001;Ana Beatriz Souza;A;Recife;85
2026002;Bruno Carvalho;B;Olinda;62
```

Passo 3, recortar a coluna da turma; passo 4, ordenar e contar; passo 5, ordenar pela contagem:

```
$ tail -n +2 alunos.csv | cut -d';' -f3 | sort | uniq -c | sort -nr
      5 A
      4 B
      3 C
```

**Pergunta:** qual é a relação dos alunos de Recife, em ordem alfabética, apenas com nome e pontuação, gravada em um arquivo?

```
$ grep ";Recife;" alunos.csv | cut -d';' -f2,5 | sort > recife.txt
$ cat recife.txt
Ana Beatriz Souza;85
Carla Menezes;91
Eduarda Lima;77
Gabriela Pinto;95
Isabela Rocha;88
Karina Duarte;66
```

Selecionar as linhas, recortar as colunas, ordenar, gravar: quatro verbos, quatro estágios. Esse é o hábito mental a cultivar: descrever a tarefa em verbos simples e procurar o filtro correspondente a cada um.

### Exemplo resolvido: um arquivo de *log*

Arquivos de *log* registram, linha a linha, o que acontece em um sistema. Considere o arquivo fictício `sistema.log`, de um servidor de escritório:

```
$ cat sistema.log
2026-12-01 08:02:11 INFO login usuario=maria ip=192.168.0.15
2026-12-01 08:05:43 ERRO login usuario=joao ip=192.168.0.22
2026-12-01 08:05:59 ERRO login usuario=joao ip=192.168.0.22
2026-12-01 08:06:20 INFO login usuario=joao ip=192.168.0.22
2026-12-01 09:14:02 AVISO disco uso=81%
2026-12-01 10:30:45 ERRO login usuario=admin ip=203.0.113.50
2026-12-01 10:30:47 ERRO login usuario=admin ip=203.0.113.50
2026-12-01 10:30:49 ERRO login usuario=root ip=203.0.113.50
2026-12-01 11:02:13 INFO login usuario=ana ip=192.168.0.31
2026-12-01 14:45:00 INFO backup concluido
2026-12-01 16:20:31 ERRO login usuario=ana ip=192.168.0.31
2026-12-01 17:58:09 INFO logout usuario=maria ip=192.168.0.15
```

Os campos são separados por espaços: data, hora, nível da mensagem, evento e detalhes.

**Pergunta 1:** quantas mensagens há de cada nível? O nível é o terceiro campo, e o delimitador é o espaço:

```
$ cut -d' ' -f3 sistema.log | sort | uniq -c | sort -nr
      6 ERRO
      5 INFO
      1 AVISO
```

**Pergunta 2:** de quais endereços partiram as falhas de login, e quantas de cada um? Construindo por etapas: primeiro selecionar as linhas; depois isolar o sexto campo; depois ficar só com o que vem após o sinal de igual; por fim, o padrão de contagem.

```
$ grep "ERRO login" sistema.log | awk '{print $6}'
ip=192.168.0.22
ip=192.168.0.22
ip=203.0.113.50
ip=203.0.113.50
ip=203.0.113.50
ip=192.168.0.31
$ grep "ERRO login" sistema.log | awk '{print $6}' | cut -d= -f2 \
    | sort | uniq -c | sort -nr
      3 203.0.113.50
      2 192.168.0.22
      1 192.168.0.31
```

A figura a seguir reproduz a construção desse *pipeline*, estágio por estágio, como você a veria no terminal.

::: figura tipo=terminal | titulo=Construção incremental de um pipeline de análise de log
$ grep "ERRO login" sistema.log | wc -l
6
$ grep "ERRO login" sistema.log | awk '{print $6}' | head -n 2
ip=192.168.0.22
ip=192.168.0.22
$ grep "ERRO login" sistema.log | awk '{print $6}' | cut -d= -f2 | sort | uniq -c
      2 192.168.0.22
      1 192.168.0.31
      3 203.0.113.50
$ grep "ERRO login" sistema.log | awk '{print $6}' | cut -d= -f2 | sort \
    | uniq -c | sort -nr | head -n 1
      3 203.0.113.50
:::

O resultado conta uma história. As duas falhas de `192.168.0.22` foram seguidas, no *log*, de um login bem-sucedido do mesmo usuário: alguém errou a senha e acertou na terceira tentativa. Já o endereço `203.0.113.50`, que não pertence à rede interna, tentou em quatro segundos os usuários `admin` e `root`: o padrão típico de uma tentativa automatizada de invasão. Para ver os nomes de usuário visados, basta trocar o campo:

```
$ grep "ERRO login" sistema.log | grep "203.0.113.50" | awk '{print $5}' \
    | sort | uniq -c
      2 usuario=admin
      1 usuario=root
```

Em um servidor real, o arquivo teria dezenas de milhares de linhas, e os comandos seriam exatamente os mesmos. Essa é a grande virtude da técnica: ela não se importa com o tamanho.

::: exemplo As dez maiores pastas da sua conta
Na Aula 3, usamos um *pipeline* para planejar o *backup*. Agora você pode lê-lo por inteiro:

```
$ du -h --max-depth=1 ~ 2> /dev/null | sort -hr | head -n 10
```

O `du` calcula o tamanho de cada pasta do primeiro nível; o `2> /dev/null` descarta avisos sobre pastas ilegíveis; o `sort -hr` ordena pelos tamanhos com sufixo, do maior para o menor; e o `head` fica com as dez primeiras linhas. Redirecionamento de erro, *pipe* e três filtros, em uma linha que você agora consegue escrever sozinho.
:::

### Erros comuns e como reconhecê-los

O quadro a seguir reúne os tropeços mais frequentes de quem começa a montar *pipelines*.

::: quadro titulo=Erros comuns em redirecionamentos e pipelines | fonte=@shotts2019
| Sintoma | Causa | Correção |
|---|---|---|
| Arquivo ficou vazio | mesmo arquivo como entrada e destino do sinal de maior | gravar em outro arquivo e renomear |
| Contagens repetidas no uniq -c | linhas iguais não estavam vizinhas | acrescentar sort antes do uniq |
| Números fora de ordem | sort alfabético em dados numéricos | usar sort -n ou sort -h |
| cut devolve campos vazios | vários espaços seguidos como delimitador | usar tr -s ou awk |
| Erros aparecem apesar do redirecionamento | só a saída padrão foi redirecionada | acrescentar 2> ou 2>&1 |
| Permissão negada com sudo e sinal de maior | o redirecionamento é feito pelo shell comum | usar sudo tee |
:::

Um último conselho de estilo: você verá muitos *pipelines* que começam com `cat arquivo |`. Funciona, mas, na maioria das vezes, o `cat` é dispensável, pois o filtro seguinte aceita o nome do arquivo como argumento: `grep ERRO sistema.log` faz o mesmo que `cat sistema.log | grep ERRO`. Não é um erro, apenas um estágio a mais; com a prática, você passará a escrever a forma direta.

## Atividades de aprendizagem

### Atividade prática

**Cenário.** Você vai analisar dois conjuntos de dados, a lista de alunos e o arquivo de *log* apresentados na aula, e depois aplicar as mesmas técnicas a dados reais do seu sistema. Tempo estimado: 1 hora e 30 minutos. Guarde os comandos que funcionaram em um arquivo `respostas.txt`, usando o redirecionamento `>>`.

**Passo 1. Preparação.** Crie a pasta `~/lab-filtros` e, com o `nano` ou o `vi`, digite os arquivos `alunos.csv` e `sistema.log` exatamente como aparecem na aula. Confira:

```
$ wc -l alunos.csv sistema.log
  13 alunos.csv
  12 sistema.log
  25 total
```

**Passo 2. Redirecionamentos.** Execute os comandos abaixo e examine o conteúdo de cada arquivo gerado. Explique, nas suas anotações, por que `tudo.txt` e `so-saida.txt` são diferentes.

```
$ ls alunos.csv inexistente.txt > so-saida.txt
$ ls alunos.csv inexistente.txt 2> so-erro.txt
$ ls alunos.csv inexistente.txt > tudo.txt 2>&1
$ ls alunos.csv inexistente.txt > /dev/null 2>&1
$ echo $?
```

**Passo 3. Acrescentar e proteger.** Crie um diário com três execuções de `date >> diario.txt`. Depois ative `set -o noclobber`, tente `date > diario.txt`, observe a recusa e desative a opção com `set +o noclobber`.

**Passo 4. Primeiros *pipelines*.** Responda com um *pipeline* para cada item, construindo estágio por estágio: quantas contas do `/etc/passwd` usam o *shell* `/usr/sbin/nologin`? Quais são os três últimos comandos do seu histórico que contêm `chmod`? Quantos arquivos e diretórios há diretamente em `/usr/bin`?

**Passo 5. Análise do CSV.** Produza, com *pipelines*: a lista de nomes em ordem alfabética, sem o cabeçalho; a quantidade de alunos por cidade, em ordem decrescente; os três alunos com menor pontuação; a relação da turma B, com nome e pontos, gravada em `turma-b.txt`; e, com `awk`, os alunos com menos de 60 pontos.

**Passo 6. Transformações.** Gere o arquivo `alunos-virgula.csv`, trocando o delimitador por vírgula com `tr`. Com `sed`, gere `alunos-2027.csv`, trocando o prefixo `2026` das matrículas por `2027` (atenção para alterar apenas o início de cada linha; lembre-se de que `^` representa o início da linha). Compare os resultados com `diff`.

**Passo 7. Análise do *log*.** Responda com *pipelines*: quantas linhas de cada nível existem? Quais usuários tiveram falhas de login, e quantas cada um? Em que horas do dia (apenas a hora, sem minutos e segundos) ocorreram erros? Dica para a última: o `cut` aceita `-c` para posições de caractere, e também pode ser aplicado duas vezes, com delimitadores diferentes.

**Passo 8. `tee` e substituição de comando.** Grave um relatório com data no nome, vendo o resultado na tela ao mesmo tempo:

```
$ grep "ERRO" sistema.log | tee erros-$(date +%F).txt | wc -l
$ ls erros-*
```

**Passo 9. Encadeamentos.** Teste as três linhas abaixo e explique a diferença de comportamento.

```
$ cd /pasta/que/nao/existe ; echo "continuei mesmo assim"
$ cd /pasta/que/nao/existe && echo "isto não aparece"
$ cd /pasta/que/nao/existe || echo "não foi possível entrar na pasta"
```

**Passo 10. Dados reais.** Aplique o que aprendeu ao seu próprio sistema: liste as cinco maiores pastas do seu diretório pessoal; conte quantos pacotes foram instalados segundo o arquivo `/var/log/dpkg.log` (linhas que contêm ` install `); e descubra quais são os cinco comandos que você mais usa, a partir do `history` (dica: o nome do comando é o segundo campo da saída do `history`, e o `awk` lida bem com os espaços).

**Produto da atividade.** O arquivo `respostas.txt` com os *pipelines* dos Passos 4, 5, 7 e 10 e as explicações pedidas nos Passos 2 e 9.

### Exercícios de fixação

**Questão 1.** Quais são os três fluxos padrão de um programa, quais são os seus números e para onde cada um aponta por padrão?

**Questão 2.** Qual comando grava a saída normal em `lista.txt` e as mensagens de erro em `erros.txt`?
a) `find / -name "*.conf" > lista.txt > erros.txt`
b) `find / -name "*.conf" > lista.txt 2> erros.txt`
c) `find / -name "*.conf" 2> lista.txt > erros.txt`
d) `find / -name "*.conf" &> lista.txt erros.txt`
e) `find / -name "*.conf" | lista.txt 2> erros.txt`

**Questão 3.** Explique por que o comando `sort lista.txt > lista.txt` destrói o conteúdo do arquivo e indique duas formas corretas de ordenar um arquivo "no lugar".

**Questão 4.** Explique a diferença entre `comando > arquivo` e `comando | programa`. O que acontece ao executar `ls > less`?

**Questão 5.** Considere o arquivo `acessos.txt`, com um endereço IP por linha, sem ordem. Qual *pipeline* mostra os cinco endereços mais frequentes, com a quantidade de ocorrências de cada um?
a) `uniq -c acessos.txt | head -n 5`
b) `sort acessos.txt | head -n 5 | uniq -c`
c) `sort acessos.txt | uniq -c | sort -nr | head -n 5`
d) `cut -c5 acessos.txt | sort -nr`
e) `sort -nr acessos.txt | wc -l | head -n 5`

**Questão 6.** Um usuário tenta `sudo echo "nameserver 9.9.9.9" > /etc/resolv.conf` e recebe "Permissão negada". Explique a causa e escreva uma forma correta de executar a operação.

**Questão 7.** Usando o arquivo `alunos.csv` da aula, escreva um *pipeline* que mostre apenas os nomes dos alunos da turma C, em ordem alfabética inversa.

**Questão 8.** Explique a diferença entre `;`, `&&` e `||` e diga qual deles deve ser usado na linha `cd /tmp/limpeza ___ rm -r *`, justificando.

### Pesquisa complementar orientada

1. No Manual de Referência do GNU Bash, leia a seção sobre redirecionamentos (*Redirections*). Produza um quadro com todos os operadores apresentados nesta aula e mais dois que não foram vistos, com um exemplo de uso para cada um.
2. No manual do GNU Coreutils, consulte as páginas de `sort`, `uniq` e `cut`. Para cada comando, escolha duas opções não tratadas na aula, explique o que fazem e demonstre-as com o arquivo `alunos.csv`.
3. Consulte as páginas de manual `sed(1)` e `awk(1)` (ou `man sed` e `man awk`) e escreva cinco comandos de uma linha úteis para o tratamento de arquivos CSV: três com `sed` e dois com `awk`. Para cada um, descreva a entrada, o comando e a saída obtida.

## Resumo da aula

Todo programa tem três fluxos padrão: a entrada (0), a saída (1) e o erro (2). Os redirecionamentos ligam esses fluxos a arquivos: `>` grava a saída, sobrescrevendo; `>>` acrescenta; `<` lê de um arquivo; `2>` desvia os erros; `2>&1` e `&>` juntam saída e erro; `/dev/null` descarta o que não interessa. O *pipe* liga a saída de um comando à entrada de outro, permitindo montar cadeias de filtros, e o `tee` grava uma cópia do que passa pela cadeia.

Com poucos filtros, cada um fazendo uma única coisa, analisam-se arquivos de qualquer tamanho: `grep` seleciona linhas, `cut` e `awk` recortam colunas, `sort` ordena, `uniq` trata repetições, `tr` e `sed` transformam o texto, `head`, `tail` e `wc` limitam e contam. A substituição de comando insere a saída de um comando em outro, e os operadores `;`, `&&` e `||` controlam a execução em sequência.

Pontos-chave:

- `>` sobrescreve sem avisar; nunca redirecione para o mesmo arquivo que está sendo lido.
- Em `> arquivo 2>&1`, a ordem importa; `&>` é a abreviação do Bash.
- Só a saída padrão atravessa o *pipe*; os erros continuam na tela.
- O redirecionamento é feito pelo *shell*: com `sudo`, use `sudo tee` para gravar em arquivos protegidos.
- `tail -n +2` descarta o cabeçalho de um CSV; `cut -d';' -f3` recorta o terceiro campo.
- `sort | uniq -c | sort -nr` conta ocorrências em ordem decrescente; `uniq` exige `sort` antes.
- `sed 's/antigo/novo/g'` substitui texto; `awk -F';' '{print $2}'` imprime colunas e aceita condições.
- `$(comando)` insere a saída de um comando na linha; `&&` só continua se o anterior deu certo.
- Construa *pipelines* um estágio por vez e depure retirando estágios do fim ou intercalando `tee`.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Pessoas e instituições citadas não existem.*

**Contexto.** O Instituto Semear é uma organização não governamental de Salvador, na Bahia, que oferece cursos gratuitos de informática e de preparação para o mercado de trabalho a jovens de bairros populares. A cada semestre, cerca de novecentas pessoas se inscrevem por um formulário na internet, e a ferramenta do formulário exporta as inscrições em um arquivo CSV, com ponto e vírgula como delimitador: data da inscrição, nome, data de nascimento, bairro, curso desejado e telefone. Quem cuida da seleção é Tânia, coordenadora pedagógica, com o apoio de Wesley, jovem aprendiz formado em uma turma anterior do próprio instituto.

**Problema.** A seleção sempre foi feita abrindo o arquivo em uma planilha. Neste semestre, o processo travou. O computador da coordenação, antigo, demorava minutos para abrir e filtrar o arquivo. Havia inscrições duplicadas, de candidatos que enviaram o formulário duas ou três vezes, e ninguém sabia quantas. Os nomes dos bairros vinham escritos de várias maneiras, com e sem maiúsculas. E o conselho do instituto pediu, com dois dias de prazo, um relatório com o número de inscritos por curso e por bairro, para decidir onde abrir uma turma extra. Na tentativa de remover as duplicatas à mão, Tânia apagou por engano um bloco de linhas e só percebeu depois de salvar por cima do arquivo original, do qual não havia cópia. Foi preciso exportar tudo de novo.

**Análise.** Wesley, que vinha estudando Linux, propôs tratar o arquivo no terminal do computador da sala de aula. Começou pelo que a experiência anterior ensinara: copiou o arquivo exportado para uma pasta de trabalho, tirou a permissão de escrita da cópia original e decidiu que todos os resultados seriam gravados em arquivos novos, nunca sobre a fonte.

Depois, olhou os dados com `head` e `wc -l`: 936 linhas, uma de cabeçalho. Para as duplicatas, raciocinou que uma inscrição repetida teria o mesmo nome e a mesma data de nascimento, ainda que a data de inscrição fosse diferente. Recortou esses dois campos com `cut`, ordenou e aplicou `uniq -d`, obtendo a lista de candidatos repetidos: eram 38, três deles com três envios. Para gerar a base limpa, usou o `sort` com as opções de chave e de unicidade, de modo a manter uma única linha por combinação de nome e data de nascimento, e conferiu a contagem final: 894 inscrições válidas, isto é, 41 linhas a menos que as 935 originais, número coerente com as repetições encontradas.

Para o relatório, bastou o padrão de contagem: recortar a coluna do curso, ordenar, contar e ordenar pela contagem. No caso dos bairros, a primeira tentativa mostrou o mesmo bairro em várias linhas, com grafias diferentes; Wesley inseriu no *pipeline* um estágio de padronização para minúsculas, antes da ordenação, e as contagens se consolidaram. Como alguns nomes tinham acentos, fez a conversão com uma ferramenta que respeita a codificação do arquivo, em vez do `tr`. Em menos de uma hora, os dois quadros pedidos pelo conselho estavam prontos, gravados em arquivos de texto com a data no nome, e cada comando utilizado foi anotado em um arquivo de procedimentos.

O relatório mostrou que o curso de informática básica concentrava quase metade das inscrições e que dois bairros vizinhos respondiam, juntos, por um terço delas; o conselho decidiu abrir a turma extra em uma escola parceira daquela região. Tânia pediu a Wesley que transformasse o procedimento em um roteiro reutilizável para os próximos semestres. Os dois combinaram, ainda, duas regras: o arquivo exportado é guardado intacto, com uma soma de verificação, em uma pasta à qual só a coordenação tem acesso, já que contém dados pessoais dos candidatos; e os relatórios que circulam fora da coordenação levam apenas totais, sem nomes nem telefones.

**Questões para reflexão**

1. Que medidas simples, estudadas neste módulo, teriam evitado a perda do arquivo original no início do caso?
2. Por que Wesley precisou ordenar os dados antes de usar o `uniq -d`? O que teria acontecido sem a ordenação?
3. Escreva um *pipeline* que produza o número de inscritos por curso, em ordem decrescente, supondo que o arquivo se chame `inscricoes.csv` e que o curso seja o quinto campo.
4. A contagem por bairro saiu errada na primeira tentativa. Descreva como o método de construção e depuração de *pipelines* ajuda a localizar esse tipo de problema.
5. O arquivo contém dados pessoais dos candidatos. Que cuidados de permissão, de cópia de segurança e de divulgação o instituto deve manter, e como eles se relacionam com o que foi estudado nas aulas deste módulo?
