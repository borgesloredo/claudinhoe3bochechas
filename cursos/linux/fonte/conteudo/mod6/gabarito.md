# Gabarito da avaliação do módulo

O quadro a seguir apresenta a resposta de cada questão e a aula em que o assunto é tratado. Em seguida, cada resposta é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 6
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | b | Aula 1 |
| 2 | d | Aula 1 |
| 3 | a | Aula 1 |
| 4 | e | Aula 1 |
| 5 | c | Aula 2 |
| 6 | a | Aula 2 |
| 7 | e | Aula 2 |
| 8 | b | Aula 2 |
| 9 | d | Aula 3 |
| 10 | c | Aula 3 |
| 11 | e | Aula 3 |
| 12 | a | Aula 3 |
| 13 | c | Aula 4 |
| 14 | b | Aula 4 |
| 15 | d | Aula 4 |
| 16 | d | Aula 4 |
| 17 | a | Aula 5 |
| 18 | c | Aula 5 |
| 19 | e | Aula 5 |
| 20 | b | Aula 5 |
:::

**Questão 1 – alternativa b.** As contas de sistema existem para executar serviços (impressão, servidor web, sincronização de horário) com poderes limitados. Têm UID baixo, não pertencem a pessoas e, em geral, usam `/usr/sbin/nologin` como *shell*, o que impede o login interativo. O UID 0 é exclusivo do `root`, e as contas de pessoas é que ficam em `/home`.

**Questão 2 – alternativa d.** No segundo campo do `/etc/passwd`, o `x` apenas indica que a informação da senha foi movida para o `/etc/shadow`, arquivo legível somente pelo `root`, onde fica o *hash*. Bloqueio, ausência de senha e expiração são registrados no `/etc/shadow`, não no `/etc/passwd`.

**Questão 3 – alternativa a.** A opção `-aG` acrescenta o usuário ao grupo suplementar indicado, preservando os demais. Sem o `-a`, a opção `-G` substitui toda a lista de grupos suplementares, o que pode retirar o usuário de grupos importantes, como o `sudo`. A opção `-g` troca o grupo primário, e `chgrp` altera o grupo de arquivos, não de usuários.

**Questão 4 – alternativa e.** O `sudo` executa um comando por vez com privilégio elevado, pede a senha do próprio usuário (que precisa estar autorizado) e registra cada uso. O `su -` pede a senha da conta de destino, normalmente o `root`, e mantém a sessão privilegiada aberta até o `exit`.

**Questão 5 – alternativa c.** Cada trio é convertido somando 4 (leitura), 2 (escrita) e 1 (execução): `rw-` vale 6, `r--` vale 4 e `---` vale 0. O resultado é 640, a permissão do `/etc/shadow`.

**Questão 6 – alternativa a.** Apagar um arquivo é retirar o seu nome da lista do diretório; o que conta é a permissão de escrita (com execução) no diretório, e não as permissões do arquivo. Ana pertence ao grupo `equipe`, que tem `rwx` no diretório, e este não tem *sticky bit*; logo, a remoção é possível. O `rm` pode pedir confirmação por se tratar de arquivo protegido contra escrita.

**Questão 7 – alternativa e.** O primeiro algarismo 2 liga o SGID, que faz os itens criados herdarem o grupo do diretório; 770 dá acesso total ao dono e ao grupo e nenhum aos outros. O valor 4770 ligaria o SUID, sem esse efeito em diretórios; 1777 é a configuração do `/tmp`; e 0660 retiraria a permissão de execução, tornando o diretório inacessível.

**Questão 8 – alternativa b.** A base é 666 para arquivos e 777 para diretórios; a máscara 022 retira a escrita do grupo e dos outros. Resultam 644 (`rw-r--r--`) e 755 (`rwxr-xr-x`).

**Questão 9 – alternativa d.** A operação `-c` cria, `-z` compacta com `gzip` e `-f` indica o nome do pacote, que deve vir logo em seguida; depois vem o que será empacotado. A alternativa e inverte os nomes e criaria um pacote chamado `site`. As opções `-x` e `-t` extraem e listam, respectivamente.

**Questão 10 – alternativa c.** Com `--delete`, o `rsync` remove do destino o que não existe mais na origem, tornando-o um espelho. Um engano na origem pode apagar a cópia; por isso se recomenda a simulação prévia com `--dry-run`. A barra no final da origem significa "o conteúdo de" e evita a pasta duplicada; a opção `-a` preserva atributos, não compacta; e o `rsync` transfere apenas as diferenças.

**Questão 11 – alternativa e.** A regra pede três cópias, em dois tipos de mídia, com uma fora do local. A empresa tem duas cópias no mesmo endereço, expostas aos mesmos riscos (furto, incêndio, descarga elétrica, programas maliciosos), ainda mais com o HD sempre conectado.

**Questão 12 – alternativa a.** O arquivo `SHA256SUMS` guarda as somas de verificação calculadas no momento da gravação. A opção `-c` recalcula as somas dos arquivos e as compara com as registradas, acusando qualquer alteração ou corrupção.

**Questão 13 – alternativa c.** Na notação do `nano`, o acento circunflexo representa a tecla Ctrl: `^O` é Ctrl+O (gravar) e `^X` é Ctrl+X (sair). A tecla Alt é indicada por `M-`.

**Questão 14 – alternativa b.** É preciso voltar ao modo normal com Esc e, então, usar a linha de comando: `:wq` grava e sai. A alternativa a descreve os atalhos do `nano`; `:q!` sairia sem gravar (e, digitado no modo de inserção, seria apenas texto); `dd` apaga uma linha.

**Questão 15 – alternativa d.** O `sudoedit` copia o arquivo para um local temporário, abre o editor com os privilégios do usuário comum e só usa o privilégio de administrador para ler e regravar o arquivo original. Ele não cria cópias de segurança permanentes nem dispensa a senha, e funciona com qualquer editor.

**Questão 16 – alternativa d.** No formato unificado, as linhas iniciadas por `+` foram acrescentadas no arquivo novo; as iniciadas por `-` existiam apenas no antigo; as demais são linhas de contexto, iguais nos dois.

**Questão 17 – alternativa a.** Os descritores padrão são 0 (entrada), 1 (saída) e 2 (erro). É por isso que `2>` redireciona os erros e que `>` equivale a `1>`.

**Questão 18 – alternativa c.** O operador `>` grava a saída padrão em `achados.txt` (sobrescrevendo o arquivo), e `2> /dev/null` envia as mensagens de erro para o dispositivo que descarta tudo o que recebe.

**Questão 19 – alternativa e.** O `cut` isola o quarto campo; o primeiro `sort` agrupa as cidades iguais; o `uniq -c` conta cada grupo; e o `sort -nr` ordena pela contagem, da maior para a menor. Sem o primeiro `sort` (alternativa a), o `uniq` não reconheceria as repetições não vizinhas.

**Questão 20 – alternativa b.** O operador `&&` executa o segundo comando somente se o primeiro terminar com sucesso. Se o `cd` falhar, o `rm -r *` não é executado, o que evita apagar o conteúdo do diretório errado. Com `;`, o `rm` rodaria de qualquer maneira.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** Alternativa b. É o UID 0 que confere os poderes de superusuário; o nome `root` é apenas a etiqueta associada a esse número.

**Questão 2.** A linha pertence ao `/etc/passwd`. Os campos são: nome de login (`ana`); marcador de senha (`x`, indicando que o *hash* está no `/etc/shadow`); UID (1002); GID do grupo primário (1002); comentário ou GECOS (nome completo, `Ana Reis`); diretório pessoal (`/home/ana`); e *shell* de login (`/bin/bash`).

**Questão 3.** O `/etc/passwd` precisa ser legível por todos, pois muitos programas o consultam para traduzir UIDs em nomes. Enquanto as senhas cifradas ficavam nele, qualquer usuário podia copiá-las e tentar adivinhá-las. Por isso foram movidas para o `/etc/shadow`, legível apenas pelo `root`. O segundo campo do `/etc/shadow` guarda o *hash* da senha (com a identificação do algoritmo e o *salt*), e não a senha; um `*` ou `!` indica que não há senha utilizável ou que a conta está bloqueada.

**Questão 4.** Alternativa c. Sem o `-a`, a opção `-G` redefine a lista completa de grupos suplementares; Maria passou a ter apenas o grupo `impressao` e saiu do `sudo`.

**Questão 5.** O `su -` pede a senha da conta de destino (normalmente a do `root`) e abre uma sessão que permanece privilegiada até o `exit`; o `sudo` pede a senha do próprio usuário e eleva o privilégio de um único comando. Além disso, o `sudo` só funciona para quem está autorizado no `sudoers` e registra cada comando executado e o seu autor. É mais adequado ao dia a dia porque dispensa o compartilhamento da senha do `root`, limita o tempo de exposição ao privilégio e permite saber quem fez o quê.

**Questão 6.** A lista de grupos de uma sessão é montada no login. Carlos está em uma sessão iniciada antes da alteração e, portanto, ainda sem o grupo `projetos`. A solução é encerrar a sessão e entrar novamente (ou, para um teste pontual, usar `newgrp projetos` no terminal).

**Questão 7.** Alternativa c. O conteúdo de `/etc/skel` é copiado para o diretório pessoal de cada conta criada a partir de então.

**Questão 8.** O `visudo` edita uma cópia temporária, impede edições simultâneas e verifica a sintaxe antes de gravar, avisando em caso de erro. Um erro de sintaxe no `sudoers` faz o `sudo` deixar de funcionar para todos; se a conta `root` estiver bloqueada, o administrador fica sem meio normal de corrigir o arquivo e precisa recorrer ao modo de recuperação.

## Aula 2

**Questão 1.** Alternativa c. Dono `rwx` = 7; grupo `r-x` = 5; outros `---` = 0: 750.

**Questão 2.** Em um arquivo, `r` permite ler o conteúdo, `w` permite alterá-lo e `x` permite executá-lo como programa. Em um diretório, `r` permite listar os nomes que ele contém, `w` permite criar, apagar e renomear itens (desde que haja também `x`) e `x` permite entrar no diretório e acessar o que há dentro dele.

**Questão 3.** Sim. Apagar depende do diretório, não do arquivo. O diretório concede `rwx` ao grupo `equipe`, ao qual Ana pertence, e não tem *sticky bit*; ela pode, portanto, remover qualquer item dele, inclusive o arquivo somente leitura (o `rm` apenas pedirá confirmação).

**Questão 4.** Alternativa a. Arquivo: base 666 com a máscara 027 resulta em 640. Diretório: base 777 com a máscara 027 resulta em 750.

**Questão 5.** O `s` no trio do dono é o SUID: o programa roda com a identidade do dono do arquivo, o `root`, o que permite a um usuário comum trocar a própria senha, gravando no `/etc/shadow`. O `t` no trio de outros é o *sticky bit*: no `/tmp`, onde todos podem criar arquivos, ele impede que um usuário apague ou renomeie os arquivos dos demais.

**Questão 6.** Uma sequência possível: `sudo addgroup projetos` (se o grupo ainda não existir); `sudo mkdir /srv/projetos`; `sudo chgrp projetos /srv/projetos`; `sudo chmod 2770 /srv/projetos`. O 2 liga o SGID, responsável pela herança do grupo; 770 restringe o acesso ao dono e ao grupo. Os integrantes são incluídos com `sudo adduser usuário projetos` e precisam de novo login.

**Questão 7.** Riscos: qualquer usuário ou serviço da máquina passa a poder alterar e apagar os arquivos do sítio, inclusive substituí-los por conteúdo malicioso; todos os arquivos ficam marcados como executáveis; e as permissões corretas de cada item se perdem, dificultando a volta ao estado seguro. Caminho adequado: identificar com `id` qual usuário ou serviço precisa do acesso, verificar dono, grupo e permissões com `ls -l` e `namei -l`, e então corrigir o dono ou o grupo (`chown`, `chgrp`) e conceder apenas a permissão necessária, por exemplo, escrita para um grupo específico em uma pasta específica.

**Questão 8.** Alternativa d. O `X` maiúsculo concede execução somente a diretórios e a arquivos que já a tenham para alguém.

## Aula 3

**Questão 1.** Empacotar é reunir vários arquivos e diretórios em um único arquivo, preservando estrutura e atributos, sem reduzir o tamanho; compactar é reescrever os dados de forma mais econômica, reduzindo o espaço ocupado. Em `fotos.tar.gz`, `.tar` indica um pacote criado pelo `tar`, e `.gz`, que esse pacote foi compactado com o `gzip`.

**Questão 2.** Alternativa c. A operação `-t` lista o conteúdo; `-z` indica o `gzip` (que o GNU tar também detecta sozinho) e `-f`, o arquivo.

**Questão 3.** O `gzip` substitui o arquivo original pela versão compactada, `relatorio.csv.gz`. Para recuperar o original, basta `gunzip relatorio.csv.gz` (ou `gzip -d`). Para manter os dois, ele deveria ter usado `gzip -k relatorio.csv`.

**Questão 4.** Com a barra no final da origem (`~/Fotos/`), o `rsync` copia o conteúdo da pasta para dentro do destino, resultando em `/media/maria/BACKUP/Fotos/arquivos`. Sem a barra (`~/Fotos`), copia a própria pasta para dentro do destino, criando `/media/maria/BACKUP/Fotos/Fotos`.

**Questão 5.** Alternativa b. A opção remove do destino o que deixou de existir na origem; como pode apagar dados se a origem estiver errada, deve ser ensaiada com `--dry-run`.

**Questão 6.** A regra recomenda três cópias dos dados, em dois tipos de mídia diferentes, com uma cópia fora do local. Uma aplicação possível para o microempreendedor: os dados em uso no notebook (cópia 1); um HD externo atualizado semanalmente com `rsync` e guardado desconectado (cópia 2, em outra mídia); e um pacote mensal enviado a um serviço de armazenamento em nuvem, ou um segundo disco guardado na casa de um familiar (cópia 3, fora do local).

**Questão 7.** O espelho reproduz o estado atual da origem, inclusive os erros: um arquivo apagado ou corrompido na origem é apagado ou substituído também na cópia na sincronização seguinte. Exemplo: uma planilha apagada por engano na segunda-feira e percebida só depois da sincronização de sexta já não está no espelho, mas pode ser recuperada do pacote datado do mês anterior.

**Questão 8.** `sha256sum -c SHA256SUMS` verifica a integridade; `tar -tf dados.tar.xz` lista o conteúdo; `mkdir -p /tmp/analise` seguido de `tar -xf dados.tar.xz -C /tmp/analise` extrai o pacote na pasta indicada.

## Aula 4

**Questão 1.** Porque os programas esperam texto puro. Um processador de texto grava, além do texto, informações de formatação em um formato próprio, e pode trocar caracteres (aspas tipográficas, por exemplo); o programa que lê a configuração não consegue interpretar o resultado.

**Questão 2.** Alternativa b. Ctrl+O grava (com confirmação do nome por Enter) e Ctrl+X sai.

**Questão 3.** Modo normal: é o inicial; as teclas são comandos de movimentação e edição. Modo de inserção: as teclas inserem texto; entra-se nele a partir do modo normal com `i`, `a`, `o` e variantes, e volta-se com Esc. Linha de comando: a partir do modo normal, a tecla `:` abre uma linha no rodapé para comandos como `:w` e `:q`, executados com Enter; depois da execução (ou com Esc), volta-se ao modo normal.

**Questão 4.** Alternativa b. Esc garante o retorno ao modo normal, e `:q!` sai descartando as alterações. As alternativas com `:wq` e `ZZ` gravariam o arquivo danificado.

**Questão 5.** Os dois-pontos abrem a linha de comando; `%` aplica o comando a todas as linhas do arquivo; `s` é o comando de substituição; `2025` é o texto procurado e `2026`, o que entra no lugar; `g` substitui todas as ocorrências de cada linha, e não só a primeira; `c` pede confirmação a cada substituição.

**Questão 6.** Em `sudo nano /etc/fstab`, o editor inteiro roda como `root` durante toda a edição. O `sudoedit` copia o arquivo para um local temporário, abre o editor com a conta comum do usuário e só usa o privilégio de administrador para ler e regravar o original ao final. É mais seguro porque reduz ao mínimo o que roda com poder total: falhas, extensões ou descuidos dentro do editor não têm alcance de `root`.

**Questão 7.** A linha `Porta 22`, do arquivo antigo, foi removida, e em seu lugar o arquivo novo traz `Porta 2222`: ou seja, o valor da porta foi alterado de 22 para 2222. Além disso, foi acrescentada uma linha de comentário registrando a data da alteração.

**Questão 8.** Entre as práticas possíveis: fazer cópia de segurança antes de alterar, para poder restaurar a versão que funcionava; alterar uma coisa por vez, para saber o que causou um eventual problema; comentar em vez de apagar e registrar data, autor e motivo, documentando a mudança; conferir a alteração com `diff`; usar `sudoedit` e os comandos dedicados (`visudo`); validar a sintaxe antes de aplicar; e testar o serviço depois da mudança.

## Aula 5

**Questão 1.** Entrada padrão, descritor 0, por padrão ligada ao teclado; saída padrão, descritor 1, por padrão ligada à tela; saída de erro padrão, descritor 2, também ligada à tela por padrão.

**Questão 2.** Alternativa b. O operador `>` grava a saída padrão e `2>` grava a saída de erro, cada um no seu arquivo.

**Questão 3.** O *shell* prepara o redirecionamento antes de executar o comando: esvazia `lista.txt` e só depois inicia o `sort`, que encontra o arquivo vazio. Formas corretas: `sort -o lista.txt lista.txt`, em que o próprio `sort` cuida de gravar no fim; ou gravar em outro arquivo e renomear, como em `sort lista.txt > ordenada.txt && mv ordenada.txt lista.txt`.

**Questão 4.** O `>` liga a saída de um comando a um arquivo; o `|` liga a saída de um comando à entrada de outro programa. Em `ls > less`, o *shell* não executa o paginador: cria no diretório atual um arquivo chamado `less` com a listagem.

**Questão 5.** Alternativa c. É o padrão de contagem de ocorrências: ordenar, contar com `uniq -c`, ordenar numericamente em ordem decrescente e limitar com `head`.

**Questão 6.** O redirecionamento é feito pelo *shell* do usuário comum, antes de o `sudo` ser executado; o `sudo` eleva apenas o `echo`. Como o usuário não pode gravar em `/etc/resolv.conf`, a abertura do arquivo falha. Forma correta: `echo "nameserver 9.9.9.9" | sudo tee /etc/resolv.conf` (ou `tee -a`, para acrescentar), ou a edição do arquivo com `sudoedit`.

**Questão 7.** Uma solução: `grep ";C;" alunos.csv | cut -d';' -f2 | sort -r`. O `grep` seleciona as linhas da turma C, o `cut` isola o nome e o `sort -r` ordena em ordem alfabética inversa. Com `awk`: `awk -F';' '$3 == "C" {print $2}' alunos.csv | sort -r`.

**Questão 8.** O `;` executa o segundo comando sempre; o `&&`, apenas se o primeiro teve sucesso; o `||`, apenas se o primeiro falhou. Na linha indicada deve-se usar `&&`: assim, o `rm -r *` só é executado se o `cd` tiver funcionado, evitando apagar o conteúdo do diretório em que o usuário estava caso `/tmp/limpeza` não exista.
