# Glossário

**Apelido (*alias*)**: nome curto definido no shell para representar um comando mais longo; no Debian e no Ubuntu, por exemplo, `ls` é um apelido para `ls --color=auto`.

**Argumento**: parte de uma linha de comando que indica sobre o que o comando deve agir, em geral um nome de arquivo ou de diretório.

**Arquivo de dispositivo**: arquivo especial, localizado em `/dev`, por meio do qual o kernel dá acesso a um equipamento ou a um dispositivo virtual; pode ser de bloco ou de caractere.

**Arquivo oculto**: arquivo ou diretório cujo nome começa com ponto e que, por convenção, não é exibido nas listagens comuns; usado principalmente para configurações.

**Arquivo regular**: arquivo comum, que contém dados como texto, imagem ou programa; aparece com um traço no início da linha do `ls -l`.

**Bash**: shell desenvolvido pelo Projeto GNU, padrão na maioria das distribuições Linux; o nome vem de *Bourne-Again SHell*.

**Caminho absoluto**: descrição da localização de um arquivo a partir do diretório raiz; sempre começa com uma barra.

**Caminho relativo**: descrição da localização de um arquivo a partir do diretório de trabalho atual; não começa com barra.

**Comando interno (*builtin*)**: comando que faz parte do próprio shell, e não de um programa separado em disco, como `cd`, `echo` e `history`.

**Console virtual**: tela de texto em tela cheia, oferecida pelo kernel, independente do ambiente gráfico e acessível por combinações de teclas como Ctrl+Alt+F3.

**Curinga (*wildcard*)**: caractere especial que o shell usa para representar partes variáveis de nomes de arquivo, como `*`, `?` e `[]`.

**Desmontagem**: operação que desfaz a associação entre um sistema de arquivos e o seu ponto de montagem, garantindo antes a gravação dos dados pendentes.

**Diretório**: arquivo especial que contém uma lista de nomes de outros arquivos e a indicação dos respectivos inodes; no ambiente gráfico, é chamado de pasta.

**Diretório de trabalho**: diretório em que o shell se encontra em dado momento e a partir do qual os caminhos relativos são interpretados; é exibido pelo comando `pwd`.

**Diretório pessoal**: diretório reservado a cada usuário para seus arquivos e configurações, normalmente em `/home`; é abreviado pelo til.

**Diretório raiz**: topo da árvore de diretórios do Linux, representado por uma barra (`/`); não deve ser confundido com `/root`.

**Emulador de terminal**: programa gráfico que oferece uma janela de texto na qual roda um shell.

**Expansão de chaves**: recurso do shell que gera uma palavra para cada alternativa escrita entre chaves, como em `{a,b,c}` ou `{1..5}`, existam ou não arquivos com esses nomes.

**Expressão regular**: notação para descrever padrões de texto, usada pelo `grep` e por muitas outras ferramentas; emprega metacaracteres como `^`, `$` e `.`.

**FHS**: sigla de *Filesystem Hierarchy Standard*, padrão que define os diretórios do sistema e a finalidade de cada um.

**Fusão do /usr**: organização adotada pelas distribuições atuais, em que `/bin`, `/sbin` e `/lib` são links simbólicos para os diretórios correspondentes dentro de `/usr`.

**Globbing**: nome dado, em inglês, à expansão de curingas em nomes de arquivo feita pelo shell antes da execução de um comando.

**Histórico**: registro dos comandos digitados no shell, guardado no arquivo `~/.bash_history` e acessível pelas setas, por Ctrl+R e pelo comando `history`.

**Inode**: estrutura do sistema de arquivos que guarda os metadados de um arquivo — tipo, tamanho, dono, permissões, datas e localização dos dados —, mas não o seu nome.

**Link físico (*hard link*)**: nome adicional para um arquivo existente, que aponta para o mesmo inode; o conteúdo permanece enquanto existir ao menos um nome.

**Link simbólico (*symlink*)**: arquivo especial que guarda o caminho de outro arquivo ou diretório e redireciona o acesso para ele; deixa de funcionar se o destino for removido.

**Metadados**: informações sobre um arquivo, distintas do seu conteúdo, como tamanho, dono, permissões e datas.

**Montagem**: operação de associar o sistema de arquivos de uma partição ou de um dispositivo a um diretório da árvore, tornando o seu conteúdo acessível.

**Opção**: parte de uma linha de comando que modifica o comportamento do comando; a forma curta tem um hífen e uma letra, e a forma longa, dois hifens e uma palavra.

**Página de manual (*man page*)**: documento de referência sobre um comando, um arquivo de configuração ou um conceito, consultado com o comando `man`.

**Paginador**: programa que exibe textos longos uma tela por vez, permitindo rolar e buscar; o `less` é o mais usado.

**PATH**: variável de ambiente que contém a lista de diretórios nos quais o shell procura os programas a executar.

**Pipe nomeado (FIFO)**: arquivo especial que serve de canal de comunicação de mão única entre programas.

**Ponto de montagem**: diretório da árvore ao qual um sistema de arquivos é associado na montagem.

**Prompt**: texto exibido pelo shell para indicar que está pronto para receber um comando; costuma informar usuário, máquina, diretório atual e nível de privilégio.

**Recursivo**: diz-se do comando ou da opção que age sobre um diretório e sobre todo o conteúdo dos seus subdiretórios, como `ls -R`, `cp -r` e `rm -r`.

**Root**: nome da conta de administrador do sistema, que não está sujeita às restrições de permissão; o seu diretório pessoal é `/root`.

**Shell**: programa que interpreta os comandos digitados pelo usuário, inicia os programas pedidos e oferece recursos como histórico, variáveis e curingas.

**Sinopse**: seção de uma página de manual que resume, em notação padronizada, as formas de uso de um comando.

**Sistema de arquivos**: em um sentido, o formato que organiza os dados em uma partição, como o ext4; em outro, a árvore de diretórios do sistema como um todo.

**Socket**: arquivo especial que serve de canal de comunicação de mão dupla entre programas.

**Tab completion**: preenchimento automático de nomes de comandos, arquivos e diretórios, acionado pela tecla Tab.

**Variável de ambiente**: nome associado a um valor, mantido pelo shell e repassado aos programas que ele inicia, como `HOME`, `USER` e `PATH`.
