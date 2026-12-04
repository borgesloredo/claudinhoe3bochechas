Esta avaliação é composta por 20 questões objetivas, quatro referentes a cada aula do módulo. Cada questão tem cinco alternativas e apenas uma correta, e vale 0,5 ponto, totalizando 10 pontos. Para ser aprovado no módulo, você precisa de pelo menos 70% de aproveitamento, isto é, 14 acertos. O tempo sugerido é de 60 minutos. Responda primeiro sem consultar a apostila; depois, confira as suas respostas no gabarito comentado e retome as aulas correspondentes às questões em que houver dúvida.

**Questão 1.** Em um sistema Linux, as contas dividem-se em superusuário, contas de sistema e contas de usuários comuns. Sobre as contas de sistema, é correto afirmar que:
a) têm sempre UID igual a 0 e poder total sobre a máquina.
b) são usadas para executar serviços e, em geral, não permitem login interativo.
c) são criadas pelo comando `adduser` para cada pessoa que usa o computador.
d) guardam os seus arquivos em subdiretórios de `/home`.
e) precisam pertencer ao grupo `sudo` para funcionar.

**Questão 2.** A linha `joao:x:1001:1001:Joao Lima,,,:/home/joao:/bin/bash` foi obtida do arquivo `/etc/passwd`. O `x` no segundo campo indica que:
a) a conta está bloqueada pelo administrador.
b) o usuário não possui senha definida.
c) a senha expirou e deve ser trocada no próximo login.
d) o *hash* da senha está armazenado no arquivo `/etc/shadow`.
e) o usuário pertence ao grupo de administradores.

**Questão 3.** Uma administradora precisa incluir o usuário `carlos` no grupo `financeiro`, sem retirá-lo dos grupos de que ele já participa. Qual comando é adequado?
a) `sudo usermod -aG financeiro carlos`
b) `sudo usermod -G financeiro carlos`
c) `sudo usermod -g financeiro carlos`
d) `sudo passwd -l carlos financeiro`
e) `sudo chgrp financeiro carlos`

**Questão 4.** Comparando `su -` e `sudo`, na configuração usual do Debian e do Ubuntu, assinale a alternativa correta.
a) O `su -` pede a senha do próprio usuário, e o `sudo` pede a senha do `root`.
b) O `sudo` abre sempre uma sessão permanente de `root`, encerrada apenas com `exit`.
c) O `su -` só pode ser usado por integrantes do grupo `sudo`.
d) Os dois comandos são idênticos; a diferença é apenas o nome.
e) O `sudo` executa um comando com privilégio elevado, pede a senha do próprio usuário e registra o uso.

**Questão 5.** As permissões `rw-r-----` correspondem, na notação octal, a:
a) 644
b) 460
c) 640
d) 620
e) 740

**Questão 6.** Ana pertence ao grupo `equipe`. O diretório `/srv/equipe` tem permissões `drwxrwx---` e grupo `equipe`; dentro dele há o arquivo `ata.txt`, com permissões `-r--r--r--`, pertencente a `joao`. Ana tenta apagar o arquivo com `rm`. O que acontece?
a) O arquivo é apagado (o `rm` pode pedir confirmação), pois remover depende da permissão de escrita no diretório.
b) A remoção é negada, pois o arquivo é somente leitura.
c) A remoção é negada, pois só o dono pode apagar os próprios arquivos em qualquer diretório.
d) O arquivo é apagado apenas se Ana usar `chmod` antes para lhe dar permissão de escrita.
e) A remoção é negada, pois Ana não tem permissão de execução no arquivo.

**Questão 7.** Um administrador quer que todos os arquivos criados em `/srv/projetos` pertençam automaticamente ao grupo `projetos`, e que apenas o dono e o grupo tenham acesso à pasta. Depois de `chgrp projetos /srv/projetos`, qual comando completa a configuração?
a) `chmod 777 /srv/projetos`
b) `chmod 1777 /srv/projetos`
c) `chmod 4770 /srv/projetos`
d) `chmod 0660 /srv/projetos`
e) `chmod 2770 /srv/projetos`

**Questão 8.** Um usuário com `umask` 022 cria um arquivo comum e um diretório. As permissões resultantes são, respectivamente:
a) 666 e 777
b) 644 e 755
c) 755 e 644
d) 600 e 700
e) 664 e 775

**Questão 9.** Qual comando cria o pacote compactado `site.tar.gz` com o conteúdo do diretório `site`?
a) `tar -xzf site.tar.gz site`
b) `tar -tzf site.tar.gz site`
c) `gzip -r site site.tar.gz`
d) `tar -czf site.tar.gz site`
e) `tar -czf site site.tar.gz`

**Questão 10.** Sobre o uso do `rsync`, analise o comando `rsync -av --delete ~/Fotos/ /media/maria/BACKUP/Fotos/` e assinale a alternativa correta.
a) A opção `--delete` apaga da origem os arquivos já copiados.
b) A barra no final da origem faz com que seja criada a pasta `Fotos/Fotos` no destino.
c) O destino torna-se um espelho da origem; por isso, convém ensaiar antes o comando com `--dry-run`.
d) A opção `-a` compacta os arquivos durante a cópia.
e) O comando recopia todos os arquivos a cada execução, mesmo os que não mudaram.

**Questão 11.** Uma pequena empresa mantém os seus dados no computador do escritório e em um HD externo que fica permanentemente conectado a ele. Em relação à regra 3-2-1, o que falta?
a) Nada; a regra exige apenas duas cópias em mídias diferentes.
b) Apenas compactar os dados com `xz` para economizar espaço.
c) Apenas trocar o HD externo por um *pendrive*.
d) Apenas formatar o HD externo com o sistema de arquivos ext4.
e) Uma terceira cópia, guardada fora do local, além de desconectar o HD após as cópias.

**Questão 12.** Depois de gravar vários pacotes de *backup*, Maria executou `sha256sum *.tar.gz > SHA256SUMS`. Meses depois, executou `sha256sum -c SHA256SUMS`. Qual é a finalidade do segundo comando?
a) Conferir se os pacotes continuam íntegros, comparando as somas atuais com as registradas.
b) Compactar novamente os pacotes com um algoritmo mais eficiente.
c) Criptografar os pacotes com uma senha.
d) Listar o conteúdo dos pacotes sem extraí-los.
e) Remover os pacotes duplicados do diretório.

**Questão 13.** No editor `nano`, os atalhos são indicados na parte inferior da tela com o símbolo `^`, como em `^O` e `^X`. Esse símbolo representa:
a) a tecla Shift.
b) a tecla Alt.
c) a tecla Ctrl.
d) a tecla Esc.
e) a tecla Tab.

**Questão 14.** Um usuário abriu um arquivo no `vi`, entrou no modo de inserção e alterou algumas linhas. Para gravar as alterações e sair, ele deve:
a) pressionar Ctrl+O e depois Ctrl+X.
b) pressionar Esc, digitar `:wq` e pressionar Enter.
c) digitar `:q!` e pressionar Enter, sem sair do modo de inserção.
d) pressionar Esc e digitar `dd`.
e) pressionar Ctrl+S e depois Ctrl+Q.

**Questão 15.** O comando `sudoedit /etc/hosts` é considerado mais seguro do que `sudo nano /etc/hosts` porque:
a) impede qualquer alteração no arquivo original.
b) dispensa a senha do usuário.
c) cria automaticamente uma cópia de segurança permanente com a extensão `.orig`.
d) o editor roda com a conta comum, sobre uma cópia temporária, e o privilégio só é usado para regravar o arquivo.
e) só funciona com o editor `vi`, que não permite erros de digitação.

**Questão 16.** Na saída do comando `diff -u antigo.conf novo.conf`, uma linha iniciada pelo sinal `+` indica que essa linha:
a) é idêntica nos dois arquivos.
b) existe apenas no arquivo antigo.
c) contém um erro de sintaxe.
d) existe no arquivo novo e não existia no antigo.
e) é um comentário do arquivo de configuração.

**Questão 17.** Os fluxos padrão de um programa são identificados por números. A correspondência correta é:
a) 0 para a entrada padrão, 1 para a saída padrão e 2 para a saída de erro.
b) 0 para a saída padrão, 1 para a entrada padrão e 2 para a saída de erro.
c) 1 para a entrada padrão, 2 para a saída padrão e 3 para a saída de erro.
d) 0 para a saída de erro, 1 para a saída padrão e 2 para a entrada padrão.
e) 1 para a saída de erro, 2 para a saída padrão e 0 para a entrada padrão.

**Questão 18.** Um usuário executa `find / -name "*.log" > achados.txt 2> /dev/null`. O resultado é:
a) saída e erros gravados juntos em `achados.txt`.
b) nada é gravado, pois `/dev/null` descarta toda a saída do comando.
c) os resultados são gravados em `achados.txt` e as mensagens de erro são descartadas.
d) os erros são gravados em `achados.txt` e os resultados aparecem na tela.
e) os resultados são acrescentados ao final de `achados.txt`, sem apagar o conteúdo anterior.

**Questão 19.** O arquivo `vendas.csv` tem um registro por linha, com os campos separados por ponto e vírgula, e a cidade no quarto campo; não há cabeçalho. Qual *pipeline* mostra quantas vendas houve em cada cidade, da maior para a menor quantidade?
a) `cut -d';' -f4 vendas.csv | uniq -c | sort`
b) `sort vendas.csv | cut -d';' -f4 | wc -l`
c) `grep -c ";" vendas.csv | sort -nr`
d) `cut -d';' -f4 vendas.csv | sort -nr | head`
e) `cut -d';' -f4 vendas.csv | sort | uniq -c | sort -nr`

**Questão 20.** Considere a linha `cd /media/maria/BACKUP/antigos && rm -r *`. O papel do operador `&&` é garantir que:
a) os dois comandos sejam executados ao mesmo tempo.
b) o `rm` só seja executado se o `cd` tiver sido bem-sucedido.
c) o `rm` só seja executado se o `cd` tiver falhado.
d) a saída do `cd` seja enviada à entrada do `rm`.
e) o `rm` seja executado com privilégios de administrador.
