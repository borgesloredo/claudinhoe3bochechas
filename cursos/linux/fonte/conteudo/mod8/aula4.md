# Introdução a scripts de shell

## Objetivos de aprendizagem

- Reconhecer quando vale a pena automatizar uma tarefa e criar um script executável com *shebang*, permissão adequada e local correto no `PATH`.
- Utilizar variáveis, aspas, leitura de dados com `read`, substituição de comando e parâmetros posicionais.
- Interpretar e usar o código de saída dos comandos para tomar decisões.
- Construir estruturas de decisão (`if`, `case`) e de repetição (`for`, `while`) e organizar o código em funções simples.
- Aplicar boas práticas de escrita, teste e depuração de scripts.
- Desenvolver e agendar no `cron` scripts úteis de backup, relatório do sistema e organização de arquivos.

## Introdução

Ao longo do curso, você digitou muitos comandos. Alguns, uma única vez. Outros, quase todo dia: atualizar o sistema, copiar a pasta de documentos para o HD externo, conferir o espaço em disco, arrumar a pasta de downloads. Nas aulas anteriores deste módulo, a lista cresceu: verificar serviços com falha, olhar os registros, rodar a lista de manutenção mensal. Se você tem a sensação de estar repetindo a mesma sequência de teclas, parabéns: você descobriu a motivação desta aula.

Um **script de shell** é um arquivo de texto com comandos, exatamente os mesmos que você digita no terminal, gravados na ordem em que devem ser executados. Em vez de lembrar e digitar dez linhas, você executa uma. O computador não se cansa, não pula etapas e não erra a ordem. E há um benefício menos óbvio: o script é também um registro escrito de **como** a tarefa é feita, que pode ser lido, revisado, melhorado e compartilhado.

Você já tem quase tudo de que precisa. Sabe criar e editar arquivos com o `nano` ou o `vim` e dar permissão de execução com `chmod` (Módulo 6). Conhece redirecionamentos, *pipes*, filtros, a substituição de comando e os encadeamentos `&&` e `||` (Módulo 6). Conhece variáveis de ambiente como `PATH` e `HOME` (Módulo 5). Falta acrescentar o que transforma uma lista de comandos em um pequeno programa: variáveis próprias, decisões e repetições.

Um aviso honesto: esta é uma introdução. Programar em shell é um assunto extenso, com livros inteiros dedicados a ele, como o de [@!jargas2008] em português e o de [@!newham2005]. O objetivo aqui é que você escreva scripts simples, corretos e seguros para as suas próprias tarefas, e que seja capaz de ler um script alheio antes de executá-lo, habilidade que, como vimos na aula passada, também é uma medida de segurança.

## O que é um script e quando automatizar

### Um arquivo de comandos

O shell, como você viu no Módulo 5, é o programa que interpreta os comandos digitados. Ele pode ler esses comandos do teclado, no uso interativo, ou de um arquivo. Quando lê de um arquivo, executa linha por linha, de cima para baixo, como se você as estivesse digitando. Não há etapa de compilação: o texto que você escreve é o que será executado. Por isso se diz que o shell é uma linguagem **interpretada** [@bash_manual].

Nesta aula usaremos o **Bash**, o shell padrão das contas de usuário no Debian, no Ubuntu e na maioria das distribuições. Existe um padrão mais enxuto, definido pela especificação POSIX, que funciona em qualquer shell compatível (como o `dash`, que o Debian e o Ubuntu usam em `/bin/sh` para os scripts do próprio sistema) [@posix2018]. O Bash oferece comodidades adicionais; quando usarmos alguma delas, avisaremos.

### Quando vale a pena

Nem tudo precisa virar script. Vale a pena automatizar quando a tarefa é **repetitiva** (você a faz toda semana), **propensa a erro** (tem muitas etapas ou detalhes fáceis de esquecer), **demorada de digitar** ou quando precisa acontecer **sem ninguém por perto**, de madrugada, pelo `cron`. Não vale a pena quando a tarefa é rara e simples, ou quando escrever e testar o script custaria mais do que executá-la à mão pelas próximas dez vezes.

Há também um limite superior. O shell é excelente para orquestrar outros programas: copiar, mover, filtrar texto, chamar ferramentas do sistema. Quando o problema passa a exigir cálculos elaborados, estruturas de dados, tratamento de muitos casos especiais ou interface com o usuário, linguagens como Python são mais adequadas [@shotts2019]. Um bom sinal de que você chegou a esse limite é o script ultrapassar uma ou duas centenas de linhas ou tornar-se difícil de entender.

### O ciclo de trabalho

Escrever scripts é um processo de pequenos passos, não de inspiração. A figura a seguir mostra o ciclo que usaremos em todos os exemplos.

::: figura tipo=ciclo | titulo=Ciclo de desenvolvimento de um script
Experimentar: testar os comandos no terminal
Escrever: gravar os passos no arquivo
Testar: executar com dados de teste
Depurar: corrigir erros com bash -x
Melhorar: tratar falhas e comentar
Usar: instalar no PATH e agendar
:::

O ponto de partida é sempre o terminal: você faz a tarefa à mão, observa o que funciona e só então transcreve para o arquivo. O histórico do shell (comando `history`) é, muitas vezes, o rascunho do script.

## O primeiro script

### Criando, dando permissão e executando

Vamos começar pelo clássico. Crie um diretório para estudos e, dentro dele, um arquivo chamado `ola.sh`:

```
$ mkdir -p ~/estudos/scripts && cd ~/estudos/scripts
$ nano ola.sh
```

Digite o conteúdo abaixo, salve e saia:

```
#!/bin/bash
# ola.sh - meu primeiro script
echo "Olá, $USER! Hoje é $(date +%d/%m/%Y)."
echo "Você está em $(hostname), no diretório $PWD."
```

Três elementos merecem atenção. A primeira linha, `#!/bin/bash`, é o ***shebang***: os caracteres `#!` seguidos do caminho do interpretador. Ela informa ao kernel qual programa deve ler o restante do arquivo. Precisa ser, obrigatoriamente, a primeira linha, sem espaços antes. A segunda linha é um **comentário**: tudo o que vem depois de `#` é ignorado pelo shell e serve para as pessoas. As demais linhas são comandos comuns.

A extensão `.sh` é apenas uma convenção para humanos; o Linux não a exige. O que torna um arquivo executável é a permissão, como você estudou no Módulo 6:

```
$ ls -l ola.sh
-rw-r--r-- 1 maria maria 142 dez  2 09:10 ola.sh
$ ./ola.sh
bash: ./ola.sh: Permissão negada
$ chmod u+x ola.sh
$ ls -l ola.sh
-rwxr--r-- 1 maria maria 142 dez  2 09:10 ola.sh
$ ./ola.sh
Olá, maria! Hoje é 02/12/2026.
Você está em notebook, no diretório /home/maria/estudos/scripts.
```

A primeira tentativa falhou porque faltava o `x`. Depois do `chmod u+x`, o dono pode executar. Repare no `./` antes do nome: ele indica "o arquivo `ola.sh` que está no diretório atual". Sem ele, o shell procuraria um comando chamado `ola.sh` apenas nos diretórios listados na variável `PATH`, e o diretório atual, por segurança, não faz parte dela.

Existe uma segunda forma de executar: `bash ola.sh`. Nesse caso, você chama o interpretador explicitamente e passa o arquivo como argumento; nem a permissão de execução nem o *shebang* são necessários. É útil para testes rápidos e para a depuração, como veremos.

::: atencao
Editores de outros sistemas operacionais gravam fim de linha em formato diferente do usado no Linux. Um script criado ou alterado neles pode falhar com a mensagem enigmática `/bin/bash^M: interpretador inválido`. Edite scripts no próprio Linux; se receber um arquivo assim, converta-o com `dos2unix arquivo` (pacote `dos2unix`) ou com `sed -i 's/\r$//' arquivo`.
:::

### Onde guardar seus scripts

Scripts de uso pessoal costumam ficar em `~/bin` ou em `~/.local/bin`. No Debian e no Ubuntu, o arquivo `~/.profile` padrão acrescenta esses diretórios ao `PATH` automaticamente, **se eles existirem** no momento do login. Portanto:

```
$ mkdir -p ~/bin
$ cp ola.sh ~/bin/ola
$ echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
```

O `~/bin` ainda não aparece porque o `.profile` só é lido no login. Encerre a sessão e entre novamente (ou execute `source ~/.profile` no terminal atual). Depois disso:

```
$ echo $PATH
/home/maria/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:...
$ ola
Olá, maria! Hoje é 02/12/2026.
```

Agora o script é chamado pelo nome, de qualquer diretório, como qualquer outro comando. Note que o copiamos sem a extensão: quem usa o comando não precisa saber em que linguagem ele foi escrito. Scripts que devem estar disponíveis para todos os usuários da máquina vão para `/usr/local/bin`, diretório reservado pelo padrão de hierarquia de arquivos a programas instalados localmente pelo administrador [@fhs2015]; copiar para lá exige `sudo`.

Antes de escolher o nome de um script, verifique se já não existe um comando igual com `type nome`. Chamar um script de `test`, por exemplo, é uma armadilha clássica: `test` é um comando interno do shell, e o seu script nunca será o escolhido.

## Variáveis, aspas e entrada de dados

### Criando e usando variáveis

Uma **variável** é um nome associado a um valor. Para criar, escreva `NOME=valor`, **sem espaços** em torno do sinal de igual. Para usar o valor, coloque `$` antes do nome:

```
#!/bin/bash
curso="Linux"
aulas=40
echo "O curso de $curso tem $aulas aulas."
echo "Arquivo: ${curso}_notas.txt"
```

A forma `${curso}` é necessária na última linha para separar o nome da variável do texto que vem colado a ele; sem as chaves, o shell procuraria uma variável chamada `curso_notas`, que não existe, e substituiria por nada. Na dúvida, use as chaves.

O erro mais comum de quem começa é o espaço: `curso = "Linux"` não cria variável; o shell entende que você quer executar um comando chamado `curso` com dois argumentos e responde "comando não encontrado". Os nomes podem ter letras, números e sublinhado, sem começar por número. Por convenção, nomes em maiúsculas são usados para variáveis de ambiente e constantes de configuração do script (`DESTINO`, `LIMITE`), e nomes em minúsculas para variáveis de trabalho.

Uma variável que nunca recebeu valor vale texto vazio, e o shell, por padrão, não reclama disso. É uma fonte de erros silenciosos, que aprenderemos a evitar com `set -u`.

### Aspas: a regra que evita metade dos erros

No Módulo 5 você viu que nomes de arquivo com espaços precisam de aspas. Em scripts, a questão é ainda mais importante, porque os valores vêm de variáveis e você não os vê ao escrever. O quadro a seguir resume o comportamento de cada tipo de aspas [@bash_manual].

::: quadro titulo=Efeito das aspas no shell | fonte=@bash_manual
| Forma | O shell expande variáveis e comandos? | Mantém espaços como um único argumento? | Exemplo com `nome="Ana Lima"` |
|---|---|---|---|
| sem aspas: `$nome` | sim | não | vira dois argumentos, `Ana` e `Lima` |
| aspas duplas: `"$nome"` | sim | sim | um argumento, `Ana Lima` |
| aspas simples: `'$nome'` | não | sim | o texto literal `$nome` |
:::

Veja a diferença na prática:

```
$ arquivo="Relatório Final.pdf"
$ ls -l $arquivo
ls: não foi possível acessar 'Relatório': Arquivo ou diretório inexist
ls: não foi possível acessar 'Final.pdf': Arquivo ou diretório inexist
$ ls -l "$arquivo"
-rw-r--r-- 1 maria maria 81234 nov 28 16:40 'Relatório Final.pdf'
```

Sem aspas, o shell quebrou o valor no espaço e entregou dois nomes ao `ls`. Agora imagine o mesmo engano em um `rm` ou em um `mv`. Daí a regra de ouro, repetida por praticamente todos os autores [@shotts2019 @jargas2008]: **sempre escreva variáveis entre aspas duplas**, `"$variavel"`, a menos que tenha um motivo específico para não fazê-lo.

### Substituição de comando e aritmética

A substituição de comando, `$(comando)`, que você usou no Módulo 6, é o que permite guardar em uma variável o resultado de um comando:

```
hoje=$(date +%Y-%m-%d)
usuarios=$(who | wc -l)
livre=$(df -h --output=avail / | tail -n 1)
echo "Em $hoje há $usuarios sessão(ões) e $livre livres na raiz."
```

O formato `%Y-%m-%d` (ano, mês, dia) é o preferido para nomes de arquivo, porque a ordem alfabética coincide com a ordem cronológica. Para contas com números inteiros, o Bash oferece a expansão aritmética `$(( ))`:

```
total=$(( 7 * 24 ))
contador=$(( contador + 1 ))
echo "Uma semana tem $total horas."
```

Dentro de `$(( ))` não é preciso usar `$` nos nomes de variáveis. O shell só trabalha com inteiros; para contas com decimais, usam-se programas auxiliares como o `bc` ou o `awk`.

### Lendo dados do teclado com read

O comando `read` espera o usuário digitar uma linha e guarda o texto em uma variável. A opção `-p` exibe uma pergunta; `-s` esconde o que é digitado, para senhas; `-r` evita que a barra invertida seja interpretada e deve ser usada por padrão.

```
#!/bin/bash
read -r -p "Qual é o seu nome? " nome
read -r -p "Em que cidade você mora? " cidade
echo "Prazer, $nome! Como está o tempo em $cidade?"
```

::: exemplo Script interativo de anotações
A `maria` quer registrar rapidamente lembretes em um arquivo, com data e hora. Ela escreve `~/bin/anota`:

```
#!/bin/bash
# anota - acrescenta um lembrete datado ao arquivo de notas
ARQUIVO="$HOME/Documentos/notas.txt"

read -r -p "Lembrete: " texto
echo "$(date '+%d/%m/%Y %H:%M') - $texto" >> "$ARQUIVO"
echo "Anotado em $ARQUIVO. Últimos registros:"
tail -n 3 "$ARQUIVO"
```

Em uso:

```
$ anota
Lembrete: ligar para a gráfica sobre os cartazes
Anotado em /home/maria/Documentos/notas.txt. Últimos registros:
01/12/2026 17:20 - renovar domínio do site
02/12/2026 08:45 - comprar toner
02/12/2026 09:31 - ligar para a gráfica sobre os cartazes
```

Seis linhas, e já há ali variável de configuração, leitura do teclado, substituição de comando, redirecionamento com `>>` e aspas em todo lugar onde aparece uma variável.
:::

## Parâmetros e códigos de saída

### Parâmetros posicionais

Perguntar tudo pelo teclado é simpático, mas impede o uso em agendamentos e em *pipelines*. A forma mais comum de entregar dados a um script é a mesma dos comandos que você já usa: **argumentos** na linha de comando. Dentro do script, eles ficam disponíveis em variáveis especiais, os **parâmetros posicionais**.

::: quadro titulo=Variáveis especiais de um script | fonte=@bash_manual
| Variável | Conteúdo |
|---|---|
| `$0` | nome pelo qual o script foi chamado |
| `$1`, `$2`, ... | primeiro argumento, segundo argumento, e assim por diante |
| `$#` | quantidade de argumentos recebidos |
| `"$@"` | todos os argumentos, cada um preservado como um item |
| `$?` | código de saída do último comando executado |
| `$$` | PID do próprio shell que executa o script |
:::

Um exemplo que mostra todos eles:

```
#!/bin/bash
# args.sh - demonstra os parâmetros posicionais
echo "Script: $0"
echo "Quantidade de argumentos: $#"
echo "Primeiro: $1"
echo "Segundo: $2"
for item in "$@"; do
    echo " - $item"
done
```

```
$ ./args.sh relatorio.txt "Notas de Aula" 2026
Script: ./args.sh
Quantidade de argumentos: 3
Primeiro: relatorio.txt
Segundo: Notas de Aula
 - relatorio.txt
 - Notas de Aula
 - 2026
```

O argumento com espaço, protegido por aspas na chamada, chegou inteiro como `$2`, e o `"$@"` entre aspas duplas o manteve inteiro no laço. O comando interno `shift` descarta o primeiro argumento e desloca os demais (o `$2` passa a ser `$1`), recurso útil para tratar opções.

É boa prática dar a um parâmetro um **valor padrão** quando ele não é informado. A expansão `${1:-padrão}` faz isso: usa `$1` se existir e não for vazio; caso contrário, usa o texto indicado.

```
PASTA="${1:-$HOME/Downloads}"
```

### Código de saída: como os comandos dizem se deu certo

Todo comando, ao terminar, devolve ao shell um número entre 0 e 255, o **código de saída** (*exit status*). A convenção é simples e universal: **zero significa sucesso; qualquer outro valor significa algum tipo de falha** [@posix2018 @bash_manual]. O código do último comando fica na variável `$?`:

```
$ ls /etc/hostname
/etc/hostname
$ echo $?
0
$ ls /nao/existe
ls: não foi possível acessar '/nao/existe': Arquivo ou diretório inexi
$ echo $?
2
$ grep -q maria /etc/passwd; echo $?
0
$ grep -q fantasma /etc/passwd; echo $?
1
```

O significado dos valores diferentes de zero varia de programa para programa e está descrito na página de manual de cada um; o `grep`, por exemplo, devolve 1 quando não encontra o padrão e 2 quando ocorre erro. A opção `-q` do `grep` suprime a saída: interessa apenas a resposta "achou ou não achou".

Os encadeamentos `&&` e `||` que você viu no Módulo 6 funcionam exatamente com base nesse código: `comando1 && comando2` executa o segundo apenas se o primeiro devolver zero. O `if`, que veremos em seguida, também.

Seu script também deve devolver um código de saída honesto, com o comando `exit`: `exit 0` para sucesso, `exit 1` (ou outro número) para falha. Sem `exit`, o script devolve o código do último comando que executou. Isso é o que permite a outros scripts, e ao `cron`, saber se o seu funcionou.

::: saiba Mensagens de erro vão para a saída de erro
Por convenção, mensagens de erro e de uso devem ir para a saída de erro padrão (descritor 2), e não para a saída normal, para que não se misturem aos dados quando alguém redirecionar o resultado do script. Em um script, isso se faz com `echo "mensagem" >&2`. Você verá essa forma em todos os exemplos resolvidos desta aula.
:::

## Tomando decisões: if, test e case

### A estrutura if

O `if` executa um comando e decide o caminho conforme o código de saída dele. A forma geral é:

```
if comando; then
    # executado se o comando devolveu zero
elif outro_comando; then
    # executado se o primeiro falhou e este devolveu zero
else
    # executado se nenhum dos anteriores devolveu zero
fi
```

As partes `elif` e `else` são opcionais; o `fi` (o `if` ao contrário) encerra a estrutura. Qualquer comando pode servir de condição:

```
if grep -q "^maria:" /etc/passwd; then
    echo "A conta maria existe."
else
    echo "A conta maria não existe."
fi
```

### O comando test e os colchetes

Para comparar valores e verificar arquivos, existe o comando `test`, que avalia uma expressão e devolve 0 se ela for verdadeira e 1 se for falsa. Ele tem uma segunda grafia, muito mais usada: os colchetes `[ expressão ]`. Sim, `[` é um comando, e é por isso que os **espaços depois de `[` e antes de `]` são obrigatórios**. O quadro a seguir reúne os testes mais usados [@bash_manual @coreutils_manual].

::: quadro titulo=Testes mais usados com colchetes | fonte=@bash_manual
| Categoria | Expressão | Verdadeira quando |
|---|---|---|
| Arquivos | `-e caminho` | o caminho existe |
| Arquivos | `-f caminho` | existe e é arquivo regular |
| Arquivos | `-d caminho` | existe e é diretório |
| Arquivos | `-r`, `-w`, `-x caminho` | há permissão de leitura, escrita ou execução |
| Arquivos | `-s caminho` | existe e não está vazio |
| Texto | `"$a" = "$b"` | os textos são iguais |
| Texto | `"$a" != "$b"` | os textos são diferentes |
| Texto | `-z "$a"` | o texto é vazio |
| Texto | `-n "$a"` | o texto não é vazio |
| Números | `"$x" -eq "$y"` e `-ne` | igual e diferente |
| Números | `"$x" -lt "$y"` e `-le` | menor e menor ou igual |
| Números | `"$x" -gt "$y"` e `-ge` | maior e maior ou igual |
| Lógica | `! expressão` | a expressão é falsa |
:::

Observe que números e textos têm operadores diferentes: `=` compara textos; `-eq` compara inteiros. Para combinar condições, encadeie testes com `&&` (e) e `||` (ou):

```
if [ -f "$arquivo" ] && [ -r "$arquivo" ]; then
    echo "Posso ler $arquivo."
fi
```

O Bash oferece ainda os colchetes duplos, `[[ expressão ]]`, uma versão aprimorada que não faz parte do padrão POSIX: tolera variáveis sem aspas, aceita `&&` e `||` dentro dos colchetes e permite comparação com padrões (`[[ "$nome" == *.pdf ]]`) [@newham2005]. Em scripts que começam com `#!/bin/bash`, pode ser usada à vontade. Nesta aula, damos preferência aos colchetes simples com aspas, que funcionam em qualquer shell e criam o hábito correto.

::: exemplo Validando argumentos no início do script
Um script que recebe um arquivo e mostra estatísticas dele deve conferir o que recebeu antes de trabalhar. O arquivo `conta.sh`:

```
#!/bin/bash
# conta.sh - mostra linhas, palavras e tamanho de um arquivo de texto
if [ "$#" -ne 1 ]; then
    echo "Uso: $0 ARQUIVO" >&2
    exit 1
fi

arquivo="$1"

if [ ! -f "$arquivo" ]; then
    echo "Erro: '$arquivo' não existe ou não é um arquivo." >&2
    exit 2
fi

linhas=$(wc -l < "$arquivo")
palavras=$(wc -w < "$arquivo")
tamanho=$(du -h "$arquivo" | cut -f1)
echo "$arquivo: $linhas linhas, $palavras palavras, $tamanho"
```

```
$ ./conta.sh
Uso: ./conta.sh ARQUIVO
$ ./conta.sh /etc/passwd
/etc/passwd: 38 linhas, 67 palavras, 4,0K
$ ./conta.sh /etc; echo "código: $?"
Erro: '/etc' não existe ou não é um arquivo.
código: 2
```

O padrão "verificar, avisar na saída de erro e sair com código diferente de zero" aparece no início de quase todo script bem escrito. Repare também no `wc -l < "$arquivo"`: com o redirecionamento de entrada, o `wc` imprime apenas o número, sem o nome do arquivo.
:::

### A estrutura case

Quando há várias alternativas para o valor de uma mesma variável, uma sequência de `elif` fica cansativa. O `case` compara um valor com vários padrões e executa o bloco do primeiro que combinar:

```
#!/bin/bash
# servico.sh - atalho para consultar ou reiniciar a impressão
case "$1" in
    estado|status)
        systemctl status cups --no-pager
        ;;
    reiniciar)
        sudo systemctl restart cups && echo "Impressão reiniciada."
        ;;
    fila)
        lpstat -o
        ;;
    *)
        echo "Uso: $0 {estado|reiniciar|fila}" >&2
        exit 1
        ;;
esac
```

Cada padrão termina com `)`, cada bloco termina com `;;`, e a estrutura fecha com `esac`. A barra vertical separa alternativas (`estado|status`), e os padrões aceitam os mesmos curingas dos nomes de arquivo; por isso `*` no final funciona como "qualquer outra coisa". O `case` é a ferramenta natural para tratar opções e extensões de arquivo, como veremos no script de organização de downloads.

## Repetições e funções

### O laço for

O `for` percorre uma lista de itens e executa um bloco de comandos para cada um, guardando o item da vez em uma variável:

```
for nome in ana bruno carla; do
    echo "Criando pasta de $nome"
    mkdir -p "turma/$nome"
done
```

A lista pode vir de qualquer expansão do shell. As mais úteis são os curingas de nomes de arquivo, os argumentos do script e a expansão de chaves, que você conheceu no Módulo 5:

```
for arquivo in *.txt; do          # cada arquivo .txt do diretório atual
    echo "$arquivo tem $(wc -l < "$arquivo") linhas"
done

for argumento in "$@"; do         # cada argumento recebido pelo script
    echo "Processando $argumento"
done

for n in {1..5}; do               # os números de 1 a 5
    echo "Tentativa $n"
done
```

Dois cuidados evitam surpresas. Primeiro: escreva `for arquivo in *.txt`, e nunca `for arquivo in $(ls *.txt)`. A segunda forma parece equivalente, mas quebra nomes com espaços em pedaços, pelo mesmo motivo que vimos no estudo das aspas. Segundo: se nenhum arquivo combinar com o curinga, o Bash entrega ao laço o próprio texto `*.txt`; por isso é comum conferir dentro do laço se o item existe, com `[ -e "$arquivo" ] || continue`. O comando `continue` pula para a próxima volta; o comando `break` interrompe o laço inteiro.

::: exemplo Renomeando fotos em lote
A `maria` baixou da câmera 240 fotos com nomes como `DSC_0412.JPG` e quer padronizá-las para `feira-ciencias-001.jpg` em diante. Ela testa primeiro com `echo` no lugar do `mv`, para ver o que seria feito, e só depois executa de verdade:

```
#!/bin/bash
# renomeia.sh - numera as fotos .JPG do diretório atual
prefixo="${1:-foto}"
n=1
for foto in *.JPG; do
    [ -e "$foto" ] || continue
    novo=$(printf "%s-%03d.jpg" "$prefixo" "$n")
    echo mv -n "$foto" "$novo"
    n=$(( n + 1 ))
done
```

```
$ ./renomeia.sh feira-ciencias | head -n 3
mv -n DSC_0412.JPG feira-ciencias-001.jpg
mv -n DSC_0413.JPG feira-ciencias-002.jpg
mv -n DSC_0414.JPG feira-ciencias-003.jpg
```

O `printf` formata o número com três dígitos (`%03d`), para que a ordem alfabética coincida com a numérica. Conferida a lista, ela remove a palavra `echo` da linha do `mv` e executa novamente. A opção `-n` do `mv` impede sobrescrever um arquivo que já exista com o novo nome. Essa técnica de "ensaio com `echo`" é uma das mais valiosas para quem escreve scripts que alteram arquivos.
:::

### O laço while

O `while` repete um bloco **enquanto** um comando devolver código zero. Serve para contagens, para esperar que algo aconteça e, sobretudo, para ler um arquivo linha por linha:

```
contador=3
while [ "$contador" -gt 0 ]; do
    echo "Iniciando em $contador..."
    sleep 1
    contador=$(( contador - 1 ))
done
```

Para processar um arquivo de texto, a construção consagrada combina `while` e `read` com redirecionamento de entrada [@jargas2008 @sobell2017]:

```
#!/bin/bash
# turma.sh - lê alunos.csv (nome;turma;nota) e mostra a situação
while IFS=';' read -r nome turma nota; do
    if [ "$nota" -ge 7 ]; then
        situacao="aprovado"
    else
        situacao="em recuperação"
    fi
    echo "$nome ($turma): $situacao"
done < alunos.csv
```

O `read` devolve zero enquanto consegue ler uma linha e diferente de zero no fim do arquivo, o que encerra o laço. A variável especial `IFS` (separador interno de campos), definida apenas para aquele `read`, informa que os campos são separados por ponto e vírgula; cada campo vai para uma variável. O arquivo entra pelo `< alunos.csv` colocado depois do `done`. O teste `-ge` exige notas inteiras; com notas decimais, o caminho seria o `awk`, que você conheceu no Módulo 6 e que, para processamento de colunas, costuma ser mais indicado que um laço de shell.

Um `while` cuja condição nunca se torna falsa roda para sempre. Se isso acontecer por engano, você já sabe a saída: Ctrl+C, ou `kill` a partir de outro terminal, como aprendeu na primeira aula deste módulo.

### Funções

Quando um mesmo trecho aparece em vários pontos do script, ou quando o script cresce e fica difícil de ler, é hora de dar nomes às partes. Uma **função** é um bloco de comandos com nome, que passa a funcionar como um comando novo dentro do script:

```
#!/bin/bash
registrar() {
    echo "$(date '+%F %T') $1" >> "$HOME/logs/tarefas.log"
}

erro() {
    echo "ERRO: $1" >&2
    registrar "ERRO: $1"
    exit 1
}

mkdir -p "$HOME/logs"
registrar "Início da tarefa"
[ -d /media/maria/BACKUP ] || erro "HD de backup não montado"
registrar "Fim da tarefa"
```

A função precisa ser definida antes de ser usada. Dentro dela, `$1`, `$2` e `"$@"` referem-se aos argumentos **da função**, não aos do script. O comando `return` encerra a função devolvendo um código de saída, permitindo usá-la em um `if`; o `exit` encerra o script inteiro. As variáveis criadas dentro de uma função são, por padrão, visíveis em todo o script; para restringi-las à função, o Bash oferece a palavra `local` (por exemplo, `local temp="$1"`).

Funções tornam o script mais legível porque o trecho principal passa a contar a história em alto nível ("registrar início, verificar HD, copiar, registrar fim"), deixando os detalhes para as definições.

## Boas práticas e depuração

### Escrevendo scripts que não envergonham no futuro

Um script é lido muito mais vezes do que é escrito, quase sempre por você mesmo, meses depois, tentando lembrar por que fez daquele jeito. As recomendações a seguir são consenso entre os autores da área [@jargas2008 @shotts2019 @sobell2017]:

- **Cabeçalho.** Depois do *shebang*, comente o nome do script, o que ele faz e como se usa. Uma linha de exemplo de uso vale ouro.
- **Comente o porquê, não o óbvio.** `# incrementa o contador` não ajuda; `# o HD demora alguns segundos para montar após o login` ajuda.
- **Nomes claros.** `DESTINO` e `arquivo_log` dizem mais do que `d` e `x`.
- **Configuração no topo.** Caminhos, limites e quantidades ficam em variáveis no início do script, e não espalhados pelo código.
- **Aspas em todas as variáveis.** Sempre.
- **Verifique antes de agir.** Confirme que diretórios existem, que argumentos foram informados e que comandos críticos funcionaram, antes de prosseguir para etapas destrutivas.
- **Mensagens úteis e código de saída correto.** Erros na saída de erro, com informação suficiente para o diagnóstico; `exit` diferente de zero em caso de falha.
- **Caminhos absolutos** para arquivos, sobretudo em scripts que serão agendados.
- **Indentação consistente.** Quatro espaços dentro de cada bloco deixam a estrutura visível.

### Modos de segurança: set -e e set -u

Por padrão, o shell é tolerante demais: se um comando falha, ele segue para o próximo; se uma variável não existe, ele a trata como vazia. Em um script, isso pode ser desastroso. O exemplo clássico, que você conheceu como alerta no Módulo 5:

```
rm -rf "$PASTA_TEMP"/*
```

Se, por um erro de digitação, a variável `PASTA_TEMP` estiver vazia, o comando se torna `rm -rf /*`. Duas opções do shell ajudam a evitar esse tipo de acidente [@bash_manual]:

- `set -u` faz o script **parar com erro** ao usar uma variável não definida. No exemplo, o script terminaria com "PASTA_TEMP: variável não associada" em vez de apagar o que não devia. É uma proteção barata, recomendável em praticamente todo script. Para parâmetros opcionais, use a forma com valor padrão, `"${1:-}"`.
- `set -e` faz o script **parar no primeiro comando que falhar**. A intenção é boa, mas o comportamento tem várias exceções (comandos em condições de `if`, em *pipelines*, antes de `&&` ou `||`) que surpreendem até pessoas experientes. Considere-o uma rede de segurança adicional, não um substituto para verificar explicitamente os comandos importantes.

Ambas podem ser ativadas juntas com uma linha `set -eu` logo após o cabeçalho. Nos exemplos desta aula, usamos `set -u` e verificações explícitas, que são mais fáceis de acompanhar por quem está começando.

::: atencao
Nunca execute como root, nem com `sudo`, um script que você não leu ou não entendeu, venha ele de um site, de um fórum ou de um colega. E, nos seus próprios scripts, peça privilégio apenas onde for necessário: é preferível um script executado como usuário comum que chama `sudo` em uma linha específica a um script inteiro executado como root. Antes de testar qualquer script que apague, mova ou sobrescreva arquivos, use uma pasta de teste com cópias, nunca os dados reais.
:::

### Depurando com bash -x

Quando o script não faz o que você esperava, o primeiro recurso é pedir ao Bash que mostre cada comando **depois** das substituições, imediatamente antes de executá-lo. Isso se faz com a opção `-x`:

```
$ bash -x ./conta.sh "Notas de Aula.txt"
+ '[' 1 -ne 1 ']'
+ arquivo='Notas de Aula.txt'
+ '[' '!' -f 'Notas de Aula.txt' ']'
++ wc -l
+ linhas=42
++ wc -w
+ palavras=311
++ du -h 'Notas de Aula.txt'
++ cut -f1
+ tamanho=4,0K
+ echo 'Notas de Aula.txt: 42 linhas, 311 palavras, 4,0K'
Notas de Aula.txt: 42 linhas, 311 palavras, 4,0K
```

Cada linha iniciada por `+` é um comando prestes a ser executado, já com os valores das variáveis; `++` indica comandos dentro de uma substituição `$( )`. É como assistir ao script em câmera lenta: você vê exatamente em que ponto um valor veio vazio ou um teste tomou o caminho inesperado. Para depurar apenas um trecho, coloque `set -x` antes dele e `set +x` depois, dentro do próprio arquivo.

Outros recursos simples: `bash -n script` verifica a sintaxe sem executar nada, apontando um `fi` ou um `done` esquecido; e `echo` temporários, mostrando o valor de variáveis em pontos estratégicos, continuam sendo uma técnica legítima. A figura a seguir mostra a aparência de uma sessão de depuração em que o erro é localizado.

::: figura tipo=terminal | titulo=Localizando um erro com bash -x
$ ./limpa.sh
./limpa.sh: linha 6: [: argumento ausente para operador unário
$ bash -x ./limpa.sh
+ PASTA=/home/maria/tmp
++ find /home/maria/tmp -type f -mtime +30
++ wc -l
+ antigos=12
+ '[' -gt 0 ']'
./limpa.sh: linha 6: [: argumento ausente para operador unário
$ sed -n 6p limpa.sh
if [ $antigo -gt 0 ]; then
:::

Na figura, o rastro revela que o teste foi executado como `[ -gt 0 ]`, sem nada à esquerda do operador. A linha 6 do script usa `$antigo`, mas a variável criada na linha anterior chama-se `antigos`: um erro de digitação. Com `set -u`, o shell teria apontado a variável inexistente de imediato; com aspas (`"$antigo"`), a mensagem seria outra, mais clara ("esperava expressão de número inteiro"). As duas práticas, juntas, encurtam muito o tempo de depuração.

::: saiba Um revisor automático
Existe um programa livre chamado ShellCheck, disponível nos repositórios do Debian e do Ubuntu (`sudo apt install shellcheck`), que analisa scripts e aponta erros comuns: variáveis sem aspas, testes malformados, comandos obsoletos. Basta executar `shellcheck meu-script.sh`. Cada aviso vem com um código que pode ser pesquisado na documentação do projeto. É uma excelente forma de aprender boas práticas enquanto escreve.
:::

## Três scripts resolvidos

Chegou a hora de aplicar tudo em três scripts completos, do tipo que se usa de verdade. Leia cada um com calma, digite-o (digitar ensina mais do que copiar) e teste em sua máquina, adaptando os caminhos.

### Backup da pasta pessoal com data no nome

O problema: gerar um arquivo compactado da pasta pessoal em um HD externo, com a data no nome, registrar o que aconteceu e manter apenas as sete cópias mais recentes. Você já conhece o `tar` do Módulo 6; o script acrescenta as verificações e a rotina em torno dele. A figura a seguir mostra a lógica antes do código.

::: figura tipo=fluxo | titulo=Lógica do script de backup
Preparar: definir origem, destino, nome com data e arquivo de registro
Verificar: confirmar que o destino existe; se não existir, avisar e sair com erro
Copiar: executar o tar com as exclusões e guardar o código de saída
Avaliar: se o tar falhou, registrar o erro e sair; se funcionou, registrar o tamanho
Rotacionar: apagar as cópias mais antigas, mantendo as sete mais recentes
:::

```
#!/bin/bash
# backup.sh - cópia compactada da pasta pessoal, com data no nome
# Uso: backup.sh [DESTINO]
set -u

ORIGEM="$HOME"
DESTINO="${1:-/media/$USER/BACKUP}"
DATA=$(date +%Y-%m-%d_%H%M)
ARQUIVO="$DESTINO/backup-$USER-$DATA.tar.gz"
LOG="$HOME/logs/backup.log"
MANTER=7

registrar() {
    echo "$(date '+%F %T') $1" >> "$LOG"
}

mkdir -p "$HOME/logs"

if [ ! -d "$DESTINO" ]; then
    registrar "ERRO: destino $DESTINO não encontrado"
    echo "Destino $DESTINO não encontrado. O HD está conectado?" >&2
    exit 1
fi

registrar "Início: $ORIGEM -> $ARQUIVO"

tar -czf "$ARQUIVO" \
    --exclude="$ORIGEM/.cache" \
    --exclude="$ORIGEM/Downloads" \
    --exclude="$ORIGEM/.local/share/Trash" \
    "$ORIGEM" 2>> "$LOG"
STATUS=$?

if [ "$STATUS" -gt 1 ]; then
    registrar "ERRO: tar terminou com código $STATUS"
    echo "Backup falhou; veja $LOG" >&2
    exit 1
fi

TAMANHO=$(du -h "$ARQUIVO" | cut -f1)
registrar "Fim: $ARQUIVO ($TAMANHO)"

ls -1t "$DESTINO"/backup-"$USER"-*.tar.gz | tail -n +$((MANTER + 1)) |
while read -r antigo; do
    rm -f "$antigo"
    registrar "Removido backup antigo: $antigo"
done

echo "Backup concluído: $ARQUIVO ($TAMANHO)"
```

Comentários sobre as decisões:

- **Configuração no topo.** Origem, destino, quantidade de cópias e arquivo de registro estão em variáveis. O destino pode ser informado como argumento; se não for, vale o padrão.
- **Verificação do destino.** Se o HD não estiver montado, o diretório não existe. Sem essa verificação, o `tar` falharia, ou, pior, em outros desenhos de script, a cópia seria gravada no disco interno, enchendo-o.
- **Exclusões.** Cache, downloads e lixeira não precisam de backup e podem ser grandes.
- **Código de saída do `tar`.** Guardamos `$?` em uma variável logo após o comando, porque o próximo comando o sobrescreveria. Segundo o manual do GNU tar, o código 1 indica que algum arquivo mudou durante a leitura, o que é esperado ao copiar uma pasta pessoal em uso; códigos maiores indicam erro grave [@tar_manual]. Por isso o teste é `-gt 1`.
- **Mensagens do `tar` vão para o registro** (`2>> "$LOG"`). Entre elas estará o aviso de que a barra inicial dos nomes foi removida, comportamento normal ao empacotar caminhos absolutos.
- **Rotação.** O `ls -1t` lista os backups do mais novo para o mais antigo; o `tail -n +8` seleciona da oitava linha em diante; o `while read` apaga cada um e registra. Aqui, usar a saída do `ls` é aceitável porque os nomes são gerados pelo próprio script e não contêm espaços.

Teste primeiro com um destino de ensaio e uma origem pequena, alterando temporariamente as variáveis, e **faça o teste que importa**: liste o conteúdo com `tar -tzf` e restaure um arquivo em uma pasta temporária.

### Relatório do estado do sistema

O problema: reunir em um único comando as verificações do roteiro de diagnóstico e da lista de manutenção das aulas anteriores, destacando o que merece atenção.

```
#!/bin/bash
# relatorio.sh - resumo do estado do sistema
# Uso: relatorio.sh [LIMITE_DE_DISCO_EM_%]
set -u

LIMITE="${1:-85}"

titulo() {
    echo
    echo "== $1 =="
}

echo "Relatório de $(hostname) em $(date '+%d/%m/%Y %H:%M')"

titulo "Sistema"
echo "Kernel: $(uname -r)"
echo "Ligado desde: $(uptime -s)"
echo "Carga (1, 5 e 15 min): $(cut -d' ' -f1-3 /proc/loadavg)"
echo "Núcleos: $(nproc)"

titulo "Memória"
free -h | sed -n '1,3p'

titulo "Disco"
df -h -x tmpfs -x devtmpfs --output=target,size,avail,pcent
df -x tmpfs -x devtmpfs --output=pcent,target | tail -n +2 |
while read -r uso ponto; do
    uso="${uso%\%}"
    if [ "$uso" -ge "$LIMITE" ]; then
        echo "ATENÇÃO: $ponto está com ${uso}% de uso"
    fi
done

titulo "Serviços com falha"
falhas=$(systemctl --failed --no-legend | wc -l)
if [ "$falhas" -eq 0 ]; then
    echo "Nenhum."
else
    systemctl --failed --no-legend
fi

titulo "Cinco maiores consumidores de memória"
ps -eo pid,user,%mem,comm --sort=-%mem | head -n 6

titulo "Atualizações pendentes"
pendentes=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)
echo "$pendentes pacote(s)."
```

Pontos a observar:

- **A função `titulo`** padroniza os cabeçalhos das seções e deixa o corpo do script legível.
- **Fontes de informação.** `uptime -s` informa desde quando a máquina está ligada; `/proc/loadavg` contém a carga média, e o `cut` extrai os três primeiros campos; `nproc` dá a referência para interpretar a carga, como vimos na primeira aula.
- **Verificação de disco.** O segundo `df` produz apenas duas colunas, percentual e ponto de montagem; o `tail -n +2` descarta o cabeçalho; o `while read` separa as colunas em `uso` e `ponto`. A expansão `${uso%\%}` remove o sinal de porcentagem do final, para que o valor possa ser comparado como inteiro com `-ge`.
- **Serviços com falha.** Contamos as linhas e decidimos com `if` o que mostrar.
- **Atualizações.** O `apt` avisa, na saída de erro, que sua interface de linha de comando não é estável para uso em scripts; para um contador informativo como este, o uso é aceitável, e o aviso é descartado em `/dev/null`.

Um trecho da saída:

```
$ relatorio.sh 80
Relatório de notebook em 02/12/2026 14:05

== Sistema ==
Kernel: 6.12.48+deb13-amd64
Ligado desde: 2026-12-02 08:01:12
Carga (1, 5 e 15 min): 0.42 0.51 0.47
Núcleos: 4
...
== Disco ==
Montado em      Tam. Disp. Uso%
/               234G   25G  89%
/boot/efi       511M  505M   2%
ATENÇÃO: / está com 89% de uso
```

Como o script apenas consulta, pode ser executado por um usuário comum, sem `sudo`. Uma evolução natural é gravar a saída em arquivo com data (`relatorio.sh > ~/relatorios/$(date +%F).txt`) e guardar o histórico.

### Organização da pasta de downloads por extensão

O problema: a pasta Downloads vira um depósito. Queremos mover cada arquivo para uma subpasta conforme o tipo, com uma opção de simulação que apenas mostre o que seria feito.

```
#!/bin/bash
# organiza.sh - move arquivos de uma pasta para subpastas por tipo
# Uso: organiza.sh [-n] [PASTA]     (-n apenas simula)
set -u

SIMULAR=0
if [ "${1:-}" = "-n" ]; then
    SIMULAR=1
    shift
fi

PASTA="${1:-$HOME/Downloads}"

if [ ! -d "$PASTA" ]; then
    echo "Pasta não encontrada: $PASTA" >&2
    exit 1
fi

movidos=0
for arquivo in "$PASTA"/*; do
    [ -f "$arquivo" ] || continue
    nome=$(basename "$arquivo")
    ext="${nome##*.}"
    ext="${ext,,}"
    case "$ext" in
        pdf|doc|docx|odt|txt)   destino="Documentos" ;;
        ods|xls|xlsx|csv)       destino="Planilhas" ;;
        jpg|jpeg|png|gif|webp)  destino="Imagens" ;;
        mp3|ogg|wav|flac)       destino="Audio" ;;
        mp4|mkv|avi|webm)       destino="Videos" ;;
        zip|tar|gz|xz|7z)       destino="Compactados" ;;
        deb|appimage|iso)       destino="Instaladores" ;;
        *)                      destino="Outros" ;;
    esac
    if [ "$SIMULAR" -eq 1 ]; then
        echo "(simulação) $nome -> $destino/"
    else
        mkdir -p "$PASTA/$destino"
        mv -n "$arquivo" "$PASTA/$destino/"
        echo "$nome -> $destino/"
    fi
    movidos=$(( movidos + 1 ))
done

echo "Total: $movidos arquivo(s)."
```

O que há de novo:

- **Opção `-n`.** O script verifica se o primeiro argumento é `-n`; em caso positivo, liga a simulação e usa `shift` para descartá-lo, de modo que a pasta, se informada, passe a ser `$1`. A forma `"${1:-}"` evita erro do `set -u` quando não há argumentos.
- **Somente arquivos regulares.** O teste `[ -f "$arquivo" ] || continue` pula os diretórios, inclusive as subpastas criadas pelo próprio script em execuções anteriores.
- **Extraindo a extensão.** `${nome##*.}` remove tudo até o último ponto, deixando a extensão; `${ext,,}` converte para minúsculas, de modo que `.PDF` e `.pdf` recebam o mesmo tratamento. Ambas são expansões do Bash [@bash_manual]. Um arquivo sem ponto no nome, como `LEIAME`, não combina com nenhum padrão e vai para `Outros`; o mesmo ocorre com `.tar.gz`, cuja extensão final é `gz` e vai para `Compactados`.
- **`mv -n`** não sobrescreve se já existir um arquivo de mesmo nome no destino; nesse caso, o arquivo permanece onde estava, e você decide o que fazer.

Em uso, primeiro a simulação, depois a execução:

```
$ organiza.sh -n
(simulação) Boleto Dezembro.PDF -> Documentos/
(simulação) debian-13-netinst.iso -> Instaladores/
(simulação) foto-turma.jpg -> Imagens/
(simulação) notas.ods -> Planilhas/
Total: 4 arquivo(s).
$ organiza.sh
Boleto Dezembro.PDF -> Documentos/
...
```

### Agendando os scripts no cron

Um script testado e instalado em `~/bin` está pronto para trabalhar sozinho. Na primeira aula deste módulo você conheceu a sintaxe da crontab e as três armadilhas do agendamento: ambiente mínimo, ausência de tela e máquina desligada. Agora que os scripts usam caminhos absolutos, registram em arquivo e devolvem código de saída correto, as armadilhas estão tratadas. Edite a tabela com `crontab -e`:

```
# m  h  dia mes dia-da-semana  comando
30 22 * * * /home/maria/bin/backup.sh >> /home/maria/logs/cron.log 2>&1
0  8 * * 1 /home/maria/bin/relatorio.sh > /home/maria/relatorio.txt 2>&1
```

A primeira linha executa o backup todos os dias às 22h30; a segunda gera o relatório toda segunda-feira às 8h. Em ambas, a saída e os erros são redirecionados para arquivos, pois não há tela. Algumas observações finais sobre scripts agendados:

- **Teste no ambiente do cron.** Um modo simples é agendar o script para dali a dois minutos e conferir o registro. Se falhar apenas no cron, a causa quase sempre é um comando ou arquivo referido por caminho relativo, ou uma variável de ambiente que só existe na sessão interativa.
- **O HD externo precisa estar montado.** Em uma estação, discos removíveis são montados quando o usuário inicia a sessão gráfica. O script de backup já trata a ausência do destino, registrando o erro em vez de falhar em silêncio.
- **Evite execuções sobrepostas.** Se um backup pode demorar mais de um dia, coloque o comando `flock` na frente: `flock -n /tmp/backup.lock /home/maria/bin/backup.sh`. Ele só executa o script se nenhuma outra instância estiver segurando o mesmo arquivo de trava; caso contrário, desiste imediatamente.
- **Leia os registros.** Um agendamento que ninguém confere é um backup que talvez não exista. Inclua a leitura de `~/logs/backup.log` na sua lista de manutenção mensal.
- **Tarefas do sistema** que exigem root devem ser agendadas na crontab do root (`sudo crontab -e`) ou em `/etc/cron.d`, e não com `sudo` dentro da crontab pessoal, que ficaria parado esperando uma senha que ninguém vai digitar.

Com isso, o ciclo se fecha: você identificou uma tarefa repetitiva, experimentou os comandos, escreveu, testou, depurou, instalou no `PATH` e entregou ao sistema para executar sozinho. Esse é, em miniatura, o trabalho de automação que sustenta a administração de sistemas em qualquer escala.

## Atividades de aprendizagem

### Atividade prática

Você vai construir, testar e agendar um pequeno conjunto de scripts. Trabalhe em `~/estudos/scripts` e use sempre dados de teste. Reserve cerca de uma hora e meia.

1. **Preparação.** Crie `~/bin` e `~/logs`, garanta que `~/bin` está no `PATH` (encerre e reabra a sessão, se preciso) e confirme com `echo $PATH`.
2. **Primeiro script.** Digite o `ola.sh` da aula, dê permissão de execução e execute-o das três formas: `./ola.sh`, `bash ola.sh` e, depois de copiá-lo para `~/bin/ola`, apenas `ola`. Explique por escrito a diferença entre elas.
3. **Variáveis e leitura.** Escreva `saudacao.sh`, que pergunta o nome e o ano de nascimento com `read` e responde com a idade aproximada, calculada com `$(( ))` e `date +%Y`.
4. **Parâmetros e validação.** Digite o `conta.sh` da aula. Teste-o sem argumentos, com um arquivo existente, com um diretório e com um nome que contenha espaços. Depois de cada execução, consulte `echo $?` e anote.
5. **Laço e ensaio.** Crie uma pasta de teste com dez arquivos vazios (`touch teste/DSC_{01..10}.JPG`). Adapte o `renomeia.sh` e execute-o primeiro com `echo`, depois de verdade.
6. **Depuração.** Introduza de propósito um erro no `conta.sh` (por exemplo, troque `$arquivo` por `$arqivo` em uma linha) e localize-o com `bash -x`. Acrescente `set -u` e observe a nova mensagem. Se quiser, instale o `shellcheck` e analise seus scripts.
7. **Script de backup.** Digite o `backup.sh`. Para testar, crie `~/estudos/destino-teste` e execute `backup.sh ~/estudos/destino-teste`. Liste o conteúdo do arquivo gerado com `tar -tzf`, restaure um arquivo em `/tmp` e leia `~/logs/backup.log`. Execute também com um destino inexistente e confira a mensagem e o código de saída.
8. **Relatório.** Digite o `relatorio.sh`, execute com limites diferentes (`relatorio.sh 50`) e grave a saída em um arquivo com a data no nome.
9. **Organização.** Crie uma pasta de teste com arquivos de extensões variadas (`touch` basta) e execute o `organiza.sh` com `-n` e sem `-n`. Acrescente uma categoria nova ao `case`.
10. **Agendamento.** Agende o `relatorio.sh` para executar dali a três minutos, redirecionando a saída para `~/logs/relatorio-cron.txt`. Confira o resultado e remova o agendamento.

### Exercícios de fixação

**Questão 1.** Para que serve a linha `#!/bin/bash` e por que ela precisa ser a primeira do arquivo? O que muda quando o script é executado com `bash script.sh`?

**Questão 2.** Um aluno escreveu `total = 10` em um script e recebeu "total: comando não encontrado". Explique o erro e corrija a linha.

**Questão 3.** Considere `arquivo="Lista de Compras.txt"`. Qual comando exibe corretamente o conteúdo do arquivo?
a) `cat $arquivo`
b) `cat '$arquivo'`
c) `cat "$arquivo"`
d) `cat ${arquivo}`

**Questão 4.** O que significam `$1`, `$#`, `"$@"` e `$?`? Dê um exemplo de uso para cada um.

**Questão 5.** Escreva um trecho de script que verifique se o diretório recebido como primeiro argumento existe; se não existir, deve exibir uma mensagem na saída de erro e terminar com código 1.

**Questão 6.** Por que `for f in *.pdf` é preferível a `for f in $(ls *.pdf)`? Que problema a segunda forma apresenta?

**Questão 7.** O que fazem `set -u` e `bash -x`? Em que momento do trabalho cada um é mais útil?

**Questão 8.** Um script funciona perfeitamente quando executado no terminal, mas não produz resultado quando agendado no `cron`. Cite três causas prováveis e como verificar cada uma.

### Pesquisa complementar orientada

1. No Manual de Referência do GNU Bash (seção sobre expansões de parâmetros do shell), pesquise as formas `${var:-padrão}`, `${var#padrão}`, `${var##padrão}`, `${var%padrão}` e `${var%%padrão}`. Monte um quadro com a descrição de cada uma e um exemplo testado por você no terminal.
2. Na página de manual `man test` (GNU Coreutils), identifique cinco testes de arquivo que não foram apresentados na aula e escreva, para cada um, uma linha de script que o utilize.
3. No manual do GNU tar, localize a seção que descreve os códigos de saída do programa e explique, em um parágrafo, como você alteraria o script de backup para tratar de forma diferente os códigos 1 e 2.

## Resumo da aula

Um script de shell é um arquivo de texto com os mesmos comandos que você digita no terminal, executados em sequência pelo interpretador indicado no *shebang*. Para executá-lo pelo nome, ele precisa de permissão de execução e de estar em um diretório do `PATH`, como `~/bin`. Automatizar vale a pena para tarefas repetitivas, sujeitas a erro ou que precisam rodar sozinhas.

Os blocos de construção são poucos: variáveis (sem espaços no sinal de igual e sempre entre aspas duplas ao usar), substituição de comando, `read` para entrada, parâmetros posicionais para argumentos, e o código de saída, em que zero significa sucesso. Com `if` e os testes entre colchetes, o script toma decisões; com `case`, escolhe entre alternativas; com `for` e `while`, repete; com funções, organiza-se.

Boas práticas fazem a diferença entre um script útil e uma armadilha: cabeçalho e comentários, configuração no topo, verificações antes de ações destrutivas, mensagens de erro na saída de erro, `set -u`, ensaio com `echo` e dados de teste, depuração com `bash -x`. Os três exemplos resolvidos (backup com data, relatório do sistema e organização de downloads) reuniram essas técnicas, e o `cron` os colocou para trabalhar sozinhos.

- *Shebang* na primeira linha, `chmod u+x` e diretório no `PATH`.
- `NOME=valor` sem espaços; `"$NOME"` sempre entre aspas duplas.
- `$(comando)` captura a saída; `$(( ))` faz contas com inteiros.
- `$1`, `$#`, `"$@"` trazem os argumentos; `$?` traz o código de saída; zero é sucesso.
- `[ ]` é um comando: espaços obrigatórios; `=` para textos, `-eq` para números.
- `for item in lista`, `while read -r linha`, `case "$valor" in`.
- `set -u` contra variáveis vazias; `bash -x` para ver o que acontece.
- Ensaiar com `echo` e com pasta de teste antes de mover ou apagar.
- No `cron`: caminhos absolutos, saída redirecionada, registros conferidos.
- Nunca executar como root um script que você não leu.

## Estudo de caso

Caso fictício elaborado para fins didáticos; nomes de pessoas e de empresas não correspondem a entidades reais.

**Contexto.** A Gráfica Rápida Ipê, em Londrina, é uma microempresa com quatro funcionários. O dono, Reginaldo Sakamoto, atende no balcão; a designer Thaís Moreira prepara os arquivos dos clientes em duas estações Linux. Todos os trabalhos (cartões, convites, banners) ficam em uma pasta compartilhada chamada `trabalhos`, em um dos computadores. Thaís fez um curso livre de Linux e passou a cuidar das máquinas.

**Problema.** Toda sexta-feira, no fim do expediente, Thaís faz "a faxina": copia a pasta `trabalhos` para um HD externo, move para uma pasta `arquivo-morto` os trabalhos entregues há mais de 60 dias e apaga os arquivos temporários de exportação, que têm extensão `.tmp`. São uns quarenta minutos de cliques, e ela já errou duas vezes: uma vez esqueceu de conectar o HD e só percebeu na semana seguinte; outra vez apagou, junto com os temporários, uma pasta de um cliente que ainda estava em produção.

Ela decide escrever um script, `faxina.sh`. A primeira versão, feita às pressas, tinha três linhas: um `cp -r` para `/media/thais/HD`, um `find` com `-delete` para os `.tmp` e um `mv` dos trabalhos antigos. Na primeira execução, o HD estava com outro nome de montagem; o `cp` criou um diretório `/media/thais/HD` no disco interno e copiou 90 GB para ele, lotando a partição raiz. Com o disco cheio, a estação não iniciava mais a sessão gráfica na segunda-feira.

**Análise.** Thaís recupera a máquina pelo console de texto, removendo a cópia indevida, e reescreve o script com o que aprendeu. As correções seguem as boas práticas, uma a uma. Configuração no topo: origem, destino e prazos em variáveis. `set -u` na segunda linha. Verificação do destino antes de qualquer cópia: o script testa se o ponto de montagem existe e, com o comando `mountpoint -q`, se há de fato um dispositivo montado ali; caso contrário, registra o erro e sai com código 1. Substituição do `cp -r` por `rsync -a`, que copia apenas o que mudou. Opção de simulação `-n`, que troca as ações destrutivas por `echo`, para conferir a lista de arquivos antes. Remoção de temporários restrita ao que tem mais de sete dias (`-mtime +7`) e somente dentro de uma subpasta específica, em vez da pasta inteira. Registro de cada etapa em um arquivo de log com data, por meio de uma função `registrar`. E código de saída honesto.

Ela testa em uma cópia reduzida da pasta, com `bash -x`, até o comportamento ser o esperado, incluindo os casos de erro: HD desconectado, pasta vazia, nome com espaços e acentos. Só então instala o script em `~/bin` e o agenda para as sextas-feiras às 18h30, com `flock` e saída redirecionada. Na segunda-feira, a primeira tarefa passa a ser ler o log, o que leva um minuto. Reginaldo pergunta se não é arriscado "deixar o computador apagar coisas sozinho". Thaís mostra o modo de simulação e o registro, e explica que o risco maior era o procedimento manual, que dependia da memória dela às seis da tarde de uma sexta-feira.

**Questões para reflexão**

1. Quais boas práticas, se adotadas na primeira versão, teriam evitado o enchimento do disco? Indique a linha de código correspondente a cada uma.
2. Por que testar se o diretório de destino existe não é suficiente no caso de um HD externo? Que verificação adicional Thaís incluiu?
3. Que vantagens o modo de simulação traz para um script que move e apaga arquivos? Como você o implementaria?
4. O dono teme a automação de tarefas destrutivas. Que argumentos e que salvaguardas tornam o script mais seguro do que o procedimento manual?
5. Que itens você incluiria no arquivo de log para que, em caso de problema, fosse possível reconstruir o que o script fez?
