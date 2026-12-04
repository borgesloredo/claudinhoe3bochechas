# Permissões e propriedade de arquivos

## Objetivos de aprendizagem

- Explicar o modelo de permissões do Linux, baseado em dono, grupo e outros e nas permissões de leitura, escrita e execução.
- Interpretar a primeira coluna do `ls -l`, diferenciando o significado das permissões em arquivos e em diretórios.
- Alterar permissões com o `chmod`, nas notações simbólica e octal.
- Alterar o dono e o grupo de arquivos com `chown` e `chgrp` e explicar o efeito da `umask` nas permissões iniciais.
- Reconhecer os bits especiais SUID, SGID e *sticky bit* e montar uma pasta compartilhada de grupo.
- Diagnosticar mensagens de "Permissão negada" e evitar erros perigosos, como o `chmod 777`.

## Introdução

Na aula anterior você conheceu os personagens do sistema: usuários, grupos e o superusuário. Agora vamos ver as regras do jogo. Cada arquivo e cada diretório do Linux carrega consigo uma pequena ficha que responde a três perguntas: de quem é, a que grupo está associado e o que cada categoria de pessoa pode fazer com ele. É essa ficha que o sistema consulta, milhares de vezes por segundo, sempre que um programa tenta abrir, gravar ou executar alguma coisa.

Você já viu essa ficha muitas vezes. No Módulo 5, ao estudar o `ls -l`, combinamos que a primeira coluna, aquela sequência parecida com `-rw-r--r--`, ficaria para depois. O depois chegou. Ao final desta aula, você lerá essa coluna com a mesma naturalidade com que lê o nome do arquivo, e saberá alterá-la com segurança.

Entender permissões resolve três tipos de situação do cotidiano. O primeiro é a privacidade: como garantir que os outros usuários do computador não leiam os seus documentos. O segundo é a colaboração: como fazer com que a equipe do setor consiga editar os arquivos de uma pasta comum sem que cada um precise pedir ajuda ao administrador. O terceiro é o diagnóstico: o que fazer diante da mensagem mais famosa do terminal, "Permissão negada". Na maioria das vezes, a resposta não é "coloque `sudo`", e sim "descubra qual permissão está faltando e por quê".

Um aviso: este é um dos assuntos em que mais circulam maus conselhos na internet. O campeão é o `chmod 777`, apresentado como solução universal. Você vai entender por que ele "funciona", por que é perigoso e o que fazer no lugar dele.

## O modelo de permissões: quem pode fazer o quê

### Três categorias de pessoas

Para cada arquivo, o Linux divide o mundo em três categorias [@shotts2019]:

- **Dono** (*user*, abreviado `u`): o usuário proprietário do arquivo. Em geral, quem o criou.
- **Grupo** (*group*, `g`): os integrantes do grupo associado ao arquivo. Em geral, o grupo primário de quem o criou.
- **Outros** (*others*, `o`): todos os demais usuários do sistema, que não são o dono nem pertencem ao grupo.

Repare que cada arquivo tem **um** dono e **um** grupo, nada mais. Essa simplicidade é a força e a limitação do modelo: ele é fácil de entender e de conferir, mas não permite dizer diretamente "liberar para `ana` e para `carlos`, que não têm grupo em comum". Para casos assim existem as listas de controle de acesso, que situaremos no fim da aula.

### Três tipos de permissão

Para cada categoria, há três permissões possíveis:

- **Leitura** (*read*, `r`);
- **Escrita** (*write*, `w`);
- **Execução** (*execute*, `x`).

Três categorias multiplicadas por três permissões dão nove combinações, e são exatamente esses nove indicadores que aparecem no `ls -l`. Esse esquema acompanha o Unix desde as primeiras versões e é descrito nos livros de sistemas operacionais como o exemplo clássico de mecanismo de proteção de arquivos [@tanenbaum2016].

### O mesmo `rwx`, dois significados

Aqui está o ponto em que quase todo iniciante tropeça: as letras `r`, `w` e `x` significam coisas diferentes conforme se trate de um arquivo comum ou de um diretório. O quadro a seguir faz a comparação, e vale a pena lê-lo devagar.

::: quadro titulo=Significado das permissões em arquivos e em diretórios | fonte=@shotts2019
| Permissão | Em um arquivo | Em um diretório |
|---|---|---|
| `r` (leitura) | ler o conteúdo | listar os nomes que o diretório contém |
| `w` (escrita) | alterar o conteúdo | criar, apagar e renomear itens dentro dele |
| `x` (execução) | executar como programa | entrar nele e acessar o que há dentro |
:::

Para entender os diretórios, pense neles como **listas de nomes**. Um diretório não "contém" os arquivos fisicamente; ele é uma lista que relaciona nomes aos arquivos (aos *inodes*, como você viu no Módulo 5). Assim:

- Ter `r` no diretório permite ler a lista: é o que o `ls` precisa.
- Ter `w` no diretório permite alterar a lista: acrescentar um nome (criar um arquivo), tirar um nome (apagar) ou trocar um nome (renomear).
- Ter `x` no diretório permite atravessá-lo: usar o diretório como parte de um caminho, entrar nele com `cd` e alcançar os itens que estão lá dentro.

Dessa lógica saem três consequências práticas, que explicam boa parte das dúvidas sobre o assunto.

**Primeira consequência: quem apaga é o diretório, não o arquivo.** Apagar um arquivo é retirar um nome da lista do diretório. Logo, o que importa é a permissão `w` (com `x`) **no diretório**, e não as permissões do arquivo em si. Um arquivo só de leitura, dentro de uma pasta em que você pode escrever, pode ser apagado por você. O `rm` até pede confirmação nesse caso, por gentileza, mas não é impedido.

**Segunda consequência: sem `x`, o diretório é uma porta trancada.** Um diretório com `r`, mas sem `x`, deixa ver os nomes dos arquivos, mas não deixa abrir nenhum deles nem consultar os seus detalhes. O inverso também existe: com `x` e sem `r`, você não consegue listar o conteúdo, mas consegue abrir um arquivo se souber o nome exato. Na prática, `r` e `x` quase sempre andam juntos em diretórios.

**Terceira consequência: o caminho inteiro conta.** Para abrir `/home/maria/Documentos/carta.txt`, o usuário precisa de `x` em `/`, em `/home`, em `/home/maria` e em `/home/maria/Documentos`, além de `r` no arquivo. Basta um diretório do caminho negar a passagem para o acesso falhar, por mais liberais que sejam as permissões do arquivo final. É por isso que um diretório pessoal fechado para os outros protege tudo o que está dentro dele.

::: exemplo Arquivo protegido em pasta aberta
Maria tem uma pasta de rascunhos em que pode escrever e, dentro dela, um arquivo só de leitura.

```
$ ls -ld rascunhos rascunhos/modelo.txt
drwxr-xr-x 2 maria maria 4096 dez  4 09:00 rascunhos
-r--r--r-- 1 maria maria  120 dez  4 09:00 rascunhos/modelo.txt
$ echo "teste" >> rascunhos/modelo.txt
bash: rascunhos/modelo.txt: Permissão negada
$ rm rascunhos/modelo.txt
rm: remover arquivo comum protegido contra escrita 'rascunhos/modelo.txt'? s
$ ls rascunhos
$
```

Alterar o conteúdo foi negado, porque o arquivo não tem `w`. Apagar foi possível, porque o diretório tem `w` para a dona. Conclusão: tirar a permissão de escrita de um arquivo protege contra alteração acidental, mas não contra remoção; para isso, é a pasta que precisa ser protegida.
:::

### Como o sistema decide

Quando um processo tenta acessar um arquivo, o kernel faz a verificação nesta ordem [@ward2021]:

1. Se o processo roda como `root`, o acesso é concedido (com poucas exceções, como executar um arquivo que não tem `x` para ninguém).
2. Se o usuário do processo é o **dono** do arquivo, valem as permissões do dono, e só elas.
3. Senão, se o usuário pertence ao **grupo** do arquivo, valem as permissões do grupo, e só elas.
4. Senão, valem as permissões de **outros**.

O detalhe importante é o "só elas": as categorias não se somam. O sistema usa a primeira em que você se encaixa e para. Se um arquivo tiver permissões `----rw-rw-`, o dono não consegue lê-lo, ainda que o grupo e os outros consigam. É uma situação rara, mas mostra que a regra é de encaixe, e não de acúmulo. (O dono, de todo modo, pode alterar as permissões do próprio arquivo e devolver a si mesmo o acesso.)

A figura a seguir representa essa sequência de decisão.

::: figura tipo=fluxo | titulo=Como o kernel decide se um acesso é permitido
O processo é do root?: se for, o acesso é concedido sem consultar as permissões
O usuário é o dono?: se for, aplicam-se somente as permissões do dono
O usuário pertence ao grupo?: se pertencer, aplicam-se somente as permissões do grupo
Nenhum dos anteriores: aplicam-se as permissões de outros
Resultado: a operação pedida é comparada com a permissão encontrada e é concedida ou negada
:::

## Lendo as permissões no `ls -l`

### Os dez caracteres

Peça uma listagem longa de alguns itens bem diferentes entre si:

```
$ ls -ld Documentos relatorio.odt backup.sh /etc/shadow /tmp
drwxr-xr-x 2 maria maria   4096 dez  1 10:15 Documentos
-rw-r--r-- 1 maria maria  18230 dez  3 16:42 relatorio.odt
-rwxr-xr-x 1 maria maria    214 dez  2 08:30 backup.sh
-rw-r----- 1 root  shadow  1284 nov 28 11:02 /etc/shadow
drwxrwxrwt 18 root root    4096 dez  4 09:55 /tmp
```

A primeira coluna tem dez caracteres. O primeiro indica o **tipo** do item, como visto no Módulo 5: `-` para arquivo comum, `d` para diretório, `l` para *link* simbólico. Os nove seguintes são as permissões, em três trios: dono, grupo e outros, sempre na ordem `r`, `w`, `x`. Um hífen no lugar de uma letra significa que aquela permissão está desligada. A terceira e a quarta colunas da listagem mostram, respectivamente, o dono e o grupo.

A figura a seguir decompõe a primeira coluna de um arquivo.

::: figura tipo=comparativo | titulo=Anatomia da sequência -rwxr-x--- exibida pelo ls -l
Tipo (1º caractere) | hífen indica arquivo comum; d indica diretório; l indica link simbólico
Dono (rwx) | pode ler; pode escrever; pode executar
Grupo (r-x) | pode ler; não pode escrever; pode executar
Outros (---) | não pode ler; não pode escrever; não pode executar
:::

Vamos ler as cinco linhas do exemplo:

- `Documentos` é um diretório (`d`). A dona, `maria`, tem `rwx`: lista, cria e apaga itens e entra. O grupo `maria` e os outros têm `r-x`: listam e entram, mas não criam nem apagam nada.
- `relatorio.odt` é um arquivo comum. A dona lê e altera (`rw-`); o grupo e os outros apenas leem (`r--`). É a permissão mais comum para documentos.
- `backup.sh` é um arquivo comum com `x` ligado: pode ser executado como programa. A dona pode também alterá-lo; os demais podem ler e executar.
- `/etc/shadow` pertence ao `root` e ao grupo `shadow`. O dono lê e altera; o grupo apenas lê; os outros não têm permissão alguma (`---`). É por isso que o `cat /etc/shadow` falhou na aula anterior.
- `/tmp` é um diretório em que todos podem tudo (`rwxrwxrwx`), mas com um `t` no lugar do último `x`. Esse `t` é um dos bits especiais, que veremos adiante.

### `stat`: a ficha completa

O comando `stat`, apresentado no Módulo 5, mostra as mesmas informações com mais detalhe, incluindo a forma numérica das permissões, que estudaremos em seguida:

```
$ stat relatorio.odt
  Arquivo: relatorio.odt
  Tamanho: 18230     	Blocos: 40         bloco de E/S: 4096   arquivo comum
Dispositivo: 259,2	Inode: 1311862     Links: 1
Acesso: (0644/-rw-r--r--)  Uid: ( 1000/   maria)   Gid: ( 1000/   maria)
...
```

A linha "Acesso" traz as permissões nas duas notações (`0644` e `-rw-r--r--`), o UID e o GID com os nomes correspondentes. Para obter só o essencial, use um formato personalizado, muito prático para conferir várias pastas de uma vez [@coreutils_manual]:

```
$ stat -c "%a %A %U:%G %n" relatorio.odt backup.sh Documentos
644 -rw-r--r-- maria:maria relatorio.odt
755 -rwxr-xr-x maria:maria backup.sh
755 drwxr-xr-x maria:maria Documentos
```

## Alterando permissões com `chmod`

O comando `chmod` (*change mode*) altera as permissões de arquivos e diretórios. Só duas contas podem alterar as permissões de um arquivo: o dono e o `root`. Pertencer ao grupo, mesmo com permissão de escrita, não dá esse direito.

O `chmod` aceita duas notações. A simbólica usa letras e é ideal para ajustes pontuais ("acrescente execução para o dono"). A octal usa números e é ideal para definir o conjunto todo de uma vez ("deixe exatamente assim"). Você precisa dominar as duas, porque encontrará ambas em manuais, tutoriais e mensagens de ajuda.

### Notação simbólica

A sintaxe é `chmod QUEM OPERAÇÃO PERMISSÃO arquivo`, tudo junto, sem espaços entre as três primeiras partes:

- **Quem**: `u` (dono), `g` (grupo), `o` (outros), `a` (todos; equivale a `ugo`). Pode-se combinar: `ug`, `go`.
- **Operação**: `+` (acrescenta), `-` (retira), `=` (define exatamente).
- **Permissão**: `r`, `w`, `x`, combináveis.

Exemplos comentados, um por vez:

```
$ ls -l backup.sh
-rw-r--r-- 1 maria maria 214 dez  2 08:30 backup.sh
$ chmod u+x backup.sh
$ ls -l backup.sh
-rwxr--r-- 1 maria maria 214 dez  2 08:30 backup.sh
```

O `u+x` acrescentou execução para a dona e não tocou no resto. Essa é a grande vantagem da notação simbólica com `+` e `-`: ela muda apenas o que você citou.

```
$ chmod go-r backup.sh
$ ls -l backup.sh
-rwx------ 1 maria maria 214 dez  2 08:30 backup.sh
```

O `go-r` retirou a leitura do grupo e dos outros. Agora o arquivo é privado.

```
$ chmod u=rw,go=r relatorio.odt
$ chmod a+r aviso.txt
$ chmod o= segredo.txt
```

Na primeira linha, duas instruções separadas por vírgula (sem espaço): o dono fica exatamente com `rw` e os demais exatamente com `r`. Na segunda, todos ganham leitura. Na terceira, o `=` seguido de nada zera as permissões de outros. Uma observação: se você omitir o "quem", como em `chmod +x arquivo`, o comando age como se fosse `a`, mas respeitando a `umask` (que veremos adiante); com a configuração usual, o resultado para `+x` é execução para todos.

::: exemplo Tornando um script executável
Você escreveu um pequeno programa de *shell* (assunto do Módulo 8) e tenta executá-lo:

```
$ ./ola.sh
bash: ./ola.sh: Permissão negada
$ ls -l ola.sh
-rw-r--r-- 1 maria maria 32 dez  4 10:05 ola.sh
$ chmod u+x ola.sh
$ ./ola.sh
Olá, mundo!
```

O arquivo existia e podia ser lido, mas não tinha a permissão `x`. No Linux, não é a extensão do nome que torna um arquivo executável, e sim essa permissão. Arquivos novos nascem sem ela por segurança: nada vira programa por acidente.
:::

### Notação octal

Na notação octal, cada trio de permissões é representado por um algarismo de 0 a 7, obtido pela soma de três valores:

- leitura (`r`) vale **4**;
- escrita (`w`) vale **2**;
- execução (`x`) vale **1**.

Some os valores das permissões ligadas e você terá o algarismo do trio. A tabela a seguir traz todas as combinações possíveis.

::: tabela titulo=Valores octais das permissões de um trio | fonte=@coreutils_manual
| Octal | Soma | Trio | Significado |
|---|---|---|---|
| 0 | 0 | `---` | nenhuma permissão |
| 1 | 1 | `--x` | só execução |
| 2 | 2 | `-w-` | só escrita |
| 3 | 2 + 1 | `-wx` | escrita e execução |
| 4 | 4 | `r--` | só leitura |
| 5 | 4 + 1 | `r-x` | leitura e execução |
| 6 | 4 + 2 | `rw-` | leitura e escrita |
| 7 | 4 + 2 + 1 | `rwx` | leitura, escrita e execução |
:::

Três algarismos, na ordem dono, grupo e outros, descrevem o conjunto completo. Assim, `rw-r--r--` é 6 (4+2), 4 e 4: **644**. E `rwxr-xr-x` é 7, 5 e 5: **755**. O nome "octal" vem do fato de cada algarismo ir de 0 a 7, isto é, de ser um número na base 8; por trás, cada permissão é um bit ligado ou desligado.

```
$ chmod 644 relatorio.odt
$ chmod 755 backup.sh
$ chmod 600 senhas.txt
$ chmod 700 Privado
```

Diferentemente do `+` e do `-` simbólicos, a notação octal **define tudo de uma vez**: o que não estiver no número é desligado. O quadro a seguir reúne as combinações que você mais usará.

::: quadro titulo=Combinações octais mais usadas | fonte=@shotts2019
| Octal | Simbólico | Uso típico |
|---|---|---|
| 600 | `rw-------` | arquivo privado (anotações, chaves, senhas) |
| 644 | `rw-r--r--` | documento que os demais podem ler |
| 664 | `rw-rw-r--` | arquivo editável pelo grupo |
| 700 | `rwx------` | diretório privado ou programa só do dono |
| 750 | `rwxr-x---` | diretório aberto ao grupo, fechado aos outros |
| 755 | `rwxr-xr-x` | diretórios comuns e programas |
| 770 | `rwxrwx---` | diretório de trabalho de um grupo |
:::

Com um pouco de prática, a conversão vira reflexo. Um método para fixar: leia o trio como "quatro, dois, um" e some apenas onde houver letra. `r-x`: quatro, nada, um; cinco. `rw-`: quatro, dois, nada; seis.

::: exemplo Convertendo nos dois sentidos
**De simbólico para octal.** Qual é o número de `rwxr-x---`? Dono: 4+2+1 = 7. Grupo: 4+0+1 = 5. Outros: 0. Resposta: 750.

**De octal para simbólico.** O que significa 640? O 6 é 4+2, logo `rw-`. O 4 é `r--`. O 0 é `---`. Resposta: `rw-r-----`: o dono lê e altera, o grupo só lê, os outros nada podem. É exatamente a permissão do `/etc/shadow`.

**Um caso para pensar.** O que há de estranho em 466? Seria `r--rw-rw-`: o dono com menos poder do que os demais. O sistema aceita, mas quase sempre é erro de digitação de quem queria 664.
:::

### Recursão e o `X` maiúsculo

A opção `-R` aplica a alteração a um diretório e a tudo o que há dentro dele:

```
$ chmod -R go-rwx Privado
```

Esse comando retira todas as permissões do grupo e dos outros em `Privado` e em todo o seu conteúdo. A notação simbólica combina bem com `-R`, porque muda só o necessário. Já a octal com `-R` esconde uma armadilha: arquivos e diretórios precisam de permissões diferentes. Diretórios precisam de `x` para funcionar; documentos não devem ter `x`. Um `chmod -R 644 Projetos` tira o `x` das pastas, e você não consegue mais entrar nelas; um `chmod -R 755 Projetos` transforma todos os documentos em "executáveis".

A solução elegante é o **`X` maiúsculo** da notação simbólica, que significa "execução apenas para diretórios e para arquivos que já tenham execução para alguém" [@coreutils_manual]:

```
$ chmod -R u=rwX,go=rX Projetos
```

Resultado: diretórios ficam com `rwxr-xr-x` (755) e arquivos comuns com `rw-r--r--` (644), em um único comando. Outra saída é combinar `find` (Módulo 5) com `chmod`, tratando cada tipo separadamente:

```
$ find Projetos -type d -exec chmod 755 {} +
$ find Projetos -type f -exec chmod 644 {} +
```

::: atencao Cuidado com chmod -R fora da sua pasta pessoal
Um `chmod -R` aplicado ao lugar errado é um dos acidentes mais destrutivos da administração de sistemas. Executado com `sudo` sobre `/etc`, `/usr` ou, pior, sobre `/`, ele descaracteriza as permissões de milhares de arquivos, cada um com o seu valor correto; o `sudo` deixa de funcionar, serviços param e, em geral, sai mais barato reinstalar o sistema do que consertá-lo. Antes de qualquer `chmod -R`, confira o caminho duas vezes e certifique-se de que ele aponta para uma pasta de dados sua.
:::

## Dono e grupo: `chown` e `chgrp`

### Trocar o dono

O `chown` (*change owner*) altera o dono de um arquivo e, opcionalmente, o grupo. Por segurança, apenas o `root` pode transferir a propriedade de arquivos; por isso o comando quase sempre aparece com `sudo` [@manpages]. As formas de uso:

```
$ sudo chown joao planilha.ods
$ sudo chown joao:financeiro planilha.ods
$ sudo chown :financeiro planilha.ods
$ sudo chown -R joao:joao /home/joao/recuperados
```

Na primeira linha, só o dono muda. Na segunda, mudam dono e grupo, separados por dois-pontos. Na terceira, com o dono omitido, só o grupo muda. Na quarta, a opção `-R` aplica a troca recursivamente. Por que um usuário comum não pode "dar" um arquivo seu a outra pessoa? Entre outras razões, porque isso permitiria burlar limites de espaço em disco e atribuir a terceiros a autoria de arquivos indevidos.

O `chown` é a ferramenta certa em situações como estas: um arquivo criado por engano com `sudo` dentro da sua pasta pessoal ficou pertencendo ao `root`; arquivos restaurados de um *backup* vieram com o dono errado; a pasta de um funcionário que saiu precisa passar para o substituto.

::: exemplo Arquivo do root perdido na pasta pessoal
Maria usou `sudo` sem necessidade para criar um arquivo de anotações e agora não consegue alterá-lo:

```
$ ls -l notas.txt
-rw-r--r-- 1 root root 58 dez  4 11:20 notas.txt
$ echo "nova linha" >> notas.txt
bash: notas.txt: Permissão negada
$ sudo chown maria:maria notas.txt
$ ls -l notas.txt
-rw-r--r-- 1 maria maria 58 dez  4 11:20 notas.txt
```

O diagnóstico está na terceira e na quarta colunas do `ls -l`: o arquivo era do `root`. A correção não é passar a usar `sudo` para editar o arquivo, e sim devolver a propriedade a quem ele pertence de fato.
:::

### Trocar o grupo

O `chgrp` (*change group*) altera apenas o grupo. Ao contrário do `chown`, pode ser usado pelo dono do arquivo sem `sudo`, desde que o dono pertença ao grupo de destino:

```
$ chgrp financeiro orcamento.ods
$ ls -l orcamento.ods
-rw-r--r-- 1 maria financeiro 9120 dez  4 11:30 orcamento.ods
$ chmod 660 orcamento.ods
```

Com as duas últimas linhas, `maria` entregou o arquivo ao grupo `financeiro` e deu ao grupo permissão de leitura e escrita, fechando o acesso aos demais. Trocar o grupo e ajustar a permissão do grupo andam sempre juntos: uma coisa sem a outra não produz efeito.

::: atencao chown -R é tão perigoso quanto chmod -R
Um `sudo chown -R maria /` ou um `sudo chown -R maria:maria /usr`, digitados por engano ou copiados de um fórum, quebram o sistema: programas que dependem de pertencer ao `root`, como o próprio `sudo`, recusam-se a funcionar. Um engano particularmente traiçoeiro é o espaço sobrando: `sudo chown -R maria: /home/maria /` contém dois caminhos, e o segundo é a raiz. Antes de pressionar Enter em um comando recursivo com `sudo`, leia o caminho em voz alta.
:::

## Permissões iniciais e a `umask`

Você já deve ter reparado que os arquivos novos nascem com certas permissões sem que ninguém as tenha definido: documentos com `rw-r--r--`, pastas com `rwxr-xr-x`. De onde vêm esses valores? Da combinação de uma base com um filtro chamado ***umask*** (máscara de criação de arquivos).

Funciona assim. Os programas pedem ao sistema, por convenção, a permissão mais ampla que faz sentido: **666** (`rw-rw-rw-`) para arquivos comuns, pois nada deve nascer executável, e **777** (`rwxrwxrwx`) para diretórios. A `umask` indica quais permissões devem ser **retiradas** desse pedido. Consulte a sua:

```
$ umask
0022
$ umask -S
u=rwx,g=rx,o=rx
```

A máscara 022 (o zero inicial refere-se aos bits especiais, que veremos a seguir) retira nada do dono, retira o 2 (escrita) do grupo e retira o 2 (escrita) dos outros. Portanto:

- arquivos: 666 menos a máscara 022 resulta em **644** (`rw-r--r--`);
- diretórios: 777 menos a máscara 022 resulta em **755** (`rwxr-xr-x`).

A forma `umask -S` mostra o mesmo de maneira direta: as permissões que **sobram** depois do filtro. Em algumas distribuições e configurações, a máscara padrão dos usuários comuns é 002, que preserva a escrita do grupo: arquivos nascem com 664 e diretórios com 775. Isso combina com o esquema de grupo privado da aula anterior: como o grupo primário de cada usuário só tem ele mesmo, liberar a escrita ao grupo não expõe nada [@debian_reference].

A tabela a seguir compara as máscaras mais comuns.

::: tabela titulo=Efeito das máscaras mais comuns nas permissões iniciais | fonte=@bash_manual
| umask | Arquivos novos | Diretórios novos | Perfil |
|---|---|---|---|
| 022 | 644 | 755 | todos leem, só o dono altera |
| 002 | 664 | 775 | o grupo também altera |
| 027 | 640 | 750 | o grupo lê, os outros nada |
| 077 | 600 | 700 | tudo privado |
:::

Um cuidado conceitual: falamos em "menos" para simplificar, mas a operação não é uma subtração aritmética, e sim o desligamento de bits. A máscara só consegue desligar o que estava ligado. Com a máscara 033, por exemplo, um arquivo novo fica com 644, e não com 633: os bits de escrita (2) são desligados e os de execução (1), que a máscara também cita, já estavam desligados na base 666.

Para mudar a máscara da sessão atual, basta informar o novo valor:

```
$ umask 077
$ touch diario.txt
$ mkdir Cofre
$ ls -ld diario.txt Cofre
-rw------- 1 maria maria    0 dez  4 11:45 diario.txt
drwx------ 2 maria maria 4096 dez  4 11:45 Cofre
```

A alteração vale apenas para aquele terminal e para os programas abertos a partir dele; ao fechar, volta-se ao padrão. Para torná-la permanente na sua conta, a linha `umask 077` pode ser acrescentada ao arquivo `~/.profile` ou ao `~/.bashrc` [@bash_manual]. Lembre-se de que a `umask` só age na **criação**: arquivos existentes não mudam, e arquivos copiados ou extraídos de pacotes podem trazer permissões próprias.

::: saiba Por que arquivos nunca nascem executáveis
A base 666 para arquivos é uma medida de segurança deliberada. Se documentos, imagens e arquivos baixados da internet nascessem com permissão de execução, bastaria um clique descuidado para rodar um programa malicioso disfarçado. No Linux, tornar um arquivo executável exige um ato consciente, o `chmod +x`. Desconfie de instruções que mandam dar permissão de execução a arquivos de origem desconhecida.
:::

## Bits especiais: SUID, SGID e *sticky bit*

Além dos nove bits de permissão, existem três bits especiais, que modificam o comportamento de programas e diretórios. Eles explicam três "mistérios" do sistema: como um usuário comum consegue trocar a própria senha, se o `/etc/shadow` só pode ser alterado pelo `root`; como fazer os arquivos de uma pasta de equipe pertencerem automaticamente ao grupo certo; e por que, no `/tmp`, onde todos podem escrever, ninguém consegue apagar os arquivos dos outros.

### SUID: executar com a identidade do dono

Normalmente, um programa roda com a identidade de quem o executou. Quando o bit **SUID** (*set user ID*) está ligado em um arquivo executável, o programa roda com a identidade **do dono do arquivo**. O exemplo clássico é o comando `passwd`:

```
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 118168 abr  7  2025 /usr/bin/passwd
```

Repare no `s` no lugar do `x` do dono. O arquivo pertence ao `root` e tem SUID; logo, quando `maria` executa `passwd`, o programa roda como `root` e consegue gravar no `/etc/shadow`. O programa, por sua vez, foi escrito com extremo cuidado para permitir apenas uma coisa: que cada pessoa troque a própria senha. O `sudo` e o `su` usam o mesmo mecanismo [@nemeth2018].

O SUID é poderoso e, por isso mesmo, delicado: uma falha em um programa SUID de `root` pode entregar o controle da máquina. As distribuições mantêm pouquíssimos programas com esse bit, todos auditados. Como iniciante, a regra é simples: **não ligue SUID em nada**. Saiba reconhecê-lo, e desconfie de qualquer tutorial que mande executar `chmod u+s` ou `chmod 4755` em um programa. Em *scripts* de *shell*, aliás, o Linux ignora esse bit.

### SGID: herança de grupo em diretórios

O bit **SGID** (*set group ID*) tem dois usos. Em arquivos executáveis, funciona como o SUID, mas para o grupo: o programa roda com o grupo do arquivo. O uso mais importante no dia a dia, porém, é em **diretórios**: em um diretório com SGID, todo arquivo ou subdiretório criado **herda o grupo do diretório**, em vez de receber o grupo primário de quem o criou; os subdiretórios novos também nascem com SGID, propagando o comportamento.

```
$ ls -ld /srv/financeiro
drwxrws--- 2 root financeiro 4096 dez  4 12:00 /srv/financeiro
```

O `s` aparece no lugar do `x` do grupo. Esse é o segredo das pastas compartilhadas, como veremos no exemplo resolvido da próxima seção.

### *Sticky bit*: cada um apaga só o que é seu

Vimos que, em um diretório com permissão de escrita, qualquer pessoa pode apagar qualquer arquivo, pois apagar é alterar a lista do diretório. Em diretórios de uso coletivo, isso seria um convite ao caos. O ***sticky bit*** resolve: em um diretório com esse bit, um arquivo só pode ser apagado ou renomeado **pelo dono do arquivo, pelo dono do diretório ou pelo `root`**. O exemplo clássico é o `/tmp`:

```
$ ls -ld /tmp
drwxrwxrwt 18 root root 4096 dez  4 09:55 /tmp
```

O `t` no lugar do `x` de outros indica o *sticky bit*. Todos os usuários e programas podem criar arquivos temporários ali, mas cada um só remove os seus [@nemeth2007].

### Como ligar e como reconhecer

Na notação octal, os bits especiais ocupam um quarto algarismo, à esquerda: SUID vale 4, SGID vale 2 e *sticky* vale 1. Na simbólica, usam-se `u+s`, `g+s` e `+t`.

::: quadro titulo=Bits especiais de permissão | fonte=@nemeth2018
| Bit | Octal | Simbólico | No `ls -l` | Efeito principal |
|---|---|---|---|---|
| SUID | 4000 | `u+s` | `s` no trio do dono | programa roda como o dono do arquivo |
| SGID | 2000 | `g+s` | `s` no trio do grupo | diretório transmite o grupo aos itens novos |
| *Sticky* | 1000 | `+t` | `t` no trio de outros | no diretório, só o dono apaga o seu arquivo |
:::

```
$ sudo chmod 2770 /srv/financeiro
$ sudo chmod g+s /srv/projetos
$ sudo chmod 1777 /srv/publico
```

Um detalhe de leitura: se a letra aparecer **maiúscula** (`S` ou `T`), o bit especial está ligado, mas o `x` correspondente não está. Em geral é sinal de configuração incompleta: um diretório `drwxrwS---` tem SGID, mas o grupo não consegue entrar nele.

## Pasta compartilhada de grupo: exemplo resolvido

Vamos reunir tudo em um problema real. No escritório, Maria, João e Ana precisam trabalhar nos mesmos arquivos do setor financeiro. Requisitos: os três criam e editam arquivos na pasta; qualquer arquivo criado por um deve poder ser editado pelos outros dois; quem não é do setor não deve sequer ver o conteúdo.

### A tentativa ingênua e por que ela falha

A primeira ideia costuma ser criar a pasta, entregá-la ao grupo e dar permissão de escrita ao grupo:

```
$ sudo mkdir /srv/financeiro
$ sudo chgrp financeiro /srv/financeiro
$ sudo chmod 770 /srv/financeiro
```

Parece suficiente, mas veja o que acontece quando João cria uma planilha:

```
$ ls -l /srv/financeiro
-rw-r--r-- 1 joao joao 8200 dez  4 14:00 caixa-dezembro.ods
```

O arquivo nasceu com o grupo `joao`, o grupo primário de quem o criou, e não com o grupo `financeiro`. Para o arquivo, Maria e Ana caem na categoria "outros" e só conseguem ler. Elas até poderiam apagá-lo (a pasta permite), mas não editá-lo. A cada arquivo novo, alguém teria de corrigir grupo e permissões à mão.

### A solução com SGID

O SGID no diretório resolve a primeira metade do problema, a do grupo:

```
$ sudo chmod 2770 /srv/financeiro
$ ls -ld /srv/financeiro
drwxrws--- 2 root financeiro 4096 dez  4 14:10 /srv/financeiro
```

Agora todo item criado ali herda o grupo `financeiro`. Falta a segunda metade: a permissão de escrita para o grupo nos arquivos novos, que depende da `umask` de quem cria. Com a máscara 002, o arquivo nasce com 664 e o problema está resolvido; com a máscara 022, nasce com 644, e o grupo só lê. Há três saídas: adotar a máscara 002 para os usuários do setor (o que é seguro justamente por causa dos grupos privados de usuário); usar ACLs padrão no diretório, que situaremos na próxima seção; ou ajustar ocasionalmente as permissões com `chmod -R g+rwX`. Com a máscara 002 configurada, o teste fica assim:

```
$ umask
0002
$ touch /srv/financeiro/contas-a-pagar.ods
$ mkdir /srv/financeiro/2026
$ ls -l /srv/financeiro
drwxrwsr-x 2 joao financeiro 4096 dez  4 14:20 2026
-rw-rw-r-- 1 joao financeiro    0 dez  4 14:20 contas-a-pagar.ods
```

Os dois itens pertencem ao grupo `financeiro`, o grupo pode escrever, e a subpasta `2026` já nasceu com o seu próprio SGID. As permissões de "outros" nos itens internos (`r-x` e `r--`) não preocupam: como a pasta principal é 2770, ninguém de fora consegue atravessá-la.

A figura a seguir resume o roteiro completo, que você pode guardar como receita.

::: figura tipo=fluxo | titulo=Roteiro para criar uma pasta compartilhada de grupo
Criar o grupo: sudo addgroup financeiro e incluir os integrantes com adduser usuário grupo
Criar a pasta: sudo mkdir /srv/financeiro, em um local fora dos diretórios pessoais
Entregar ao grupo: sudo chgrp financeiro /srv/financeiro
Permissões com SGID: sudo chmod 2770 /srv/financeiro
Escrita do grupo nos arquivos novos: umask 002 para os integrantes ou ACL padrão no diretório
Testar: cada integrante faz novo login, cria um arquivo e edita o arquivo de um colega
:::

Por que `/srv` e não a pasta pessoal de alguém? Porque, para chegar a `/home/maria/financeiro`, os colegas precisariam de permissão para atravessar `/home/maria`, o que abriria uma fresta na privacidade da dona da pasta. O padrão de hierarquia de diretórios reserva o `/srv` para dados servidos pelo sistema, e áreas compartilhadas costumam ficar ali ou em um diretório criado para esse fim [@fhs2015].

Se a equipe quiser impedir que um colega apague por engano o arquivo de outro, pode somar o *sticky bit*: `sudo chmod 3770 /srv/financeiro` liga SGID (2) e *sticky* (1) ao mesmo tempo. Todos continuam editando os arquivos de todos, mas cada um só remove os próprios.

### ACLs: quando dono, grupo e outros não bastam

O modelo tradicional tem um limite claro: um dono e um grupo por arquivo. E se a pasta do financeiro precisar ser lida, somente lida, pela auditora Carla, que não é do grupo? Criar um grupo novo para cada combinação de pessoas logo se torna impraticável. Para esses casos existem as **ACLs** (*access control lists*, listas de controle de acesso), que permitem acrescentar ao arquivo permissões para usuários e grupos específicos, além do trio tradicional [@hertzog2022].

Os comandos são `getfacl`, para consultar, e `setfacl`, para alterar. Em muitas instalações eles já estão presentes; se não estiverem, fazem parte do pacote `acl` (a instalação de pacotes é assunto do Módulo 7). Um exemplo:

```
$ sudo setfacl -m u:carla:rx /srv/financeiro
$ getfacl /srv/financeiro
# file: srv/financeiro
# owner: root
# group: financeiro
# flags: -s-
user::rwx
user:carla:r-x
group::rwx
mask::rwx
other::---
$ ls -ld /srv/financeiro
drwxrws---+ 2 root financeiro 4096 dez  4 14:10 /srv/financeiro
```

A opção `-m` (*modify*) acrescentou uma entrada: a usuária `carla` com leitura e travessia. Na saída do `getfacl`, as linhas `user::`, `group::` e `other::` são as permissões tradicionais, e `user:carla:r-x` é a entrada extra. Repare no sinal de mais no fim da primeira coluna do `ls -l`: ele avisa que o item tem ACL e que os nove caracteres não contam a história toda. Para remover a entrada, usa-se `setfacl -x u:carla /srv/financeiro`; para remover todas, `setfacl -b`.

As ACLs também resolvem a segunda metade do problema da pasta compartilhada. Uma **ACL padrão** (*default*), definida em um diretório, é herdada pelos itens criados dentro dele, independentemente da `umask` de cada pessoa:

```
$ sudo setfacl -d -m g:financeiro:rwX /srv/financeiro
```

Neste curso, a intenção é que você saiba que as ACLs existem, reconheça o sinal de mais no `ls -l` e saiba consultar uma ACL com `getfacl`. A regra de bom senso é usar primeiro o modelo tradicional, que é mais simples de conferir, e recorrer às ACLs apenas quando ele de fato não der conta.

::: saiba Pendrives e HDs externos não guardam permissões do Linux
Sistemas de arquivos criados para outros sistemas operacionais, como os das famílias FAT e NTFS, comuns em *pendrives* e HDs externos, não armazenam dono, grupo e permissões no formato do Linux. Ao montar um dispositivo desses, o sistema aplica um conjunto fixo de permissões a todos os arquivos, e comandos como `chmod` e `chown` não produzem efeito duradouro. Se você copiar seus arquivos para um *pendrive* assim e trazê-los de volta, as permissões originais terão se perdido. Na próxima aula veremos como o `tar` contorna essa limitação ao guardar as permissões dentro do próprio pacote.
:::

## Erros perigosos e diagnóstico de "Permissão negada"

### O mito do `chmod 777`

Em fóruns e tutoriais apressados, a resposta padrão para qualquer problema de permissão é `chmod 777` ou, pior, `chmod -R 777`. O comando "funciona" pelo mesmo motivo que arrancar a porta resolve o problema da chave perdida: 777 significa que **qualquer usuário e qualquer programa** do sistema podem ler, alterar, apagar e executar aquilo. As consequências:

- qualquer conta, inclusive contas de serviço comprometidas por um ataque, pode alterar ou apagar os seus dados;
- qualquer arquivo pode ser substituído por uma versão maliciosa e, como tudo está marcado como executável, pode ser executado;
- alguns programas simplesmente se recusam a funcionar quando encontram arquivos sensíveis com permissões abertas demais. É o caso do cliente de SSH com as chaves privadas e do próprio `sudo` com os seus arquivos de configuração.

O 777 raramente é necessário. Quando alguém o recomenda, o problema real quase sempre é um dono errado (corrige-se com `chown`), um grupo errado (corrige-se com `chgrp`) ou um usuário que deveria estar em um grupo (corrige-se com `adduser usuário grupo`). A pergunta a fazer é: "**quem** precisa de **qual** acesso?", e conceder exatamente isso [@negus2020].

O mesmo vale para o oposto. Fechar demais também causa problemas: um `chmod 600` em um diretório tira o `x` do próprio dono, que não consegue mais entrar nele; um `chmod -R 000` em uma pasta parece tê-la destruído, embora baste devolver as permissões.

### Um método para o diagnóstico

Diante de "Permissão negada", resista ao impulso do `sudo` e siga um roteiro. Quatro perguntas, nesta ordem, resolvem a grande maioria dos casos [@shotts2019]:

1. **Quem sou eu?** Confira com `id` o usuário e os grupos da sessão atual. Lembre-se de que um grupo recém-atribuído só vale após novo login.
2. **O que estou tentando fazer?** Ler, alterar, executar, criar, apagar? Cada operação exige uma permissão diferente, e criar ou apagar dependem do diretório, não do arquivo.
3. **De quem é o item e quais são as permissões?** Use `ls -l` para o arquivo e `ls -ld` para o diretório. Em qual categoria você se encaixa: dono, grupo ou outros?
4. **O caminho todo permite a passagem?** Verifique o `x` em cada diretório do caminho.

Para a quarta pergunta existe uma ferramenta excelente, o `namei`, que mostra as permissões de cada componente de um caminho:

```
$ namei -l /srv/financeiro/2026/caixa.ods
f: /srv/financeiro/2026/caixa.ods
drwxr-xr-x root root       /
drwxr-xr-x root root       srv
drwxrws--- root financeiro financeiro
drwxrwsr-x joao financeiro 2026
-rw-rw-r-- joao financeiro caixa.ods
```

Lendo de cima para baixo, vê-se de imediato onde está a barreira para quem não é do grupo: o diretório `financeiro`, que não concede nada a outros.

O quadro a seguir relaciona sintomas comuns, causas prováveis e correções.

::: quadro titulo=Diagnóstico de problemas comuns de permissão | fonte=@shotts2019
| Sintoma | Causa provável | Correção |
|---|---|---|
| Script não executa | arquivo sem `x` | `chmod u+x arquivo` |
| Não consigo salvar na minha pasta | arquivo criado com sudo, pertence ao root | `sudo chown usuário:grupo arquivo` |
| Entrei no grupo e nada mudou | sessão antiga, sem o novo grupo | encerrar a sessão e entrar de novo |
| `cd` falha em pasta legível | diretório sem `x` | `chmod u+x pasta` ou `g+x` |
| Não consigo criar arquivo na pasta | diretório sem `w` para você | ajustar grupo e permissão da pasta |
| chmod não surte efeito no pendrive | sistema de arquivos sem permissões Unix | usar pacote tar ou outro formato de disco |
:::

Há ainda causas menos frequentes, que convém conhecer de nome: um sistema de arquivos montado em modo somente leitura ou com execução desativada, e mecanismos adicionais de segurança, como o AppArmor, presente no Ubuntu e no Debian, que podem restringir um programa específico mesmo quando as permissões tradicionais liberam o acesso. Se as quatro perguntas não explicarem o problema, é nessa direção que a investigação deve seguir.

::: atencao Quando o sudo é a resposta, e quando não é
Use `sudo` quando a tarefa é administrativa por natureza: alterar arquivos em `/etc`, instalar programas, gerenciar contas. Não use `sudo` para contornar um problema de permissão nos **seus dados**: você estará tratando o sintoma e criando arquivos do `root` no meio das suas pastas, o que gera novos erros adiante. E jamais execute como `root` um comando que você não compreende só porque "com `sudo` funcionou".
:::

## Atividades de aprendizagem

### Atividade prática

**Cenário.** Você vai montar um laboratório de permissões na sua pasta pessoal e, depois, a pasta compartilhada do escritório fictício Contábil Aurora. Use, de preferência, uma máquina virtual. Tempo estimado: 1 hora e 30 minutos. Registre as saídas pedidas em um arquivo de anotações.

**Passo 1. Preparação.** Crie a pasta de trabalho e alguns arquivos.

```
$ mkdir -p ~/lab-permissoes/publico ~/lab-permissoes/privado
$ cd ~/lab-permissoes
$ echo "Aviso geral do escritório" > publico/aviso.txt
$ echo "Anotações pessoais" > privado/diario.txt
$ echo 'echo "Script funcionando"' > ola.sh
$ ls -lR
$ umask
```

Anote as permissões iniciais de arquivos e diretórios e o valor da sua `umask`. Verifique se os valores batem com a regra da base 666 e 777.

**Passo 2. Leitura.** Para cada item, escreva por extenso o que o dono, o grupo e os outros podem fazer. Depois confira a forma octal com `stat -c "%a %A %n" *`.

**Passo 3. Notação simbólica.** Torne o *script* executável apenas para você, execute-o e, em seguida, feche a pasta `privado` para o grupo e os outros.

```
$ ./ola.sh
$ chmod u+x ola.sh
$ ./ola.sh
$ chmod go-rwx privado
$ ls -ld privado
```

**Passo 4. Notação octal.** Sem usar a notação simbólica, deixe `publico/aviso.txt` legível por todos e alterável só por você; `privado/diario.txt` acessível só por você; e `ola.sh` executável por você e pelo grupo, sem acesso para outros. Escreva os três comandos antes de executá-los e confira com `ls -l`.

**Passo 5. Diretórios e o `x`.** Faça os experimentos abaixo e explique cada resultado.

```
$ chmod u-x privado
$ ls privado
$ cat privado/diario.txt
$ cd privado
$ chmod u+x privado
$ chmod u-w publico
$ touch publico/novo.txt
$ rm publico/aviso.txt
$ chmod u+w publico
```

**Passo 6. A `umask` em ação.** Mude a máscara para 077, crie um arquivo e uma pasta, confira as permissões e volte ao valor original anotado no Passo 1.

```
$ umask 077
$ touch secreto.txt
$ mkdir cofre
$ ls -ld secreto.txt cofre
$ umask 022
```

**Passo 7. Bits especiais na natureza.** Observe os exemplos do próprio sistema e liste outros programas com SUID.

```
$ ls -l /usr/bin/passwd /usr/bin/sudo
$ ls -ld /tmp
$ find /usr/bin -perm -4000 -ls
```

**Passo 8. Pasta compartilhada.** Crie os usuários de teste `joao` e `ana` e o grupo `contabil` (como na aula anterior), inclua os três no grupo e monte a pasta.

```
$ sudo addgroup contabil
$ sudo adduser joao contabil
$ sudo adduser ana contabil
$ sudo adduser $USER contabil
$ sudo mkdir /srv/contabil
$ sudo chgrp contabil /srv/contabil
$ sudo chmod 2770 /srv/contabil
$ ls -ld /srv/contabil
```

Abra uma sessão como `joao` (`su - joao`), execute `umask 002`, crie um arquivo em `/srv/contabil` e saia. Faça o mesmo como `ana` e tente acrescentar uma linha ao arquivo de `joao`. Verifique com `ls -l` o grupo dos arquivos. Repita o teste sem o `umask 002` e observe a diferença.

**Passo 9. Diagnóstico.** Use `namei -l` para analisar o caminho de um dos arquivos criados e identifique o que impediria um usuário de fora do grupo de lê-lo.

**Passo 10. Limpeza.** Remova a pasta `/srv/contabil`, os usuários de teste, o grupo e a pasta `~/lab-permissoes`.

**Produto da atividade.** Um relatório com as respostas dos Passos 2, 4 e 5 e uma explicação, em um parágrafo, do papel do SGID e da `umask` observado no Passo 8.

### Exercícios de fixação

**Questão 1.** Qual é a notação octal correspondente a `rwxr-x---`?
a) 640
b) 740
c) 750
d) 754
e) 770

**Questão 2.** Explique a diferença entre o significado das permissões `r`, `w` e `x` em um arquivo comum e em um diretório.

**Questão 3.** Um arquivo tem permissões `-r--r--r--` e está em um diretório com permissões `drwxrwxr-x`, pertencente ao usuário `joao` e ao grupo `equipe`. A usuária `ana`, do grupo `equipe`, consegue apagar o arquivo? Justifique.

**Questão 4.** Com a `umask` 027, quais serão as permissões de um arquivo comum e de um diretório recém-criados?
a) Arquivo 640 e diretório 750.
b) Arquivo 750 e diretório 750.
c) Arquivo 027 e diretório 027.
d) Arquivo 644 e diretório 755.
e) Arquivo 660 e diretório 770.

**Questão 5.** O que indicam, respectivamente, o `s` em `-rwsr-xr-x` (arquivo `/usr/bin/passwd`) e o `t` em `drwxrwxrwt` (diretório `/tmp`)? Por que cada um desses bits é necessário nesses dois casos?

**Questão 6.** Escreva os comandos necessários para criar a pasta `/srv/projetos`, de uso exclusivo do grupo `projetos`, de forma que os arquivos criados nela herdem o grupo da pasta.

**Questão 7.** Um colega sugere executar `sudo chmod -R 777 /var/www` para resolver um erro de permissão em um sítio em desenvolvimento. Apresente dois riscos dessa solução e descreva um caminho mais adequado para investigar o problema.

**Questão 8.** Qual comando aplica, recursivamente, permissão de leitura e escrita ao dono e somente leitura aos demais, mantendo a permissão de execução apenas nos diretórios (e em arquivos que já a possuam)?
a) `chmod -R 644 pasta`
b) `chmod -R 755 pasta`
c) `chmod -R u=rwx,go=rx pasta`
d) `chmod -R u=rwX,go=rX pasta`
e) `chmod -R a+x pasta`

### Pesquisa complementar orientada

1. No manual do GNU Coreutils, leia a parte dedicada aos modos de arquivo (*file permissions*), incluindo a explicação sobre a notação simbólica e os bits especiais. Produza um resumo de uma página com cinco exemplos de `chmod` simbólico que não foram mostrados nesta aula, explicando o efeito de cada um.
2. Consulte as páginas de manual `chmod(1)`, `chown(1)` e `umask(2)` ou a ajuda interna do Bash (`help umask`). Explique, em um parágrafo, a relação entre a `umask` e as permissões pedidas pelos programas ao criar arquivos.
3. No Manual do Administrador Debian (*The Debian Administrator's Handbook*), localize a seção sobre gerenciamento de direitos. Monte um quadro comparando o modelo tradicional de permissões com as ACLs: o que cada um permite, quando usar e quais comandos empregar.

## Resumo da aula

Cada arquivo do Linux tem um dono, um grupo e nove bits de permissão, que definem o que o dono, o grupo e os outros podem fazer: ler (`r`), escrever (`w`) e executar (`x`). O sistema aplica somente a categoria em que o usuário se encaixa primeiro, e o `root` passa por cima das verificações. Em diretórios, as letras mudam de sentido: `r` lista os nomes, `w` cria e apaga itens e `x` permite atravessar. Por isso, apagar um arquivo depende do diretório, e todo o caminho até um arquivo precisa conceder passagem.

O `chmod` altera as permissões, com letras (notação simbólica) ou números (notação octal, em que leitura vale 4, escrita 2 e execução 1). O `chown` e o `chgrp` trocam o dono e o grupo. A `umask` determina as permissões com que os itens nascem. Os bits especiais completam o quadro: o SUID faz um programa rodar com a identidade do dono, o SGID faz um diretório transmitir o seu grupo aos itens novos e o *sticky bit* impede que usuários apaguem arquivos alheios em diretórios coletivos.

Pontos-chave:

- A primeira coluna do `ls -l` traz o tipo e três trios `rwx`: dono, grupo e outros.
- Valores octais mais comuns: 644 e 600 para arquivos; 755, 750 e 700 para diretórios.
- A notação simbólica com `+` e `-` muda só o que foi citado; a octal redefine tudo.
- Em operações recursivas, use o `X` maiúsculo para dar execução apenas aos diretórios.
- Só o `root` transfere a propriedade de arquivos (`chown`); o dono pode trocar o grupo para um grupo seu (`chgrp`).
- Com a `umask` 022, arquivos nascem 644 e diretórios 755; com 002, 664 e 775.
- Pasta de equipe: grupo próprio, `chmod 2770` (SGID) e escrita para o grupo nos arquivos novos.
- ACLs (`getfacl`, `setfacl`) estendem o modelo quando um dono e um grupo não bastam.
- Diante de "Permissão negada", investigue: quem sou eu, o que quero fazer, de quem é o item e se o caminho permite. `chmod 777` não é solução.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Pessoas e instituições citadas não existem.*

**Contexto.** A Escola Estadual Professora Dalva Moreira, em uma cidade do interior de Minas Gerais, tem na secretaria um computador com Ubuntu que funciona como servidor de arquivos da equipe administrativa. Quatro pessoas o utilizam: a diretora Helena, as secretárias Rosângela e Patrícia e o professor Márcio, que, por gostar de informática, acabou assumindo a manutenção da máquina. Na pasta `/dados/secretaria` ficam as fichas de matrícula, os históricos escolares e as planilhas de notas.

**Problema.** Há meses a equipe convive com um incômodo: cada vez que Rosângela cria uma planilha, Patrícia não consegue alterá-la, e vice-versa. As duas se acostumaram a salvar cópias com nomes como `notas-9A-patricia-final-2.ods`, e ninguém mais sabe qual é a versão válida de cada documento. Um dia, pressionado pelo fechamento do bimestre, Márcio procurou uma solução rápida em um fórum e executou `sudo chmod -R 777 /dados`. O problema desapareceu na hora.

Três semanas depois, surgiram os efeitos. Um estagiário que usava o computador com uma conta própria, criada para digitar o inventário da biblioteca, abriu por curiosidade a pasta da secretaria e comentou com colegas as notas de uma turma. Além disso, uma subpasta inteira de históricos sumiu; ninguém sabia quem a tinha apagado, pois qualquer conta podia fazê-lo. A diretora, ao perceber que dados pessoais de alunos, muitos deles crianças e adolescentes, tinham ficado expostos a quem não precisava vê-los, convocou uma reunião.

**Análise.** Márcio reconheceu o erro e resolveu estudar o assunto antes de mexer de novo. Reconstruiu a história com o `ls -l`. No início, a pasta pertencia a Rosângela, com permissões 755, e cada arquivo nascia com o grupo primário de quem o criava e permissões 644: por isso uma secretária não conseguia editar o arquivo da outra. O problema nunca foi "falta de permissão para todos", e sim a falta de um grupo comum e de uma pasta preparada para a colaboração. O 777 resolveu o sintoma abrindo a pasta para o sistema inteiro, o que incluiu o estagiário e qualquer programa em execução na máquina.

O plano de correção teve cinco passos. Primeiro, restaurar a subpasta apagada a partir da última cópia de segurança, o que revelou outro problema: a cópia mais recente tinha dois meses. Segundo, criar o grupo `secretaria`, com Helena, Rosângela e Patrícia. Terceiro, entregar a pasta ao grupo e aplicar o SGID com `chmod 2770`, de modo que tudo o que for criado ali pertença ao grupo e que usuários de fora não entrem. Quarto, normalizar o conteúdo existente com um `chown -R` restrito à pasta, para acertar o grupo, e com `chmod -R u=rwX,g=rwX,o=` para desfazer o 777 sem deixar documentos marcados como executáveis. Quinto, garantir a escrita do grupo nos arquivos novos, o que Márcio fez definindo uma ACL padrão no diretório.

Para os históricos, que não devem ser alterados depois de emitidos, a equipe criou uma subpasta em que só a diretora tem escrita, e as secretárias, apenas leitura. O estagiário continuou com a sua conta, fora do grupo, e passou a trabalhar em uma pasta própria da biblioteca. Por fim, a diretora pediu que o procedimento ficasse registrado em um caderno da secretaria, com os comandos usados e a lista de quem pertence a cada grupo, para que a escola não dependa da memória de uma única pessoa.

**Questões para reflexão**

1. Explique por que, na situação inicial, uma secretária conseguia ler, mas não alterar, os arquivos da outra. Que informações do `ls -l` confirmariam esse diagnóstico?
2. O comando `chmod -R 777 /dados` "resolveu" o problema. Liste todos os efeitos indesejados que ele produziu e relacione cada um com o significado dos bits que foram ligados.
3. Por que Márcio usou `X` maiúsculo ao normalizar as permissões? O que teria acontecido se usasse `chmod -R 660`?
4. Que relação existe entre o controle de acesso por grupos e os deveres de quem guarda dados pessoais de alunos? Quem, na escola, realmente precisa de acesso a cada tipo de documento?
5. Proponha uma organização de grupos e pastas para o caso de a escola contratar uma coordenadora pedagógica, que precisa ler as planilhas de notas, mas não as fichas de matrícula.
