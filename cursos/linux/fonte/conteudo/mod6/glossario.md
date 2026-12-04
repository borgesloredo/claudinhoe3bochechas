**ACL (lista de controle de acesso)**: extensão do modelo tradicional de permissões que permite conceder acesso a usuários e grupos específicos, além do dono, do grupo e dos outros. É consultada com `getfacl` e alterada com `setfacl`.

**Arquivo de configuração**: arquivo de texto puro, em geral localizado em `/etc` ou no diretório pessoal, em que um programa lê as suas definições de funcionamento.

**Backup (cópia de segurança)**: cópia dos dados guardada separadamente dos originais, que permite restaurá-los depois de uma perda.

**Backup incremental**: cópia que inclui apenas o que mudou desde o último *backup* de qualquer tipo; é rápida, mas a restauração depende da cópia completa e de todas as incrementais seguintes.

**Código de saída**: número devolvido por um comando ao terminar; zero indica sucesso e qualquer outro valor indica falha. Fica disponível na variável `$?`.

**Compactação**: reescrita dos dados de forma mais econômica, para que ocupem menos espaço, podendo ser reconstituídos exatamente como eram.

**Conta de sistema**: conta criada pela distribuição ou por um pacote para executar um serviço; não pertence a uma pessoa e, em geral, não permite login.

**Descritor de arquivo**: número com que o sistema identifica cada arquivo ou canal aberto por um programa; 0, 1 e 2 correspondem à entrada, à saída e ao erro padrão.

**Diretório pessoal**: diretório reservado a cada usuário, normalmente em `/home`, no qual ficam os seus arquivos e as suas configurações.

**Dono**: usuário proprietário de um arquivo, ao qual se aplica o primeiro trio de permissões.

**Empacotamento**: reunião de vários arquivos e diretórios em um único arquivo, preservando a estrutura e os atributos, sem necessariamente reduzir o tamanho.

**Entrada padrão (stdin)**: canal de onde um programa lê dados; por padrão, o teclado. Tem o descritor 0.

**Erro padrão (stderr)**: canal em que um programa escreve mensagens de erro e avisos; por padrão, a tela. Tem o descritor 2.

**Espelho**: cópia que reproduz o estado atual de um diretório, inclusive as remoções; não guarda versões anteriores dos arquivos.

**Filtro**: programa que lê texto pela entrada padrão, transforma-o e escreve o resultado na saída padrão, podendo ser encaixado em *pipelines*.

**GECOS**: quinto campo do `/etc/passwd`, usado como comentário, que guarda o nome completo do usuário e dados opcionais.

**GID**: número inteiro que identifica um grupo no sistema.

**Grupo**: conjunto de usuários ao qual se podem conceder permissões de uma só vez.

**Grupo primário**: grupo principal de um usuário, registrado no `/etc/passwd` e atribuído por padrão aos arquivos que ele cria.

**Grupo suplementar**: cada um dos grupos adicionais de que um usuário participa, registrados no `/etc/group`.

**Hash de senha**: resultado de um cálculo de mão única aplicado à senha; é o que o sistema guarda no `/etc/shadow`, em lugar da senha original.

**Here-document**: forma de fornecer várias linhas de entrada a um comando diretamente no terminal ou em um *script*, com o operador `<<` e uma palavra delimitadora.

**Modo de inserção**: modo do `vi` e do Vim em que as teclas digitadas são inseridas como texto; sai-se dele com a tecla Esc.

**Modo normal**: modo inicial do `vi` e do Vim, em que as teclas funcionam como comandos de movimentação e de edição.

**Notação octal**: representação das permissões por algarismos de 0 a 7, em que leitura vale 4, escrita vale 2 e execução vale 1.

**Notação simbólica**: representação das permissões por letras (`u`, `g`, `o`, `a`; `r`, `w`, `x`) e operadores (`+`, `-`, `=`), usada no `chmod`.

**Pipe**: mecanismo, escrito com a barra vertical, que liga a saída padrão de um comando à entrada padrão do comando seguinte.

**Pipeline**: cadeia de comandos ligados por *pipes*, em que cada um processa a saída do anterior.

**Privilégio mínimo**: princípio segundo o qual cada pessoa e cada programa devem ter apenas as permissões necessárias à tarefa que executam.

**Redirecionamento**: ligação, feita pelo *shell*, de um fluxo padrão de um comando a um arquivo, com operadores como `>`, `>>`, `<` e `2>`.

**Regra 3-2-1**: orientação de manter três cópias dos dados, em dois tipos de mídia diferentes, com uma cópia fora do local.

**root**: conta do superusuário, de UID 0, à qual não se aplicam as verificações de permissão.

**Saída padrão (stdout)**: canal em que um programa escreve os seus resultados; por padrão, a tela. Tem o descritor 1.

**SGID**: bit especial que, em um diretório, faz os itens criados herdarem o grupo do diretório e, em um executável, faz o programa rodar com o grupo do arquivo.

**Soma de verificação**: sequência de tamanho fixo calculada a partir do conteúdo de um arquivo, usada para conferir se ele permanece íntegro; é gerada, por exemplo, com `sha256sum`.

**Sticky bit**: bit especial que, em um diretório, impede que um usuário apague ou renomeie arquivos que não lhe pertencem; é usado no `/tmp`.

**Substituição de comando**: recurso do *shell*, escrito como `$(comando)`, que insere a saída de um comando na linha de outro.

**sudo**: comando que executa um único comando com os privilégios de outro usuário, por padrão o `root`, mediante autorização registrada no arquivo `sudoers`.

**SUID**: bit especial que faz um arquivo executável rodar com a identidade do dono do arquivo, e não com a de quem o executou; é usado no comando `passwd`.

**Tarball**: nome informal de um pacote criado com o `tar`, normalmente compactado, como um arquivo `.tar.gz`.

**Texto puro**: arquivo que contém apenas caracteres e quebras de linha, sem informação de formatação.

**UID**: número inteiro que identifica um usuário no sistema; o UID 0 pertence ao `root`.

**umask**: máscara que define quais permissões são retiradas dos arquivos e diretórios no momento da criação.
