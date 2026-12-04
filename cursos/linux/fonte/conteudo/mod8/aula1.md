# Processos e serviços

## Objetivos de aprendizagem

- Diferenciar programa, processo e serviço, reconhecendo os atributos básicos de um processo (PID, PPID, dono, estado e prioridade).
- Listar e acompanhar processos com `ps`, `top`, `htop`, `pstree` e `pgrep`, interpretando as colunas mais importantes.
- Encerrar, pausar e retomar processos por meio de sinais, escolhendo entre `TERM` e `KILL` de forma consciente.
- Controlar tarefas em primeiro e segundo plano e ajustar a prioridade de execução com `nice` e `renice`.
- Gerenciar serviços com `systemctl` e consultar registros do sistema com `journalctl` e os arquivos de `/var/log`.
- Agendar tarefas com o `cron` e aplicar um roteiro de diagnóstico para um computador lento.

## Introdução

Até aqui você aprendeu a instalar o Linux, a usar o ambiente gráfico, a navegar pela árvore de diretórios, a cuidar de usuários e permissões e a instalar programas com o APT. Em todos esses momentos, havia algo acontecendo nos bastidores que ainda não paramos para olhar de perto: cada comando digitado, cada janela aberta e cada atualização baixada existiu, durante algum tempo, como um **processo** na memória do computador. Nesta aula, vamos acender a luz dessa sala de máquinas.

Pense em uma cozinha de restaurante. A receita escrita no caderno é o programa: está lá, parada, e pode ser consultada quantas vezes for preciso. O prato sendo preparado é o processo: tem um cozinheiro responsável, ocupa uma boca do fogão, consome ingredientes, tem começo, meio e fim. E há tarefas que ficam o expediente inteiro em andamento, sem que nenhum cliente as tenha pedido diretamente, como manter o forno aquecido e a louça lavada: são os serviços. Administrar um sistema Linux é, em boa parte, saber o que está "no fogo", quem pediu, quanto está consumindo e o que fazer quando uma panela começa a transbordar.

Esse conhecimento tem utilidade imediata. O navegador travou e a janela não fecha? O notebook ficou lento de repente e a ventoinha disparou? O servidor de impressão do escritório parou de responder depois da queda de energia? A cópia de segurança precisa rodar sozinha toda noite? Todas essas situações são resolvidas com as ferramentas desta aula. E você vai perceber que elas conversam com o que já estudou: os filtros e *pipes* do Módulo 6 ajudam a ler listas de processos, as permissões explicam por que você não consegue encerrar o processo de outra pessoa, e o `sudo` aparece sempre que mexemos em serviços do sistema.

Vamos caminhar do simples para o complexo: primeiro entender o que é um processo, depois observá-lo, depois interferir nele, e só então chegar aos serviços que o sistema inicia sozinho, aos registros que eles deixam e ao agendamento de tarefas. No final, um roteiro prático de diagnóstico reúne tudo.

## Do programa ao processo

### Programa, processo e serviço

Um **programa** é um arquivo guardado no disco que contém instruções: `/usr/bin/firefox`, `/usr/bin/ls`, um script que você escreveu. Enquanto ninguém o executa, ele é apenas um arquivo, sujeito às permissões que você estudou no Módulo 6. Um **processo** é um programa em execução, junto com tudo o que o sistema precisa manter para que ele funcione: a região de memória que ocupa, os arquivos que abriu, o usuário em nome de quem roda, o diretório em que está trabalhando e o ponto exato em que a execução se encontra. A literatura de sistemas operacionais resume essa ideia dizendo que o programa é uma entidade passiva e o processo, uma entidade ativa [@silberschatz2015 @tanenbaum2016].

A distinção importa porque um mesmo programa pode dar origem a vários processos ao mesmo tempo. Se você abrir três terminais, haverá três processos do `bash`, cada um com seu próprio histórico em memória, seu diretório atual e suas variáveis. Encerrar um deles não afeta os outros. Da mesma forma, se a `maria` e o `joao` estiverem conectados à mesma máquina, cada um terá seus processos, e o kernel impedirá que um interfira nos do outro.

Um **serviço** (também chamado de *daemon*, na tradição Unix) é um processo que roda em segundo plano, normalmente sem janela e sem terminal, e que costuma ser iniciado junto com o sistema para atender a pedidos: o serviço de impressão espera documentos, o serviço de rede mantém a conexão, o serviço de agendamento espera a hora de disparar tarefas. Você os reconhece muitas vezes pelo nome terminado em `d`, de *daemon*: `sshd`, `cupsd`, `systemd`, `crond`.

### Como o kernel faz tudo "ao mesmo tempo"

Um processador com quatro núcleos executa, a rigor, quatro coisas simultaneamente. No entanto, um sistema comum mantém centenas de processos. A mágica está no **escalonador** do kernel: ele entrega a cada processo uma pequena fatia de tempo de processador, interrompe, passa a vez ao próximo, e repete isso milhares de vezes por segundo. Como as trocas são muito rápidas, temos a impressão de que tudo roda em paralelo. Esse revezamento é chamado de multiprogramação ou multitarefa e é uma das funções centrais de qualquer sistema operacional moderno [@tanenbaum2016 @machado2013].

Na prática, a maioria dos processos passa quase todo o tempo sem pedir processador: estão esperando você apertar uma tecla, um pacote chegar pela rede, o disco responder. Por isso uma máquina com centenas de processos pode estar praticamente ociosa. O problema aparece quando vários processos querem processador de verdade ao mesmo tempo, ou quando a memória acaba. É aí que você entra.

### Os atributos de um processo

Cada processo carrega uma espécie de crachá. Os campos que você mais vai usar são:

- **PID** (*Process ID*): número único que identifica o processo enquanto ele existe. É o "CPF" temporário do processo; quase todos os comandos desta aula recebem um PID como argumento.
- **PPID** (*Parent Process ID*): o PID do processo que o criou. Todo processo tem um pai; quando você digita `ls` no terminal, o `bash` é o pai e o `ls` é o filho.
- **Usuário dono** (UID): em nome de quem o processo roda. É isso que define o que ele pode ler, gravar e executar.
- **Estado**: o que o processo está fazendo neste instante (rodando, dormindo, parado, etc.).
- **Prioridade** e valor de *nice*: o quanto o escalonador deve favorecê-lo.
- **Terminal de controle** (TTY): o terminal ao qual o processo está ligado, se houver. Serviços normalmente não têm terminal e aparecem com `?` nessa coluna.

O primeiro processo criado pelo kernel na inicialização recebe o PID 1. Nas distribuições atuais das famílias Debian, Ubuntu, Fedora e na maioria das outras, o PID 1 é o `systemd`, que estudaremos mais adiante. Todos os demais processos descendem dele, direta ou indiretamente, formando uma árvore genealógica [@ward2021]. A figura a seguir mostra um recorte simplificado dessa árvore em um computador de mesa.

::: figura tipo=arvore | titulo=Recorte da árvore de processos de uma estação de trabalho
systemd  # PID 1, pai de todos
  systemd-journald  # coleta os registros
  NetworkManager  # cuida da rede
  cupsd  # serviço de impressão
  cron  # agendador de tarefas
  sshd  # acesso remoto, se instalado
  gdm3  # tela de login gráfica
    gnome-shell  # sessão gráfica da maria
      firefox  # navegador
      gnome-terminal-server  # janelas de terminal
        bash  # shell interativo
          ps  # comando que você digitou
:::

Repare na última linha: o `ps` que lista os processos também é um processo, filho do `bash`, que é filho do terminal gráfico, e assim por diante até o PID 1. Essa relação de parentesco tem consequências práticas. Quando um terminal é fechado, os processos iniciados nele recebem um aviso para encerrar; é por isso que um programa aberto pelo terminal costuma fechar junto com a janela, comportamento que aprenderemos a contornar com o `nohup`.

### Os estados de um processo

Ao longo da vida, um processo alterna entre alguns estados. Os livros de sistemas operacionais usam um modelo de três estados básicos (executando, pronto e bloqueado) [@tanenbaum2016], e o Linux mostra variações desse modelo nas ferramentas de monitoramento, com uma letra para cada situação. O quadro a seguir traz as letras que você verá na coluna `STAT` do `ps` e na coluna `S` do `top`.

::: quadro titulo=Estados de processo exibidos pelo ps e pelo top | fonte=@manpages
| Letra | Estado | O que significa na prática |
|---|---|---|
| `R` | executando ou pronto (*running*) | está usando o processador ou na fila para usá-lo |
| `S` | dormindo (*sleeping*) | espera um evento, como uma tecla ou um dado da rede |
| `D` | espera não interrompível | aguarda entrada e saída, em geral disco |
| `T` | parado (*stopped*) | foi suspenso, por exemplo com Ctrl+Z |
| `Z` | zumbi (*zombie*) | já terminou, mas o pai ainda não recolheu o resultado |
| `I` | ocioso (*idle*) | tarefa interna do kernel sem trabalho no momento |
:::

Dois desses estados merecem comentário. O estado `D` em muitos processos por muito tempo indica que o disco (ou um compartilhamento de rede) está sendo o gargalo. Já o **zumbi** assusta pelo nome, mas é quase sempre inofensivo: trata-se de um processo que já terminou e não consome memória nem processador; ocupa apenas uma linha na tabela de processos até que o pai leia seu código de saída. Um ou outro zumbi passageiro é normal. Muitos zumbis acumulados apontam para um defeito no programa pai, e a solução é reiniciar o pai, não tentar "matar" o zumbi, que já está morto.

A figura a seguir resume o ciclo de vida típico.

::: figura tipo=ciclo | titulo=Ciclo de vida simplificado de um processo | fonte=@tanenbaum2016
Criação: o pai gera o filho
Pronto: aguarda vez no processador
Executando: usa uma fatia de tempo
Bloqueado: espera disco, rede ou teclado
Término: devolve código de saída
:::

::: saiba O diretório /proc
No Módulo 5 você viu que `/proc` é um sistema de arquivos virtual. Agora dá para entender melhor: para cada processo existe um diretório `/proc/PID`, com arquivos que descrevem seu estado. Experimente `cat /proc/$$/status` (a variável `$$` contém o PID do shell atual) e `ls -l /proc/$$/cwd`, que aponta para o diretório de trabalho do shell. Ferramentas como `ps` e `top` não têm acesso secreto ao kernel: elas simplesmente leem esses arquivos e organizam a informação.
:::

## Observando processos

### O comando ps

O `ps` (*process status*) tira uma fotografia dos processos no instante em que é executado. Sem argumentos, ele mostra muito pouco: apenas os processos ligados ao terminal atual.

```
$ ps
    PID TTY          TIME CMD
   4212 pts/0    00:00:00 bash
   4390 pts/0    00:00:00 ps
```

São quatro colunas: o PID, o terminal (`pts/0` é o primeiro terminal gráfico aberto), o tempo de processador consumido e o comando. Para enxergar o sistema inteiro, existem duas formas consagradas, herdadas de dois ramos históricos do Unix. As duas funcionam em qualquer distribuição; escolha a que preferir e acostume-se a ler ambas, porque você as encontrará em tutoriais e na documentação [@shotts2019 @barrett2024].

A primeira é a sintaxe no estilo BSD, sem hífen:

```
$ ps aux
USER   PID %CPU %MEM    VSZ   RSS TTY   STAT START   TIME COMMAND
root     1  0.0  0.1 168480 12980 ?     Ss   08:02   0:02 /sbin/init
root   412  0.0  0.3  66544 26112 ?     S<s  08:02   0:01 /usr/lib/syste
maria 2101  1.2  4.8 4521660 386k ?     Ssl  08:05   1:14 /usr/bin/gnome
maria 3344  6.5  9.1 3312456 731k ?     Sl   09:10   3:40 /usr/lib/firef
maria 4212  0.0  0.0  11324  5376 pts/0 Ss   10:31   0:00 bash
maria 4391  0.0  0.0  13820  3712 pts/0 R+   10:33   0:00 ps aux
```

As letras significam: `a`, processos de todos os usuários; `u`, formato voltado ao usuário (com dono, consumo e horário); `x`, incluir também os que não têm terminal. O quadro a seguir explica cada coluna.

::: quadro titulo=Colunas da saída de ps aux | fonte=@manpages
| Coluna | Significado |
|---|---|
| `USER` | usuário dono do processo |
| `PID` | identificador do processo |
| `%CPU` | parcela de tempo de processador usada desde que o processo iniciou |
| `%MEM` | parcela da memória física ocupada |
| `VSZ` | memória virtual reservada, em kibibytes |
| `RSS` | memória física realmente em uso, em kibibytes |
| `TTY` | terminal de controle (`?` indica que não há) |
| `STAT` | estado do processo, com letras adicionais |
| `START` | horário ou data de início |
| `TIME` | tempo acumulado de processador |
| `COMMAND` | linha de comando que originou o processo |
:::

Na coluna `STAT`, a primeira letra é o estado do quadro anterior, e as seguintes dão detalhes: `s` indica líder de sessão, `l` indica que o processo tem várias *threads*, `+` que está em primeiro plano no terminal, `<` que tem prioridade elevada e `N` que tem prioridade reduzida. Um erro comum de iniciante é somar a coluna `VSZ` e concluir que a memória acabou: a memória virtual inclui áreas reservadas e bibliotecas compartilhadas e costuma ser muito maior que o uso real. Para avaliar consumo de memória, olhe para `RSS` e `%MEM`.

A segunda forma é a sintaxe no estilo System V, com hífen:

```
$ ps -ef
UID      PID  PPID  C STIME TTY      TIME CMD
root       1     0  0 08:02 ?    00:00:02 /sbin/init
root     412     1  0 08:02 ?    00:00:01 /usr/lib/systemd/systemd-jou
maria   4212  4198  0 10:31 pts/0 00:00:00 bash
maria   4395  4212  0 10:34 pts/0 00:00:00 ps -ef
```

A vantagem do `ps -ef` é mostrar o **PPID**. Observe que o pai do `ps -ef` (PPID 4212) é justamente o `bash` da linha de cima. Quando você precisar descobrir "quem iniciou isto?", é essa coluna que responde.

::: exemplo Encontrando os maiores consumidores de memória
O `ps` aceita a opção `--sort` para ordenar por uma coluna, e a opção `-o` para escolher quais colunas exibir. Combinando com o `head`, que você conhece do Módulo 5, obtemos os cinco processos que mais usam memória:

```
$ ps -eo pid,user,%mem,rss,comm --sort=-%mem | head -n 6
    PID USER     %MEM   RSS COMMAND
   3344 maria     9.1 731204 firefox
   3511 maria     5.3 426880 Isolated Web Co
   2101 maria     4.8 386112 gnome-shell
   3920 maria     3.9 312764 soffice.bin
   3498 maria     2.7 219532 WebExtensions
```

O sinal de menos em `-%mem` pede ordem decrescente. A primeira linha é o cabeçalho, por isso pedimos seis linhas ao `head`. Para ordenar por processador, troque por `--sort=-%cpu`.
:::

### Filtrando: grep, pgrep e pidof

Com centenas de linhas, o natural é filtrar. Você já sabe fazer isso com o `grep`:

```
$ ps aux | grep firefox
maria 3344  6.5  9.1 3312456 731204 ?  Sl 09:10 3:40 /usr/lib/firefox/fi
maria 4402  0.0  0.0   9212   2304 pts/0 S+ 10:36 0:00 grep --color fire
```

Note a pegadinha: a última linha é o próprio `grep`, que contém a palavra procurada em sua linha de comando. Para evitar esse ruído e obter diretamente os PIDs, existe o `pgrep`, que procura processos pelo nome:

```
$ pgrep firefox
3344
$ pgrep -l -u maria bash
4212 bash
4877 bash
```

A opção `-l` mostra o nome ao lado do PID, `-u` restringe a um usuário e `-a` exibe a linha de comando completa. O `pidof nome` faz algo parecido para nomes exatos de programa. Guardar o `pgrep` na memória é útil porque ele tem um irmão, o `pkill`, que usa os mesmos critérios para enviar sinais, como veremos adiante.

### A árvore com pstree

O `pstree` desenha a genealogia dos processos. Com `-p`, inclui os PIDs; com um nome de usuário, mostra apenas os processos daquela pessoa.

```
$ pstree -p maria | head -n 8
systemd(1980)-+-(sd-pam)(1981)
              |-dbus-daemon(2004)
              |-gnome-shell(2101)-+-firefox(3344)-+-{firefox}(3350)
              |                   |               `-Isolated Web(3511)
              |-gnome-terminal-(4198)---bash(4212)---pstree(4410)
              `-pipewire(2012)
```

Os nomes entre chaves são *threads*, linhas de execução dentro do mesmo processo. Se o `pstree` não estiver instalado, ele faz parte do pacote `psmisc` (`sudo apt install psmisc`). Outra forma de ver a árvore é `ps -ef --forest`.

### Monitoramento contínuo com top

Enquanto o `ps` tira uma foto, o `top` mostra um filme: atualiza a tela a cada poucos segundos e ordena os processos pelo uso de processador. Digite `top` e observe; para sair, tecle `q`. A figura a seguir reproduz a parte superior da tela.

::: figura tipo=terminal | titulo=Tela do top em uma estação com 8 GB de memória
top - 10:41:07 up  2:39,  1 user,  load average: 0,42, 0,61, 0,58
Tarefas: 287 total,   1 em exec., 286 dormindo,   0 parado,   0 zumbi
%CPU(s):  4,3 us,  1,2 sy,  0,0 ni, 94,1 id,  0,3 wa,  0,0 hi,  0,1 si
MiB Mem :   7850,4 total,   1320,7 livre,   3411,9 usados,   3117,8 buff/cache
MiB Swap:   2048,0 total,   2048,0 livre,      0,0 usados.   3992,6 mem dispon.

    PID USUARIO   PR  NI    VIRT    RES    SHR S  %CPU  %MEM    TEMPO+ COMANDO
   3344 maria     20   0 3312456 731204 198340 S   6,3   9,1   3:52.18 firefox
   2101 maria     20   0 4521660 386112 141288 S   2,0   4,8   1:19.77 gnome-shell
   4198 maria     20   0  561324  52480  40116 S   0,7   0,7   0:04.02 gnome-terminal
   4420 maria     20   0   14344   4480   3584 R   0,3   0,1   0:00.05 top
      1 root      20   0  168480  12980   9216 S   0,0   0,2   0:02.31 systemd
:::

Vale a pena aprender a ler o cabeçalho, porque ele responde rapidamente à pergunta "o que está errado?" [@nemeth2018]:

- **Primeira linha**: hora atual, tempo ligado (*uptime*), usuários conectados e a **carga média** (*load average*) do último minuto, dos últimos 5 e dos últimos 15 minutos. A carga média indica, grosso modo, quantos processos estavam usando ou esperando processador (e, no Linux, também disco). A referência é o número de núcleos: em uma máquina de quatro núcleos, carga perto de 4 significa processador totalmente ocupado; acima disso, há fila. Você descobre o número de núcleos com `nproc`.
- **Tarefas**: quantos processos existem e em que estado estão.
- **%CPU(s)**: como o tempo de processador se divide. `us` é tempo em programas de usuário, `sy` é tempo do kernel, `id` é tempo ocioso e `wa` é tempo esperando entrada e saída. Um `wa` alto e persistente denuncia disco lento ou sobrecarregado.
- **Mem e Swap**: memória física e área de troca. O campo mais honesto é **mem dispon.** (disponível), não o "livre".

::: atencao
Memória "livre" baixa não é sinal de problema. O Linux usa a memória que sobraria para guardar em *cache* os arquivos lidos do disco (coluna `buff/cache`), o que acelera o sistema, e devolve esse espaço imediatamente quando um programa precisa. O que indica aperto de verdade é a memória **disponível** perto de zero combinada com uso crescente de *swap*. O comando `free -h`, apresentado no Módulo 3, mostra os mesmos números de forma resumida.
:::

Dentro do `top`, algumas teclas mudam a exibição: `P` ordena por processador, `M` por memória, `1` mostra cada núcleo separadamente, `u` filtra por usuário, `k` pede um PID para enviar um sinal e `h` abre a ajuda. Lembre-se de que são teclas sensíveis a maiúsculas.

### O htop

O `htop` é uma alternativa mais amigável: colorida, com barras de uso por núcleo, rolagem com as setas, busca com F3, filtro com F4, visão em árvore com F5 e envio de sinais com F9. Não vem instalado em todas as distribuições, mas está nos repositórios oficiais (`sudo apt install htop`, como você praticou no Módulo 7). Para quem está começando, o `htop` costuma ser a ferramenta do dia a dia; ainda assim, conheça o `top`, porque ele está presente em praticamente qualquer sistema, inclusive servidores mínimos e equipamentos embarcados.

Quem prefere o ambiente gráfico encontra as mesmas informações no Monitor do Sistema do GNOME ou do KDE Plasma, vistos no Módulo 4. As ferramentas gráficas e as de terminal leem as mesmas fontes; a diferença é que as de terminal funcionam também por acesso remoto e quando a interface gráfica travou.

## Sinais: como conversar com um processo

### O que é um sinal

Um **sinal** é um aviso curto que o kernel entrega a um processo. Não carrega dados, apenas um número que representa um pedido ou um acontecimento: "por favor, encerre", "pare por enquanto", "continue", "seu terminal foi fechado". Cada programa pode decidir como reagir à maioria dos sinais, por exemplo salvando arquivos antes de sair, mas existem dois que o programa não consegue interceptar: `KILL` e `STOP`, tratados diretamente pelo kernel [@manpages].

Você já usa sinais sem saber. Quando aperta Ctrl+C no terminal, o processo em primeiro plano recebe o sinal `INT` (interrupção). Quando aperta Ctrl+Z, recebe `TSTP` (suspensão pelo terminal). O quadro a seguir reúne os sinais que um iniciante precisa conhecer; a lista completa aparece com `kill -l` e na página `man 7 signal`.

::: quadro titulo=Sinais mais usados na administração do dia a dia | fonte=@manpages
| Nome | Número | Efeito padrão | Uso típico |
|---|---|---|---|
| `HUP` | 1 | encerra | terminal fechado; alguns serviços releem a configuração |
| `INT` | 2 | encerra | Ctrl+C no terminal |
| `KILL` | 9 | encerra à força | último recurso; não pode ser ignorado |
| `TERM` | 15 | encerra | pedido educado de término; padrão do `kill` |
| `CONT` | 18 | continua | retoma um processo parado |
| `STOP` | 19 | para | congela o processo; não pode ser ignorado |
| `TSTP` | 20 | para | Ctrl+Z no terminal |
:::

### kill, killall e pkill

Apesar do nome dramático, o comando `kill` apenas envia sinais. A sintaxe é `kill [-SINAL] PID`. Sem indicar o sinal, ele envia `TERM`.

```
$ pgrep -l gedit
5120 gedit
$ kill 5120
```

O editor recebe o pedido, tem a chance de fechar arquivos e sai. Se o programa estiver realmente travado e ignorar o `TERM`, aguarde alguns segundos e só então use o `KILL`:

```
$ kill -KILL 5120
```

As formas `kill -9 5120` e `kill -s KILL 5120` são equivalentes. Prefira os nomes aos números: são mais legíveis e não variam entre arquiteturas.

::: atencao
`TERM` é um pedido; `KILL` é uma execução sumária. Com `KILL`, o programa não tem oportunidade de salvar dados, remover arquivos temporários ou encerrar conexões com um banco de dados. Usar `kill -9` como primeira opção é um vício comum e pode corromper arquivos que estavam sendo gravados. A ordem correta é: tentar fechar normalmente; enviar `TERM`; esperar; e só então, se necessário, enviar `KILL`.
:::

Quando não se quer procurar o PID, há dois atalhos. O `killall nome` envia o sinal a todos os processos com aquele nome exato. O `pkill padrão` usa as mesmas regras de busca do `pgrep`:

```
$ killall firefox
$ pkill -u maria -f "soffice.bin"
```

No segundo comando, `-u maria` restringe aos processos da `maria` e `-f` faz a busca na linha de comando completa, não só no nome. Antes de usar `pkill`, rode o mesmo critério com `pgrep -a` para conferir exatamente o que será atingido. Esse hábito de "olhar antes de atirar" é o mesmo que você desenvolveu com o `rm` no Módulo 5.

Há uma regra de permissão simples: um usuário comum só pode enviar sinais aos próprios processos. Para sinalizar processos de outro usuário ou do sistema, é preciso `sudo`. Se você receber "Operação não permitida", verifique na coluna `USER` do `ps` de quem é o processo antes de sair usando `sudo`: talvez você esteja mirando no alvo errado.

::: exemplo Janela gráfica travada
A `maria` está com uma janela do LibreOffice que não responde e cobre parte da tela. Ela abre um terminal (Ctrl+Alt+T) e procede assim:

```
$ pgrep -a soffice
3920 /usr/lib/libreoffice/program/soffice.bin --writer
$ kill 3920
$ sleep 10; pgrep -a soffice
3920 /usr/lib/libreoffice/program/soffice.bin --writer
$ kill -KILL 3920
$ pgrep -a soffice
$
```

O primeiro `kill` não surtiu efeito em dez segundos, então ela recorreu ao `KILL`. A última consulta sem saída confirma que o processo terminou. Ao reabrir o LibreOffice, o recurso de recuperação de documentos provavelmente oferecerá a última versão salva automaticamente. Se até o terminal gráfico estiver inacessível, é possível ir a um console de texto com Ctrl+Alt+F3, fazer login e executar os mesmos comandos; Ctrl+Alt+F1 ou F2 retorna à sessão gráfica, conforme a distribuição.
:::

## Primeiro plano, segundo plano e prioridade

### Controle de tarefas no shell

Quando você executa um comando demorado, o terminal fica "preso" até ele terminar: dizemos que o comando está em **primeiro plano** (*foreground*). O Bash permite colocar comandos em **segundo plano** (*background*), liberando o *prompt* para continuar trabalhando. Esse recurso é chamado de controle de tarefas (*job control*) e é descrito no manual do Bash [@bash_manual].

Para iniciar algo já em segundo plano, acrescente `&` ao final:

```
$ tar -czf fotos.tar.gz Imagens/ &
[1] 5310
$
```

O shell responde com o número da tarefa entre colchetes (`[1]`) e o PID (5310), e devolve o *prompt* imediatamente. O número de tarefa é local daquele terminal; o PID vale para o sistema todo. O comando `jobs` lista as tarefas do terminal atual:

```
$ jobs
[1]+  Executando     tar -czf fotos.tar.gz Imagens/ &
```

Se você já iniciou o comando em primeiro plano e se arrependeu, aperte Ctrl+Z. O processo recebe `TSTP` e fica **parado** (não confunda com encerrado). Então use `bg` para que ele continue em segundo plano, ou `fg` para trazê-lo de volta ao primeiro plano:

```
$ cp -r Videos/ /media/maria/HD-EXTERNO/
^Z
[2]+  Parado         cp -r Videos/ /media/maria/HD-EXTERNO/
$ bg %2
[2]+ cp -r Videos/ /media/maria/HD-EXTERNO/ &
$ fg %2
cp -r Videos/ /media/maria/HD-EXTERNO/
```

O `%2` refere-se à tarefa número 2; sem argumento, `fg` e `bg` atuam sobre a tarefa mais recente, marcada com `+`. Também é possível usar `kill %2` para sinalizar uma tarefa pelo número. A figura a seguir compara as duas situações.

::: figura tipo=comparativo | titulo=Primeiro plano e segundo plano no terminal
Primeiro plano | ocupa o terminal; recebe o teclado; Ctrl+C encerra; Ctrl+Z suspende; iniciado normalmente
Segundo plano | libera o prompt; não lê o teclado; listado por jobs; iniciado com & ou bg; volta com fg
:::

Um erro frequente: colocar em segundo plano um programa que precisa perguntar algo (por exemplo, um `apt install` sem `-y`). Ele ficará parado esperando o teclado, e o `jobs` mostrará "Parado (entrada tty)". Traga-o com `fg`, responda, e pronto. Outra surpresa comum é a saída do programa em segundo plano aparecer no meio do que você está digitando; para evitar, redirecione a saída para um arquivo, como aprendeu no Módulo 6.

### Sobrevivendo ao fechamento do terminal: nohup

Tarefas em segundo plano continuam ligadas ao terminal. Ao fechá-lo (ou ao cair uma conexão remota), o shell envia `HUP` aos filhos, e eles normalmente encerram. Para tarefas longas que devem continuar, use o `nohup`, que faz o comando ignorar esse sinal:

```
$ nohup rsync -a Documentos/ /media/maria/HD-EXTERNO/doc/ &
[1] 5544
nohup: ignorando entrada e anexando saída a 'nohup.out'
```

A saída que iria para a tela passa a ser gravada no arquivo `nohup.out`, no diretório atual; você pode acompanhá-la com `tail -f nohup.out`. Se preferir escolher o arquivo, redirecione: `nohup comando > copia.log 2>&1 &`. Em administração remota, é comum usar também multiplexadores de terminal como `tmux` ou `screen`, que mantêm sessões inteiras vivas; fica aqui a indicação para estudo posterior.

### Prioridade: nice e renice

Nem todo processo tem a mesma urgência. Compactar um arquivo enorme pode demorar um pouco mais sem prejuízo, desde que o navegador continue respondendo. O Linux permite expressar isso com o valor de **gentileza** (*niceness*), um número de -20 a 19. Quanto **maior** o valor, mais "gentil" o processo é com os demais, isto é, **menor** sua prioridade. O padrão é 0. A lógica invertida confunde no início; memorize assim: *nice* alto cede a vez [@nemeth2018 @coreutils_manual].

Para iniciar um comando com gentileza diferente, use `nice -n`:

```
$ nice -n 10 tar -cJf projetos.tar.xz Projetos/ &
```

Para alterar um processo que já está rodando, use `renice`:

```
$ renice -n 15 -p 5310
5310 (process ID) prioridade antiga 10, prioridade nova 15
```

Um usuário comum só pode **aumentar** a gentileza dos próprios processos (ou seja, reduzir a prioridade). Valores negativos, que elevam a prioridade, exigem `sudo`, e devem ser usados com parcimônia: um processo com -20 que entre em laço pode deixar a máquina quase sem resposta. No `top`, a coluna `NI` mostra o valor de gentileza e a coluna `PR`, a prioridade calculada pelo kernel.

::: saiba E a prioridade de disco?
O `nice` atua sobre o uso de processador. Quando o gargalo é o disco, existe o comando `ionice`, que ajusta a classe de prioridade de entrada e saída de um processo. Por exemplo, `ionice -c 3 comando` pede que o comando só use o disco quando ninguém mais estiver usando. O efeito depende do escalonador de disco configurado no kernel, por isso trate-o como um ajuste fino, não como garantia.
:::

## A inicialização do sistema e o systemd

### Do botão de ligar ao PID 1

No Módulo 3 você acompanhou a inicialização do ponto de vista de quem instala: firmware (BIOS ou UEFI), carregador de inicialização (GRUB) e kernel. Falta o último trecho: depois que o kernel está carregado e reconheceu o hardware, ele inicia um único programa, o processo de PID 1, e entrega a ele a responsabilidade de pôr o restante do sistema de pé: montar sistemas de arquivos, configurar a rede, iniciar serviços e apresentar a tela de login [@ward2021]. A figura a seguir mostra a sequência.

::: figura tipo=fluxo | titulo=Etapas da inicialização de um sistema Linux | fonte=@ward2021
Firmware: BIOS ou UEFI testa o hardware e localiza o carregador de inicialização
GRUB: apresenta o menu e carrega o kernel e o disco inicial em memória
Kernel: detecta dispositivos, monta a raiz e inicia o processo de PID 1
systemd: ativa as unidades necessárias, em paralelo, até atingir o alvo padrão
Serviços: rede, registro, impressão, agendador e demais daemons entram em operação
Login: tela gráfica ou console de texto aguarda o usuário
:::

Durante décadas, o PID 1 dos sistemas Unix foi um programa chamado `init`, que executava scripts em sequência, um após o outro (o modelo conhecido como SysV init). Você ainda encontrará referências a ele em livros mais antigos, como o de [@!nemeth2007] e o de [@!ferreira2008]. As principais distribuições adotaram, ao longo da década de 2010, o **systemd**, um gerenciador de sistema e de serviços que inicia tarefas em paralelo, controla dependências entre elas, supervisiona os serviços enquanto rodam e centraliza os registros [@systemd_docs]. Para conferir qual é o PID 1 da sua máquina:

```
$ ps -p 1 -o pid,comm
    PID COMMAND
      1 systemd
```

Algumas distribuições usam outros sistemas de inicialização, e os comandos mudam nelas. Como nossa referência é a família Debian/Ubuntu, e como o systemd também é o padrão em Fedora, RHEL e derivadas, openSUSE e Arch, o que você aprender aqui terá ampla aplicação.

### Unidades e alvos

O systemd organiza tudo o que gerencia em **unidades** (*units*), descritas por pequenos arquivos de texto. O sufixo do nome indica o tipo: `.service` para serviços, `.timer` para agendamentos, `.mount` para pontos de montagem, `.socket` para ativação por conexão, `.target` para grupos de unidades. Os arquivos fornecidos pelos pacotes ficam em `/usr/lib/systemd/system` (ou `/lib/systemd/system`), e os criados ou alterados pelo administrador ficam em `/etc/systemd/system`, que tem precedência [@systemd_docs @debian_reference].

Um **alvo** (*target*) representa um estado do sistema. Os dois que mais interessam são `multi-user.target` (sistema completo em modo texto, típico de servidores) e `graphical.target` (o anterior mais a interface gráfica). O comando `systemctl get-default` mostra qual é o alvo padrão da máquina.

Para ter uma noção do formato, veja o arquivo de unidade de um serviço simples. Você não precisa escrever um agora; basta saber ler.

```
$ systemctl cat cron.service
# /usr/lib/systemd/system/cron.service
[Unit]
Description=Regular background program processing daemon
After=remote-fs.target nss-user-lookup.target

[Service]
ExecStart=/usr/sbin/cron -f -P $EXTRA_OPTS
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

A seção `[Unit]` descreve a unidade e sua ordem em relação a outras; `[Service]` informa qual programa executar e o que fazer se ele falhar; `[Install]` diz a qual alvo o serviço se associa quando é habilitado. O conteúdo exato varia conforme a versão do pacote.

### O comando systemctl

O `systemctl` é o painel de controle do systemd. Consultas podem ser feitas por qualquer usuário; ações que alteram o estado de serviços do sistema exigem `sudo`. Comece sempre pela consulta de estado:

```
$ systemctl status cups
● cups.service - CUPS Scheduler
     Loaded: loaded (/usr/lib/systemd/system/cups.service; enabled;
             preset: enabled)
     Active: active (running) since Mon 2026-11-30 08:02:41 -03; 2h ago
TriggeredBy: ● cups.socket
             ● cups.path
       Docs: man:cupsd(8)
   Main PID: 911 (cupsd)
      Tasks: 1 (limit: 9282)
     Memory: 6.1M
        CPU: 312ms
     CGroup: /system.slice/cups.service
             └─911 /usr/sbin/cupsd -l

nov 30 08:02:41 notebook systemd[1]: Started cups.service - CUPS Sche...
```

Há muita informação aqui, e vale a pena ler com calma:

- **Loaded** informa que o arquivo de unidade foi encontrado e, logo depois do caminho, se o serviço está `enabled` (habilitado para iniciar com o sistema) ou `disabled`.
- **Active** informa o estado atual: `active (running)` significa rodando; `inactive (dead)` significa parado; `failed` significa que tentou iniciar ou estava rodando e terminou com erro.
- **Main PID** é o PID do processo principal; você pode conferi-lo com `ps -p 911`.
- As últimas linhas são os registros mais recentes do serviço, uma mão na roda para diagnóstico.

Perceba que existem duas perguntas independentes: o serviço **está rodando agora**? E o serviço **vai iniciar no próximo boot**? Confundi-las é o erro mais comum de quem começa. O quadro a seguir organiza os subcomandos de acordo com essas duas perguntas.

::: quadro titulo=Subcomandos essenciais do systemctl | fonte=@systemd_docs
| Comando | O que faz | Efeito |
|---|---|---|
| `systemctl status nome` | mostra estado, PID e últimos registros | apenas consulta |
| `sudo systemctl start nome` | inicia o serviço | agora |
| `sudo systemctl stop nome` | encerra o serviço | agora |
| `sudo systemctl restart nome` | encerra e inicia de novo | agora |
| `sudo systemctl reload nome` | relê a configuração sem encerrar | agora |
| `sudo systemctl enable nome` | habilita início automático | próximos boots |
| `sudo systemctl disable nome` | desabilita início automático | próximos boots |
| `sudo systemctl enable --now nome` | habilita e inicia | agora e próximos boots |
| `systemctl is-active nome` | responde `active` ou `inactive` | apenas consulta |
| `systemctl is-enabled nome` | responde `enabled` ou `disabled` | apenas consulta |
:::

O sufixo `.service` pode ser omitido: `systemctl status cups` e `systemctl status cups.service` são equivalentes. Nem todo serviço aceita `reload`; quando não aceita, use `restart`, sabendo que haverá uma breve interrupção.

Para ter visão do conjunto, existem as listagens:

```
$ systemctl list-units --type=service --state=running
  UNIT                     LOAD   ACTIVE SUB     DESCRIPTION
  cron.service             loaded active running Regular background pro
  cups.service             loaded active running CUPS Scheduler
  NetworkManager.service   loaded active running Network Manager
  systemd-journald.service loaded active running Journal Service
  ...
$ systemctl --failed
  UNIT LOAD ACTIVE SUB DESCRIPTION
0 loaded units listed.
```

O `systemctl --failed` merece entrar na sua rotina: ele mostra as unidades que falharam. Em um sistema saudável, a lista vem vazia. Já `systemctl list-unit-files --type=service` mostra todos os serviços instalados e se estão habilitados, independentemente de estarem rodando.

::: exemplo A impressora do escritório parou
Em um escritório, ninguém consegue imprimir desde a manhã. A `maria`, responsável pelo computador que compartilha a impressora, verifica o serviço de impressão:

```
$ systemctl is-active cups
inactive
$ sudo systemctl start cups
$ systemctl is-active cups
active
$ systemctl is-enabled cups
disabled
$ sudo systemctl enable cups
```

O serviço estava parado e, pior, desabilitado: por isso não voltou depois que o computador foi religado. O `start` resolveu o problema de agora; o `enable` evita que ele se repita no próximo boot. Em seguida, ela consulta `journalctl -u cups --since today` para tentar entender por que o serviço havia sido desativado.
:::

::: atencao
Não saia parando ou desabilitando serviços que você não conhece para "deixar o sistema mais leve". Vários deles são dependências de outros (rede, som, sessão gráfica, relógio), e o ganho costuma ser irrisório. Antes de mexer, leia a descrição em `systemctl status nome` e a página de manual indicada no campo `Docs`. E nunca execute `systemctl stop` em um serviço do qual depende sua própria conexão, como o `ssh` em uma máquina acessada remotamente, sem ter outro caminho de acesso.
:::

O systemd também gerencia serviços que pertencem à sessão de cada usuário, como o servidor de áudio. Eles são consultados com a opção `--user`, sem `sudo`: `systemctl --user status pipewire`. É por isso que, na saída do `pstree`, apareceu um `systemd` com PID diferente de 1 como raiz dos processos da `maria`.

## Registros do sistema: journalctl e /var/log

### Por que ler logs

Quando algo dá errado em um ambiente gráfico, aparece uma janela de erro. Serviços não têm janela: eles escrevem o que acontece em **registros** (*logs*). Aprender a consultá-los é o que separa o "reinstala tudo" do diagnóstico de verdade. Uma mensagem de log normalmente informa quando o evento ocorreu, em qual máquina, qual programa a gerou e o texto do evento. Ler logs é um hábito central da administração de sistemas [@nemeth2018].

No Linux atual convivem dois mecanismos. O **journal** do systemd, mantido pelo serviço `systemd-journald`, recolhe as mensagens do kernel, da inicialização e de todos os serviços em um formato binário indexado, consultado com `journalctl`. E os tradicionais arquivos de texto em `/var/log`, alguns escritos diretamente pelos programas e outros por um serviço de registro como o `rsyslog`, quando instalado [@debian_reference @hertzog2022].

### Consultas com journalctl

Sem argumentos, `journalctl` mostra tudo, do mais antigo ao mais recente, dentro do paginador `less` (as teclas são as que você aprendeu no Módulo 5: setas, `/` para buscar, `G` para ir ao fim, `q` para sair). Na prática, quase sempre filtramos. Para ler todos os registros do sistema, o usuário precisa usar `sudo` ou pertencer a um grupo com esse direito (`adm` ou `systemd-journal`, conforme a distribuição); sem isso, verá apenas as mensagens da própria sessão.

```
$ journalctl -u cups --since today
nov 30 08:02:41 notebook systemd[1]: Started cups.service - CUPS Sche
nov 30 09:47:10 notebook systemd[1]: Stopping cups.service - CUPS Sch
nov 30 09:47:10 notebook systemd[1]: cups.service: Deactivated succes
nov 30 10:58:03 notebook systemd[1]: Started cups.service - CUPS Sche
```

Cada linha traz data e hora, nome da máquina, programa (com o PID entre colchetes) e a mensagem. As opções mais úteis são:

- `-u unidade`: apenas mensagens de um serviço. Pode ser repetida para acompanhar mais de um.
- `-b`: apenas a inicialização atual. `-b -1` mostra a inicialização anterior, valioso para investigar um travamento que obrigou a desligar no botão.
- `-f`: acompanha em tempo real, como o `tail -f`. Deixe rodando em um terminal enquanto reproduz o problema em outro.
- `--since` e `--until`: recorte de tempo. Aceitam expressões como `today`, `yesterday`, `"1 hour ago"` e datas no formato `"2026-11-30 09:00"`.
- `-p err`: apenas mensagens de prioridade erro ou mais grave. Os níveis vão de `emerg` a `debug`.
- `-k`: apenas mensagens do kernel, equivalentes às do comando `dmesg`; é onde aparecem problemas de hardware e de *drivers*.
- `-n 50`: as últimas 50 linhas. `-e` salta para o final. `-r` inverte a ordem.

As opções se combinam. Um bom ponto de partida quando "algo está estranho" é:

```
$ sudo journalctl -b -p err
```

Esse comando lista os erros desde que a máquina ligou. Não se assuste se aparecerem algumas linhas mesmo em um sistema que funciona bem: mensagens sobre recursos de hardware ausentes são comuns. O que interessa são erros que coincidem, no horário, com o problema que você percebeu.

::: exemplo Lendo uma mensagem de erro com método
Depois de editar um arquivo de configuração do servidor SSH, a `maria` reinicia o serviço e recebe uma falha. Ela consulta o journal:

```
$ sudo systemctl restart ssh
Job for ssh.service failed because the control process exited with
error code.
$ sudo journalctl -u ssh -n 5 --no-pager
nov 30 11:20:14 notebook sshd[6021]: /etc/ssh/sshd_config: line 34:
    Bad configuration option: PermitRootLogim
nov 30 11:20:14 notebook sshd[6021]: /etc/ssh/sshd_config: terminat
    ing, 1 bad configuration options
nov 30 11:20:14 notebook systemd[1]: ssh.service: Failed with resul
    t 'exit-code'.
```

A mensagem diz exatamente o arquivo, a linha (34) e o problema: um erro de digitação no nome da opção (`PermitRootLogim` em vez de `PermitRootLogin`). Ela corrige com `sudoedit /etc/ssh/sshd_config`, como aprendeu no Módulo 6, e reinicia de novo. Moral: a primeira frase do erro (`Job for ssh.service failed`) só diz que falhou; o motivo está no log. A opção `--no-pager` imprime direto na tela, sem abrir o `less`.
:::

O journal ocupa espaço. Para saber quanto, use `journalctl --disk-usage`; para reduzir mantendo, por exemplo, as duas últimas semanas, `sudo journalctl --vacuum-time=2weeks`. Os limites permanentes são definidos em `/etc/systemd/journald.conf`.

### Os arquivos de /var/log

Mesmo com o journal, o diretório `/var/log` continua importante. Alguns arquivos que você encontrará em sistemas Debian e Ubuntu:

- `/var/log/apt/history.log` e `/var/log/dpkg.log`: histórico de instalação e remoção de pacotes, que você consultou no Módulo 7.
- `/var/log/syslog` (mensagens gerais) e `/var/log/auth.log` (autenticação, uso de `sudo`, logins): existem quando o `rsyslog` está instalado. Instalações recentes do Debian não o trazem por padrão e deixam essas informações apenas no journal; nesse caso, os equivalentes são `journalctl` e `journalctl -t sudo` ou `journalctl -u ssh`.
- `/var/log/boot.log`, `/var/log/kern.log`, `/var/log/cups/`, `/var/log/unattended-upgrades/`: registros específicos de componentes.

Como são arquivos de texto, valem as ferramentas de sempre: `less`, `tail -f`, `grep`. Por exemplo, `sudo grep -i "failed" /var/log/auth.log | tail` mostra as últimas tentativas de autenticação que falharam. Você notará arquivos com sufixos como `.1` e `.2.gz`: são versões antigas, criadas pela **rotação de logs**, mecanismo que arquiva e descarta registros antigos para o disco não encher. Voltaremos a ele na aula sobre manutenção.

## Agendamento de tarefas e desligamento

### O cron e o crontab

Muitas tarefas de administração são repetitivas: fazer a cópia de segurança toda noite, limpar uma pasta temporária toda semana, gerar um relatório no primeiro dia do mês. O serviço **cron** existe para isso: ele acorda a cada minuto, verifica as tabelas de agendamento e executa o que estiver marcado para aquele momento [@nemeth2018 @shotts2019]. Confirme que ele está ativo com `systemctl status cron` (em distribuições da família Red Hat, o serviço se chama `crond`).

Cada usuário tem sua própria tabela, a **crontab**, editada com `crontab -e`. Na primeira vez, o comando pergunta qual editor usar; escolha o `nano` se estiver em dúvida. Cada linha da tabela tem cinco campos de tempo seguidos do comando:

```
# m  h  dia-do-mes  mes  dia-da-semana  comando
  30 22 *           *    *              /home/maria/bin/backup.sh
  0  7  *           *    1-5            /home/maria/bin/relatorio.sh
  */15 * *          *    *              /home/maria/bin/verifica.sh
  0  9  1           *    *              echo "Conferir contas" >> ~/avisos.txt
```

Os campos são, na ordem: minuto (0 a 59), hora (0 a 23), dia do mês (1 a 31), mês (1 a 12) e dia da semana (0 a 7, em que 0 e 7 são domingo). O asterisco significa "todos". Assim, a primeira linha roda todos os dias às 22h30; a segunda, de segunda a sexta às 7h; a terceira, a cada 15 minutos; a quarta, às 9h do dia 1º de cada mês. Para listar a tabela, use `crontab -l`.

::: atencao
Cuidado com `crontab -r`: ele **remove a tabela inteira**, sem pedir confirmação, e a tecla `r` fica ao lado da tecla `e` no teclado. Mantenha uma cópia com `crontab -l > ~/crontab-backup.txt` sempre que alterar seus agendamentos.
:::

Três armadilhas explicam quase todos os casos de "funciona no terminal, mas não funciona no cron":

1. **O ambiente é mínimo.** O cron não lê seu `~/.bashrc`, e a variável `PATH` é reduzida. Use caminhos absolutos para scripts e arquivos.
2. **Não há tela.** A saída do comando não aparece em lugar nenhum visível; redirecione-a para um arquivo, por exemplo `>> /home/maria/logs/backup.log 2>&1`.
3. **A máquina precisa estar ligada.** Se o notebook estava desligado às 22h30, a tarefa daquele dia simplesmente não acontece. Para máquinas que não ficam sempre ligadas, existe o `anacron`, que executa tarefas diárias, semanais e mensais atrasadas quando o sistema volta.

Além das tabelas pessoais, existem agendamentos do sistema em `/etc/crontab`, `/etc/cron.d/` e nos diretórios `/etc/cron.daily`, `/etc/cron.weekly` e `/etc/cron.monthly`, onde pacotes instalam suas rotinas de manutenção. Na aula sobre scripts de shell, você agendará um script completo de backup.

### Timers do systemd e o comando at

O systemd oferece um mecanismo próprio de agendamento, os **timers**: unidades `.timer` que disparam unidades `.service`. Eles têm vantagens, como registrar a saída no journal, recuperar execuções perdidas e expressar dependências, ao custo de exigirem dois arquivos em vez de uma linha [@systemd_docs]. Muitas tarefas internas da distribuição já usam *timers*; veja com:

```
$ systemctl list-timers
NEXT                        LEFT     LAST                        UNIT
Mon 2026-11-30 12:10:00 -03 38min    Mon 2026-11-30 11:10:02 -03 anacro
Tue 2026-12-01 00:00:00 -03 12h      Mon 2026-11-30 00:00:01 -03 logrot
Tue 2026-12-01 06:14:21 -03 18h      Mon 2026-11-30 06:40:11 -03 apt-da
```

Para o iniciante, a recomendação é: use o `cron` para suas tarefas pessoais e saiba ler a lista de *timers* para entender o que o sistema faz sozinho. Para uma tarefa que deve rodar uma única vez no futuro, existe ainda o comando `at` (pacote `at`), por exemplo `echo "/home/maria/bin/backup.sh" | at 23:00`.

### Desligar e reiniciar corretamente

Desligar um sistema operacional não é cortar a energia: é pedir aos processos que encerrem, gravar no disco o que estava em memória e desmontar os sistemas de arquivos. No terminal, os comandos são:

```
$ sudo shutdown -h +10 "Manutenção: salvem seus arquivos"
$ sudo shutdown -c
$ sudo shutdown -r now
$ systemctl poweroff
$ systemctl reboot
```

O `shutdown` aceita um horário (`22:00`), um prazo em minutos (`+10`) ou `now`. A opção `-h` desliga, `-r` reinicia e `-c` cancela um desligamento agendado. A mensagem entre aspas é enviada aos usuários conectados, o que é uma gentileza indispensável em máquinas compartilhadas. Os comandos `reboot` e `poweroff` são atalhos para as ações correspondentes do `systemctl`. Em uma estação de trabalho, o usuário da sessão gráfica local normalmente pode desligar e reiniciar sem `sudo`.

Evite ao máximo desligar segurando o botão de energia: isso equivale a puxar o cabo da tomada e pode corromper arquivos que estavam sendo gravados. Reserve para quando o sistema estiver totalmente sem resposta e você já tiver tentado o console de texto.

## Roteiro de diagnóstico: o computador está lento

"Está lento" é uma queixa, não um diagnóstico. Um computador fica lento quando algum recurso se esgota: processador, memória, disco (em velocidade ou em espaço) ou, às vezes, rede. O trabalho do administrador é descobrir **qual** recurso e **quem** o está consumindo, antes de tomar qualquer providência [@nemeth2018 @ward2021]. Siga a ordem abaixo, que vai do mais barato de verificar ao mais trabalhoso.

1. **Olhe a carga.** Execute `uptime` e compare a carga média com o resultado de `nproc`. Carga bem abaixo do número de núcleos sugere que o problema não é falta de processador.
2. **Identifique o maior consumidor de processador.** Abra o `top` (ou `htop`) e observe por um minuto. Um único processo fixo perto de 100% (ou mais, em máquinas com vários núcleos) é suspeito. Anote o nome e o PID.
3. **Verifique a memória.** No cabeçalho do `top` ou com `free -h`, veja a memória disponível e o uso de *swap*. *Swap* em uso crescente com pouca memória disponível indica que a máquina está trocando dados com o disco, o que derruba o desempenho. Ordene por memória (tecla `M`) para ver os responsáveis.
4. **Verifique a espera por disco.** O campo `wa` alto no `top` indica gargalo de entrada e saída. Pergunte-se: há uma cópia grande, um backup, uma atualização ou uma indexação de arquivos rodando? Processos no estado `D` reforçam a suspeita.
5. **Verifique o espaço em disco.** Execute `df -h`. Uma partição em 100%, especialmente `/` ou `/home`, causa lentidão, erros estranhos e falhas ao salvar. Use `du -sh` nos diretórios suspeitos, como aprendeu no Módulo 5.
6. **Consulte os registros.** `sudo journalctl -b -p err` e `systemctl --failed` podem revelar um serviço que falha e reinicia em laço, ou erros de leitura de disco relatados pelo kernel.
7. **Aja de forma proporcional.** Feche abas e programas que não usa; encerre com `TERM` o processo descontrolado; reduza a prioridade de uma tarefa pesada com `renice`; adie o backup para outro horário. Reiniciar a máquina resolve muita coisa, mas apaga as evidências: se o problema é recorrente, investigue antes.

A figura a seguir condensa o raciocínio.

::: figura tipo=fluxo | titulo=Roteiro para diagnosticar lentidão
Carga: uptime e nproc mostram se há fila por processador
Processador: top ordenado por CPU revela o processo dominante
Memória: free -h e uso de swap indicam falta de RAM
Disco: campo wa e df -h apontam gargalo ou partição cheia
Registros: journalctl e systemctl --failed mostram serviços com erro
Ação: encerrar, reduzir prioridade, liberar espaço ou reagendar
:::

::: exemplo Diagnóstico resolvido
O notebook da `maria`, com quatro núcleos e 8 GB de memória, ficou arrastado depois do almoço. Ela investiga:

```
$ uptime
 13:42:10 up  5:39,  1 user,  load average: 5,81, 5,10, 3,02
$ nproc
4
$ ps -eo pid,user,%cpu,%mem,comm --sort=-%cpu | head -n 4
    PID USER     %CPU %MEM COMMAND
   7712 maria    97.3  0.4 xz
   7711 maria     2.1  0.1 tar
   3344 maria     1.8  9.4 firefox
$ free -h | head -n 2
        total   usada   livre  compart.  buff/cache  disponível
Mem.:   7,7Gi   3,6Gi   1,1Gi     412Mi       3,0Gi       3,7Gi
```

A carga (5,81) está acima do número de núcleos (4) e subiu nos últimos minutos. O campeão é o `xz`, a 97% de processador, filho de um `tar`: é o backup compactado que ela mesma agendou e esqueceu. Memória não é o problema: há 3,7 GiB disponíveis. A decisão proporcional não é matar o backup, e sim torná-lo mais gentil: `renice -n 19 -p 7712 7711`. O navegador volta a responder e a cópia termina alguns minutos depois. Como medida definitiva, ela muda o horário na crontab para as 22h30 e passa a iniciar o script com `nice -n 19`.
:::

Com a prática, esse roteiro vira reflexo e leva dois minutos. O mais importante é a postura: observar, formular uma hipótese, confirmar com um segundo indício e só então agir.

## Atividades de aprendizagem

### Atividade prática

Nesta atividade você vai observar, controlar e agendar processos em sua própria instalação (ou na máquina virtual criada no Módulo 3). Reserve cerca de uma hora e meia e registre em um arquivo de texto os comandos usados e o que observou em cada etapa.

1. Abra um terminal e execute `ps`, `ps aux | wc -l` e `ps -ef | head`. Anote quantos processos existem e identifique o PID e o PPID do seu `bash`. Confirme o parentesco com `pstree -p $$` e descreva a cadeia de pais até o PID 1.
2. Execute `top`. Anote a carga média, o número de tarefas, a memória disponível e os três processos que mais consomem processador. Tecle `M` e anote os três que mais consomem memória. Saia com `q`. Se quiser, instale o `htop` e repita a observação.
3. Em um terminal, execute `sleep 600`. Suspenda com Ctrl+Z, confira com `jobs`, mande para segundo plano com `bg` e traga de volta com `fg`. Encerre com Ctrl+C.
4. Inicie três tarefas em segundo plano: `sleep 300 &`, `sleep 400 &` e `sleep 500 &`. Liste-as com `jobs -l`. Encerre a primeira pelo PID com `kill`, a segunda pelo número de tarefa com `kill %2` e a terceira com `pkill -f "sleep 500"`. Confirme com `jobs` e `pgrep sleep`.
5. Execute `nice -n 10 sleep 200 &` e verifique o valor de gentileza com `ps -o pid,ni,comm -p PID`. Altere para 15 com `renice`. Tente alterar para 5 sem `sudo` e anote a mensagem recebida, explicando-a.
6. Consulte `systemctl status cron`, `systemctl is-enabled cron` e `systemctl --failed`. Liste os serviços em execução com `systemctl list-units --type=service --state=running` e escolha três que você não conhece; descubra a função de cada um pela descrição e pelo campo `Docs`.
7. Execute `sudo journalctl -b -p warning -n 30 --no-pager` e escolha duas mensagens para interpretar: qual programa as gerou, em que horário e o que parecem indicar.
8. Crie um agendamento com `crontab -e` que grave a data em um arquivo a cada dois minutos: `*/2 * * * * date >> /home/SEU_USUARIO/cron-teste.txt`. Aguarde cinco minutos, confira o arquivo com `cat` e remova a linha da crontab. Guarde uma cópia da tabela com `crontab -l` antes e depois.
9. Finalize aplicando o roteiro de diagnóstico de lentidão em sua máquina, mesmo que ela esteja normal, e escreva um parágrafo com o "retrato" do sistema: carga, memória, disco e serviços com falha.

### Exercícios de fixação

**Questão 1.** Explique, com suas palavras e um exemplo, a diferença entre programa, processo e serviço.

**Questão 2.** Na saída de `ps -ef`, um processo aparece com PID 4395 e PPID 4212. O que essa informação revela e como você descobriria qual é o programa de PID 4212?

**Questão 3.** Um processo aparece no `top` com a letra `Z` na coluna de estado. Assinale a alternativa correta.
a) Ele está consumindo toda a memória e deve ser encerrado com `kill -9`.
b) Ele já terminou e aguarda que o processo pai recolha seu código de saída.
c) Ele foi suspenso com Ctrl+Z e pode ser retomado com `fg`.
d) Ele está em espera por operação de disco.

**Questão 4.** Por que se recomenda enviar `TERM` antes de `KILL`? Que risco se corre ao usar `kill -9` como primeira opção?

**Questão 5.** Você iniciou uma cópia demorada em primeiro plano e quer continuar usando o mesmo terminal sem interromper a cópia. Descreva a sequência de teclas e comandos.

**Questão 6.** Um serviço aparece como `active (running)` e `disabled`. O que acontecerá após a próxima reinicialização? Que comando corrige a situação, se o desejado é que ele sempre esteja disponível?

**Questão 7.** Escreva a linha de crontab que executa `/home/maria/bin/limpa.sh` todo domingo às 6h15, gravando saída e erros em `/home/maria/logs/limpa.log`.

**Questão 8.** Em uma máquina de dois núcleos, `uptime` mostra carga média de 0,30, e mesmo assim o usuário reclama de lentidão ao abrir arquivos. Cite duas outras verificações do roteiro de diagnóstico que você faria e o que procuraria em cada uma.

### Pesquisa complementar orientada

1. Consulte a página de manual `man 7 signal` (ou sua versão no Linux man-pages project) e elabore um quadro com seis sinais que não foram detalhados nesta aula, indicando número, ação padrão e uma situação em que cada um ocorre.
2. Na documentação oficial do systemd (systemd.io) e nas páginas `man systemd.timer` e `man systemd.time`, pesquise como se escreve a expressão `OnCalendar`. Produza três exemplos equivalentes a linhas de crontab apresentadas na aula, explicando cada campo.
3. Na Referência Debian, localize o capítulo que trata da inicialização do sistema e do systemd e redija um resumo de até uma página sobre a sequência de inicialização, citando os comandos sugeridos ali para inspecionar o estado do sistema.

## Resumo da aula

Nesta aula você passou a enxergar o sistema em funcionamento. Um programa é um arquivo; um processo é esse programa em execução, com PID, pai, dono, estado e prioridade; um serviço é um processo de segundo plano que o sistema mantém para atender a pedidos. O kernel reveza o processador entre os processos, e todos descendem do PID 1, que nas distribuições de referência é o systemd.

Você aprendeu a observar (`ps`, `top`, `htop`, `pstree`, `pgrep`), a interferir com sinais (`kill`, `killall`, `pkill`), a organizar o trabalho no terminal (`&`, `jobs`, `fg`, `bg`, `nohup`) e a negociar prioridades (`nice`, `renice`). Em seguida, subiu um degrau para os serviços: `systemctl` para consultar, iniciar, parar e habilitar; `journalctl` e `/var/log` para entender o que aconteceu; `cron` e *timers* para fazer o sistema trabalhar sozinho; `shutdown` para desligar com segurança.

Por fim, o roteiro de diagnóstico mostrou que lentidão se investiga recurso por recurso, com hipóteses e evidências, e que a ação deve ser proporcional ao problema.

- Programa é passivo; processo é ativo; serviço é processo de longa duração em segundo plano.
- `ps aux` e `ps -ef` fotografam os processos; `top` e `htop` acompanham em tempo real.
- Memória "livre" baixa é normal; observe a memória disponível e o uso de *swap*.
- `kill` envia sinais: primeiro `TERM`, e `KILL` somente como último recurso.
- `&`, Ctrl+Z, `bg`, `fg` e `jobs` controlam tarefas; `nohup` as mantém após fechar o terminal.
- *Nice* alto significa prioridade baixa; só o root pode usar valores negativos.
- `start` e `stop` valem para agora; `enable` e `disable` valem para os próximos boots.
- O motivo de uma falha de serviço está no log: `journalctl -u nome`.
- No cron, use caminhos absolutos e redirecione a saída; nunca confunda `crontab -e` com `crontab -r`.
- Diagnóstico de lentidão: carga, processador, memória, disco, registros e só então ação.

## Estudo de caso

Caso fictício elaborado para fins didáticos; nomes de pessoas e de instituições não correspondem a entidades reais.

**Contexto.** A Escola Municipal Professora Dalva Nogueira, no interior de Minas Gerais, tem um laboratório com doze computadores doados, todos com Linux, e um computador mais robusto na secretaria, que funciona como pequeno servidor: guarda as pastas compartilhadas dos professores, controla a fila da impressora multifuncional e executa, toda noite, uma cópia de segurança das pastas para um HD externo. Quem cuida de tudo é o professor de matemática Anselmo Tavares, que fez um curso livre de Linux e é o "responsável pela informática" por falta de outra pessoa.

**Problema.** Em uma segunda-feira de fechamento de bimestre, por volta das 10h, os professores começam a reclamar: as pastas compartilhadas demoram minutos para abrir e a impressora não imprime os boletins. A diretora pede que Anselmo "reinicie o servidor", como sempre se fez. Ele decide, antes, gastar cinco minutos investigando.

Pelo terminal, ele executa `uptime` e vê carga média de 9,4 em uma máquina de quatro núcleos. No `top`, dois processos `rsync` aparecem alternando no topo da lista, e o campo `wa` marca mais de 60%. A memória disponível é confortável. Com `ps -ef | grep rsync`, ele nota que há **duas** cópias de segurança rodando ao mesmo tempo: uma iniciada às 23h de sexta-feira e outra às 23h de domingo. Ele lembra que, na sexta, um professor havia copiado para a pasta compartilhada mais de 200 GB de vídeos de uma feira de ciências. O backup de sexta não terminou até domingo; o cron, que não sabe de nada disso, iniciou outro por cima. No sábado a máquina ficou desligada por causa de uma manutenção elétrica no prédio.

Em seguida, ele consulta `systemctl status cups` e encontra o serviço como `failed`. O `journalctl -u cups -n 20` mostra que o serviço não conseguiu gravar arquivos temporários. Um `df -h` fecha o quebra-cabeça: a partição `/var` está com 100% de uso, ocupada por trabalhos de impressão acumulados e por um arquivo de log do script de backup que cresceu sem controle, pois registrava cada arquivo copiado.

**Análise.** Havia três problemas encadeados, e reiniciar teria mascarado todos: na noite seguinte, o ciclo recomeçaria. Anselmo age de forma proporcional. Primeiro, encerra com `TERM` o `rsync` mais recente (o de domingo), deixando o mais antigo terminar, e reduz sua prioridade com `renice` e `ionice` para que as pastas voltem a responder durante o expediente. Segundo, libera espaço em `/var`: compacta e move o log gigante para o HD externo e limpa a fila de impressão travada. Terceiro, reinicia o serviço de impressão com `sudo systemctl restart cups` e confirma com `systemctl is-active cups`. Em quinze minutos, os boletins estão saindo.

À tarde, com calma, ele trata as causas. Altera o script de backup para que verifique, antes de começar, se já existe outra cópia em andamento (com `pgrep`), e para registrar apenas um resumo em vez de cada arquivo. Passa a iniciar o `rsync` com `nice -n 19`. Combina com a direção uma regra para vídeos grandes, que passam a ir para outro disco. E anota tudo em um caderno de ocorrências do laboratório, com data, sintomas, causa e solução.

**Questões para reflexão**

1. Que evidências levaram Anselmo a concluir que o gargalo era o disco, e não o processador ou a memória? Que outras verificações poderiam confirmar a hipótese?
2. Por que reiniciar o servidor, como a diretora sugeriu, não resolveria o problema de forma duradoura? Em que situações reiniciar é, de fato, a decisão adequada?
3. O cron iniciou um segundo backup sem saber que o primeiro ainda rodava. Que mecanismos estudados nesta aula ajudam a evitar execuções sobrepostas?
4. Anselmo escolheu encerrar o backup mais recente e preservar o mais antigo. Você faria o mesmo? Justifique considerando o que cada processo já havia copiado.
5. Qual é o valor de manter um caderno de ocorrências em um ambiente pequeno como o de uma escola? Que informações mínimas cada registro deveria conter?
