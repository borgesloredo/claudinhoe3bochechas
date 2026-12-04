# Ajuda, visualização e busca de conteúdo

## Objetivos de aprendizagem

- Consultar a documentação instalada no próprio sistema com `--help`, `man`, `info`, `apropos`, `whatis` e o diretório `/usr/share/doc`.
- Ler uma página de manual, interpretando as convenções da sinopse e navegando por suas seções.
- Visualizar o conteúdo de arquivos de texto com `cat`, `less`, `head`, `tail`, `wc` e `nl`, escolhendo a ferramenta adequada a cada situação.
- Localizar arquivos por nome, tipo, tamanho e data com `find` e por nome com `locate`.
- Buscar texto dentro de arquivos com `grep`, usando suas principais opções e expressões regulares básicas.
- Reconhecer fontes confiáveis de ajuda e formular perguntas claras e completas ao pedir suporte.

## Introdução

Chegamos à última aula do módulo. Você já conhece a árvore de diretórios, conversa com o shell, navega e manipula arquivos. Falta uma habilidade, e talvez seja a mais valiosa de todas: a de se virar sozinho. Ninguém — nem o administrador mais experiente — sabe de cor todas as opções de todos os comandos. O que distingue o profissional do iniciante não é a memória, e sim a rapidez com que ele encontra a resposta: na documentação, dentro de um arquivo ou em algum lugar do disco.

Pense em um bom mecânico. Ele não decorou o torque de cada parafuso de cada modelo de carro; ele sabe consultar o manual do fabricante, sabe onde estão as peças no almoxarifado e sabe ler o painel do veículo para descobrir o que está acontecendo. Esta aula trata exatamente dessas três competências, transportadas para o Linux: consultar os manuais, ler o conteúdo dos arquivos e encontrar o que se procura — seja um arquivo perdido no disco, seja uma linha de texto perdida em um arquivo.

Você notará que os comandos desta aula se apoiam uns nos outros. O manual é exibido por um visualizador, o `less`, que é o mesmo usado para ler arquivos longos. A busca dentro do manual usa a mesma tecla da busca dentro do `less`. As expressões usadas para procurar texto com o `grep` reaparecem em muitas outras ferramentas. Essa economia é típica do Linux: poucas ideias, reaproveitadas em toda parte.

Uma observação sobre o alcance da aula. Vários destes comandos mostram todo o seu poder quando combinados entre si por meio de *pipes* e redirecionamentos, que são assunto do Módulo 6. Aqui, usaremos somente a forma `comando | less`, que você já viu na aula de navegação, para paginar saídas longas. O restante fica para depois; por ora, o objetivo é dominar cada ferramenta isoladamente.

## A ajuda que já está no seu computador

### Uma escada de recursos

Uma das melhores características do Linux é que a documentação vem junto com o sistema. Quase todo comando instalado traz a sua própria ajuda, disponível mesmo sem internet. Há vários recursos, do mais rápido ao mais completo, e convém consultá-los nessa ordem, como degraus de uma escada. A figura a seguir apresenta o percurso recomendado.

::: figura tipo=fluxo | titulo=Percurso recomendado para buscar ajuda sobre um comando
Identificar: usar type para saber que tipo de comando é
Ajuda rápida: consultar comando --help ou help para comandos internos
Manual: ler a página com man comando
Documentação do pacote: verificar info e o diretório /usr/share/doc
Documentação oficial: consultar os manuais da distribuição e do projeto
Comunidade: perguntar em canais oficiais, com as informações completas
:::

### --help: a ajuda de bolso

Praticamente todos os programas aceitam a opção `--help`, que imprime um resumo de uso: a sintaxe, a lista de opções e uma linha de explicação para cada uma. Nas distribuições configuradas em português, boa parte desses resumos aparece traduzida.

```
$ mkdir --help
Uso: mkdir [OPÇÃO]... DIRETÓRIO...
Cria o(s) DIRETÓRIO(s), se eles já não existirem.

Argumentos obrigatórios para opções longas também o são para opções curtas.
  -m, --mode=MODO   define o modo do arquivo (como no chmod), e não a=rwx
  -p, --parents     não gera erro caso já exista, cria os diretórios pais
                      na medida do necessário
  -v, --verbose     exibe uma mensagem para cada diretório criado
  ...
```

O `--help` é ideal para o caso mais comum: você conhece o comando, mas esqueceu qual é a letra de uma opção. Quando a saída é maior do que a tela, como a do `ls`, pagine-a com `ls --help | less`.

Os **comandos internos do shell**, como `cd`, `echo` e `history`, não são programas separados e, por isso, a ajuda deles é fornecida pelo próprio Bash, por meio do comando `help`:

```
$ help cd
cd: cd [-L|[-P [-e]] [-@]] [dir]
    Altera o diretório de trabalho do shell.
    ...
```

É aqui que o comando `type`, estudado na segunda aula, mostra a sua utilidade: se `type` responde que o nome é um comando interno do shell, a ajuda está em `help`; se responde com o caminho de um arquivo, está em `--help` e no manual [@bash_manual].

### man: as páginas de manual

O recurso de ajuda mais importante do Linux são as **páginas de manual** (*man pages*), consultadas com o comando `man` seguido do nome do que se quer conhecer:

```
$ man ls
```

A tela é tomada pelo manual do `ls`, exibido por um programa paginador — o `less`, que estudaremos ainda nesta aula. Para sair, pressione a tecla `q`. Guarde isso antes de tudo, pois é a dúvida mais frequente de quem abre um manual pela primeira vez.

As páginas de manual são documentos de referência: descrevem tudo o que o comando faz, opção por opção, com precisão e sem floreios. Não são tutoriais. Ninguém as lê do começo ao fim; consulta-se o trecho de que se precisa. Elas existem não só para comandos, mas também para arquivos de configuração, formatos de arquivo e conceitos do sistema, e são mantidas pelos próprios projetos que desenvolvem cada programa, com um núcleo comum mantido pelo projeto Linux man-pages [@manpages].

A figura a seguir mostra o aspecto do início de uma página de manual.

::: figura tipo=terminal | titulo=Início da página de manual do comando ls
LS(1)                      Comandos de usuário                      LS(1)

NOME
       ls - lista o conteúdo do diretório

SINOPSE
       ls [OPÇÃO]... [ARQUIVO]...

DESCRIÇÃO
       Lista informações sobre os ARQUIVOs (no diretório atual por padrão).
       Organiza as entradas em ordem alfabética se não for usada nenhuma
       opção de ordenação.

       -a, --all
              não ignora entradas começando com .

 Manual page ls(1) line 1 (press h for help or q to quit)
:::

### A estrutura de uma página de manual

Quase todas as páginas seguem a mesma organização, o que facilita encontrar a informação [@shotts2019]. As partes mais comuns são:

- **NOME** (*NAME*): o nome do comando e uma descrição de uma linha.
- **SINOPSE** (*SYNOPSIS*): a forma de uso, em notação compacta, que aprenderemos a ler a seguir.
- **DESCRIÇÃO** (*DESCRIPTION*): a explicação do que o comando faz e, em geral, a lista de opções.
- **OPÇÕES** (*OPTIONS*): em algumas páginas, as opções vêm em seção própria.
- **EXEMPLOS** (*EXAMPLES*): quando existe, é a seção mais útil para quem está começando.
- **ARQUIVOS** (*FILES*): arquivos de configuração relacionados.
- **VEJA TAMBÉM** (*SEE ALSO*): outras páginas sobre assuntos próximos — um ótimo ponto de partida para descobrir comandos novos.

Dependendo dos pacotes instalados, a página aparece em português ou em inglês. No Debian e no Ubuntu, as traduções para o português do Brasil são fornecidas por um pacote à parte, e nem todas as páginas estão traduzidas. Não se assuste com o inglês dos manuais: o vocabulário é repetitivo e limitado, e a estrutura fixa ajuda muito. Com um pouco de prática e um dicionário, lê-se sem dificuldade.

### As seções do manual

O manual do sistema é dividido em seções numeradas, de acordo com o assunto. O número aparece entre parênteses ao lado do nome, como em `LS(1)` na figura anterior. O quadro a seguir lista as seções.

::: quadro titulo=Seções do manual do sistema | fonte=@manpages
| Seção | Conteúdo | Exemplo |
|---|---|---|
| 1 | comandos de usuário | `man 1 ls` |
| 2 | chamadas de sistema (interface do kernel) | `man 2 open` |
| 3 | funções de bibliotecas | `man 3 printf` |
| 4 | arquivos especiais (dispositivos) | `man 4 null` |
| 5 | formatos de arquivo e arquivos de configuração | `man 5 passwd` |
| 6 | jogos | variam |
| 7 | convenções, padrões e assuntos diversos | `man 7 hier` |
| 8 | comandos de administração do sistema | `man 8 mount` |
:::

Para o usuário e o administrador, importam as seções 1, 5 e 8; as seções 2 e 3 interessam a programadores. Saber da existência das seções resolve uma situação que confunde: alguns nomes têm mais de uma página. O exemplo clássico é `passwd`, que é, ao mesmo tempo, um comando (seção 1) e um arquivo de configuração (seção 5). Sem número, o `man` mostra a primeira que encontrar; para escolher, informe a seção:

```
$ man passwd
$ man 5 passwd
```

::: saiba O mapa da aula 1 está no manual
A página `man 7 hier` (e, em sistemas que usam o systemd, também `man 7 file-hierarchy`) descreve a hierarquia de diretórios do sistema: é a versão em página de manual do que você estudou na primeira aula deste módulo. A seção 7 reúne várias páginas conceituais desse tipo, que valem a leitura. Para ver uma descrição do próprio manual e de suas seções, execute `man man`.
:::

### Navegando e buscando dentro do manual

Como o manual é exibido pelo `less`, as teclas de navegação são as desse programa. O quadro a seguir traz as essenciais; elas valerão também quando você usar o `less` para ler qualquer arquivo.

::: quadro titulo=Teclas de navegação no man e no less
| Tecla | Efeito |
|---|---|
| Seta para baixo / para cima | avança / volta uma linha |
| Espaço ou Page Down | avança uma tela |
| `b` ou Page Up | volta uma tela |
| `g` / `G` | vai ao início / ao fim |
| `/texto` | busca o texto para a frente |
| `?texto` | busca o texto para trás |
| `n` / `N` | próxima ocorrência / ocorrência anterior |
| `h` | mostra a ajuda do próprio paginador |
| `q` | sai |
:::

A busca com a barra é o que torna os manuais práticos. Ninguém rola dezenas de telas à procura de uma opção: digita-se `/`, o texto procurado e Enter. O cursor salta para a primeira ocorrência, que fica destacada; `n` leva à seguinte, e `N`, à anterior.

::: exemplo Encontrando uma opção no manual em segundos
Maria quer saber como fazer o `ls` ordenar os arquivos pela extensão. Em vez de ler a página inteira, ela procede assim:

1. Executa `man ls`.
2. Digita `/extens` e pressiona Enter (se o manual estiver em inglês, `/extension`).
3. O cursor salta para a primeira ocorrência. Ela pressiona `n` até chegar à linha que descreve a opção `-X`, que ordena alfabeticamente pela extensão.
4. Pressiona `q` para sair e testa: `ls -lX`.

Um truque adicional: para procurar a descrição de uma opção específica, busque-a no início da linha, com espaços antes, como em `/   -t`. Assim, a busca não para em cada lugar do texto em que a letra é mencionada.
:::

### Lendo uma sinopse

A seção SINOPSE condensa em uma ou duas linhas toda a gramática de um comando. Para isso, usa uma notação padronizada, que vale também para as mensagens do `--help`. O quadro a seguir explica as convenções.

::: quadro titulo=Convenções usadas nas sinopses de comandos | fonte=@manpages
| Notação | Significado | Exemplo |
|---|---|---|
| texto em negrito ou literal | digitar exatamente como está | `ls`, `-l` |
| texto em itálico, sublinhado ou MAIÚSCULAS | substituir pelo valor adequado | `ARQUIVO`, `DIRETÓRIO` |
| `[ ]` | elemento opcional | `[OPÇÃO]` |
| `...` | o elemento anterior pode ser repetido | `ARQUIVO...` |
| barra vertical entre itens | alternativas: escolher uma | `-L` ou `-P` |
| `{ }` | escolha obrigatória entre as alternativas listadas | `{start, stop}` |
:::

Os colchetes, as reticências e a barra vertical fazem parte da notação e **não são digitados**. Vamos ler algumas sinopses reais.

```
ls [OPÇÃO]... [ARQUIVO]...
```

O comando é `ls`. Opções são opcionais (estão entre colchetes) e podem ser várias (reticências). Os arquivos também são opcionais e podem ser vários. Logo, `ls`, sozinho, é um comando válido, e `ls -l -a /etc /tmp` também.

```
mkdir [OPÇÃO]... DIRETÓRIO...
```

Aqui, `DIRETÓRIO` não está entre colchetes: pelo menos um é obrigatório. Por isso, `mkdir` sem argumentos produz erro.

```
cp [OPÇÃO]... [-T] ORIGEM DESTINO
cp [OPÇÃO]... ORIGEM... DIRETÓRIO
cp [OPÇÃO]... -t DIRETÓRIO ORIGEM...
```

Quando há várias linhas, cada uma é uma forma de uso diferente. As duas primeiras são exatamente as formas do `cp` que você praticou na aula anterior: uma origem e um destino; ou várias origens e um diretório. A terceira revela algo novo: com a opção `-t`, o diretório de destino pode vir antes das origens.

Depois de aprender a ler sinopses, você consegue entender a forma de uso de um comando que nunca viu antes — e é esse o objetivo.

### apropos e whatis: quando não se sabe o nome do comando

O `man` pressupõe que você saiba o nome do que procura. E quando a pergunta é "qual comando faz tal coisa?" Para isso existe o `apropos`, que busca uma palavra nos nomes e nas descrições curtas de todas as páginas de manual instaladas. O comando `man -k` faz exatamente o mesmo.

```
$ apropos calendar
cal (1)              - displays a calendar and the date of Easter
ncal (1)             - displays a calendar and the date of Easter
$ man -k "copy files"
cp (1)               - copy files and directories
install (1)          - copy files and set attributes
```

Cada linha traz o nome da página, a seção e a descrição. Como as descrições costumam estar em inglês, vale buscar pela palavra nesse idioma (*copy*, *rename*, *directory*, *search*) e, se houver traduções instaladas, também em português. Se o `apropos` responder que não encontrou nada apropriado, tente um sinônimo ou uma palavra mais geral.

O `whatis` faz o caminho inverso: dado um nome, mostra a descrição de uma linha. O comando `man -f` é equivalente. Serve para responder rapidamente "o que é isto?" diante de um comando desconhecido e para ver em quais seções um nome tem página:

```
$ whatis passwd
passwd (1)           - change user password
passwd (5)           - the password file
```

### info e /usr/share/doc

Alguns projetos, em especial os do GNU, mantêm a sua documentação mais completa em outro formato, o **Info**, lido com o comando `info`. Um documento Info é organizado como um pequeno livro, com capítulos e ligações entre eles. O manual do Coreutils, que documenta `ls`, `cp`, `mv`, `rm` e dezenas de outros comandos desta apostila, está disponível assim [@coreutils_manual]:

```
$ info coreutils
$ info ls
```

A navegação é diferente da do `man`: as teclas `n` e `p` levam ao nó seguinte e ao anterior, `u` sobe um nível, Enter segue a ligação sob o cursor e `q` sai. Se o pacote com os documentos Info não estiver instalado, o comando `info` exibe a própria página de manual. O mesmo conteúdo está publicado na internet, no site do Projeto GNU, o que para muita gente é mais confortável de ler.

Por fim, o diretório **`/usr/share/doc`**, que você visitou na aula de navegação, tem um subdiretório para cada pacote instalado. Ali ficam arquivos como `README` (apresentação e instruções), `changelog` (histórico de mudanças), `copyright` (licença, que você aprendeu a ler no Módulo 1) e, às vezes, exemplos de configuração. No Debian e no Ubuntu, esse é o lugar em que os mantenedores registram particularidades do pacote naquela distribuição, em arquivos como `README.Debian` [@hertzog2022].

```
$ ls /usr/share/doc/bash
```

Muitos desses arquivos estão compactados, com a extensão `.gz`, para economizar espaço. Para lê-los sem descompactar, use `zless` no lugar de `less`. A compactação de arquivos é assunto do Módulo 6.

::: atencao
Quando a documentação instalada e um tutorial da internet disserem coisas diferentes, confie na documentação instalada. O `man` e o `--help` descrevem exatamente a versão do programa que está no seu computador; o tutorial pode ter sido escrito para outra versão ou para outra distribuição, em que as opções têm outros nomes ou nem existem.
:::

## Visualizando o conteúdo de arquivos

### Arquivos de texto, em toda parte

Como você viu na primeira aula, grande parte do Linux é feita de arquivos de texto: configurações, registros de eventos, *scripts*, documentação. Para lê-los, não é preciso abrir um editor — e, em muitos casos, nem convém, pois um editor permite alterar por descuido. Existem comandos específicos para **visualizar**, cada um adequado a uma situação. A figura a seguir os compara.

::: figura tipo=comparativo | titulo=Comandos de visualização de arquivos de texto
cat | Mostra o arquivo inteiro de uma vez; Bom para arquivos curtos; Não permite voltar; Une vários arquivos
less | Mostra uma tela por vez; Bom para arquivos longos; Permite rolar e buscar; Sai com a tecla q
head | Mostra o início; Dez linhas por padrão; Opção -n define a quantidade; Bom para ver cabeçalhos
tail | Mostra o fim; Dez linhas por padrão; Opção -f acompanha ao vivo; Bom para registros
:::

Esses comandos servem para arquivos de **texto**. Aplicados a arquivos binários — imagens, programas, documentos de escritório —, despejam na tela símbolos sem sentido, que podem até desconfigurar o terminal. Na dúvida, verifique antes o tipo do arquivo com o comando `file`, estudado na aula de navegação. Se o terminal ficar exibindo caracteres estranhos depois de um acidente desses, o comando `reset` costuma restaurá-lo.

### cat: mostrar tudo

O `cat` envia o conteúdo de um ou mais arquivos para a tela, do começo ao fim, sem pausa. O nome vem de *concatenate* (concatenar), pois, ao receber vários arquivos, ele os mostra em sequência, como se fossem um só [@coreutils_manual].

```
$ cat /etc/hostname
notebook
$ cat /etc/hostname /etc/os-release
notebook
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
VERSION_ID="13"
...
```

A opção `-n` numera as linhas. O `cat` é perfeito para arquivos de poucas linhas. Para arquivos longos, é a ferramenta errada: o texto passa voando e só se vê o final.

### less: ler com calma

Para arquivos que não cabem na tela, usa-se um **paginador**. O `less` é o paginador padrão do Linux e você já o conhece sem saber: é ele que exibe as páginas de manual. Todas as teclas do quadro de navegação apresentado há pouco valem aqui: setas, Espaço, `b`, `g`, `G`, busca com `/`, `n` e `q` para sair.

```
$ less /etc/services
```

O arquivo `/etc/services`, que lista os nomes dos serviços de rede e os números das portas correspondentes, tem centenas de linhas e é um bom campo de treino. Experimente: abra-o, avance com Espaço, busque `/https`, pressione `n`, vá ao fim com `G`, volte ao início com `g` e saia com `q`.

Algumas vantagens do `less` merecem destaque. Ele não carrega o arquivo inteiro antes de exibir, e por isso abre instantaneamente arquivos enormes. Ele não altera nada: é somente leitura. E, dentro dele, a opção `-N` (digitada com o programa aberto, seguida de Enter) liga e desliga a numeração de linhas.

O `less` também pagina a saída de outros comandos, por meio da barra vertical, como você viu na aula de navegação. É a única combinação de comandos que usaremos neste módulo:

```
$ ls -l /usr/bin | less
```

::: saiba Por que o paginador se chama less
O primeiro paginador popular do Unix chamava-se `more` ("mais"), por causa da palavra que exibia no rodapé para indicar que havia mais texto. Ele só avançava. O `less`, criado depois, permitia também voltar, e o nome é uma brincadeira com a expressão em inglês "*less is more*" (menos é mais). O `more` ainda existe em praticamente todos os sistemas, mas o `less` é mais completo e é o que recomendamos [@shotts2019].
:::

### head e tail: o começo e o fim

Muitas vezes, não é preciso ver o arquivo todo. O `head` (cabeça) mostra as primeiras linhas de um arquivo, e o `tail` (cauda), as últimas. Ambos mostram dez linhas por padrão, e a opção `-n` define outra quantidade.

```
$ head -n 3 /etc/os-release
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
VERSION_ID="13"
$ tail -n 2 /etc/os-release
SUPPORT_URL="https://www.debian.org/support"
BUG_REPORT_URL="https://bugs.debian.org/"
```

O `head` é útil para espiar o início de um arquivo e descobrir do que se trata, ou para ver o cabeçalho de uma planilha exportada em texto. O `tail` é o comando por excelência dos **arquivos de registro**: como os programas acrescentam as novas mensagens ao final do arquivo, é lá que estão os acontecimentos mais recentes.

O `tail` tem ainda uma opção muito usada em diagnóstico: `-f` (*follow*, acompanhar). Com ela, o comando mostra as últimas linhas e **não termina**: fica aguardando e exibe cada nova linha no instante em que ela é gravada no arquivo. É como assistir ao registro ao vivo. Para encerrar, usa-se Ctrl+C [@coreutils_manual].

::: exemplo Acompanhando um registro ao vivo
O arquivo `/var/log/dpkg.log`, no Debian e no Ubuntu, registra cada instalação e remoção de pacote. Para ver as últimas operações e acompanhar as próximas:

```
$ tail -n 5 /var/log/dpkg.log
2026-12-01 09:14:07 status installed man-db:amd64 2.13.1-1
2026-12-01 09:14:08 status installed libc-bin:amd64 2.41-12
...
$ tail -f /var/log/dpkg.log
```

Com o `tail -f` rodando em uma janela, qualquer instalação de programa feita em outra janela fará surgir novas linhas, em tempo real. O administrador usa a mesma técnica para observar o registro de um serviço enquanto tenta reproduzir um problema. Ao terminar, Ctrl+C devolve o *prompt*. As versões de pacotes mostradas são ilustrativas.
:::

### wc e nl: contar e numerar

O `wc` (*word count*) conta linhas, palavras e bytes de um arquivo, nessa ordem. As opções selecionam uma única contagem: `-l` para linhas, `-w` para palavras, `-c` para bytes e `-m` para caracteres.

```
$ wc /etc/services
  441  1953 12813 /etc/services
$ wc -l /etc/passwd
42 /etc/passwd
```

O primeiro resultado diz que o arquivo tem 441 linhas, 1.953 palavras e 12.813 bytes; os números do seu sistema podem ser diferentes. O segundo é um uso clássico: como o arquivo `/etc/passwd` tem uma linha para cada conta, contar as linhas equivale a contar as contas existentes no sistema, incluídas as contas de serviço. Contar linhas é uma forma simples de responder a muitos "quantos?": quantos registros, quantos alunos em uma lista, quantas ocorrências.

O `nl` (*number lines*) exibe o arquivo com as linhas numeradas. Por padrão, ele numera apenas as linhas que não estão em branco, o que o diferencia de `cat -n`. É útil para citar um trecho com precisão ("o erro está na linha 12") ao pedir ajuda ou ao combinar uma alteração com um colega.

```
$ nl /etc/os-release
     1  PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
     2  NAME="Debian GNU/Linux"
     3  VERSION_ID="13"
     ...
```

## Buscando arquivos: find e locate

### find: a busca na árvore

Com o tempo, todo usuário acumula milhares de arquivos, e chega o dia em que é preciso achar um deles sem lembrar onde foi salvo. No terminal, a ferramenta para isso é o `find`. Ele percorre a árvore de diretórios a partir de um ponto de partida, examina cada arquivo e cada diretório que encontra e mostra aqueles que satisfazem os critérios indicados. Diferentemente da busca dos gerenciadores gráficos, ele permite combinar critérios com total liberdade: nome, tipo, tamanho, data, dono e muitos outros [@shotts2019].

A sintaxe do `find` foge do padrão dos outros comandos, e por isso convém memorizar o seu esqueleto, representado na figura a seguir: primeiro **onde** procurar, depois **o que** procurar e, por último, **o que fazer** com o que for encontrado.

::: figura tipo=fluxo | titulo=Estrutura de um comando find
Onde: diretório de partida, como ~ ou /etc ou o ponto
O quê: testes que selecionam, como -name e -type e -size
O que fazer: ação sobre cada resultado, como -print ou -exec
:::

Se o ponto de partida for omitido, vale o diretório atual. Se nenhuma ação for indicada, vale `-print`: mostrar o caminho de cada item encontrado. E, se nenhum teste for indicado, tudo é selecionado: `find ~/Documentos`, sozinho, lista todos os arquivos e diretórios que existem abaixo de `Documentos`.

O quadro a seguir reúne os testes mais usados.

::: quadro titulo=Testes mais usados do comando find
| Teste | Seleciona | Exemplo |
|---|---|---|
| `-name "padrão"` | nome que combina com o padrão | `-name "*.pdf"` |
| `-iname "padrão"` | o mesmo, sem diferenciar maiúsculas | `-iname "*relat*"` |
| `-type f` / `-type d` | arquivos regulares / diretórios | `-type d` |
| `-size +N` / `-size -N` | maiores / menores que N | `-size +100M` |
| `-mtime -N` / `-mtime +N` | modificados há menos / mais de N dias | `-mtime -7` |
| `-mmin -N` | modificados há menos de N minutos | `-mmin -30` |
| `-empty` | arquivos e diretórios vazios | `-type d -empty` |
| `-maxdepth N` | limita a profundidade da busca | `-maxdepth 1` |
:::

### Buscando por nome

O teste mais comum é `-name`, que compara o nome de cada arquivo com um padrão escrito com os mesmos curingas que você aprendeu na aula de navegação.

```
$ find ~ -name "curriculo.odt"
/home/maria/Documentos/pessoal/curriculo.odt
$ find ~/Documentos -name "*.pdf"
/home/maria/Documentos/relatorio_2025.pdf
/home/maria/Documentos/escola/horario.pdf
$ find ~ -iname "*orcamento*"
/home/maria/Documentos/Orcamento_reforma.ods
/home/maria/treino/feira_ciencias_2026/financeiro/orcamento.ods
```

O primeiro comando procura, em toda a pasta pessoal, um arquivo com exatamente aquele nome. O segundo procura todos os PDF abaixo de `Documentos`. O terceiro usa `-iname` para ignorar a diferença entre maiúsculas e minúsculas e os asteriscos para aceitar qualquer coisa antes e depois da palavra — a combinação ideal para quando só se lembra de um pedaço do nome.

::: atencao
Coloque sempre o padrão do `-name` **entre aspas**. Sem elas, o shell tenta expandir o asterisco antes de executar o `find`, como você aprendeu na aula de navegação. Se houver, no diretório atual, arquivos que combinem com o padrão, o `find` receberá os nomes desses arquivos no lugar do padrão e produzirá um erro ou, pior, um resultado incompleto sem aviso. Com as aspas, o padrão chega intacto ao `find`, que o aplica em cada diretório percorrido.
:::

### Buscando por tipo, tamanho e data

O teste `-type` restringe a busca a um tipo de arquivo: `f` para arquivos regulares, `d` para diretórios, `l` para links simbólicos. As letras são as mesmas do primeiro caractere do `ls -l`, com exceção do arquivo regular, indicado por `f`.

```
$ find ~/treino -type d -name "fotos"
/home/maria/treino/lote/fotos
/home/maria/treino/feira_ciencias_2026/fotos
```

O teste `-size` seleciona pelo tamanho. O número é precedido de `+` (maior que) ou de `-` (menor que) e seguido de uma unidade: `k` para kibibytes, `M` para mebibytes, `G` para gibibytes. É a forma direta de localizar os arquivos que estão consumindo o disco:

```
$ find ~ -type f -size +500M
/home/maria/Downloads/debian-13-amd64-netinst.iso
/home/maria/Vídeos/formatura_2025.mp4
```

Os testes de data usam a mesma lógica de sinais. Com `-mtime`, a unidade é o dia: `-mtime -7` seleciona o que foi modificado há menos de sete dias, e `-mtime +365`, o que não é modificado há mais de um ano. Com `-mmin`, a unidade é o minuto, o que é ótimo para responder "onde foi parar o arquivo que acabei de salvar?":

```
$ find ~ -type f -mmin -10
$ find ~/Downloads -type f -mtime +90
```

Os testes podem ser combinados livremente; quando escritos em sequência, **todos** precisam ser satisfeitos. O exemplo a seguir procura, em `Documentos`, as planilhas com mais de 1 MiB modificadas nos últimos trinta dias:

```
$ find ~/Documentos -type f -name "*.ods" -size +1M -mtime -30
```

### Mensagens de permissão negada

Ao buscar fora da sua pasta pessoal com uma conta comum, o `find` encontra diretórios que não pode ler e exibe uma mensagem para cada um:

```
$ find /etc -name "*.conf"
/etc/adduser.conf
find: ‘/etc/polkit-1/rules.d’: Permissão negada
/etc/ca-certificates.conf
...
```

Essas mensagens não indicam defeito: a busca prossegue normalmente nos demais diretórios. Elas apenas avisam que aquele trecho não pôde ser examinado. No Módulo 6, você aprenderá a separar as mensagens de erro da saída normal; em muitos tutoriais, isso aparece como `2>/dev/null` ao final do comando, e agora você já sabe o que é o `/dev/null`.

### Agindo sobre os resultados: -exec

Encontrar é, muitas vezes, só a primeira metade da tarefa. A ação `-exec` faz o `find` executar um comando para cada item encontrado. A forma básica é:

```
find onde testes -exec comando {} \;
```

As chaves `{}` são substituídas pelo caminho de cada item encontrado, e a sequência `\;` marca o fim do comando a executar — a barra invertida impede que o shell interprete o ponto e vírgula, que precisa chegar ao `find`. Entre `{}` e `\;` deve haver um espaço.

```
$ cd ~/Downloads
$ find . -type f -size +100M -exec ls -lh {} \;
-rw-r--r-- 1 maria maria 754M nov 20 07:40 ./debian-13-amd64-netinst.iso
-rw-r--r-- 1 maria maria 212M out  3 19:22 ./cursos/aula_video.mp4
```

Aqui, a busca parte do diretório atual, indicado pelo ponto, e, para cada arquivo grande encontrado, o `find` executa um `ls -lh`, mostrando tamanho e data. Qualquer comando pode ser usado: `file`, para identificar o tipo de cada resultado; `cp`, para copiá-los para um diretório; `wc -l`, para contar as linhas de cada um.

::: exemplo Reunindo todos os PDF em uma pasta
Maria quer copiar para um pendrive todos os documentos PDF espalhados pela sua pasta `Documentos`. Ela procede em duas etapas: primeiro confere a lista, depois acrescenta a ação.

```
$ cd ~/Documentos
$ find . -type f -name "*.pdf"
./relatorio_2025.pdf
./escola/horario.pdf
./trabalho/contrato.pdf
$ find . -type f -name "*.pdf" -exec cp -v {} /media/maria/TRABALHOS \;
'./relatorio_2025.pdf' -> '/media/maria/TRABALHOS/relatorio_2025.pdf'
'./escola/horario.pdf' -> '/media/maria/TRABALHOS/horario.pdf'
'./trabalho/contrato.pdf' -> '/media/maria/TRABALHOS/contrato.pdf'
```

O segundo comando é o primeiro com a ação no final: recuperado com a seta para cima e completado. É o mesmo método da aula anterior: ver antes de agir.
:::

::: atencao
O `-exec` executa o comando indicado sem pedir confirmação, uma vez para cada resultado. Com comandos destrutivos, como `rm`, um teste mal escrito apaga centenas de arquivos em um instante. Antes de usar `-exec` com `rm` ou `mv`, execute o mesmo `find` **sem** a ação e leia a lista. Para remoções, prefira `-ok` no lugar de `-exec`: funciona do mesmo modo, mas pergunta antes de cada execução. O `find` tem ainda a ação `-delete`, que apaga diretamente o que encontrar; trate-a com o mesmo respeito que você aprendeu a ter pelo `rm -r`.
:::

### locate: a busca instantânea

O `find` examina o disco no momento da busca, e, por isso, é sempre exato, mas pode demorar em árvores grandes. O `locate` adota outra estratégia: consulta um **banco de dados** com os nomes de todos os arquivos do sistema, atualizado periodicamente por um serviço automático. O resultado sai em uma fração de segundo [@barrett2024].

```
$ locate horario.pdf
/home/maria/Documentos/escola/horario.pdf
$ locate -i regulamento
/home/maria/treino/feira_ciencias_2026/documentos/regulamento_feira_2026.odt
...
```

O `locate` mostra todos os caminhos que contêm o texto informado; a opção `-i` ignora maiúsculas e minúsculas. A rapidez tem um preço: como o banco de dados é atualizado, em geral, uma vez por dia, um arquivo criado há cinco minutos ainda não consta dele, e um arquivo apagado hoje pode continuar aparecendo. O administrador pode forçar a atualização com o comando `updatedb`, que exige privilégios. Além disso, o `locate` busca apenas pelo nome: não conhece tamanho nem data.

No Debian e no Ubuntu atuais, o comando é fornecido pelo pacote `plocate` e pode não estar instalado por padrão. A figura a seguir resume quando usar cada ferramenta.

::: figura tipo=comparativo | titulo=Comparação entre find e locate
find | Percorre o disco na hora da busca; Resultado sempre atualizado; Mais lento em árvores grandes; Busca por nome, tipo, tamanho e data; Pode executar ações com -exec
locate | Consulta um banco de dados pronto; Pode estar desatualizado; Resposta quase instantânea; Busca apenas pelo nome; Pode precisar ser instalado
:::

## Buscando texto dentro de arquivos: grep

### O que o grep faz

O `find` e o `locate` procuram arquivos pelo que eles são por fora: nome, tamanho, data. O `grep` procura pelo que há **dentro**: ele lê arquivos de texto e mostra as linhas que contêm determinado padrão. É uma das ferramentas mais usadas do Linux, presente em praticamente todo diagnóstico: achar a linha de erro em um registro de milhares de linhas, descobrir em qual arquivo de configuração está definida uma opção, localizar um nome em uma lista [@barrett2024].

A sintaxe básica é:

```
grep [opções] padrão arquivo...
```

Para os exemplos, crie um arquivo de teste. Abra o editor de texto do ambiente gráfico, digite as oito linhas a seguir — uma lista fictícia de alunos, com número, nome, turma e turno separados por ponto e vírgula — e salve como `alunos.txt` no diretório `~/treino`.

```
001;Ana Beatriz Souza;6A;manha
002;Bruno Carvalho Lima;7B;tarde
003;Carla Mendes;6A;manha
004;Daniel Souza Prado;8A;tarde
005;Eduarda Lima;7B;manha
006;Felipe SOUZA Neto;9A;tarde
007;Gabriela Antunes;8A;manha
008;Heitor Carvalho;6B;tarde
```

A busca mais simples informa uma palavra e o arquivo:

```
$ cd ~/treino
$ grep Souza alunos.txt
001;Ana Beatriz Souza;6A;manha
004;Daniel Souza Prado;8A;tarde
```

O `grep` exibiu as linhas inteiras em que a sequência "Souza" aparece. No terminal, o trecho encontrado costuma vir destacado em cor. Repare que a linha 006 não apareceu: lá está escrito "SOUZA", em maiúsculas, e o `grep`, como tudo no Linux, diferencia maiúsculas de minúsculas.

### As opções essenciais

O quadro a seguir apresenta as opções que resolvem a maior parte das necessidades.

::: quadro titulo=Principais opções do comando grep
| Opção | Efeito |
|---|---|
| `-i` | ignora a diferença entre maiúsculas e minúsculas |
| `-n` | mostra o número da linha de cada ocorrência |
| `-v` | inverte: mostra as linhas que não contêm o padrão |
| `-c` | conta as linhas com ocorrência, em vez de mostrá-las |
| `-r` | busca recursivamente em todos os arquivos de um diretório |
| `-l` | mostra apenas os nomes dos arquivos com ocorrência |
| `-w` | considera apenas palavras inteiras |
| `-E` | habilita expressões regulares estendidas |
:::

Veja cada uma em ação sobre o arquivo de teste.

```
$ grep -i souza alunos.txt
001;Ana Beatriz Souza;6A;manha
004;Daniel Souza Prado;8A;tarde
006;Felipe SOUZA Neto;9A;tarde
$ grep -n Lima alunos.txt
2:002;Bruno Carvalho Lima;7B;tarde
5:005;Eduarda Lima;7B;manha
$ grep -c manha alunos.txt
4
$ grep -v manha alunos.txt
002;Bruno Carvalho Lima;7B;tarde
004;Daniel Souza Prado;8A;tarde
006;Felipe SOUZA Neto;9A;tarde
008;Heitor Carvalho;6B;tarde
```

Com `-i`, as três pessoas de sobrenome Souza aparecem, não importa como o nome foi digitado. Com `-n`, cada linha vem precedida do seu número no arquivo, o que permite ir direto a ela em um editor. Com `-c`, o `grep` responde "quantos?": há quatro alunos no turno da manhã. Com `-v`, a lógica se inverte: aparecem as linhas que **não** contêm "manha".

As opções combinam-se como em qualquer comando: `grep -in souza alunos.txt` ignora maiúsculas e numera as linhas; `grep -ic souza alunos.txt` conta as ocorrências sem distinguir maiúsculas.

Quando o padrão tem espaços ou caracteres especiais, deve vir entre aspas, pela razão que você já conhece: sem elas, o shell o dividiria em vários argumentos, e o `grep` tomaria a segunda palavra por nome de arquivo.

```
$ grep "Souza Prado" alunos.txt
004;Daniel Souza Prado;8A;tarde
```

### Buscando em muitos arquivos: -r e -l

O `grep` aceita vários arquivos como argumento, inclusive por meio de curingas, e, nesse caso, indica em qual arquivo está cada linha encontrada. Com a opção `-r`, ele percorre um diretório inteiro, com todos os subdiretórios. É a resposta para a pergunta "em qual arquivo está escrito isso?".

```
$ grep -r "notebook" /etc
/etc/hostname:notebook
/etc/hosts:127.0.1.1       notebook
grep: /etc/shadow: Permissão negada
...
$ grep -rl "notebook" /etc
/etc/hostname
/etc/hosts
```

O primeiro comando mostra, para cada ocorrência, o arquivo e a linha, separados por dois-pontos. Com ele, descobre-se em quais arquivos de configuração o nome da máquina está registrado. O segundo, com `-l`, mostra apenas os nomes dos arquivos. Como no `find`, as mensagens de "Permissão negada" são esperadas quando um usuário comum busca em diretórios do sistema.

::: exemplo Descobrindo onde uma configuração está definida
Na segunda aula, vimos que, no Debian e no Ubuntu, `ls` é um apelido para `ls --color=auto`. Onde isso está definido? Maria procura, nos arquivos ocultos de configuração do shell em sua pasta pessoal, as linhas que definem apelidos para o `ls`:

```
$ grep -n "alias ls" ~/.bashrc ~/.profile
/home/maria/.bashrc:76:    alias ls='ls --color=auto'
```

A resposta: no arquivo `~/.bashrc`, linha 76 (o número pode ser outro no seu sistema). Com uma única linha de comando, ela descobriu o arquivo e a posição exata, sem abrir nenhum deles. Agora poderia ler o trecho com `less ~/.bashrc`, digitando `76g` para saltar direto à linha.
:::

### Expressões regulares básicas

Até aqui, os padrões foram textos literais. O `grep` vai muito além: seu padrão é uma **expressão regular** (em inglês, *regular expression*, abreviada como *regex*), uma pequena linguagem para descrever formatos de texto — "linhas que começam com tal coisa", "um dígito seguido de uma letra", "esta palavra ou aquela". O próprio nome do comando vem daí: é a abreviação de um antigo comando de editor que significava buscar globalmente uma expressão regular e imprimir as linhas encontradas [@shotts2019].

O quadro a seguir apresenta os símbolos fundamentais, chamados **metacaracteres**.

::: quadro titulo=Metacaracteres básicos de expressões regulares
| Símbolo | Significado | Exemplo | Combina com |
|---|---|---|---|
| `^` | início da linha | `^00` | linhas que começam com 00 |
| `$` | fim da linha | `tarde$` | linhas que terminam com tarde |
| `.` | um caractere qualquer | `6.` | 6A, 6B, 60 |
| `[abc]` | um caractere da lista ou da faixa | `[67]A` | 6A, 7A |
| `[^abc]` | um caractere fora da lista | `[^0-9]` | qualquer não dígito |
| `*` | zero ou mais repetições do item anterior | `0*1` | 1, 01, 001 |
| `+` | uma ou mais repetições (com `-E`) | `0+1` | 01, 001 |
| `?` | item anterior opcional (com `-E`) | `manh?a` | mana, manha |
| barra vertical | alternativa: isto ou aquilo (com `-E`) | `6A` ou `7B` | 6A, 7B |
:::

Os três últimos pertencem às **expressões regulares estendidas**, que o `grep` aceita com a opção `-E`. Recomendamos usar `-E` sempre que o padrão tiver metacaracteres: a escrita fica mais simples e uniforme. E recomendamos, com ainda mais ênfase, escrever as expressões regulares **entre aspas simples**, para que o shell não interprete nenhum dos símbolos antes de entregá-los ao `grep` [@sobell2017].

```
$ grep -E '^00[1-3]' alunos.txt
001;Ana Beatriz Souza;6A;manha
002;Bruno Carvalho Lima;7B;tarde
003;Carla Mendes;6A;manha
$ grep 'tarde$' alunos.txt
002;Bruno Carvalho Lima;7B;tarde
004;Daniel Souza Prado;8A;tarde
006;Felipe SOUZA Neto;9A;tarde
008;Heitor Carvalho;6B;tarde
$ grep -E ';6A;|;7B;' alunos.txt
001;Ana Beatriz Souza;6A;manha
002;Bruno Carvalho Lima;7B;tarde
003;Carla Mendes;6A;manha
005;Eduarda Lima;7B;manha
$ grep -E ';[6-7][AB];' alunos.txt
```

O primeiro padrão seleciona as linhas que **começam** com 001, 002 ou 003: o circunflexo ancora a busca no início da linha, e os colchetes aceitam um dígito de 1 a 3. O segundo seleciona as linhas que **terminam** com "tarde". O terceiro usa a barra vertical para pedir uma turma **ou** outra; os pontos e vírgulas no padrão garantem que só o campo da turma seja considerado. O quarto, que você pode executar para conferir, seleciona todas as turmas de 6º e 7º anos, A ou B.

Duas âncoras merecem ser memorizadas desde já, pela utilidade no dia a dia. O padrão `'^#'` encontra as linhas que começam com cerquilha, que são os **comentários** na maioria dos arquivos de configuração. Com `-v`, obtém-se o contrário: `grep -v '^#' arquivo` mostra o arquivo sem as linhas de comentário, isto é, só a configuração efetiva. E o padrão `'^$'` — início seguido imediatamente de fim — encontra as linhas vazias.

::: atencao
Não confunda expressões regulares com os curingas do shell. Os símbolos são parecidos, mas os significados diferem. Nos curingas, `*` significa "qualquer sequência de caracteres" e `?`, "um caractere qualquer". Nas expressões regulares, o asterisco significa "repetição do item anterior", e quem representa "um caractere qualquer" é o ponto; para "qualquer sequência", escreve-se `.*`. Assim, para achar as linhas que contêm "Ana" seguida, em algum ponto, de "Souza", o padrão é `'Ana.*Souza'`, e não `'Ana*Souza'`. Outra consequência: o ponto é um metacaractere. Para buscar um ponto literal, como em um endereço de site, escreva `\.`.
:::

As expressões regulares são um assunto vasto, usado também em editores de texto, em linguagens de programação e em ferramentas como `sed` e `awk`, que você conhecerá no Módulo 6. O que foi visto aqui é o núcleo comum a todas elas, e já resolve a maioria dos problemas práticos.

## Onde buscar ajuda confiável e como fazer uma boa pergunta

### Uma hierarquia de fontes

Haverá situações em que a documentação instalada não basta: um erro que você não entende, uma tarefa que não sabe por onde começar. A internet oferece respostas em abundância, de qualidade muito desigual. Como você viu na segunda aula, um comando copiado de uma fonte ruim pode causar mais estrago do que o problema original. Adote, por isso, uma ordem de preferência.

**Primeiro, a documentação oficial.** Os projetos que produzem o software são a fonte mais confiável sobre ele. Para os comandos desta apostila, os manuais do Projeto GNU — do Bash e do Coreutils — e as páginas do projeto Linux man-pages são a referência [@bash_manual @coreutils_manual @manpages]. Para o que é específico da distribuição, consulte a documentação dela: a Referência Debian e o Manual do Administrador Debian, ambos com versão em português, cobrem do uso básico à administração [@debian_reference @hertzog2022]; o Ubuntu mantém um portal oficial de documentação [@ubuntu_docs].

**Depois, os canais oficiais das comunidades.** As distribuições mantêm listas de discussão, fóruns e sistemas de acompanhamento de falhas, nos quais usuários e desenvolvedores respondem a dúvidas. Na última aula do Módulo 8, você conhecerá esses canais e a etiqueta de participação.

**Por último, e com espírito crítico, as demais fontes**: blogs, vídeos, redes sociais, respostas automáticas. Podem ser úteis, mas exigem verificação. Aplique sempre o roteiro da segunda aula: de quando é o texto, para qual distribuição e versão foi escrito, se você entende o que cada comando faz, e se o `man` da sua máquina confirma as opções citadas.

Os livros de referência indicados ao final desta apostila completam o quadro: são a melhor fonte para aprender de forma organizada, enquanto a documentação serve para consultar.

### Como fazer uma boa pergunta

Pedir ajuda é uma habilidade. Quem responde em listas e fóruns é, quase sempre, voluntário e não está vendo a sua tela. Uma pergunta como "meu Linux não funciona, alguém ajuda?" não pode ser respondida; uma pergunta completa costuma receber resposta em minutos. Antes de perguntar, faça a sua parte: leia a mensagem de erro inteira, consulte o `man`, pesquise a mensagem exata. Muitas vezes, a resposta aparece nessa preparação. Se não aparecer, monte a pergunta com os elementos a seguir.

1. **Um título específico.** "Erro 'Arquivo ou diretório inexistente' ao copiar pasta com cp -r no Debian 13" diz mais do que "Ajuda urgente!!!".
2. **O que você quer fazer.** Descreva o objetivo, e não apenas o comando que falhou; pode haver um caminho melhor.
3. **O seu ambiente.** Distribuição e versão (o conteúdo de `/etc/os-release`), e o que mais for pertinente, como a versão do kernel (`uname -r`).
4. **O que você fez, exatamente.** Copie os comandos do terminal como texto. O `history` ajuda a reconstituir a sequência.
5. **O que aconteceu, exatamente.** Copie a mensagem de erro completa, como texto, e não como foto da tela: texto pode ser pesquisado e citado.
6. **O que você esperava que acontecesse** e o que já tentou para resolver.
7. **Cuidado com os dados pessoais.** Antes de publicar, retire senhas, nomes de pessoas, endereços e outras informações sensíveis das saídas copiadas.

Depois, acompanhe a conversa, responda a quem pedir mais informações, agradeça e, resolvido o problema, conte qual foi a solução. A pessoa que tiver a mesma dúvida daqui a um ano vai encontrar a sua pergunta e ser ajudada por ela. É assim que as comunidades de software livre, que você conheceu no Módulo 1, constroem o seu acervo de conhecimento.

::: exemplo Da pergunta ruim à pergunta boa
Versão ruim: "Tentei copiar uns arquivos e deu erro. O Linux é muito complicado. Alguém sabe resolver?"

Versão boa: "Título: cp recusa copiar diretório ('-r não especificado') no Ubuntu LTS. Quero copiar a pasta `projeto`, com subpastas, da minha pasta pessoal para um pendrive montado em `/media/maria/TRABALHOS`. Executei `cp projeto /media/maria/TRABALHOS` e recebi: `cp: -r não especificado; omitindo o diretório 'projeto'`. Li o `cp --help`, mas não entendi qual opção devo usar para manter também as datas dos arquivos. A saída de `ls -ld projeto` é `drwxr-xr-x 5 maria maria 4096 dez 2 17:40 projeto`."

A segunda versão informa o objetivo, o ambiente, o comando, a mensagem exata e o que já foi consultado. Quem a lê consegue responder de imediato — e você, que concluiu a aula anterior, também: a opção é `-a`.
:::

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você usará os recursos de ajuda, de visualização e de busca para investigar o seu próprio sistema. Reserve cerca de uma hora e meia. Todos os comandos são de consulta, com exceção da criação de dois arquivos de teste no diretório `~/treino`. Anote os comandos usados e as respostas obtidas.

**Passo 1 – Tipos de ajuda.** Para cada um dos nomes `cd`, `ls`, `history` e `find`, use `type` para descobrir a natureza do comando e, conforme o resultado, obtenha a ajuda rápida com `help` ou com `--help`. Registre, para cada um, qual recurso funcionou.

**Passo 2 – Navegação no manual.** Abra `man ls`. Usando a busca com `/`, descubra: qual opção ordena os arquivos pelo tamanho; qual opção lista os diretórios antes dos arquivos; e o que faz a opção `-1`. Vá ao final da página com `G` e anote quais páginas são indicadas na seção "VEJA TAMBÉM" (*SEE ALSO*). Saia com `q`.

**Passo 3 – Seções e sinopses.** Execute `whatis passwd` e anote as seções em que o nome aparece. Abra `man 5 passwd` e descubra quantos campos tem cada linha do arquivo `/etc/passwd` e qual caractere os separa. Em seguida, abra `man mv`, copie a sinopse para o caderno e explique, por escrito, cada elemento dela.

**Passo 4 – Descobrindo comandos.** Use `apropos` (ou `man -k`) para descobrir comandos relacionados a três assuntos, buscando as palavras em inglês: *calendar*, *disk space* e *compare*. Escolha um comando desconhecido de cada lista e leia o início da página de manual dele.

**Passo 5 – Documentação dos pacotes.** Liste o conteúdo de `/usr/share/doc/bash` e de `/usr/share/doc/coreutils`. Identifique os tipos de arquivo com `file` e leia um deles com `less` ou, se estiver compactado, com `zless`.

**Passo 6 – Visualização.** Com o arquivo `/etc/services`: conte as linhas com `wc -l`; veja as quinze primeiras com `head` e as cinco últimas com `tail`; abra-o no `less`, busque a palavra `ssh` e anote o número da porta associada; veja-o numerado com `nl /etc/services | less`.

**Passo 7 – Acompanhamento ao vivo.** Abra duas janelas de terminal. Na primeira, execute `touch ~/treino/registro.txt` e, em seguida, `tail -f ~/treino/registro.txt`. Na segunda, execute três vezes o comando `date >> ~/treino/registro.txt`, que acrescenta a data ao final do arquivo (o operador `>>` será estudado no Módulo 6). Observe a primeira janela a cada execução. Encerre o `tail` com Ctrl+C.

**Passo 8 – Buscas com find.** Na sua pasta pessoal, use o `find` para localizar: todos os arquivos PDF; todos os diretórios vazios; os arquivos modificados nos últimos dois dias; os arquivos com mais de 50 MiB. Depois, repita a última busca acrescentando `-exec ls -lh {} \;` e anote o maior arquivo encontrado. Se o `locate` estiver instalado, procure com ele um arquivo antigo e outro criado hoje, e explique a diferença nos resultados.

**Passo 9 – Buscas com grep.** Crie o arquivo `alunos.txt` conforme o modelo da aula e acrescente mais quatro linhas inventadas por você. Use o `grep` para: listar os alunos da tarde; contar os alunos da turma 6A; listar, com número de linha, quem tem "Lima" no nome, sem diferenciar maiúsculas; listar quem **não** é do 6º ano; listar as linhas cujo número começa com `00` e termina com um dígito par.

**Passo 10 – Investigação final.** Usando `grep -r`, descubra em quais arquivos de `/etc` aparece o nome da sua máquina. Usando `grep -c` e `grep -vc` com o padrão `'^#'`, descubra quantas linhas de comentário e quantas linhas que não são comentário tem o arquivo `~/.bashrc`. Por fim, redija uma "boa pergunta" completa, conforme o roteiro da aula, sobre uma dúvida real que você teve durante este módulo.

### Exercícios de fixação

**Questão 1.** Explique por que `ls --help` funciona, mas `cd --help` pode não trazer o resultado esperado, e qual comando deve ser usado para obter ajuda sobre o `cd`.

**Questão 2.** Qual comando abre a página de manual que descreve o **formato do arquivo** `/etc/passwd`, e não o comando `passwd`?
a) `man passwd`
b) `man 1 passwd`
c) `man 5 passwd`
d) `man -k passwd`
e) `whatis passwd`

**Questão 3.** Interprete a sinopse `rmdir [OPÇÃO]... DIRETÓRIO...`, indicando o que é obrigatório, o que é opcional e o que pode ser repetido.

**Questão 4.** Para cada situação, indique o comando de visualização mais adequado e justifique: (I) ler um arquivo de configuração de 800 linhas; (II) conferir o conteúdo de um arquivo de uma linha; (III) ver as últimas mensagens de um arquivo de registro; (IV) acompanhar um registro enquanto se reproduz um erro; (V) saber quantas linhas tem um arquivo.

**Questão 5.** Qual comando localiza, na pasta pessoal, os arquivos regulares com extensão `.odt` modificados há menos de sete dias?
a) `find ~ -type d -name "*.odt" -mtime +7`
b) `find ~ -type f -name "*.odt" -mtime -7`
c) `locate -mtime -7 "*.odt"`
d) `grep -r "*.odt" ~ -mtime -7`
e) `find ~ -name *.odt -size -7`

**Questão 6.** Explique por que o padrão do teste `-name` do `find` deve ser escrito entre aspas. O que pode acontecer se elas forem omitidas?

**Questão 7.** Considerando o arquivo `alunos.txt` do modelo da aula, escreva o comando `grep` que: (a) conta quantos alunos estudam à tarde; (b) mostra, com número de linha, os alunos de sobrenome Carvalho; (c) mostra os alunos das turmas 8A ou 9A.

**Questão 8.** Um colega quer encontrar as linhas que contêm "erro" seguido, mais adiante na mesma linha, de "disco" e escreveu `grep 'erro*disco' registro.txt`. Explique por que o padrão não faz o que ele pretende e escreva o padrão correto.

### Pesquisa complementar orientada

1. No site do projeto Linux man-pages, hospedado em kernel.org, localize a versão publicada da página `man-pages(7)`, que descreve as convenções de redação das páginas de manual. Identifique quais seções uma página deve ter e em que ordem, e compare com a estrutura de três páginas instaladas no seu sistema, registrando as diferenças em um quadro.
2. No Manual do Administrador Debian (*The Debian Administrator's Handbook*), disponível gratuitamente no site do projeto, localize a parte que trata das fontes de documentação (páginas de manual, documentos Info e documentação específica dos pacotes). Produza um resumo de quinze a vinte linhas, destacando as recomendações que não foram mencionadas nesta aula.
3. Na documentação oficial do Ubuntu ou do Debian, localize a página que orienta sobre como obter ajuda e suporte da comunidade. Liste os canais oficiais indicados e as regras de conduta recomendadas, e avalie a "boa pergunta" que você redigiu no Passo 10 à luz dessas regras.

## Resumo da aula

Nesta aula você aprendeu a encontrar respostas por conta própria. Começou pela ajuda instalada no sistema: `--help` para a consulta rápida, `help` para os comandos internos do shell, `man` para as páginas de manual, com suas seções numeradas e sua estrutura padronizada, `apropos` e `whatis` para descobrir e identificar comandos, e `info` e `/usr/share/doc` para a documentação mais extensa. Aprendeu a ler uma sinopse, o que permite entender a forma de uso de qualquer comando.

Em seguida, conheceu as ferramentas de visualização — `cat` para arquivos curtos, `less` para os longos, `head` e `tail` para o começo e o fim, `tail -f` para acompanhar registros, `wc` para contar e `nl` para numerar — e as de busca: `find`, que percorre a árvore selecionando por nome, tipo, tamanho e data e pode agir sobre os resultados; `locate`, que consulta um banco de dados; e `grep`, que procura texto dentro dos arquivos, com o apoio das expressões regulares.

Por fim, viu como hierarquizar as fontes de ajuda e como formular uma pergunta que possa ser respondida. Os pontos-chave são:

- `type` indica onde está a ajuda: `help` para comandos internos, `--help` e `man` para programas.
- No `man` e no `less`: Espaço avança, `b` volta, `/texto` busca, `n` repete a busca e `q` sai.
- O manual tem seções; as mais usadas são a 1 (comandos), a 5 (arquivos de configuração) e a 8 (administração).
- Na sinopse, colchetes indicam o que é opcional, reticências indicam repetição e palavras em maiúsculas devem ser substituídas.
- `cat` mostra tudo; `less` pagina; `head` e `tail` mostram as pontas; `tail -f` acompanha ao vivo; `wc -l` conta linhas.
- `find onde testes ação`: `-name` (com aspas), `-type`, `-size`, `-mtime`; `-exec comando {} \;` age sobre cada resultado.
- `locate` é instantâneo, mas depende de um banco de dados que pode estar desatualizado.
- `grep` mostra as linhas que contêm um padrão; `-i`, `-n`, `-v`, `-c`, `-r` e `-E` são as opções essenciais.
- Nas expressões regulares, `^` é início de linha, `$` é fim, `.` é um caractere qualquer e `.*` é qualquer sequência; escreva-as entre aspas simples.
- Prefira a documentação oficial; ao pedir ajuda, informe objetivo, ambiente, comandos e mensagens exatas, em texto.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas, de órgãos e de municípios são inventados.*

A Secretaria de Assistência Social de Ribeirão das Palmeiras, município de vinte mil habitantes, mantém seus documentos em um servidor de arquivos com Linux, instalado seis anos atrás por uma empresa contratada. Desde então, cada servidor público que passou pelo setor criou pastas a seu modo. O resultado é uma árvore com cerca de quarenta mil arquivos, espalhados por diretórios com nomes como `Novos`, `Diversos 2`, `Backup da Sônia` e `NÃO APAGAR`.

Em uma terça-feira, a secretaria recebeu um pedido do órgão de controle interno: apresentar, em quarenta e oito horas, todos os documentos relativos ao convênio de número 017 de 2023, firmado com uma entidade local, incluindo ofícios, planilhas de prestação de contas e atas. A servidora que havia acompanhado o convênio tinha se aposentado. Ninguém sabia onde os arquivos estavam.

A tarefa coube a Luciana, técnica administrativa recém-chegada, que havia concluído um curso de Linux. Seus colegas sugeriram abrir as pastas uma a uma, pelo gerenciador de arquivos. Ela calculou que isso levaria dias e propôs outro caminho.

Primeiro, procurou pelo nome. Com o `find` e o teste `-iname`, buscou arquivos cujo nome contivesse "convenio" ou "017". Encontrou onze, em quatro diretórios diferentes — um bom começo, mas ela sabia que muitos documentos tinham nomes genéricos, como `oficio.odt` ou `planilha final.ods`. Em seguida, procurou pela data: o convênio tinha vigorado de março a dezembro de 2023, e uma busca por arquivos modificados nesse intervalo reduziu o universo de quarenta mil para cerca de três mil.

Restava procurar pelo conteúdo. Parte dos documentos antigos estava em texto puro e em formatos baseados em texto, e, para esses, o `grep -ril` com o número do convênio apontou vinte e três arquivos, vários deles com nomes que jamais teriam sido encontrados de outra forma. Para os documentos de escritório, que são arquivos compactados e não podem ser lidos diretamente pelo `grep`, Luciana recorreu à busca por conteúdo do ambiente gráfico, restrita às pastas que o `find` já havia apontado como prováveis.

Uma dúvida a deteve por meia hora: o `grep` devolvia também o convênio 1017, de outro ano. Consultou o `man grep`, buscou por "palavra" e encontrou a opção `-w`, que resolveu o problema. Em outro ponto, sem conseguir filtrar arquivos por um intervalo de datas, redigiu uma pergunta para a lista de discussão de usuários da distribuição, informando a versão do sistema, o comando que havia tentado e o resultado. A resposta, com a indicação da opção adequada na página de manual do `find`, chegou na mesma tarde.

Ao final do segundo dia, Luciana havia reunido, em uma pasta nova, cópias de sessenta e um documentos, feitas com `cp -a` para preservar as datas originais, e uma lista, gerada pelo próprio `find`, com o caminho de origem de cada um. Os originais não foram movidos nem alterados. O pedido foi atendido no prazo.

No relatório que entregou à chefia, Luciana acrescentou uma proposta: definir uma estrutura padrão de diretórios por ano e por convênio, adotar regras de nomes de arquivo e registrar, em um arquivo de texto na raiz de cada pasta, a descrição do conteúdo. "Encontramos tudo desta vez porque tivemos sorte e ferramentas", escreveu. "Da próxima, deveríamos precisar só das ferramentas."

**Questões para reflexão**

1. Luciana combinou três critérios de busca: nome, data e conteúdo. Que limitação de cada critério foi compensada pelos outros dois?
2. Por que foi importante copiar os documentos, em vez de movê-los, e usar uma opção que preservasse as datas originais, considerando que se tratava de uma demanda de órgão de controle?
3. O `grep` não lê diretamente o conteúdo de documentos de escritório. O que isso ensina sobre os limites das ferramentas e sobre a combinação entre linha de comando e ambiente gráfico?
4. Identifique, na conduta de Luciana ao consultar o manual e ao escrever para a lista de discussão, os elementos de busca de ajuda estudados nesta aula.
5. Avalie a proposta final de organização. Que conteúdos das aulas anteriores deste módulo ela mobiliza, e que cuidados com dados pessoais dos cidadãos atendidos deveriam ser considerados em um setor como esse?
