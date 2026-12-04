# Editores de texto no terminal

## Objetivos de aprendizagem

- Justificar o uso de editores de texto no terminal na administração de sistemas Linux.
- Editar arquivos com o `nano`: abrir, salvar, sair, buscar, substituir, recortar e colar, e personalizar o editor pelo `nanorc`.
- Operar o essencial do `vi` e do Vim: alternar entre modos, inserir, mover, apagar, copiar, desfazer, buscar, substituir, salvar e sair.
- Editar arquivos de configuração do sistema com segurança, usando `sudoedit` e cópias de segurança.
- Reconhecer o formato usual dos arquivos de configuração e aplicar boas práticas ao alterá-los.
- Comparar versões de um arquivo com o comando `diff`.

## Introdução

Até aqui, neste curso, você criou arquivos de texto com truques: um `echo` redirecionado para um arquivo, um `touch`, uma cópia de algo que já existia. Funcionou para os exercícios, mas não é assim que se escreve um arquivo de verdade. Chegou a hora de aprender a editar texto dentro do terminal, com conforto e segurança.

Por que isso importa tanto no Linux? Porque, como você viu no Módulo 5, quase toda a configuração do sistema está guardada em arquivos de texto, a maior parte no diretório `/etc`. O nome da máquina, a lista de contas, as regras do `sudo`, os repositórios de programas, os serviços de rede: tudo isso é texto. Administrar um sistema Linux é, em boa medida, ler e alterar arquivos de texto com cuidado. Na Aula 1, por exemplo, falamos do `visudo` e combinamos que você só leria o `sudoers`; depois desta aula, você terá as ferramentas para editá-lo quando for preciso.

Vamos estudar dois editores. O `nano` é simples e amigável: os comandos ficam à vista na tela, e em meia hora você estará produtivo. O `vi`, com a sua versão moderna, o Vim, é o oposto: estranho no primeiro contato, poderosíssimo depois de dominado e, principalmente, presente em praticamente qualquer sistema da família Unix. Não é preciso tornar-se especialista em Vim neste curso, mas é indispensável saber o suficiente para abrir um arquivo, fazer uma alteração, salvar e sair. Mais cedo ou mais tarde, você cairá dentro dele sem querer, e é bom saber onde fica a porta.

Editar bem, porém, não é só saber as teclas. Um arquivo de configuração alterado com descuido pode impedir um serviço de iniciar ou até o sistema de ligar. Por isso, a segunda metade da aula trata do método: fazer cópia antes de alterar, editar com o privilégio mínimo, entender o formato do arquivo e comparar o "antes" com o "depois".

## Por que editar texto no terminal

### Texto puro: a matéria-prima da configuração

Um arquivo de **texto puro** contém apenas caracteres: letras, números, sinais e quebras de linha. Não guarda negrito, cores, margens nem fontes. É diferente de um documento de processador de texto, como os arquivos `.odt` do LibreOffice Writer ou `.docx`, que, além do texto, carregam uma grande quantidade de informação de formatação e só podem ser abertos por programas que entendam o formato.

A opção do Unix pelo texto puro como formato universal é antiga e deliberada: arquivos de texto podem ser lidos por pessoas, examinados com ferramentas simples como `cat` e `grep`, comparados, copiados entre máquinas e editados por qualquer editor, em qualquer época [@nemeth2018]. Um arquivo de configuração escrito há vinte anos continua legível hoje. Daí decorre uma regra prática: **arquivos de configuração e programas se editam com editores de texto, nunca com processadores de texto**. Um arquivo do sistema salvo pelo Writer como documento formatado deixa de ser compreendido pelo programa que o lê.

### Três situações em que o terminal é o único caminho

Se existem bons editores gráficos, por que insistir no terminal? Porque há situações frequentes em que a interface gráfica não está disponível ou não é a melhor opção:

- **Servidores sem ambiente gráfico.** A maior parte dos servidores Linux, sejam máquinas físicas, virtuais ou na nuvem, não tem interface gráfica instalada: ela consumiria recursos e ampliaria a superfície de ataque sem trazer benefício. O acesso é feito por conexão remota de texto (SSH, assunto do Módulo 8), e a edição acontece ali mesmo.
- **Sistema em modo de recuperação.** Quando o ambiente gráfico não sobe, por um *driver* de vídeo problemático ou por um erro de configuração, resta o console de texto. Saber editar um arquivo nessa hora é a diferença entre consertar o sistema em cinco minutos e reinstalar tudo.
- **Edições rápidas com privilégio de administrador.** Para trocar uma linha em um arquivo de `/etc`, abrir um editor no próprio terminal, com o mecanismo adequado de elevação de privilégio, é mais rápido e mais seguro do que iniciar um programa gráfico como `root`.

Há ainda uma razão pedagógica: os editores de terminal funcionam de modo idêntico em qualquer distribuição e em qualquer ambiente gráfico. O que você aprender aqui valerá no Debian do seu notebook, no Ubuntu de um servidor e no Fedora de um laboratório.

### Quais editores você vai encontrar

O quadro a seguir situa os editores de terminal mais comuns.

::: quadro titulo=Editores de texto de terminal mais comuns | fonte=@barrett2024
| Editor | Perfil | Onde costuma estar |
|---|---|---|
| `nano` | simples, comandos visíveis na tela | instalado por padrão em Debian e Ubuntu |
| `vi` | editor clássico do Unix, por modos | presente em praticamente todo sistema |
| `vim` | versão ampliada do vi | disponível em todas as distribuições |
| `emacs` | editor extensível, quase um ambiente | instalado sob demanda |
:::

O `nano` é o editor padrão para iniciantes na família Debian. O `vi` faz parte da tradição e da especificação dos sistemas do tipo Unix, e por isso alguma versão dele está sempre presente [@posix2018]; no Debian e no Ubuntu, o comando `vi` costuma acionar uma versão reduzida do Vim. O Emacs é outro editor histórico e poderoso, com uma comunidade dedicada; fica apenas situado aqui, pois seu estudo foge ao escopo do curso.

## O `nano`: primeiros passos

### Abrir, escrever, salvar e sair

Para abrir um arquivo, existente ou novo, basta informar o nome:

```
$ nano anotacoes.txt
```

Se o arquivo não existir, o `nano` abre uma área vazia, e o arquivo só será criado quando você salvar. A figura a seguir reproduz a tela do editor.

::: figura tipo=terminal | titulo=A tela do nano com as três áreas: título, texto e atalhos
  GNU nano 8.4                    anotacoes.txt                    Modificado

Lista de tarefas do escritório
1. Conferir o backup de sexta-feira
2. Criar a conta da nova estagiária
3. Atualizar o sistema


^G Ajuda      ^O Gravar     ^W Onde está? ^K Recortar   ^T Executar
^X Sair       ^R Ler o arq  ^\ Substituir ^U Colar      ^J Justificar
:::

A tela tem três áreas. No alto, a **barra de título** mostra a versão do programa, o nome do arquivo e, à direita, a palavra "Modificado" quando há alterações não salvas. No centro fica a **área de edição**. Embaixo, duas linhas listam os **atalhos** principais; logo acima delas aparece, quando necessário, uma linha de mensagens e perguntas. A versão e a tradução dos rótulos podem variar no seu sistema.

O segredo para ler os atalhos é o acento circunflexo: `^` significa a tecla **Ctrl**. Assim, `^O` é Ctrl+O, e `^X` é Ctrl+X. As letras aparecem maiúsculas, mas não se usa Shift. Outros atalhos são anunciados com `M-`, de *Meta*, que nos teclados atuais é a tecla **Alt**: `M-U` é Alt+U [@shotts2019].

No `nano` não há modos: o que você digita entra no texto, as setas movem o cursor, Backspace e Delete apagam. O ciclo básico de trabalho é:

1. digitar ou alterar o texto;
2. pressionar **Ctrl+O** para gravar; o `nano` mostra o nome do arquivo na linha de mensagens e espera a confirmação com **Enter** (ali você pode alterar o nome para salvar uma cópia);
3. pressionar **Ctrl+X** para sair.

Se você pressionar Ctrl+X com alterações pendentes, o editor pergunta se deseja salvar o que foi modificado. Responda `S` para salvar (e confirme o nome com Enter) ou `N` para descartar; Ctrl+C cancela a saída e devolve você à edição. Em versões recentes, Ctrl+S grava diretamente, sem pedir confirmação do nome.

::: atencao Atalhos de outros programas não valem aqui
No terminal, Ctrl+S, Ctrl+C, Ctrl+V e Ctrl+Z não têm o significado dos programas gráficos. No `nano`, Ctrl+C mostra a posição do cursor (ou cancela uma pergunta), Ctrl+V desce uma página e Ctrl+Z, em algumas configurações, suspende o editor e devolve o *prompt*, dando a impressão de que tudo se perdeu. Se isso acontecer, digite `fg` e pressione Enter para voltar ao editor. Para colar texto vindo de outro programa, use o atalho de colar do próprio emulador de terminal, que normalmente é Ctrl+Shift+V, como visto no Módulo 5.
:::

### Movimentação

As setas, Home, End, Page Up e Page Down funcionam como esperado. Em conexões remotas ou teclados incomuns, alguns atalhos alternativos são úteis:

- Ctrl+A e Ctrl+E levam ao início e ao fim da linha;
- Ctrl+Y e Ctrl+V sobem e descem uma página;
- Alt+\ e Alt+/ levam à primeira e à última linha do arquivo;
- Ctrl+_ (em muitos teclados, Ctrl+/) pede um número e leva o cursor àquela linha.

Esse último é precioso no diagnóstico: quando uma mensagem de erro diz "erro de sintaxe na linha 42", você vai direto ao ponto. Também é possível abrir o arquivo já na linha desejada:

```
$ nano +42 /etc/ssh/sshd_config
```

### Ajuda embutida

Ctrl+G abre a ajuda completa do editor, com todos os atalhos; Ctrl+X fecha a ajuda. Como apenas uma parte dos comandos cabe nas duas linhas inferiores, vale percorrer a ajuda ao menos uma vez. O `nano` também tem página de manual (`man nano`).

## Recursos do `nano` para o dia a dia

### Buscar e substituir

Para **buscar**, pressione Ctrl+W, digite o termo e confirme com Enter. O cursor salta para a próxima ocorrência. Para repetir a busca, use Alt+W; para buscar para trás, Alt+Q. Por padrão, a busca não diferencia maiúsculas de minúsculas.

Para **substituir**, pressione Ctrl+\ (em alguns teclados, é mais fácil usar a alternativa Alt+R). O `nano` pergunta o termo a procurar, depois o texto que entrará no lugar e, a cada ocorrência encontrada, o que fazer: `S` substitui aquela, `N` pula para a próxima, `T` substitui todas de uma vez, e Ctrl+C cancela.

::: exemplo Trocando o nome de um servidor em um arquivo
O arquivo `enderecos.txt` cita doze vezes o servidor antigo, `srv-arquivos`, que passou a se chamar `nas-escritorio`.

1. Abra o arquivo: `nano enderecos.txt`.
2. Pressione Ctrl+\ e digite `srv-arquivos`; Enter.
3. Digite `nas-escritorio`; Enter.
4. Na primeira ocorrência, confira se a troca faz sentido e pressione `S`. Depois de conferir duas ou três, pressione `T` para substituir as demais.
5. Ctrl+O, Enter, para gravar; Ctrl+X para sair.

Conferir algumas ocorrências antes de usar "todas" evita substituições indesejadas, por exemplo, quando o termo procurado também aparece como parte de outra palavra.
:::

### Recortar, copiar e colar

O `nano` trabalha com **linhas inteiras** de forma muito direta:

- Ctrl+K recorta a linha atual; pressionado várias vezes seguidas, acumula as linhas recortadas;
- Ctrl+U cola o que foi recortado na posição do cursor;
- Alt+6 copia a linha atual sem removê-la.

Para apagar uma linha, portanto, basta Ctrl+K. Para duplicar uma linha, Alt+6 seguido de Ctrl+U. Para mover um bloco de cinco linhas, Ctrl+K cinco vezes, levar o cursor ao destino e Ctrl+U.

Para trabalhar com **trechos**, marca-se o início com Alt+A, move-se o cursor até o fim do trecho (o texto fica destacado) e aplica-se Ctrl+K, para recortar, ou Alt+6, para copiar. A área de transferência do `nano` é interna: não é a mesma do ambiente gráfico.

Desfazer e refazer existem: **Alt+U** desfaz a última ação e **Alt+E** a refaz.

### Números de linha e outras opções de abertura

Alt+N liga e desliga a exibição dos números de linha na margem esquerda, enquanto Ctrl+C mostra, na linha de mensagens, a linha e a coluna do cursor. Algumas opções de linha de comando são úteis [@manpages]:

- `nano -l arquivo` abre com os números de linha visíveis;
- `nano -v arquivo` abre em modo somente leitura, bom para consultar sem risco de alterar;
- `nano -B arquivo` grava, a cada salvamento, uma cópia da versão anterior com um til no fim do nome (`arquivo~`);
- `nano -m arquivo` habilita o uso do *mouse* para posicionar o cursor.

O quadro a seguir reúne os atalhos essenciais.

::: quadro titulo=Atalhos essenciais do nano | fonte=@manpages
| Atalho | Ação |
|---|---|
| Ctrl+O | gravar o arquivo |
| Ctrl+X | sair |
| Ctrl+G | abrir a ajuda |
| Ctrl+W e Alt+W | buscar e repetir a busca |
| Ctrl+\ | buscar e substituir |
| Ctrl+K e Ctrl+U | recortar a linha e colar |
| Alt+6 | copiar a linha ou o trecho marcado |
| Alt+A | iniciar a marcação de um trecho |
| Alt+U e Alt+E | desfazer e refazer |
| Ctrl+_ | ir para a linha indicada |
| Alt+N | exibir ou ocultar números de linha |
:::

### Personalização com o `nanorc`

As opções de linha de comando valem para uma execução. Para torná-las permanentes, usa-se o arquivo de configuração do editor. Existe um arquivo geral, `/etc/nanorc`, que vale para todos os usuários, e um pessoal, `~/.nanorc` (ou `~/.config/nano/nanorc`), que vale para a sua conta e tem precedência. Cada linha do arquivo define uma opção com a palavra `set`:

```
$ nano ~/.nanorc
```

```
# Configuração pessoal do nano
set linenumbers
set tabsize 4
set tabstospaces
set autoindent
set mouse
set softwrap
```

Na ordem: exibir números de linha; fazer a tecla Tab avançar quatro colunas; converter tabulações em espaços; manter o recuo da linha anterior ao pressionar Enter; habilitar o *mouse*; e quebrar visualmente as linhas longas, sem alterar o arquivo. As linhas iniciadas por `#` são comentários. O arquivo `/etc/nanorc` traz, comentadas, todas as opções disponíveis, com uma breve explicação de cada uma; lê-lo é a melhor maneira de descobrir o que mais pode ser ajustado. O realce de sintaxe (cores diferentes para comentários, palavras-chave e valores) vem de arquivos de definição instalados em `/usr/share/nano` e, em muitas instalações, já está ativado no arquivo geral.

Este é, a propósito, o seu primeiro arquivo de configuração escrito do zero: texto puro, uma diretiva por linha, comentários com `#`. O padrão se repetirá em quase tudo o que você configurar no Linux.

## `vi` e Vim: modos e sobrevivência

### Um editor diferente de todos os outros

O `vi` foi criado na década de 1970, para terminais lentos, com teclados sem setas e sem teclas de função. Para ser eficiente nessas condições, adotou uma ideia radical: o teclado tem **modos**. Em um modo, as teclas inserem texto; em outro, as mesmas teclas são comandos. O Vim (*Vi IMproved*) é a versão ampliada mais difundida, com realce de sintaxe, múltiplos níveis de desfazer e muitos outros recursos [@robbins2021].

Por que aprender uma ferramenta tão peculiar? Por três razões. A primeira é a onipresença: em servidores, roteadores, sistemas embarcados e instalações mínimas, pode não haver `nano`, mas quase sempre há um `vi`. A segunda é que vários comandos do sistema abrem o `vi` por padrão quando precisam que você edite algo, conforme a configuração da máquina. A terceira é a eficiência: quem domina o Vim edita texto com uma economia de movimentos difícil de igualar. Para este curso, o objetivo é modesto e inegociável: **sobreviver** no `vi`, isto é, fazer uma edição simples e sair com segurança.

No Debian e no Ubuntu, o comando `vi` costuma estar disponível desde a instalação, em uma versão reduzida do Vim. A versão completa, que inclui o tutorial `vimtutor`, vem com o pacote `vim` (a instalação de pacotes é assunto do Módulo 7). Os comandos desta aula funcionam nas duas.

### Os três modos essenciais

- **Modo normal** (ou de comandos). É o modo em que o editor inicia. As teclas não inserem texto: movem o cursor, apagam, copiam, colam.
- **Modo de inserção**. As teclas inserem texto, como em qualquer editor. Entra-se nele com `i` (e variantes) e sai-se com **Esc**.
- **Modo de linha de comando**. A partir do modo normal, a tecla `:` abre uma linha no rodapé da tela, em que se digitam comandos como salvar e sair, confirmados com Enter.

A figura a seguir mostra os modos e as teclas de passagem entre eles.

::: figura tipo=comparativo | titulo=Os três modos essenciais do vi e do Vim
Modo normal | modo inicial; teclas são comandos; mover, apagar, copiar e colar; Esc sempre volta para cá
Modo de inserção | entra com i, a ou o; teclas inserem texto; rodapé mostra INSERÇÃO; sai com Esc
Linha de comando | entra com dois-pontos; salvar com w; sair com q; comandos confirmados com Enter
:::

A regra de ouro: **na dúvida, pressione Esc**. Não importa em que modo você esteja ou o que tenha começado a digitar: Esc (uma ou duas vezes) devolve o editor ao modo normal, de onde tudo parte.

### Sobreviver: abrir, inserir, salvar e sair

Vamos ao roteiro mínimo. Abra um arquivo:

```
$ vi lista.txt
```

A tela mostra o conteúdo ou, em um arquivo novo, linhas marcadas com til (`~`), que indicam "aqui não há texto". Você está no modo normal. Agora:

1. Pressione `i`. No rodapé aparece `-- INSERÇÃO --` (ou `-- INSERT --`). Em versões reduzidas do editor, o aviso pode não aparecer.
2. Digite o texto normalmente. Enter cria linhas novas.
3. Pressione **Esc** para voltar ao modo normal. O aviso do rodapé some.
4. Digite `:wq` e pressione Enter. O `w` grava (*write*) e o `q` sai (*quit*).

Pronto: você editou um arquivo no `vi`. Os comandos de saída merecem um quadro próprio, porque são a dúvida mais famosa do mundo Linux.

::: quadro titulo=Comandos para salvar e sair do vi e do Vim | fonte=@robbins2021
| Comando | Efeito |
|---|---|
| `:w` | grava o arquivo e continua editando |
| `:q` | sai, se não houver alterações pendentes |
| `:wq` ou `:x` | grava e sai |
| `:q!` | sai descartando as alterações |
| `:w novo.txt` | grava uma cópia com outro nome |
| `ZZ` | no modo normal, grava e sai (sem os dois-pontos) |
:::

Se você tentar sair com `:q` havendo alterações, o editor recusa e avisa que o arquivo não foi gravado, sugerindo acrescentar `!` para forçar. O ponto de exclamação significa "eu sei o que estou fazendo": `:q!` abandona tudo o que foi alterado desde a última gravação. É a saída de emergência perfeita quando você bagunçou o arquivo e quer recomeçar.

::: exemplo Caí no vi sem querer. E agora?
Você executou um comando que abriu o `vi` inesperadamente, digitou algumas teclas ao acaso e a tela ficou confusa. O procedimento de saída segura:

1. Pressione Esc duas vezes.
2. Digite `:q!` e pressione Enter.

Nada do que foi digitado será gravado, e o arquivo permanece como estava. Memorize esta sequência: Esc, dois-pontos, `q`, exclamação, Enter.
:::

::: atencao Sintomas de modo errado
Se, ao digitar, o cursor salta de lugar, linhas somem ou o editor emite sinais sonoros, você está no modo normal achando que está no de inserção: cada letra está sendo interpretada como comando. Pare, pressione Esc, use `u` para desfazer os estragos (repetidamente, se preciso) e só então pressione `i` para inserir. O contrário também acontece: se aparecer `:wq` escrito no meio do seu texto, você estava no modo de inserção; pressione Esc, apague o trecho e repita o comando.
:::

## Vim: edição essencial

Com a sobrevivência garantida, vale conhecer um conjunto pequeno de comandos do modo normal que já tornam o Vim confortável. Todos são digitados sem Enter e diferenciam maiúsculas de minúsculas.

### Entrar no modo de inserção de várias formas

- `i` insere antes do cursor; `a` insere depois do cursor (*append*);
- `I` insere no início da linha; `A` insere no fim da linha;
- `o` abre uma linha nova abaixo da atual e entra em inserção; `O` faz o mesmo acima.

O `A` e o `o` são os mais usados em arquivos de configuração: "completar esta linha" e "acrescentar uma linha depois desta".

### Mover o cursor

As setas funcionam no Vim. As teclas tradicionais, porém, são `h` (esquerda), `j` (baixo), `k` (cima) e `l` (direita), herdadas do teclado do terminal em que o `vi` foi criado, e têm a vantagem de manter as mãos na posição de digitação. Outros movimentos úteis:

- `w` avança para o início da próxima palavra; `b` volta para o início da anterior;
- `0` vai ao início da linha; `$` vai ao fim;
- `gg` vai à primeira linha do arquivo; `G` vai à última;
- `:42` seguido de Enter (ou `42G`) vai à linha 42;
- Ctrl+F e Ctrl+B avançam e retrocedem uma tela.

Para ver os números das linhas, digite `:set number`; para ocultá-los, `:set nonumber`. Também é possível abrir o arquivo diretamente em uma linha: `vi +42 arquivo`.

### Apagar, copiar e colar

No Vim, apagar é também recortar: o que foi apagado fica guardado e pode ser colado.

- `x` apaga o caractere sob o cursor;
- `dd` apaga (recorta) a linha inteira; `3dd` apaga três linhas;
- `dw` apaga do cursor até o início da próxima palavra; `d$` (ou `D`) apaga até o fim da linha;
- `yy` copia a linha (*yank*); `5yy` copia cinco linhas;
- `p` cola depois do cursor (ou abaixo da linha atual, se o conteúdo for de linhas inteiras); `P` cola antes.

Repare na gramática: muitos comandos combinam um **operador** (`d` de apagar, `y` de copiar) com um **movimento** (`w`, `$`) e podem ser precedidos de um **número** de repetições. Quem entende essa lógica aprende poucos elementos e os combina, em vez de decorar dezenas de atalhos [@robbins2021]. Para selecionar visualmente, a tecla `v` inicia uma seleção por caracteres e `V`, por linhas; depois de estender a seleção com os movimentos, `d` apaga e `y` copia.

### Desfazer e refazer

- `u` desfaz a última alteração; pressionado repetidamente, volta passo a passo;
- Ctrl+R refaz o que foi desfeito;
- `.` (ponto) repete a última alteração, um dos comandos mais produtivos do editor.

### Buscar e substituir

A busca é igual à do `less` e das páginas de manual, que você conheceu no Módulo 5, e não por coincidência: esses programas herdaram as teclas do `vi`.

- `/termo` e Enter busca para a frente; `?termo` busca para trás;
- `n` repete a busca no mesmo sentido; `N`, no sentido contrário.

A substituição é feita na linha de comando, com uma sintaxe que reaparecerá na próxima aula, no comando `sed`:

```
:s/antigo/novo/
:s/antigo/novo/g
:%s/antigo/novo/g
:%s/antigo/novo/gc
```

A primeira forma troca a primeira ocorrência na linha atual. A segunda, com `g` (*global*), troca todas as ocorrências da linha. A terceira, com `%`, aplica a troca a todas as linhas do arquivo. A quarta acrescenta `c` (*confirm*): o editor para em cada ocorrência e pergunta se deve substituir, o que é a opção prudente em arquivos de configuração [@sobell2017].

::: exemplo Alterando uma linha de configuração com o Vim
Tarefa: no arquivo de teste `servico.conf`, mudar a porta de 8080 para 9090 e acrescentar um comentário.

1. `vi servico.conf` abre o arquivo no modo normal.
2. `/8080` e Enter leva o cursor até a ocorrência.
3. `cw` (*change word*) apaga a palavra e entra em inserção; digite `9090` e pressione Esc.
4. `O` abre uma linha acima; digite `# Porta alterada em 04/12/2026 por Maria` e pressione Esc.
5. `:wq` e Enter gravam e saem.

Cinco passos, sem tirar as mãos do teclado principal. Com a prática, sequências assim tornam-se automáticas.
:::

O quadro a seguir consolida os comandos do modo normal vistos nesta seção.

::: quadro titulo=Comandos essenciais do modo normal do Vim | fonte=@robbins2021
| Categoria | Comandos | Efeito |
|---|---|---|
| Inserir | `i`, `a`, `A`, `o`, `O` | entram no modo de inserção em posições diferentes |
| Mover | `h` `j` `k` `l`, `w`, `b`, `0`, `$`, `gg`, `G` | deslocam o cursor |
| Apagar | `x`, `dd`, `dw`, `D` | apagam caractere, linha, palavra, resto da linha |
| Copiar e colar | `yy`, `p`, `P` | copiam a linha e colam depois ou antes |
| Desfazer | `u`, Ctrl+R, `.` | desfazem, refazem, repetem |
| Buscar | `/termo`, `n`, `N` | buscam e repetem a busca |
:::

### O arquivo de troca, o `vimrc` e o `vimtutor`

Enquanto você edita, o Vim mantém um **arquivo de troca** oculto (por exemplo, `.servico.conf.swp`) com as alterações ainda não gravadas. Se a sessão cair, por queda de energia ou de conexão, o trabalho pode ser recuperado. A consequência é que, ao abrir um arquivo que tem um arquivo de troca, o Vim exibe um aviso longo e oferece opções: abrir somente para leitura, editar assim mesmo, recuperar, apagar o arquivo de troca ou sair. Se o aviso aparecer porque **outra sessão sua está com o arquivo aberto**, saia e volte à sessão original; se for resto de uma sessão que caiu, escolha recuperar, confira o conteúdo, grave e apague o arquivo de troca.

As preferências pessoais do Vim ficam no arquivo `~/.vimrc`. Um começo modesto:

```
" Configuração pessoal do Vim (aspas iniciam comentários)
set number
syntax on
set tabstop=4
set expandtab
```

Por fim, o melhor caminho para ir além: o comando `vimtutor`, que acompanha o Vim completo. Ele abre um tutorial interativo, dentro do próprio editor, em que você aprende fazendo, em lições curtas. Reserve cerca de meia hora para percorrê-lo.

```
$ vimtutor
```

## Editar arquivos do sistema com segurança

### O problema de editar como root

Os arquivos de `/etc` pertencem ao `root`, e um usuário comum não consegue gravá-los. Se você abrir um deles com o `nano` e tentar salvar, receberá um erro de permissão, coerente com tudo o que estudamos nas Aulas 1 e 2. A solução ingênua é rodar o editor inteiro como `root`:

```
$ sudo nano /etc/hosts
```

Funciona, e você verá essa forma em inúmeros tutoriais. Mas ela tem inconvenientes: o editor, com todos os seus recursos e eventuais extensões, passa a rodar com poder total; arquivos de configuração e de histórico do editor podem acabar gravados em nome do `root` dentro da sua pasta pessoal; e um editor poderoso rodando como `root` permite abrir e sobrescrever qualquer outro arquivo do sistema por descuido.

### `sudoedit`: o caminho recomendado

O `sudo` oferece um mecanismo mais cuidadoso para a edição, o `sudoedit` (equivalente a `sudo -e`):

```
$ sudoedit /etc/hosts
```

O que acontece nos bastidores: o `sudo` cria uma **cópia temporária** do arquivo, pertencente a você; abre essa cópia no editor, **rodando com a sua conta comum**; e, quando você grava e sai, copia o conteúdo de volta para o arquivo original, com privilégio de administrador. Se você sair sem alterar nada, o original nem é tocado. O privilégio de `root` é usado apenas no instante de ler e de regravar o arquivo, uma aplicação exemplar do princípio do privilégio mínimo [@nemeth2018].

Qual editor o `sudoedit` abre? Aquele indicado pelas variáveis de ambiente `SUDO_EDITOR`, `VISUAL` ou `EDITOR`, nessa ordem; se nenhuma estiver definida, o editor padrão do sistema. Para usar o `nano` em uma execução:

```
$ EDITOR=nano sudoedit /etc/hosts
```

Para tornar a escolha permanente na sua conta, acrescente a linha `export EDITOR=nano` ao final do arquivo `~/.bashrc`. No Debian e no Ubuntu, o editor padrão do sistema inteiro é definido pelo mecanismo de alternativas, com `sudo update-alternatives --config editor`, e cada usuário pode escolher o seu com `select-editor` [@debian_reference]. Essa configuração é a que decide qual editor comandos como `visudo` e `crontab -e` abrem.

### Cópia de segurança antes de alterar

Antes de modificar qualquer arquivo de configuração, guarde a versão que funciona. Leva cinco segundos e já salvou muitas madrugadas de trabalho:

```
$ sudo cp -a /etc/hosts /etc/hosts.orig
$ sudo cp -a /etc/fstab /root/fstab.2026-12-04
```

A opção `-a` do `cp`, vista no Módulo 5, preserva dono, permissões e datas. Duas convenções de nome são comuns: `.orig` para a versão original, de fábrica, e a data para versões intermediárias. Um cuidado: em diretórios cujo nome termina em `.d` (como `/etc/sudoers.d` ou `/etc/apt/sources.list.d`), os programas leem vários arquivos, segundo regras próprias de nome, e uma cópia deixada ali pode ser lida como se fosse configuração válida ou gerar avisos. Nesses casos, guarde a cópia em outro lugar, como `/root` ou uma pasta de *backups* na sua *home*.

Se a alteração der errado, a restauração é imediata:

```
$ sudo cp -a /etc/hosts.orig /etc/hosts
```

A figura a seguir resume o método completo para alterar um arquivo de configuração.

::: figura tipo=fluxo | titulo=Método seguro para alterar um arquivo de configuração
Entender: ler o arquivo, os comentários e a página de manual correspondente
Copiar: guardar a versão atual com cp -a, com data ou extensão orig no nome
Editar: usar sudoedit e alterar o mínimo necessário, comentando o que foi feito
Comparar: conferir com diff se a mudança foi exatamente a pretendida
Validar e aplicar: usar o verificador de sintaxe, se houver, e recarregar o serviço
Testar: confirmar o efeito e, se algo falhar, restaurar a cópia
:::

::: saiba Arquivos com editor próprio
Alguns arquivos críticos têm comandos de edição dedicados, que travam o arquivo e verificam a sintaxe antes de gravar. Você já conhece dois da Aula 1: `visudo`, para o `sudoers`, e `vipw` e `vigr`, para as bases de contas e grupos. Outro exemplo é `crontab -e`, para as tarefas agendadas. Sempre que existir um comando dedicado, use-o em vez de abrir o arquivo diretamente. Vários serviços oferecem ainda um modo de teste da configuração, que aponta erros sem aplicar nada; o `visudo -c`, por exemplo, apenas confere o `sudoers`.
:::

## Arquivos de configuração: formato e boas práticas

### Como os arquivos de configuração costumam ser

Não existe um formato único de arquivo de configuração no Linux; cada programa define o seu. Ainda assim, algumas convenções se repetem tanto que, conhecendo-as, você consegue ler quase qualquer arquivo de `/etc` [@ward2021]:

- **Comentários.** Linhas iniciadas por `#` são ignoradas pelo programa e servem para explicar e para desativar configurações. Alguns formatos usam ponto e vírgula ou outros sinais.
- **Uma diretiva por linha.** Em geral no formato `chave valor` ou `chave = valor`.
- **Linhas em branco** são ignoradas e servem para organizar.
- **Seções.** Alguns formatos agrupam as diretivas sob títulos entre colchetes, como `[rede]`.
- **Campos separados** por um delimitador, como os dois-pontos do `/etc/passwd`.

Veja um arquivo real e simples, o `/etc/hosts`, que associa nomes a endereços de rede (o seu papel será detalhado no Módulo 8):

```
$ cat /etc/hosts
127.0.0.1       localhost
127.0.1.1       notebook

# As linhas a seguir são desejáveis para máquinas com suporte a IPv6
::1     localhost ip6-localhost ip6-loopback
```

Cada linha útil tem um endereço, seguido de um ou mais nomes, separados por espaços ou tabulações. A linha iniciada por `#` é um comentário.

A técnica de **comentar em vez de apagar** é a mais importante das boas práticas. Quando quiser desativar uma linha, coloque um `#` na frente; quando quiser alterá-la, duplique-a, comente a original e modifique a cópia:

```
# Alterado em 04/12/2026 por Maria: tempo de espera ampliado
#TempoLimite 30
TempoLimite 120
```

Assim, o valor anterior fica documentado ao lado do novo, e desfazer a mudança é questão de trocar um `#` de lugar. Muitos arquivos já vêm com as opções disponíveis comentadas, mostrando o valor padrão: para ativar uma delas, basta retirar o `#` e ajustar o valor.

### Sensibilidade a detalhes

Programas não interpretam intenções: leem o arquivo literalmente. Os tropeços mais comuns de quem começa:

- **Maiúsculas e minúsculas** costumam ser significativas, tanto nas chaves quanto nos valores.
- **Espaços e tabulações** podem importar. Há formatos em que o recuo define a estrutura e em que tabulações são proibidas; é o caso do YAML, usado, por exemplo, nos arquivos de configuração de rede do Ubuntu [@ubuntu_docs].
- **Aspas e caracteres especiais.** Copiar trechos de páginas da internet ou de documentos formatados pode trazer aspas "curvas" e hifens tipográficos, que parecem corretos aos olhos, mas não são os caracteres que o programa espera.
- **A última linha** de um arquivo de texto deve terminar com uma quebra de linha. Os editores de terminal cuidam disso automaticamente.

::: saiba Finais de linha de outros sistemas
Arquivos de texto criados no Windows marcam o fim de cada linha com dois caracteres (retorno de carro e avanço de linha), enquanto o Linux usa apenas um (avanço de linha). Um arquivo de configuração ou um *script* editado no Windows e levado para o Linux pode falhar de forma misteriosa por causa desse caractere invisível. O comando `file` denuncia o problema ao descrever o arquivo como texto "com terminadores de linha CRLF". A conversão pode ser feita com o utilitário `dos2unix`, disponível nos repositórios das distribuições.
:::

### Boas práticas reunidas

1. **Leia antes de escrever.** Os comentários do próprio arquivo e a página de manual (muitas vezes na seção 5, como em `man 5 passwd`) explicam o formato.
2. **Copie antes de alterar**, como visto na seção anterior.
3. **Altere uma coisa por vez** e teste. Dez mudanças simultâneas tornam impossível saber qual delas causou o problema.
4. **Comente o que fez**, com data e autor. O seu eu do futuro, ou o colega que herdar a máquina, agradecerá.
5. **Prefira os diretórios de complemento.** Muitos programas leem, além do arquivo principal, os arquivos de um diretório com o sufixo `.d` (como `/etc/sudoers.d`). Colocar ali as suas personalizações, em um arquivo próprio, evita conflitos quando o pacote é atualizado [@hertzog2022].
6. **Valide e aplique.** Use o verificador de sintaxe, quando existir, e lembre-se de que muitos serviços só leem a configuração ao iniciar; pode ser preciso recarregá-los (Módulo 8).
7. **Não edite o que é gerado automaticamente.** Alguns arquivos trazem no topo o aviso de que são produzidos por um programa e de que alterações manuais serão perdidas; o aviso costuma indicar onde a mudança deve ser feita.

Em ambientes profissionais, é comum ir além e manter os arquivos de configuração sob controle de versões, com ferramentas como o Git, que registram cada alteração, quem a fez e por quê. Fica a indicação para os seus estudos futuros.

## Comparar versões com `diff` e os editores gráficos

### O comando `diff`

Depois de editar, como ter certeza de que você mudou apenas o que pretendia? Comparando a cópia de segurança com o arquivo atual. O `diff` recebe dois arquivos e mostra as linhas que diferem [@coreutils_manual]. Sem opções, usa o formato tradicional:

```
$ diff /etc/hosts.orig /etc/hosts
2c2,3
< 127.0.1.1       notebook
---
> 127.0.1.1       notebook-maria
> 192.168.0.10    nas-escritorio
```

A leitura: `2c2,3` significa que a linha 2 do primeiro arquivo foi trocada (*changed*) pelas linhas 2 e 3 do segundo; as linhas iniciadas por `<` vêm do primeiro arquivo e as iniciadas por `>`, do segundo. Além do `c`, podem aparecer um `a`, quando linhas foram apenas acrescentadas (*added*), e um `d`, quando foram apagadas (*deleted*). Se os arquivos forem idênticos, o `diff` não imprime nada.

O formato mais legível, e o mais usado hoje, é o **unificado**, obtido com `-u`. A figura a seguir mostra a mesma comparação nesse formato.

::: figura tipo=terminal | titulo=Comparação de duas versões de um arquivo com diff -u
$ diff -u /etc/hosts.orig /etc/hosts
--- /etc/hosts.orig     2026-11-28 10:02:11.000000000 -0300
+++ /etc/hosts  2026-12-04 15:40:37.000000000 -0300
@@ -1,5 +1,6 @@
 127.0.0.1       localhost
-127.0.1.1       notebook
+127.0.1.1       notebook-maria
+192.168.0.10    nas-escritorio

 # As linhas a seguir são desejáveis para máquinas com suporte a IPv6
 ::1     localhost ip6-localhost ip6-loopback
:::

No formato unificado, o cabeçalho identifica os dois arquivos (`---` para o antigo, `+++` para o novo); a linha entre arrobas indica o trecho exibido; as linhas iniciadas por `-` foram removidas, as iniciadas por `+` foram acrescentadas, e as demais são contexto, sem alteração. Uma linha modificada aparece como uma remoção seguida de um acréscimo.

Opções úteis:

- `diff -u --color antigo novo` colore remoções e acréscimos, quando o terminal permite;
- `diff -q a b` informa apenas se os arquivos diferem, sem mostrar onde;
- `diff -r pastaA pastaB` compara duas árvores de diretórios, arquivo por arquivo, como fizemos no teste de restauração da aula anterior;
- `diff -i` ignora diferenças entre maiúsculas e minúsculas, e `diff -w` ignora diferenças de espaços.

A saída do `diff -u` pode ser guardada em um arquivo, documentando com precisão o que foi alterado; esse é o formato em que alterações de programas são tradicionalmente trocadas entre desenvolvedores, e o programa `patch` é capaz de aplicá-las a outra cópia do arquivo. O Vim oferece ainda uma comparação lado a lado, com o comando `vimdiff arquivo1 arquivo2`.

### Editores gráficos: quando usar

Nada do que foi dito proíbe os editores gráficos. Para escrever textos longos, programar ou editar os seus próprios arquivos, eles são confortáveis e poderosos. Cada ambiente de trabalho estudado no Módulo 4 traz o seu: o Editor de Texto do GNOME, o Kate e o KWrite no KDE Plasma, o Mousepad no Xfce [@gnome_help]. Todos gravam texto puro e oferecem realce de sintaxe, busca e substituição.

Duas recomendações. Primeira: para arquivos do sistema, **não inicie editores gráficos com `sudo`**; isso costuma causar problemas de permissão nos arquivos de configuração do seu ambiente gráfico. Prefira o `sudoedit` no terminal ou os recursos do próprio ambiente para abrir arquivos com privilégio de administrador. Segunda: não deixe o conforto gráfico impedir que você pratique o `nano` e o `vi`. No dia em que só houver um terminal de texto entre você e o conserto de um sistema, essa prática fará toda a diferença.

## Atividades de aprendizagem

### Atividade prática

**Cenário.** Você vai praticar os dois editores em arquivos de teste e, depois, aplicar o método seguro de edição a um arquivo real do sistema, o `/etc/hosts`, restaurando-o ao final. Tempo estimado: 1 hora e 30 minutos.

**Passo 1. Um arquivo de trabalho.** Crie uma pasta de laboratório e, com o `nano`, escreva um arquivo com pelo menos doze linhas: a lista de tarefas de manutenção de um escritório.

```
$ mkdir ~/lab-editores
$ cd ~/lab-editores
$ nano tarefas.txt
```

Grave com Ctrl+O e saia com Ctrl+X. Confira com `cat -n tarefas.txt`.

**Passo 2. Recursos do `nano`.** Reabra o arquivo e execute, na ordem: ligar os números de linha (Alt+N); ir para a linha 8 (Ctrl+_); recortar essa linha (Ctrl+K) e colá-la no início do arquivo (Ctrl+U); duplicar a última linha (Alt+6 e Ctrl+U); buscar uma palavra (Ctrl+W) e repetir a busca (Alt+W); substituir todas as ocorrências de uma palavra por outra (Ctrl+\); desfazer a substituição (Alt+U) e refazê-la (Alt+E). Grave uma cópia com outro nome, alterando o nome proposto ao pressionar Ctrl+O: `tarefas-v2.txt`.

**Passo 3. O seu `nanorc`.** Crie o arquivo `~/.nanorc` com as opções `set linenumbers`, `set tabsize 4` e `set autoindent`, precedidas de uma linha de comentário. Reabra `tarefas.txt` e verifique o efeito.

**Passo 4. Sobrevivência no `vi`.** Copie o arquivo e faça o roteiro mínimo três vezes, até que saia sem pensar.

```
$ cp tarefas.txt treino.txt
$ vi treino.txt
```

Primeira vez: `i`, digite uma linha, Esc, `:wq`. Segunda vez: `G`, `o`, digite uma linha, Esc, `:wq`. Terceira vez: apague várias linhas com `dd`, perceba o estrago e saia com `:q!`. Confira com `cat` que a terceira sessão não alterou o arquivo.

**Passo 5. Edição no Vim.** Reabra `treino.txt` e pratique: `gg` e `G`; `:set number`; `:5` e Enter; `dd` seguido de `p` (mover uma linha para baixo); `yy` seguido de `P` (duplicar); `u` três vezes e Ctrl+R três vezes; `/` com uma palavra, depois `n` e `N`; `A` para completar uma linha; por fim, `:%s/tarefa/atividade/gc`, respondendo a cada ocorrência. Grave e saia com `ZZ`.

**Passo 6. Comparar.** Use o `diff` para ver o que mudou entre os arquivos.

```
$ diff tarefas.txt treino.txt
$ diff -u tarefas.txt treino.txt
$ diff -u tarefas.txt treino.txt > alteracoes.diff
$ less alteracoes.diff
```

Identifique, no formato unificado, uma linha removida, uma acrescentada e uma modificada.

**Passo 7. Método seguro em um arquivo do sistema.** Agora, o `/etc/hosts`. Faça a cópia, edite com `sudoedit` e acrescente, ao final, um comentário com a data e uma linha associando o nome `teste-curso` ao endereço `127.0.0.1`.

```
$ sudo cp -a /etc/hosts /etc/hosts.orig
$ EDITOR=nano sudoedit /etc/hosts
$ diff -u /etc/hosts.orig /etc/hosts
$ ping -c 2 teste-curso
```

O `ping` (Módulo 8) deve responder a partir de `127.0.0.1`, mostrando que a alteração surtiu efeito. Anote a saída do `diff`.

**Passo 8. Restaurar.** Desfaça a alteração a partir da cópia, confirme que os arquivos voltaram a ser idênticos e remova a cópia.

```
$ sudo cp -a /etc/hosts.orig /etc/hosts
$ diff /etc/hosts.orig /etc/hosts
$ sudo rm /etc/hosts.orig
```

**Passo 9 (opcional). `vimtutor`.** Se o Vim completo estiver instalado, execute `vimtutor` e percorra ao menos as duas primeiras lições.

**Produto da atividade.** O arquivo `alteracoes.diff`, a saída do `diff` do Passo 7 e um parágrafo comparando a sua experiência com os dois editores: qual você usaria no dia a dia, e por que é importante conhecer o outro.

### Exercícios de fixação

**Questão 1.** Por que arquivos de configuração do sistema não devem ser editados com um processador de texto, como o LibreOffice Writer?

**Questão 2.** No `nano`, quais atalhos gravam o arquivo e saem do editor, respectivamente?
a) Ctrl+S e Ctrl+Q
b) Ctrl+O e Ctrl+X
c) Ctrl+W e Ctrl+C
d) Alt+U e Alt+E
e) Ctrl+K e Ctrl+U

**Questão 3.** Descreva os três modos essenciais do `vi` e indique como se passa de um a outro.

**Questão 4.** Você abriu um arquivo importante no `vi`, apagou linhas sem querer e deseja sair sem gravar nada. Qual é a sequência correta?
a) Esc, depois `:wq` e Enter.
b) Esc, depois `:q!` e Enter.
c) Ctrl+X, depois `N`.
d) Esc, depois `ZZ`.
e) Ctrl+C, depois `:w` e Enter.

**Questão 5.** Explique o que faz cada parte do comando `:%s/2025/2026/gc` do Vim.

**Questão 6.** Compare `sudo nano /etc/fstab` com `sudoedit /etc/fstab`. O que o segundo faz de diferente e por que é considerado mais seguro?

**Questão 7.** Considere a saída abaixo, de um `diff -u`. O que foi alterado do arquivo antigo para o novo?

```
-Porta 22
+Porta 2222
+# Alterado em 04/12/2026
```

**Questão 8.** Cite quatro boas práticas para alterar um arquivo de configuração e explique a utilidade de cada uma.

### Pesquisa complementar orientada

1. Leia o arquivo `/etc/nanorc` do seu sistema (ou a página de manual `nanorc(5)`, com `man nanorc`). Escolha seis opções que não foram apresentadas nesta aula, explique o que cada uma faz e monte o `~/.nanorc` que você considera ideal para o seu uso, comentando cada linha.
2. Execute o `vimtutor` completo (instale o pacote `vim`, se necessário, depois de estudar o Módulo 7). Produza um resumo de uma página, organizado por lição, com os comandos que você considerou mais úteis.
3. Na Referência Debian e na página de manual `update-alternatives(1)`, pesquise como o sistema de alternativas define o editor padrão. Descreva o procedimento para consultar qual é o editor padrão atual e para alterá-lo, e explique a relação desse mecanismo com as variáveis `EDITOR` e `VISUAL`.

## Resumo da aula

A configuração do Linux vive em arquivos de texto puro, e saber editá-los no terminal é indispensável em servidores sem interface gráfica, em situações de recuperação e nas edições rápidas com privilégio de administrador. O `nano` é o editor amigável: sem modos, com os atalhos à vista, permite gravar (Ctrl+O), sair (Ctrl+X), buscar (Ctrl+W), substituir (Ctrl+\), recortar e colar linhas (Ctrl+K e Ctrl+U) e pode ser personalizado pelo `nanorc`. O `vi`, com a sua versão ampliada, o Vim, funciona por modos: no modo normal as teclas são comandos; no de inserção, texto; e na linha de comando, iniciada por dois-pontos, grava-se e sai-se.

Tão importante quanto as teclas é o método: copiar o arquivo antes de alterar, editar com o `sudoedit`, mudar uma coisa por vez, comentar o que foi feito, conferir com o `diff` e validar antes de aplicar.

Pontos-chave:

- Arquivos de configuração são texto puro; nunca os edite com processadores de texto.
- No `nano`, `^` significa Ctrl e `M-` significa Alt; a ajuda está em Ctrl+G.
- No `vi`: `i` para inserir, Esc para voltar ao modo normal, `:wq` para gravar e sair, `:q!` para sair sem gravar.
- Comandos do Vim combinam operador e movimento: `dd`, `dw`, `yy`, `p`; `u` desfaz e Ctrl+R refaz.
- Buscar com `/termo`; substituir em todo o arquivo com `:%s/antigo/novo/g` (acrescente `c` para confirmar).
- `sudoedit arquivo` edita uma cópia temporária com a sua conta e só usa o privilégio para regravar o original.
- Antes de alterar, `sudo cp -a arquivo arquivo.orig`; depois, `diff -u arquivo.orig arquivo`.
- Comente em vez de apagar; registre data e motivo; use os diretórios `.d` quando existirem.
- Use os comandos dedicados (`visudo`, `crontab -e`) sempre que houver.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Pessoas e instituições citadas não existem.*

**Contexto.** A Prefeitura de Lagoa Serena, município de pequeno porte no interior do Rio Grande do Sul, mantém um servidor com Debian que hospeda o sistema de protocolo usado por todas as secretarias. O servidor não tem interface gráfica e fica em uma sala trancada; a administração é feita por acesso remoto. O responsável é Everton, o único técnico de informática do município, que divide o tempo entre o servidor, as impressoras e os computadores das escolas.

**Problema.** Numa sexta-feira, perto do fim do expediente, a Secretaria de Administração pediu que o tempo de sessão do sistema de protocolo fosse ampliado, porque os servidores reclamavam de ser desconectados durante o preenchimento de formulários longos. Everton sabia qual arquivo de configuração alterar. Com pressa, conectou-se ao servidor, executou o editor como `root` diretamente sobre o arquivo, localizou a linha, alterou o valor e aproveitou para "arrumar" outras três opções que lhe pareciam inadequadas. Não fez cópia. Ao colar um trecho copiado de uma página da internet, não percebeu que as aspas vieram no formato tipográfico. Gravou, reiniciou o serviço e foi embora, sem testar.

Na segunda-feira, o sistema de protocolo estava fora do ar: o serviço não iniciava. Everton, que estava em uma escola da zona rural, só chegou ao servidor no fim da manhã. Abriu o arquivo e não conseguia lembrar exatamente o que havia mudado: quais eram os valores anteriores das quatro opções? O *backup* do servidor cobria o banco de dados do sistema, mas não o diretório `/etc`. Foram quase três horas comparando o arquivo, linha a linha, com a documentação do programa, até encontrar as aspas erradas. Nesse período, nenhuma secretaria conseguiu registrar ou consultar processos, e o atendimento ao público no balcão foi feito em formulários de papel.

**Análise.** Passado o susto, Everton escreveu um relato do incidente para a chefia, sem procurar desculpas, e listou as causas. A falha visível, as aspas, era pequena. As falhas de método eram maiores: não havia cópia da versão que funcionava; foram feitas quatro alterações de uma vez, em vez de apenas a solicitada; nada foi documentado; a configuração não foi validada antes de reiniciar o serviço; o teste depois da mudança não foi feito; e a alteração ocorreu em um horário em que ninguém estaria presente para perceber o problema.

A partir do relato, a prefeitura adotou um procedimento simples, afixado na parede da sala do servidor. Toda alteração de configuração começa por uma cópia datada do arquivo, guardada em uma pasta própria. A edição é feita com `sudoedit`, uma mudança por vez, com um comentário no próprio arquivo informando data, autor e motivo. Antes de aplicar, compara-se a cópia com o arquivo novo usando `diff -u`, e a saída é anexada ao registro do chamado. Quando o programa oferece verificação de sintaxe, ela é executada antes de reiniciar o serviço. Depois da aplicação, o técnico testa o sistema como usuário e só então encerra o chamado. Alterações que não sejam urgentes não são feitas na última hora do expediente nem em vésperas de feriado. Por fim, o diretório `/etc` passou a integrar o *backup* diário do servidor.

Everton acrescentou uma medida pessoal: passou a manter um caderno de bordo do servidor, um arquivo de texto com a data e a descrição de cada intervenção. Meses depois, quando um estagiário foi contratado para auxiliá-lo, o caderno e o procedimento permitiram que o novato fizesse as primeiras alterações com segurança.

**Questões para reflexão**

1. Entre as falhas listadas por Everton, qual você considera a mais grave? Justifique, indicando como ela ampliou o tempo de parada do sistema.
2. Como o comando `diff -u`, aplicado a uma cópia de segurança, teria reduzido o diagnóstico de três horas para poucos minutos?
3. Por que colar trechos de páginas da internet em arquivos de configuração exige atenção? Que tipos de caractere podem vir alterados?
4. O procedimento adotado proíbe alterações não urgentes no fim do expediente. Que relação essa regra tem com o teste posterior à mudança?
5. Escreva a sequência de comandos que Everton deveria ter executado para atender ao pedido original, supondo que o arquivo se chame `/etc/protocolo/sessao.conf`.
