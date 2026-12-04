# Primeiros passos no terminal e no shell

## Objetivos de aprendizagem

- Diferenciar terminal, console e shell, identificando o papel de cada um.
- Justificar o uso da linha de comando no trabalho com o Linux, reconhecendo suas vantagens e seus limites.
- Interpretar o *prompt* do Bash e decompor um comando em nome, opções e argumentos.
- Executar os primeiros comandos de consulta ao sistema e interpretar suas saídas.
- Utilizar os recursos de edição de linha, preenchimento automático, histórico e atalhos de teclado para trabalhar com rapidez e menos erros.
- Explicar o que são variáveis de ambiente, em especial `PATH`, `HOME` e `USER`, e adotar cuidados ao copiar comandos da internet.

## Introdução

Na aula anterior você conheceu o mapa: a árvore de diretórios, a função de cada um deles e o modo de descrever a localização de um arquivo por meio de um caminho. Em alguns momentos, digitou comandos prontos em uma janela escura, sem que explicássemos direito o que era aquilo. Chegou a hora de acertar essa conta. Nesta aula, a janela escura deixa de ser um mistério.

É provável que você tenha alguma resistência. Muita gente associa a tela preta com letras a filmes de *hackers* ou a algo antigo, superado pelas janelas e pelos ícones. Outros têm medo de digitar algo errado e "quebrar o computador". Vamos tratar das duas coisas com franqueza. Primeiro: a linha de comando não é uma relíquia; é a ferramenta de trabalho diária de quem administra servidores, desenvolve programas ou presta suporte, e continua sendo aperfeiçoada. Segundo: com uma conta de usuário comum, é muito difícil causar dano ao sistema; o que está ao seu alcance são os seus próprios arquivos, e você aprenderá aqui os cuidados para protegê-los.

Pense em como você conversa com um atendente em uma lanchonete. Você pode apontar para as fotos do cardápio — é assim que funciona a interface gráfica: o que não está na foto, não dá para pedir. Ou pode falar: "um pão de queijo, um café com leite sem açúcar e a conta separada". Falar exige conhecer o idioma, mas permite pedir exatamente o que se quer, combinar itens e repetir o pedido de ontem com uma frase. A linha de comando é o idioma do sistema. Nesta aula você aprenderá a gramática básica e as primeiras frases.

Não tente decorar tudo. O objetivo é que, ao final, você se sinta à vontade para abrir o terminal, entender o que está na tela, digitar comandos simples, corrigir erros de digitação sem redigitar a linha inteira e reaproveitar o que já digitou. A navegação pelos diretórios e a manipulação de arquivos virão nas duas aulas seguintes, apoiadas no que você construir agora.

## Terminal, console e shell: quem é quem

### Três palavras que costumam ser usadas como sinônimos

No dia a dia, as pessoas dizem "abre o terminal", "roda no console", "digita no shell" como se fosse tudo a mesma coisa. Na conversa informal, isso não atrapalha. Mas, para entender o que acontece quando você digita um comando, vale separar os conceitos.

O **terminal** é o meio de entrada e saída de texto: o lugar onde você digita e onde as respostas aparecem. O nome vem dos equipamentos das décadas de 1960 e 1970 — um teclado e uma tela, ou um teclado e uma impressora — que ficavam nas pontas (nos "terminais") dos cabos ligados a um computador central compartilhado por muitas pessoas [@tanenbaum2016]. Hoje esses aparelhos são peças de museu, e o que usamos é um **emulador de terminal**: um programa gráfico, que abre em uma janela e imita o comportamento daqueles equipamentos. Cada ambiente de desktop traz o seu: o Terminal do GNOME, o Konsole do KDE Plasma, o Terminal do Xfce, todos apresentados no Módulo 4.

O **console** era, originalmente, o terminal principal, ligado diretamente ao computador e usado pelo operador. No Linux atual, a palavra designa os **consoles virtuais**: telas de texto em tela cheia, sem interface gráfica, oferecidas pelo próprio kernel. Você pode alternar para um deles com combinações como Ctrl+Alt+F3 e voltar ao ambiente gráfico com Ctrl+Alt+F1 ou Ctrl+Alt+F2, conforme a distribuição. Em um servidor sem ambiente gráfico, o console é tudo o que se vê no monitor.

O **shell** é o programa que roda dentro do terminal e conversa com você. É ele quem exibe o *prompt*, lê a linha que você digitou, interpreta o que ela significa, localiza os programas pedidos, manda executá-los e devolve o controle para o próximo comando. A palavra significa "casca" ou "concha": o shell é a camada externa que envolve o kernel e o torna acessível às pessoas [@shotts2019].

Em resumo: o terminal é a janela; o shell é o interlocutor que atende dentro dela. Você pode trocar de terminal e continuar com o mesmo shell, ou manter o terminal e trocar de shell. A figura a seguir mostra como essas peças se empilham entre você e o equipamento.

::: figura tipo=camadas | titulo=Camadas entre o usuário e o hardware ao usar a linha de comando
Usuário: digita comandos e lê as respostas
Emulador de terminal: janela que recebe o teclado e exibe o texto
Shell: interpreta a linha digitada e inicia os programas
Programas e utilitários: executam a tarefa pedida, como ls ou date
Kernel: controla processos, arquivos e dispositivos
Hardware: processador, memória, disco, teclado e tela
:::

### Como abrir um terminal

Há várias formas, todas equivalentes:

- procurar por "Terminal" no menu de aplicativos ou na visão geral de atividades do seu ambiente gráfico;
- usar o atalho Ctrl+Alt+T, disponível no Ubuntu e em muitas outras distribuições;
- no gerenciador de arquivos, clicar com o botão direito em uma área vazia de uma pasta e escolher "Abrir no terminal" ou opção equivalente, quando existir. Nesse caso, o shell já começa naquela pasta.

Ao abrir, você verá uma janela com uma linha de texto terminada em `$` e um cursor piscando. Essa linha é o *prompt*, que examinaremos em detalhe mais adiante.

::: saiba O terminal dentro do navegador e de outros programas
Você encontrará terminais em lugares inesperados: dentro de editores de código, em painéis de administração de serviços de hospedagem, em aplicativos de celular para acesso remoto. Todos são emuladores de terminal, e dentro deles roda um shell como o que você está aprendendo. O que você estudar nesta apostila vale em qualquer um desses contextos, inclusive ao acessar um servidor remoto por SSH, assunto do Módulo 8.
:::

## Por que usar a linha de comando

### O que a linha de comando oferece

Se o ambiente gráfico é tão confortável, por que alguém escolheria digitar? Os manuais de administração e de linha de comando apontam um conjunto de razões bastante consistente [@shotts2019 @nemeth2018].

**Precisão e economia.** Um comando diz exatamente o que deve ser feito. Renomear trezentas fotos, encontrar todos os arquivos PDF maiores que 10 MB modificados neste mês ou contar quantas vezes um nome aparece em um conjunto de documentos são tarefas de uma linha no terminal e de muitos minutos — ou de impossibilidade prática — com o mouse.

**Repetição e automação.** Um comando digitado pode ser repetido com duas teclas, guardado em um arquivo de texto e executado de novo amanhã. Uma sequência de comandos pode virar um *script*, um pequeno programa que faz a tarefa sozinho, como você verá no Módulo 8. Cliques não se guardam.

**Comunicação.** É muito mais fácil e seguro ensinar alguém por texto ("execute `df -h` e me envie o resultado") do que descrever em qual menu clicar, ainda mais quando os menus mudam de uma versão para outra e de um ambiente gráfico para outro. Por isso, a documentação e os fóruns de ajuda usam quase sempre comandos.

**Universalidade.** O ambiente gráfico varia: GNOME, KDE Plasma e Xfce têm aparências e menus diferentes. A linha de comando é praticamente a mesma em todas as distribuições. E há máquinas em que ela é a única opção: servidores, em geral, não têm ambiente gráfico instalado, para economizar recursos e reduzir a exposição a falhas.

**Leveza e acesso remoto.** O texto consome pouquíssimos recursos e trafega bem mesmo em conexões lentas, o que torna possível administrar um computador do outro lado do país com conforto.

**Recuperação.** Quando o ambiente gráfico não inicia, é pelo console que se conserta o sistema.

### O que ela exige e quando o gráfico é melhor

Seria desonesto dizer que só há vantagens. A linha de comando não mostra o que é possível fazer: é preciso saber, ou saber onde procurar, o nome do comando. Ela pede digitação exata e, em regra, não pergunta "tem certeza?" antes de executar. E é inadequada para tarefas visuais por natureza, como editar uma foto ou diagramar um cartaz.

O profissional experiente não escolhe um lado: usa cada interface para aquilo em que ela é melhor, muitas vezes com uma janela de terminal aberta ao lado do gerenciador de arquivos. É essa a postura que propomos a você. A figura a seguir resume a comparação.

::: figura tipo=comparativo | titulo=Interface gráfica e linha de comando: pontos fortes de cada uma
Interface gráfica | Mostra as opções disponíveis; Boa para tarefas visuais; Curva de aprendizagem suave; Varia entre ambientes; Difícil de automatizar
Linha de comando | Exige conhecer os comandos; Boa para tarefas repetitivas; Precisa e fácil de documentar; Igual entre distribuições; Automatizável com scripts
:::

::: exemplo Uma tarefa, dois caminhos
A secretária de uma associação de moradores precisa saber quanto espaço livre resta no computador. Pelo ambiente gráfico, ela abre o gerenciador de arquivos, procura as propriedades do disco e lê o gráfico; o caminho exato depende do ambiente instalado. Pelo terminal, digita um comando que funciona em qualquer distribuição:

```
$ df -h /
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/sda2       234G   61G  162G  28% /
```

Se ela precisar de ajuda, pode copiar essas duas linhas de texto e enviá-las por mensagem ao voluntário que dá suporte, sem tirar foto da tela. O comando `df` será estudado na próxima aula.
:::

## O Bash e os outros shells

### Mais de um shell

O shell é um programa como outro qualquer, e por isso existem vários, criados em épocas diferentes e com propósitos diferentes. O quadro a seguir apresenta os que você tem mais chance de encontrar.

::: quadro titulo=Shells mais comuns em sistemas Linux
| Shell | Nome completo | Característica principal |
|---|---|---|
| `sh` | Bourne shell ou shell POSIX | padrão histórico; base para scripts portáveis |
| `bash` | Bourne-Again SHell | shell do Projeto GNU; padrão interativo na maioria das distribuições |
| `dash` | Debian Almquist shell | pequeno e rápido; faz o papel de `sh` em Debian e Ubuntu |
| `zsh` | Z shell | muito configurável; preenchimento automático avançado |
| `fish` | friendly interactive shell | voltado à facilidade de uso; sintaxe própria |
:::

O **Bash** é o shell desenvolvido pelo Projeto GNU e é o que você encontra, por padrão, ao abrir um terminal no Debian, no Ubuntu, no Fedora e na maioria das outras distribuições. O nome é um trocadilho: *Bourne-Again SHell* faz referência ao shell original de Stephen Bourne, do qual o Bash é sucessor compatível e ampliado [@bash_manual]. Por ser o mais difundido, é nele que quase todos os tutoriais, livros e exemplos se baseiam, e é ele que usaremos em toda a apostila.

O **sh** merece uma explicação. O nome designa, hoje, menos um programa específico e mais um padrão: o conjunto de recursos de shell definido pela norma POSIX, que busca garantir que um *script* funcione em diferentes sistemas da família Unix [@posix2018]. No Debian e no Ubuntu, o arquivo `/bin/sh` é um link para o `dash`, um shell enxuto, usado pelos *scripts* do sistema por ser rápido [@debian_reference]. Ou seja: nessas distribuições, o shell com o qual você conversa é o Bash, e o que roda boa parte dos *scripts* de bastidores é o `dash`.

O **zsh** e o **fish** são alternativas que agradam a muitos usuários pelos recursos interativos, como sugestões enquanto se digita. Podem ser instalados pelo gerenciador de pacotes e experimentados sem prejuízo. A nossa recomendação, porém, é que você aprenda primeiro o Bash: é o que estará disponível em praticamente qualquer servidor que você venha a acessar, e o essencial do que se aprende nele vale para o zsh. O fish tem sintaxe própria em vários pontos, e exemplos escritos para o Bash podem não funcionar nele sem adaptação.

### Como saber qual shell você está usando

A variável `SHELL` guarda o shell padrão da sua conta, e o arquivo `/etc/shells` lista os shells instalados e aceitos pelo sistema:

```
$ echo $SHELL
/bin/bash
$ cat /etc/shells
# /etc/shells: valid login shells
/bin/sh
/usr/bin/sh
/bin/bash
/usr/bin/bash
/bin/dash
/usr/bin/dash
```

Observe, na listagem, os caminhos duplicados (`/bin/bash` e `/usr/bin/bash`): é a fusão do `/usr`, que você conheceu na aula anterior, aparecendo na prática. O comando `echo` e o cifrão antes de `SHELL` serão explicados ainda nesta aula.

## A anatomia do prompt e de um comando

### Lendo o prompt, pedaço por pedaço

O *prompt* é o texto que o shell exibe para avisar que está pronto para receber um comando. No Debian e no Ubuntu, ele tem, por padrão, esta aparência:

```
maria@notebook:~$
```

Nada ali é decorativo. Cada trecho responde a uma pergunta que você deveria se fazer antes de digitar qualquer comando:

- **`maria`** — *quem sou eu?* É o nome da conta com a qual os comandos serão executados.
- **`@`** — lê-se "em" (*at*, em inglês).
- **`notebook`** — *em que máquina estou?* É o nome do computador. Parece dispensável quando se tem um só, mas é essencial para quem acessa outras máquinas remotamente e precisa ter certeza de onde o comando será executado.
- **`:`** — separador.
- **`~`** — *em que diretório estou?* É o diretório de trabalho atual. O til, como você aprendeu, abrevia o diretório pessoal. Se você estiver em `/etc`, o *prompt* mostrará `/etc`; em `/home/maria/Documentos`, mostrará `~/Documentos`.
- **`$`** — *com que poder?* O cifrão indica um usuário comum. Quando o shell pertence ao administrador, o símbolo final é a cerquilha (`#`).

Lendo tudo junto: "usuária maria, na máquina notebook, no diretório pessoal, como usuária comum".

::: atencao
Habitue-se a olhar o símbolo final do *prompt*. O `#` significa que você está como **root**, o administrador, e que nenhum comando será barrado por falta de permissão: um erro de digitação pode afetar o sistema inteiro. Nesta apostila, e em quase toda a documentação, os exemplos que começam com `$` devem ser executados como usuário comum, e os que começam com `#`, como administrador. Em nenhum dos casos o símbolo deve ser digitado: ele faz parte do *prompt*, não do comando.
:::

### O prompt pode ser diferente

A aparência do *prompt* é definida por uma variável do shell chamada `PS1` e pode ser personalizada. Por isso, em outras distribuições, você encontrará formatos diferentes. No Fedora, por exemplo, o padrão tradicional é `[maria@notebook ~]$`. Alguns sistemas exibem o *prompt* em cores; outros mostram apenas `$`. A lógica de leitura é a mesma: procure o usuário, a máquina, o diretório e o símbolo final. A personalização do *prompt* e de outros aspectos do shell fica para quando você estiver mais experiente; por ora, o padrão da distribuição é bem pensado e suficiente.

Nos exemplos desta apostila, para não poluir a página, escrevemos somente o símbolo final (`$` ou `#`) antes de cada comando, e não o *prompt* inteiro.

### Comando, opções e argumentos

Um comando é uma frase, e toda frase tem estrutura. A forma geral é:

```
comando  [opções]  [argumentos]
```

Os colchetes, por convenção da documentação, indicam que aquele elemento é opcional; eles não são digitados. As partes são separadas por **espaços**. Vamos a cada uma delas.

O **comando** é o verbo: o nome do programa a executar. É sempre a primeira palavra da linha. Exemplos: `ls` (listar), `date` (mostrar a data), `echo` (repetir um texto).

As **opções** são os advérbios: modificam o modo como o comando trabalha. Começam com hífen. Em `ls -l`, a opção `-l` pede a listagem em formato longo, detalhado.

Os **argumentos** são os complementos: indicam sobre o que o comando deve agir. Em `ls -l /etc`, o argumento `/etc` diz qual diretório listar. Na maioria dos casos, os argumentos são nomes de arquivos ou de diretórios.

Assim, a linha `ls -l /etc` lê-se: "liste (`ls`), em formato longo (`-l`), o diretório `/etc`". Quando você pressiona Enter, o shell divide a linha nos espaços, entende a primeira palavra como o programa a executar e entrega as demais a ele. A interpretação de cada opção e de cada argumento cabe ao próprio programa [@bash_manual].

### Opções curtas e opções longas

As ferramentas GNU, que formam a base dos comandos do Linux, aceitam dois estilos de opção [@coreutils_manual].

As **opções curtas** têm um hífen e uma letra: `-l`, `-a`, `-h`. São rápidas de digitar e podem ser **agrupadas** depois de um único hífen: `ls -l -a -h` é o mesmo que `ls -lah`. A ordem das letras, em regra, não importa.

As **opções longas** têm dois hifens e uma palavra: `--all`, `--human-readable`, `--help`. São mais demoradas de digitar, porém muito mais legíveis; por isso são preferidas em *scripts* e em instruções escritas para outras pessoas. Não podem ser agrupadas: cada uma leva os seus dois hifens.

Muitas opções existem nos dois formatos, e você pode usar o que preferir: `ls -a` e `ls --all` fazem exatamente o mesmo.

Algumas opções exigem um **valor**. No comando `head -n 5 arquivo.txt`, que mostra as cinco primeiras linhas de um arquivo, o `5` não é um argumento do comando, e sim o valor da opção `-n`. Na forma longa, o valor costuma ser ligado por um sinal de igual: `head --lines=5 arquivo.txt`.

::: exemplo Decompondo três comandos
Pratique a leitura identificando cada parte.

`uname -r` — comando `uname`; opção curta `-r`; nenhum argumento. Mostra a versão do kernel em uso.

`ls -lh --all /var/log` — comando `ls`; duas opções curtas agrupadas (`-l` e `-h`), uma opção longa (`--all`) e um argumento (`/var/log`). Lista em formato longo, com tamanhos legíveis, incluindo ocultos, o conteúdo de `/var/log`.

`cal -3` — comando `cal`; opção `-3`; nenhum argumento. Mostra o calendário do mês anterior, do atual e do próximo, lado a lado.
:::

### Erros de sintaxe mais comuns

Quem está começando costuma tropeçar sempre nos mesmos pontos. Conhecê-los poupa muita frustração.

**Esquecer o espaço.** `ls-l` não é "ls com a opção -l": é o pedido para executar um programa chamado `ls-l`, que não existe. O shell responde "comando não encontrado". O mesmo ocorre com `cd..` em vez de `cd ..`.

**Trocar maiúsculas e minúsculas.** Os comandos são, quase todos, escritos em minúsculas, e as opções diferenciam as duas formas: em `ls`, a opção `-r` inverte a ordem e a opção `-R` lista os subdiretórios recursivamente. São coisas completamente diferentes.

**Usar um hífen onde são dois, ou o contrário.** `ls -all` não é a opção longa `--all`: é o agrupamento das opções curtas `-a`, `-l` e `-l`. Por coincidência, funciona; em outros comandos, o resultado pode ser um erro ou, pior, um comportamento inesperado.

**Hifens "tipográficos".** Ao copiar comandos de documentos formatados, de apresentações ou de alguns sites, os dois hifens de uma opção longa podem ter sido trocados automaticamente por um travessão, e as aspas retas, por aspas curvas. O comando parece idêntico, mas falha. Se um comando copiado der erro inexplicável, redigite os hifens e as aspas.

**Ler a mensagem de erro com pressa.** As mensagens do shell são curtas, mas precisas. Em geral, têm o formato "programa: o que deu errado". Leia-as inteiras antes de tentar de novo.

::: exemplo Interpretando mensagens de erro
```
$ dat
bash: dat: comando não encontrado
$ ls -y
ls: opção inválida -- “y”
Tente "ls --help" para mais informações.
$ ls /documentos
ls: não foi possível acessar '/documentos': Arquivo ou diretório inexistente
```

Na primeira, quem reclama é o `bash`: ele não achou nenhum programa chamado `dat` (o correto é `date`). Na segunda, o programa `ls` foi encontrado e executado, mas não reconhece a opção `-y`. Na terceira, o `ls` e suas opções estão corretos; o que não existe é o diretório informado como argumento. Saber **quem** está reclamando indica **onde** está o erro: no nome do comando, na opção ou no argumento. O texto exato das mensagens pode variar um pouco conforme a versão dos programas e da tradução.
:::

## Primeiros comandos

### Um repertório inicial seguro

Os comandos desta seção têm uma qualidade importante para quem está começando: são todos de consulta. Nenhum deles altera ou apaga nada. Experimente à vontade. O quadro a seguir os apresenta; depois, comentaremos cada um.

::: quadro titulo=Primeiros comandos de consulta | fonte=@coreutils_manual
| Comando | O que faz | Exemplo |
|---|---|---|
| `whoami` | mostra o nome do usuário atual | `whoami` |
| `hostname` | mostra o nome da máquina | `hostname` |
| `date` | mostra data e hora | `date +%d/%m/%Y` |
| `cal` | mostra um calendário | `cal 2027` |
| `echo` | exibe um texto ou o valor de uma variável | `echo $HOME` |
| `clear` | limpa a tela do terminal | `clear` |
| `uname` | mostra informações do sistema e do kernel | `uname -a` |
| `history` | lista os comandos já digitados | `history 10` |
| `exit` | encerra o shell | `exit` |
:::

A figura a seguir mostra como fica a tela depois de uma primeira sessão com alguns desses comandos.

::: figura tipo=terminal | titulo=Primeira sessão no terminal com comandos de consulta
$ whoami
maria
$ hostname
notebook
$ date
sex 04 dez 2026 10:15:32 -03
$ uname -sr
Linux 6.12.48+deb13-amd64
$ echo Bom dia, terminal!
Bom dia, terminal!
:::

### whoami e hostname

O comando `whoami` ("quem sou eu?") mostra o nome do usuário em nome de quem os comandos estão sendo executados, e `hostname` mostra o nome da máquina. As duas informações já estão no *prompt*, é verdade. Mas esses comandos são úteis quando o *prompt* foi personalizado, dentro de *scripts* e, principalmente, para tirar a dúvida quando se trabalha com várias contas ou com várias máquinas ao mesmo tempo. Antes de executar algo delicado em um servidor remoto, o administrador cuidadoso confirma com `hostname` se está mesmo onde pensa estar.

### date e cal

Sem opções, `date` mostra a data e a hora atuais, o dia da semana e o fuso horário, no formato definido pelo idioma do sistema. O comando aceita um argumento iniciado pelo sinal de mais, que descreve o formato desejado por meio de códigos: `%d` para o dia, `%m` para o mês, `%Y` para o ano com quatro dígitos, `%H` para a hora e `%M` para os minutos [@coreutils_manual].

```
$ date
sex 04 dez 2026 10:15:32 -03
$ date +%d/%m/%Y
04/12/2026
$ date +%Y-%m-%d
2026-12-04
$ date "+Hoje é %A, %d de %B de %Y"
Hoje é sexta-feira, 04 de dezembro de 2026
```

O terceiro formato, ano-mês-dia, é o que recomendamos na aula anterior para nomes de arquivo. Mais adiante no curso, você usará exatamente esse comando para colocar a data no nome de cópias de segurança. No último exemplo, as aspas são necessárias porque o formato contém espaços: sem elas, o shell dividiria o texto em vários argumentos.

O comando `cal` exibe o calendário do mês corrente. Com um ano como argumento, mostra o ano inteiro; com mês e ano, aquele mês.

```
$ cal
   Dezembro 2026
do se te qu qu se sá
       1  2  3  4  5
 6  7  8  9 10 11 12
13 14 15 16 17 18 19
20 21 22 23 24 25 26
27 28 29 30 31
$ cal 9 2027
```

::: saiba Se o cal não estiver instalado
Em instalações recentes do Debian e do Ubuntu, o `cal` pode não vir instalado. Nesse caso, o shell informa que o comando não foi encontrado, e o Ubuntu costuma sugerir o pacote que o contém. Nessas distribuições, o comando faz parte do pacote `ncal`, que pode ser instalado pelo gerenciador de pacotes; a instalação de pacotes é o tema do Módulo 7. Receber um "comando não encontrado" para um comando que existe é uma situação corriqueira, e a causa, quase sempre, é esta: o programa não está instalado.
:::

### echo e clear

O `echo` repete na tela o que recebe como argumento. Sozinho, parece inútil. Sua importância vem de dois usos: exibir mensagens dentro de *scripts* e, no uso interativo, **mostrar o valor de variáveis** e verificar como o shell interpreta uma linha antes de executá-la de verdade.

```
$ echo Linux é um kernel
Linux é um kernel
$ echo $USER
maria
$ echo "Usuária: $USER, pasta pessoal: $HOME"
Usuária: maria, pasta pessoal: /home/maria
```

O `clear` limpa a tela e leva o *prompt* para o topo. O mesmo efeito é obtido com o atalho Ctrl+L, mais rápido. Nada é apagado de fato: na maioria dos emuladores, basta rolar a janela para cima para rever o conteúdo anterior.

### uname

O `uname` informa dados do sistema em execução. Sem opções, responde apenas `Linux`, o nome do kernel. As opções mais usadas são `-r` (versão do kernel), `-m` (arquitetura da máquina, como `x86_64`), `-n` (nome da máquina) e `-a` (todas as informações de uma vez).

```
$ uname
Linux
$ uname -r
6.12.48+deb13-amd64
$ uname -m
x86_64
```

Os valores mostrados aqui são ilustrativos; os da sua máquina dependem do kernel instalado. Uma observação: o `uname` informa o kernel, e não a distribuição. Para saber a distribuição e a versão, consulte o arquivo `/etc/os-release`, como fez na aula anterior.

### history e exit

O `history` lista, numerados, os comandos que você já digitou. Com um número como argumento, mostra apenas os últimos: `history 10` exibe os dez mais recentes. Voltaremos ao histórico em detalhe na próxima seção.

O `exit` encerra o shell. Em um emulador de terminal, isso normalmente fecha a janela ou a aba. Em um acesso remoto, encerra a conexão. Se você tiver assumido temporariamente a identidade do administrador, `exit` devolve você à sua conta comum. O atalho Ctrl+D, em uma linha vazia, tem o mesmo efeito.

## Trabalhando com eficiência: edição de linha, Tab, histórico e atalhos

### O ciclo de trabalho do shell

Antes de falar dos recursos que economizam digitação, convém fixar o ritmo da conversa com o shell. Ele é sempre o mesmo, e a figura a seguir o representa: o shell mostra o *prompt*, você digita, ele interpreta e executa, a saída aparece, e o *prompt* volta. Enquanto o *prompt* não reaparece, o comando anterior ainda está em execução.

::: figura tipo=ciclo | titulo=Ciclo de funcionamento do shell interativo | fonte=@bash_manual
Prompt: o shell avisa que está pronto
Leitura: você digita e pressiona Enter
Interpretação: a linha é dividida e expandida
Execução: o programa pedido é iniciado
Saída: o resultado aparece na tela
:::

Uma consequência prática: **nada acontece antes do Enter**. Enquanto você está digitando, a linha é apenas um rascunho, que pode ser corrigido, completado ou abandonado. Use isso a seu favor: releia a linha antes de confirmar, sobretudo quando o comando altera ou apaga algo.

### Editando a linha de comando

Não é preciso apagar tudo com a tecla Backspace para corrigir uma letra no início da linha. O Bash usa uma biblioteca de edição de linha chamada Readline, que oferece dezenas de atalhos [@bash_manual]. Os mais úteis no começo são poucos:

- as **setas para a esquerda e para a direita** movem o cursor pela linha;
- **Ctrl+A** leva o cursor ao início da linha e **Ctrl+E**, ao fim (as teclas Home e End costumam fazer o mesmo);
- **Ctrl+U** apaga do cursor até o início da linha e **Ctrl+K**, do cursor até o fim;
- **Ctrl+W** apaga a palavra à esquerda do cursor;
- **Alt+B** e **Alt+F** movem o cursor uma palavra para trás e para a frente.

Um uso típico: você digitou um comando longo e percebeu que errou o nome do programa, lá no início. Em vez de apagar tudo, pressione Ctrl+A, corrija e pressione Enter — o cursor não precisa estar no fim da linha para que o comando inteiro seja executado.

### A tecla Tab: o recurso mais importante desta aula

Se você tivesse de levar desta aula um único hábito, deveria ser este: **use a tecla Tab para completar**. O preenchimento automático (*tab completion*) funciona assim: você digita o início do nome de um comando, de um arquivo ou de um diretório e pressiona Tab. O shell procura o que combina com o que foi digitado.

- Se houver **uma única possibilidade**, o shell completa o nome.
- Se houver **várias**, o shell completa até onde elas coincidem e espera. Pressionar Tab mais uma vez (isto é, duas vezes seguidas) faz o shell listar as possibilidades, para que você digite mais uma ou duas letras e tente de novo.
- Se **não houver nenhuma**, nada acontece, e alguns terminais emitem um aviso sonoro ou piscam a tela.

Além de poupar digitação, o Tab cumpre duas funções valiosas. A primeira é **evitar erros**: um nome completado pelo shell está escrito corretamente, com as maiúsculas, os acentos e os espaços tratados da forma certa. A segunda é **servir de verificação**: se o Tab não completa, é porque o que você digitou não existe naquele lugar — o caminho está errado, a letra maiúscula está trocada ou você não está no diretório em que pensa estar. Você descobre o erro antes de pressionar Enter [@shotts2019].

::: exemplo O Tab em ação
Digite `ls /u` e pressione Tab. Só existe um diretório na raiz começando com "u", e o shell completa para `ls /usr/`. Continue digitando `sh` e pressione Tab: o shell completa para `ls /usr/share/`.

Agora digite `ls /b` e pressione Tab. Nada acontece, pois há duas possibilidades (`bin` e `boot`). Pressione Tab de novo:

```
$ ls /b
bin/  boot/
$ ls /b
```

O shell lista as opções e reescreve a linha para você continuar. Digite `o` e pressione Tab: agora só `boot` combina, e a linha vira `ls /boot/`.

O Tab também completa nomes de comandos. Digite `who` e pressione Tab duas vezes: o shell mostra todos os comandos que começam com essas letras, entre eles `who` e `whoami`.
:::

Nas distribuições Debian e Ubuntu, um pacote complementar chamado `bash-completion` amplia esse recurso e permite completar também opções e argumentos específicos de muitos comandos. Em instalações de desktop, ele normalmente já vem instalado.

### O histórico de comandos

O Bash guarda os comandos que você digita. Durante a sessão, eles ficam na memória; ao encerrar o shell, são gravados no arquivo oculto `~/.bash_history`, no seu diretório pessoal, de onde são recuperados na sessão seguinte [@bash_manual]. Há várias formas de aproveitar esse histórico.

**Setas para cima e para baixo.** A seta para cima traz o comando anterior; pressionada de novo, o anterior a ele, e assim por diante. A seta para baixo faz o caminho inverso. O comando recuperado pode ser editado antes de ser executado. É a forma mais usada de repetir ou corrigir o último comando.

**Busca com Ctrl+R.** Para reencontrar um comando digitado há mais tempo, pressione Ctrl+R e comece a digitar qualquer trecho dele. O shell mostra o comando mais recente que contém aquele trecho. Se não for o desejado, pressione Ctrl+R de novo para ir ao anterior. Quando encontrar, pressione Enter para executá-lo, ou a seta para a direita para trazê-lo à linha e editá-lo. Para desistir da busca, pressione Ctrl+C.

```
(reverse-i-search)`una': uname -r
```

**O comando history.** Lista os comandos com um número. Para reexecutar um deles, digite um ponto de exclamação seguido do número, como `!42`. O atalho `!!` repete o último comando.

::: atencao
O histórico é um arquivo de texto comum, no seu diretório pessoal. Por isso, **nunca digite senhas, chaves ou outros dados sigilosos como parte de uma linha de comando**: eles ficarão gravados em `~/.bash_history` e poderão ser lidos por quem tiver acesso à sua conta ou a uma cópia de segurança dela. Programas bem projetados pedem a senha separadamente, sem exibi-la na tela. Aliás, não se assuste: quando o Linux pede uma senha no terminal, nada aparece enquanto você digita — nem asteriscos. É o comportamento normal.
:::

### Atalhos de controle

Alguns atalhos não editam a linha: enviam sinais de controle ao terminal ou ao programa em execução. O quadro a seguir reúne os essenciais, junto com os de edição já vistos.

::: quadro titulo=Atalhos de teclado essenciais no terminal com Bash | fonte=@bash_manual
| Atalho | Efeito |
|---|---|
| Tab | completa comandos, arquivos e diretórios |
| Seta para cima / para baixo | percorre o histórico de comandos |
| Ctrl+R | busca no histórico |
| Ctrl+A / Ctrl+E | vai ao início / ao fim da linha |
| Ctrl+U / Ctrl+K | apaga até o início / até o fim da linha |
| Ctrl+W | apaga a palavra anterior |
| Ctrl+L | limpa a tela |
| Ctrl+C | interrompe o comando em execução |
| Ctrl+D | indica fim de entrada; em linha vazia, encerra o shell |
:::

**Ctrl+C** é a sua saída de emergência. Ele interrompe o programa que está rodando no terminal e devolve o *prompt*. Use-o quando um comando demorar mais do que deveria, quando a tela estiver despejando texto sem parar ou quando você tiver executado algo por engano. Também serve para abandonar uma linha que você estava digitando e não quer mais: o shell descarta o rascunho e abre uma linha nova.

**Ctrl+D** significa "fim da entrada". Para um programa que está lendo o que você digita, é o aviso de que acabou. Para o shell, em uma linha vazia, equivale a `exit`.

**Ctrl+L** limpa a tela, como o comando `clear`.

Dois atalhos costumam assustar quem os aciona sem querer. **Ctrl+S** congela a exibição do terminal: você digita e nada aparece, como se tudo tivesse travado. A solução é **Ctrl+Q**, que descongela. E **Ctrl+Z** suspende o programa em execução, sem encerrá-lo; o shell mostra uma mensagem com a palavra "Parado" e devolve o *prompt*. O controle de programas suspensos é assunto do Módulo 8; por enquanto, se isso acontecer, digite `fg` e pressione Enter para trazer o programa de volta.

::: atencao
No terminal, **Ctrl+C não copia e Ctrl+V não cola**. Esses atalhos já tinham significado nos terminais muito antes de serem adotados pelos programas gráficos: Ctrl+C interrompe o programa em execução. Quem tenta copiar um texto com Ctrl+C enquanto um comando demorado está rodando acaba cancelando o comando. Os atalhos corretos de copiar e colar estão descritos mais adiante nesta aula.
:::

### Quando o terminal parece travado

É comum o iniciante digitar algo e ficar diante de uma tela que não responde. Quase sempre é uma destas situações, todas com solução simples:

- **O programa ainda está trabalhando.** Aguarde, ou interrompa com Ctrl+C.
- **O programa está esperando que você digite algo.** Alguns comandos, quando executados sem argumentos, ficam lendo o teclado. Encerre a entrada com Ctrl+D ou interrompa com Ctrl+C.
- **Aparece um sinal `>` no lugar do *prompt*.** O shell entendeu que a linha está incompleta, em geral por causa de uma aspa aberta e não fechada. Feche a aspa e pressione Enter, ou cancele com Ctrl+C.
- **Você entrou em um programa de tela cheia**, como um visualizador de manual. Na maior parte deles, a tecla `q` encerra.
- **A exibição foi congelada com Ctrl+S.** Pressione Ctrl+Q.

## Variáveis de ambiente: uma introdução

### O que é uma variável

Uma **variável** é um nome associado a um valor, guardado na memória do shell. As **variáveis de ambiente** são aquelas que o shell repassa aos programas que ele inicia, formando o "ambiente" em que cada programa roda: quem é o usuário, onde fica a pasta pessoal, qual é o idioma, onde procurar os comandos. Por convenção, seus nomes são escritos em maiúsculas [@newham2005].

Para ver o valor de uma variável, usa-se o `echo` com um cifrão antes do nome. O cifrão é a instrução para o shell substituir o nome pelo conteúdo, antes de executar o comando:

```
$ echo USER
USER
$ echo $USER
maria
$ echo $HOME
/home/maria
$ echo $LANG
pt_BR.UTF-8
```

Compare as duas primeiras linhas: sem o cifrão, `USER` é só uma palavra; com ele, é a referência à variável. O comando `printenv`, sem argumentos, lista todas as variáveis de ambiente da sessão. O quadro a seguir destaca as que você mais vai encontrar.

::: quadro titulo=Variáveis de ambiente mais comuns
| Variável | Conteúdo | Exemplo de valor |
|---|---|---|
| `USER` | nome do usuário da sessão | `maria` |
| `HOME` | caminho do diretório pessoal | `/home/maria` |
| `PATH` | diretórios em que o shell procura os comandos | `/usr/local/bin:/usr/bin:/bin` |
| `SHELL` | shell padrão do usuário | `/bin/bash` |
| `PWD` | diretório de trabalho atual | `/home/maria/Documentos` |
| `LANG` | idioma e codificação de caracteres | `pt_BR.UTF-8` |
:::

Você já conhece o efeito de uma delas sem saber: o til (`~`) que abrevia o diretório pessoal corresponde ao valor de `HOME`. E são as variáveis de idioma, como `LANG`, que fazem os programas exibir mensagens em português e o `date` escrever "sex" em vez de "Fri".

### PATH: onde o shell procura os comandos

Na aula anterior, você viu que os programas ficam em diretórios como `/usr/bin`. Como o shell sabe que, ao digitar `date`, deve executar o arquivo `/usr/bin/date`? A resposta está na variável `PATH`. Ela contém uma lista de diretórios separados por dois-pontos:

```
$ echo $PATH
/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games
```

Quando você digita um nome de comando que não contém barra, o shell percorre esses diretórios **na ordem em que aparecem**, da esquerda para a direita, procurando um arquivo executável com aquele nome. O primeiro que encontrar é executado. Se percorrer a lista toda sem achar, responde "comando não encontrado" [@bash_manual]. O valor exato da variável muda de uma distribuição para outra e entre o usuário comum e o administrador; o conteúdo acima é o típico de uma conta comum no Debian.

Três consequências práticas decorrem desse mecanismo.

**"Comando não encontrado" tem só três causas possíveis:** o nome foi digitado errado; o programa não está instalado; ou está instalado em um diretório que não consta do `PATH`.

**O diretório atual não faz parte do `PATH`.** Diferentemente do que acontecia no antigo MS-DOS e no Prompt de Comando do Windows, o shell do Linux não procura programas no diretório em que você está. Para executar um programa ou *script* que esteja no diretório atual, é preciso indicar o caminho, usando o ponto que você aprendeu na aula anterior: `./meu_script.sh`. Trata-se de uma medida de segurança: impede que um arquivo malicioso chamado `ls`, deixado em uma pasta qualquer, seja executado no lugar do comando verdadeiro.

**A ordem importa.** Como `/usr/local/bin` vem antes de `/usr/bin`, um programa instalado pelo administrador em `/usr/local/bin` tem precedência sobre o de mesmo nome fornecido pela distribuição. É exatamente para isso que o `/usr/local` existe.

Alterar variáveis de ambiente e tornar a alteração permanente envolve editar arquivos de configuração do shell, como o `~/.bashrc`. Deixaremos isso para o Módulo 8, quando você estudar *scripts*. Por ora, basta saber consultá-las e entender o papel do `PATH`.

### type e which: que comando é esse?

Nem tudo o que você digita no terminal é um programa guardado em disco. O shell reconhece quatro categorias principais de comando [@shotts2019]:

- **programas executáveis**, arquivos localizados por meio do `PATH`, como `/usr/bin/date`;
- **comandos internos** (*builtins*), que fazem parte do próprio shell e não existem como arquivo separado, como `cd`, `echo`, `history` e `exit`;
- **apelidos** (*aliases*), nomes curtos definidos para comandos mais longos;
- **funções**, pequenos trechos de programa definidos no shell.

O comando `type` informa em qual categoria um nome se encaixa:

```
$ type date
date é /usr/bin/date
$ type cd
cd é um comando interno do shell
$ type ls
ls está apelidada para `ls --color=auto'
```

O terceiro resultado revela algo interessante: no Debian e no Ubuntu, quando você digita `ls`, o que o shell executa de fato é `ls --color=auto`. É um apelido definido na configuração padrão da conta, e é por causa dele que as listagens aparecem coloridas. A redação das mensagens do `type` pode variar conforme a versão e a tradução do Bash.

O comando `which` é mais limitado: ele apenas percorre o `PATH` e mostra o caminho do executável que seria encontrado.

```
$ which date
/usr/bin/date
$ which cd
$
```

Para `cd`, o `which` não mostra nada, porque `cd` não é um arquivo. Por conhecer apelidos e comandos internos, o `type` dá a resposta mais fiel ao que o shell realmente fará, e é o que recomendamos. A opção `type -a nome` mostra todas as ocorrências de um nome, na ordem de precedência.

## Copiar e colar no terminal e cuidados com comandos da internet

### Como copiar e colar

Já avisamos que Ctrl+C e Ctrl+V não fazem, no terminal, o que fazem nos outros programas. Há duas formas de copiar e colar texto em um emulador de terminal no Linux.

**Atalhos com Shift.** Selecione o texto com o mouse e use **Ctrl+Shift+C** para copiar e **Ctrl+Shift+V** para colar. São os atalhos adotados pela maioria dos emuladores de terminal, como os do GNOME e do Xfce e o Konsole. As mesmas ações estão disponíveis no menu que se abre com o botão direito do mouse.

**Seleção primária e botão do meio.** Os ambientes gráficos do Linux mantêm uma segunda área de transferência, chamada seleção primária: todo texto selecionado com o mouse fica automaticamente disponível e pode ser colado com um clique do **botão do meio** (a rodinha) do mouse, sem nenhum atalho. É rápido, mas requer atenção, pois um clique acidental na rodinha cola o que estiver selecionado.

Ao copiar um comando desta apostila ou de um tutorial, não copie o símbolo do *prompt* (`$` ou `#`) nem as linhas de saída: copie apenas o comando.

### Por que é preciso cuidado ao colar

Colar um comando é mais arriscado do que parece, por dois motivos.

O primeiro é mecânico: se o texto copiado contiver uma quebra de linha no final, o comando pode ser **executado imediatamente ao ser colado**, sem que você tenha a chance de lê-lo e pressionar Enter. Em um texto com várias linhas, cada uma é executada em sequência. Vários emuladores e versões recentes do Bash atenuam o problema com um recurso que insere o texto colado como bloco e aguarda a confirmação, mas você não deve contar com isso em todas as máquinas.

O segundo é de confiança. A internet está cheia de tutoriais que mandam "abrir o terminal e colar" uma linha. A maior parte é bem-intencionada; uma parte está desatualizada ou foi escrita para outra distribuição; e uma parte é maliciosa. Há ainda páginas que usam truques para que o texto copiado seja diferente do texto exibido. Executar um comando que você não entende é entregar a sua conta — e, se ele for executado como administrador, o computador inteiro — a quem escreveu o comando. As orientações gerais de segurança de não executar programas de origem desconhecida, reunidas na cartilha do CERT.br, aplicam-se integralmente aos comandos de terminal [@certbr].

::: atencao
Desconfie de qualquer instrução que peça para executar, como administrador, um comando que você não compreende. Redobre o cuidado com: linhas que começam com `sudo`; linhas que baixam algo da internet e o entregam diretamente a um shell (reconhecíveis por um endereço web seguido de uma barra vertical e de `sh` ou `bash`); comandos com `rm` acompanhado das opções `-r` e `-f`; e comandos que gravam em arquivos de `/dev`. Você entenderá cada um desses elementos ao longo do curso. Até lá, a regra é: se não sabe o que faz, não execute.
:::

### Um roteiro para avaliar um comando antes de executar

Adote o hábito de seguir estes passos sempre que encontrar um comando em um site, vídeo ou fórum:

1. **Verifique a fonte.** A documentação oficial da sua distribuição e os manuais do próprio sistema são as fontes mais confiáveis. Em fóruns, observe a data da resposta e para qual distribuição e versão ela foi escrita.
2. **Leia o comando inteiro, parte por parte.** Identifique o nome do comando, as opções e os argumentos, como você aprendeu nesta aula.
3. **Pesquise o que não conhece.** Use `type` para saber que comando é aquele e consulte a ajuda dele, por exemplo com a opção `--help`. Os recursos de ajuda serão estudados em profundidade na última aula deste módulo.
4. **Cole primeiro em um editor de texto.** Assim você vê o que realmente foi copiado, sem risco de execução automática.
5. **Pergunte-se de que privilégio o comando precisa.** Se uma tarefa simples exige `sudo`, entenda o porquê antes de aceitar.
6. **Na dúvida, teste em uma máquina virtual.** O laboratório que você montou no Módulo 3 existe para isso, e um *snapshot* permite desfazer qualquer estrago.

::: saiba O que é o sudo que aparece em tantos tutoriais
O `sudo` é um comando que permite a um usuário autorizado executar outro comando com os privilégios do administrador, depois de confirmar a própria senha. Ele é necessário para tarefas que alteram o sistema, como instalar programas. O funcionamento do `sudo`, as contas de usuário e o princípio do privilégio mínimo são temas do Módulo 6. Nesta aula e nas próximas deste módulo, nenhuma atividade exige `sudo`: se você se vir tentado a usá-lo para fazer um exemplo funcionar, pare e revise o que digitou.
:::

::: exemplo Analisando um comando encontrado em um fórum
Maria quer saber qual versão da distribuição está instalada e encontra, em um fórum, a sugestão: `cat /etc/os-release`. Antes de executar, ela analisa.

O comando é `cat`. Ela confere com `type cat`, que responde `cat é /usr/bin/cat`: é um programa do sistema. Não há opções. O argumento é `/etc/os-release`, um caminho absoluto para um arquivo de configuração que ela já conhece da aula anterior. Não há `sudo`, nada é baixado da internet, e o comando apenas exibe um arquivo de texto. Conclusão: é seguro. Ela digita o comando, usando Tab para completar o caminho, e lê o resultado.

Na mesma página, outra resposta sugere uma linha longa, iniciada por `sudo`, que baixa um arquivo de um endereço desconhecido e o executa. Maria não entende o que a linha faz, e a tarefa — apenas consultar uma informação — não justifica privilégios de administrador. Ela ignora a sugestão.
:::

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você fará a sua primeira sessão completa de trabalho no terminal. Todos os comandos são de consulta e podem ser executados com tranquilidade na sua conta de usuário comum. Reserve cerca de uma hora e meia. Anote as respostas pedidas em um caderno ou em um documento de texto: você vai precisar delas para conferir o gabarito dos exercícios.

**Passo 1 – Abra o terminal e leia o prompt.** Abra o emulador de terminal do seu ambiente gráfico. Copie para o caderno o *prompt* exatamente como aparece e identifique cada parte: usuário, máquina, diretório atual e símbolo final. Confirme as informações com os comandos a seguir.

```
$ whoami
$ hostname
$ echo $HOME
```

**Passo 2 – Descubra o seu shell.** Execute `echo $SHELL` e `cat /etc/shells`. Anote qual é o seu shell padrão e quantos shells diferentes estão instalados (lembre-se de que os caminhos em `/bin` e em `/usr/bin` são o mesmo arquivo).

**Passo 3 – Explore date e cal.** Execute `date`. Em seguida, usando os códigos de formato vistos na aula, faça o `date` exibir: a data no formato dia/mês/ano; apenas a hora e os minutos, separados por dois-pontos; e a frase "Relatório gerado em" seguida da data no formato ano-mês-dia. Se o `cal` estiver instalado, exiba o calendário do mês e do ano do seu nascimento e descubra em que dia da semana você nasceu.

**Passo 4 – Consulte o sistema.** Execute `uname`, `uname -r`, `uname -m` e `uname -a`. Anote a versão do kernel e a arquitetura. Compare a saída de `uname -a` com as anteriores e identifique onde cada informação aparece.

**Passo 5 – Provoque erros de propósito.** Digite os comandos a seguir, um por vez, e, para cada um, anote a mensagem de erro e explique quem está reclamando (o shell ou o programa) e por quê.

```
$ Date
$ ls-l
$ uname -y
$ ls /naoexiste
```

**Passo 6 – Treine o Tab.** Digite `ls /e` e pressione Tab; depois `h` e Tab duas vezes. Quantos nomes em `/etc` começam com "h"? Complete até `/etc/hostname`, mas, em vez de pressionar Enter, vá ao início da linha com Ctrl+A, apague a palavra `ls` e escreva `cat` no lugar. Só então execute. Repita o exercício para chegar a `/usr/share/doc` digitando o menor número possível de teclas e anote quantas foram necessárias.

**Passo 7 – Use o histórico.** Pressione a seta para cima até reencontrar o comando `uname -r` e execute-o de novo. Depois pressione Ctrl+R, digite `date` e veja qual comando aparece; pressione Ctrl+R mais uma vez para ver o anterior. Cancele com Ctrl+C. Execute `history 15` e reexecute um dos comandos pelo número, com o ponto de exclamação.

**Passo 8 – Treine a saída de emergência.** Execute o comando `cat`, sem argumentos. O *prompt* não volta: o programa está esperando que você digite. Escreva uma frase e pressione Enter; observe que o `cat` a repete. Encerre com Ctrl+D. Execute `cat` de novo e, desta vez, interrompa com Ctrl+C. Por fim, pressione Ctrl+S, digite `whoami` e Enter (nada aparecerá), e então pressione Ctrl+Q para descongelar.

**Passo 9 – Investigue o PATH e os tipos de comando.** Execute `echo $PATH` e copie para o caderno os diretórios, um por linha, na ordem. Em seguida, use `type` para classificar os seguintes nomes: `ls`, `cd`, `date`, `echo`, `history`, `uname`, `exit`, `clear`. Monte um pequeno quadro com duas colunas: "comando interno do shell" e "programa em disco". Para os programas, anote em qual diretório do `PATH` cada um está.

**Passo 10 – Copie e cole com segurança.** Abra um editor de texto gráfico e escreva nele o comando `echo "Copiado com sucesso"`. Selecione, copie e cole no terminal com Ctrl+Shift+V. Depois, selecione no terminal a saída do comando e cole-a no editor usando o botão do meio do mouse. Encerre a sessão com `exit`.

### Exercícios de fixação

**Questão 1.** Explique a diferença entre terminal (emulador de terminal) e shell. Qual dos dois é responsável por interpretar a linha que você digita?

**Questão 2.** Observe o *prompt* `root@servidor:/etc#`. Quem é o usuário, qual é a máquina, qual é o diretório atual e o que o último símbolo indica?

**Questão 3.** No comando `ls -lh --all /var/log`, identifique o comando, as opções curtas, a opção longa e o argumento.

**Questão 4.** Um usuário digitou `ls-la` e recebeu a mensagem "comando não encontrado". A causa do erro é:
a) o programa `ls` não está instalado.
b) a opção `-la` não existe.
c) falta o espaço entre o comando e as opções, e o shell procurou um programa chamado `ls-la`.
d) o diretório atual está vazio.
e) o usuário não tem permissão para listar arquivos.

**Questão 5.** Qual atalho de teclado deve ser usado para interromper um comando que está demorando demais e recuperar o *prompt*?
a) Ctrl+D
b) Ctrl+L
c) Ctrl+A
d) Ctrl+R
e) Ctrl+C

**Questão 6.** Explique o que o shell faz, passo a passo, para localizar o programa quando você digita `date` e pressiona Enter. Mencione a variável envolvida.

**Questão 7.** Por que o comando `which cd` não mostra nenhum caminho, enquanto `type cd` dá uma resposta? O que isso revela sobre o comando `cd`?

**Questão 8.** Cite três cuidados que devem ser tomados antes de executar um comando copiado de um site ou de um fórum.

### Pesquisa complementar orientada

1. No Manual de Referência do GNU Bash, publicado pela Free Software Foundation, localize o capítulo sobre edição de linha de comando (*Command Line Editing*). Escolha cinco atalhos que não foram apresentados nesta aula, teste-os no seu terminal e produza um quadro com o atalho, o efeito e uma situação em que ele seria útil.
2. No Manual do GNU Coreutils, localize a seção dedicada ao comando `date` e a lista de códigos de formato. Produza cinco formatos diferentes de data e hora que seriam úteis no seu trabalho ou estudo (por exemplo, para nomear arquivos ou assinar relatórios), registrando o comando completo e a saída obtida.
3. Na Cartilha de Segurança para Internet, do CERT.br, leia as orientações sobre códigos maliciosos e sobre o uso seguro de programas. Escreva um texto de dez a quinze linhas relacionando três dessas recomendações ao hábito de copiar comandos da internet para o terminal.

## Resumo da aula

Nesta aula você deu os primeiros passos na linha de comando. Aprendeu que o terminal é o programa que oferece a janela de texto, que o console é a tela de texto do próprio sistema e que o shell é o interpretador que lê e executa os seus comandos, sendo o Bash o shell padrão da maioria das distribuições. Viu por que a linha de comando continua indispensável — precisão, repetição, automação, universalidade e acesso remoto — sem deixar de reconhecer que o ambiente gráfico é melhor em muitas tarefas.

Aprendeu a ler o *prompt*, que informa usuário, máquina, diretório e nível de privilégio, e a decompor um comando em nome, opções curtas e longas e argumentos. Praticou comandos de consulta e conheceu os recursos que tornam o trabalho rápido e menos sujeito a erros: a edição de linha, a tecla Tab, o histórico e os atalhos de controle.

Por fim, foi apresentado às variáveis de ambiente, entendeu como o `PATH` determina onde o shell procura os programas, aprendeu a identificar a natureza de um comando com `type` e adotou um roteiro de cuidados para comandos copiados da internet. Os pontos-chave são:

- Terminal é a janela; shell é o programa que interpreta os comandos; o Bash é o shell padrão na maioria das distribuições.
- O *prompt* `maria@notebook:~$` indica usuário, máquina, diretório atual e privilégio; `$` é usuário comum e `#` é root.
- Um comando tem a forma `comando [opções] [argumentos]`, com as partes separadas por espaços; opções curtas usam um hífen e podem ser agrupadas, e as longas usam dois hifens.
- Maiúsculas e minúsculas fazem diferença nos nomes de comandos e nas opções.
- Nada é executado antes do Enter; releia a linha antes de confirmar.
- A tecla Tab completa nomes e ajuda a detectar erros; as setas e Ctrl+R recuperam comandos do histórico.
- Ctrl+C interrompe um programa; Ctrl+D encerra a entrada ou o shell; Ctrl+L limpa a tela; copiar e colar usam Ctrl+Shift+C e Ctrl+Shift+V.
- O shell procura os programas nos diretórios listados em `PATH`, na ordem; o diretório atual não está nessa lista.
- `type` informa se um nome é programa, comando interno ou apelido.
- Não execute comandos que você não entende, sobretudo com privilégios de administrador.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de empresas são inventados.*

A Contábil Araripe é um escritório de contabilidade com seis funcionários em Juazeiro do Norte, no Ceará. Há dois anos, por sugestão de um sobrinho do proprietário, os computadores do atendimento passaram a usar uma distribuição Linux com ambiente gráfico. A mudança deu certo: o pessoal usa navegador, planilhas e o sistema da empresa pela web sem dificuldade. Ninguém ali, porém, havia aberto um terminal.

Wellington, assistente administrativo, é quem "entende de computador" no escritório e resolve os pequenos problemas do dia a dia. Numa manhã, a impressora da recepção parou de responder. Depois de reiniciar o equipamento e o computador sem sucesso, ele buscou a mensagem de erro na internet e encontrou, em um blog, um texto intitulado "Impressora não imprime no Linux: solução definitiva". O texto dizia para abrir o terminal e colar três linhas. Wellington abriu o terminal pela primeira vez, selecionou as três linhas de uma vez e colou.

As duas primeiras foram executadas imediatamente, antes que ele pudesse lê-las. A terceira parou pedindo a senha, e ele a digitou — estranhando que nada aparecesse na tela — e pressionou Enter. Linhas de texto começaram a rolar. Um minuto depois, o *prompt* voltou. A impressora continuou sem funcionar. E, ao reiniciar o computador à tarde, o ambiente gráfico exibiu uma mensagem de erro sobre pacotes com problemas.

O proprietário chamou Ivonete, técnica autônoma que atende empresas da região. A primeira coisa que ela fez foi abrir o terminal e executar `history`. Como os comandos ficam registrados, ela pôde reconstituir exatamente o que havia sido executado. O diagnóstico veio em poucos minutos. O tutorial tinha sido escrito, anos antes, para outra distribuição e para outra versão: a primeira linha acrescentava ao sistema uma fonte de programas de terceiros incompatível com a versão instalada; a segunda atualizava a lista de programas a partir dessa fonte; a terceira, executada como administrador, substituía componentes do sistema de impressão por versões inadequadas. Não havia má-fé no texto, apenas desatualização. Mas a combinação de privilégios de administrador com instruções não compreendidas tinha deixado o sistema inconsistente.

Ivonete desfez as alterações, removeu a fonte de programas indevida e restaurou os componentes originais. Quanto à impressora, o problema era prosaico: o roteador do escritório havia sido trocado na semana anterior, e a impressora de rede tinha recebido outro endereço. Bastou reconfigurá-la no painel de impressoras do ambiente gráfico.

Antes de ir embora, Ivonete sentou-se com Wellington por meia hora. Mostrou como ler o *prompt*, como identificar as partes de um comando e como o símbolo final e a palavra `sudo` indicam o uso de privilégios de administrador. Ensinou-o a colar comandos primeiro em um editor de texto e a conferir a data e a distribuição a que um tutorial se refere. E deixou um combinado: comandos que pedem senha de administrador, só depois de entendidos ou de uma ligação para ela. Wellington, por sua vez, propôs manter um caderno de ocorrências do escritório, com a data, o problema, os comandos executados e o resultado.

**Questões para reflexão**

1. Que características do modo como Wellington colou os comandos impediram que ele os avaliasse antes da execução? Como ele poderia ter procedido?
2. O tutorial não era malicioso, mas causou dano. Que informações sobre a fonte e sobre o contexto do tutorial deveriam ter sido verificadas?
3. De que maneira o histórico de comandos ajudou no diagnóstico? Que riscos esse mesmo recurso pode representar e como reduzi-los?
4. O problema real da impressora era simples e foi resolvido pelo ambiente gráfico. O que esse desfecho ensina sobre a escolha entre interface gráfica e linha de comando e sobre investigar a causa antes de aplicar soluções prontas?
5. Avalie o combinado proposto por Ivonete e o caderno de ocorrências sugerido por Wellington. Que outras práticas simples um pequeno escritório poderia adotar para lidar com problemas técnicos com segurança?
