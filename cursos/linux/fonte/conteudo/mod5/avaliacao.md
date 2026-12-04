# Avaliação do módulo

Esta avaliação contém 20 questões objetivas sobre o conteúdo das cinco aulas do Módulo 5, quatro por aula. Cada questão tem cinco alternativas, das quais apenas uma é correta, e vale 0,5 ponto, num total de 10 pontos. Considera-se aprovado quem obtiver ao menos 70% de aproveitamento, isto é, 14 acertos. O tempo sugerido é de 60 minutos. Recomenda-se responder primeiro sem consulta e, depois, conferir as respostas no gabarito comentado, revisando na apostila os pontos em que houver erro. Nas questões que apresentam comandos, você pode testá-los no terminal após responder, como forma de estudo.

**Questão 1.** A respeito da organização de arquivos no Linux, assinale a alternativa correta.
a) Cada disco ou partição recebe uma letra de unidade, como no Windows, e forma uma árvore independente.
b) Os arquivos de um programa instalado ficam todos reunidos em uma pasta própria dentro de `/home`.
c) Existe uma única árvore de diretórios, que começa na raiz (`/`), e as unidades de armazenamento são montadas em diretórios dessa árvore.
d) O separador de diretórios em um caminho é a barra invertida.
e) O diretório raiz é o `/root`, e nele ficam os documentos de todos os usuários.

**Questão 2.** Segundo o padrão FHS, os diretórios mais adequados para, respectivamente, arquivos de configuração da máquina, registros (*logs*) dos serviços e diretórios pessoais dos usuários comuns são:
a) `/etc`, `/var/log` e `/home`.
b) `/usr`, `/tmp` e `/root`.
c) `/boot`, `/var/log` e `/srv`.
d) `/etc`, `/proc` e `/media`.
e) `/opt`, `/run` e `/home`.

**Questão 3.** Em um sistema Debian atual, o comando `ls -ld /bin` exibe uma linha iniciada pela letra `l` e terminada em `/bin -> usr/bin`. A interpretação correta é:
a) `/bin` é um diretório comum que contém um arquivo chamado `usr`.
b) `/bin` é um dispositivo de bloco associado ao disco em que está o `/usr`.
c) o sistema está corrompido e os comandos essenciais foram perdidos.
d) `/bin` é um link físico, que ocupa o dobro do espaço em disco.
e) `/bin` é um link simbólico para `/usr/bin`, consequência da fusão do `/usr`.

**Questão 4.** A usuária `maria` está no diretório `/home/maria/Documentos/escola`. O caminho relativo `../../Downloads/edital.pdf` refere-se a qual arquivo?
a) `/home/Downloads/edital.pdf`
b) `/home/maria/Downloads/edital.pdf`
c) `/home/maria/Documentos/Downloads/edital.pdf`
d) `/Downloads/edital.pdf`
e) `/home/maria/Documentos/escola/Downloads/edital.pdf`

**Questão 5.** Sobre terminal, console e shell, é correto afirmar que:
a) o shell é a janela gráfica em que o texto é exibido, e o terminal é o programa que interpreta os comandos.
b) o Bash é um emulador de terminal exclusivo do ambiente GNOME.
c) o console virtual só existe quando há ambiente gráfico instalado.
d) o shell é o programa que lê a linha digitada, interpreta-a e inicia os programas pedidos; o emulador de terminal é a janela em que essa conversa acontece.
e) terminal, console e shell são três nomes para o mesmo programa.

**Questão 6.** No comando `ls -lh --all /var/log`, os elementos `-lh`, `--all` e `/var/log` são, respectivamente:
a) um argumento, uma opção curta e uma opção longa.
b) duas opções curtas agrupadas, uma opção longa e um argumento.
c) uma opção longa, duas opções curtas e um comando.
d) duas opções longas e um argumento.
e) três argumentos do comando `ls`.

**Questão 7.** Um usuário digitou parte de um caminho e pressionou a tecla Tab duas vezes, sem que nada fosse completado nem listado. A explicação mais provável é:
a) o Bash não oferece preenchimento automático para caminhos.
b) o preenchimento automático só funciona para o usuário root.
c) há um programa em execução que deve ser encerrado com Ctrl+D.
d) a tecla Tab só completa nomes de comandos, e nunca de arquivos.
e) não existe nenhum arquivo ou diretório que comece com o que foi digitado naquele local, o que indica erro no caminho.

**Questão 8.** O shell respondeu "comando não encontrado" para um programa que está instalado em `/opt/relatorios/bin/gerar`. O usuário digitou apenas `gerar`. A causa é:
a) o diretório `/opt/relatorios/bin` não está na lista de diretórios da variável `PATH`.
b) a variável `HOME` está com valor incorreto.
c) programas instalados em `/opt` só podem ser executados pelo ambiente gráfico.
d) o shell só executa programas localizados no diretório atual.
e) o nome do programa deveria ter sido digitado em maiúsculas.

**Questão 9.** Maria está em `/etc` e executa, nesta ordem, os comandos `cd /var/log`, `cd ..`, `cd -` e `cd`. Ao final, o diretório de trabalho é:
a) `/var`
b) `/var/log`
c) `/etc`
d) `/home/maria`
e) `/`

**Questão 10.** Considere a linha `-rw-r--r-- 1 maria maria 15360 dez  2 17:40 ata.odt`, produzida por `ls -l`. É correto afirmar que:
a) trata-se de um diretório com 15.360 arquivos.
b) o número 1 indica que o arquivo foi aberto uma única vez.
c) trata-se de um arquivo regular, de 15.360 bytes, pertencente à usuária `maria` e ao grupo `maria`, modificado pela última vez em 2 de dezembro.
d) a data mostrada é a de criação do arquivo, que nunca se altera.
e) o primeiro caractere, `-`, indica que o arquivo está oculto.

**Questão 11.** Em um diretório existem os arquivos `ata1.txt`, `ata2.txt`, `ata10.txt`, `ataA.txt` e `ata1.pdf`. O padrão `ata?.txt` seleciona:
a) `ata1.txt`, `ata2.txt` e `ataA.txt`.
b) `ata1.txt`, `ata2.txt`, `ata10.txt` e `ataA.txt`.
c) apenas `ata1.txt` e `ata2.txt`.
d) todos os cinco arquivos.
e) `ata1.txt` e `ata1.pdf`.

**Questão 12.** O computador de um escritório avisa que o disco está quase cheio. A sequência de comandos mais adequada para, primeiro, confirmar qual sistema de arquivos está cheio e, depois, descobrir quais pastas da conta do usuário ocupam mais espaço é:
a) `du -sh /` e depois `ls -l ~`.
b) `ls -lS /` e depois `df -h ~`.
c) `df -h` e depois `du -sh ~/*`.
d) `stat /` e depois `file ~/*`.
e) `pwd` e depois `tree /`.

**Questão 13.** O comando `mkdir -p clientes/2026/{contratos,notas}` executado em um diretório vazio:
a) falha, porque o diretório `clientes` ainda não existe.
b) cria apenas o diretório `clientes`.
c) cria um único diretório cujo nome contém chaves e vírgula.
d) cria os arquivos vazios `contratos` e `notas`.
e) cria `clientes`, `clientes/2026` e, dentro deste, os diretórios `contratos` e `notas`.

**Questão 14.** Sobre os comandos `cp` e `mv`, assinale a alternativa correta.
a) Ambos pedem confirmação, por padrão, antes de substituir um arquivo existente no destino.
b) Por padrão, ambos sobrescrevem um arquivo existente no destino sem avisar; a opção `-i` faz com que perguntem antes.
c) O `mv` exige a opção `-r` para mover diretórios.
d) O `cp` copia diretórios com todo o conteúdo mesmo sem nenhuma opção.
e) Para renomear um arquivo, é necessário um comando específico, pois o `mv` apenas move.

**Questão 15.** Um arquivo `lista.txt` possui um link físico `lista_hl.txt` e um link simbólico `lista_sl.txt`, todos no mesmo diretório. Após a execução de `rm lista.txt`:
a) os dois links deixam de funcionar.
b) os dois links continuam dando acesso ao conteúdo.
c) o link simbólico continua funcionando e o link físico fica quebrado.
d) o link físico continua dando acesso ao conteúdo e o link simbólico fica quebrado.
e) o conteúdo é enviado para a lixeira do ambiente gráfico.

**Questão 16.** Um usuário, no diretório `~/trabalhos`, pretendia apagar os arquivos terminados em `.tmp` e digitou `rm * .tmp`. O resultado foi:
a) a remoção apenas dos arquivos terminados em `.tmp`.
b) nenhuma remoção, pois o comando contém erro de sintaxe.
c) o envio dos arquivos `.tmp` para a lixeira.
d) uma pergunta de confirmação para cada arquivo.
e) a remoção de todos os arquivos não ocultos do diretório e uma mensagem de erro sobre um arquivo `.tmp` inexistente.

**Questão 17.** Para obter ajuda sobre o comando `cd`, que é um comando interno do Bash, o recurso mais adequado é:
a) `cd --version`
b) `help cd`
c) `locate cd`
d) `which cd`
e) `find cd`

**Questão 18.** Um administrador quer observar, em tempo real, as novas linhas gravadas em um arquivo de registro enquanto reproduz um problema. O comando indicado é:
a) `cat registro.log`
b) `head -n 20 registro.log`
c) `wc -l registro.log`
d) `tail -f registro.log`
e) `nl registro.log`

**Questão 19.** Qual comando localiza, a partir da pasta pessoal, os arquivos regulares com mais de 100 MiB?
a) `find ~ -type f -size +100M`
b) `find ~ -type d -size -100M`
c) `locate -size +100M`
d) `grep -r 100M ~`
e) `ls -lh ~ +100M`

**Questão 20.** O arquivo `alunos.txt` tem uma linha por aluno, no formato `número;nome;turma;turno`. O comando `grep -ic 'tarde$' alunos.txt`:
a) mostra as linhas que começam com a palavra "tarde".
b) mostra as linhas que não contêm a palavra "tarde".
c) mostra a quantidade de linhas que terminam com "tarde", sem diferenciar maiúsculas de minúsculas.
d) busca a palavra "tarde" em todos os arquivos do diretório, recursivamente.
e) apaga do arquivo as linhas que terminam com "tarde".
