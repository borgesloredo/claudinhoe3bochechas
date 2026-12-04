# Usuários e grupos

## Objetivos de aprendizagem

- Explicar por que o Linux é um sistema multiusuário e qual é o papel das contas de usuário, das contas de sistema e do superusuário `root`.
- Identificar usuários e grupos por meio de UID e GID, usando os comandos `id`, `whoami`, `groups`, `who` e `w`.
- Ler e interpretar os campos dos arquivos `/etc/passwd`, `/etc/shadow` e `/etc/group`.
- Diferenciar `sudo` de `su` e aplicar o princípio do privilégio mínimo no uso cotidiano do sistema.
- Criar, alterar e remover contas e grupos com `adduser`, `passwd`, `usermod`, `deluser`, `addgroup` e `gpasswd`.
- Adotar uma política básica de senhas e situar o papel do arquivo `sudoers` e do comando `visudo`.

## Introdução

No Módulo 5 você aprendeu a caminhar pela árvore de diretórios, a criar, copiar, mover e apagar arquivos e a buscar ajuda no próprio sistema. Em vários momentos, porém, alguma coisa ficou no ar: por que o `ls -l` mostra dois nomes ao lado de cada arquivo? Por que alguns comandos só funcionam quando escrevemos `sudo` na frente? Por que a sua pasta fica em `/home/maria` e não simplesmente em `/home`? Todas essas perguntas têm a mesma resposta: o Linux foi pensado, desde a origem, para ser usado por muitas pessoas ao mesmo tempo, e tudo o que acontece nele acontece **em nome de alguém**.

Este módulo trata exatamente disso. Nesta primeira aula vamos conhecer os "alguéns" do sistema: os usuários e os grupos. Na próxima, veremos como o Linux usa essas identidades para decidir quem pode ler, alterar ou executar cada arquivo. Uma coisa depende da outra: não dá para entender permissões sem antes entender quem são os donos.

Talvez você pense: "mas eu sou a única pessoa que usa este computador; para que me preocupar com usuários?". Há três boas razões. A primeira é que, mesmo em um notebook pessoal, existem dezenas de contas que você nunca criou, usadas pelos próprios programas do sistema; conhecê-las evita sustos. A segunda é que computadores compartilhados são a regra em casas, escolas, telecentros, pequenos escritórios e lan houses do Brasil, e separar bem as contas é a maneira mais simples de proteger a privacidade e o trabalho de cada pessoa. A terceira é que toda a segurança do Linux se apoia na diferença entre o usuário comum e o administrador, e quem entende essa diferença comete muito menos erros graves.

Ao final da aula você terá montado, na prática, o cenário de um computador de escritório usado por várias pessoas, cada uma com a sua conta, os seus grupos e o seu nível de acesso. Tenha o terminal aberto ao lado da apostila: como sempre, este é um conteúdo para ser digitado, e não apenas lido.

## Linux, um sistema multiusuário

### De onde vem essa característica

O Linux herdou do Unix o desenho de sistema **multiusuário**: várias pessoas podem ter contas no mesmo computador e, inclusive, usá-lo ao mesmo tempo, cada uma com os seus arquivos, as suas preferências e os seus programas em execução. Quando o Unix surgiu, computadores eram máquinas caras, instaladas em universidades e empresas, e dezenas de pessoas se conectavam a uma única máquina por meio de terminais. O sistema operacional precisava, portanto, impedir que o trabalho de uma pessoa atrapalhasse o de outra, e que um estudante curioso apagasse os arquivos do professor [@tanenbaum2016].

Essa necessidade moldou o sistema de ponta a ponta. Todo arquivo tem um dono. Todo programa em execução (todo processo, como veremos no Módulo 8) roda em nome de um usuário. Toda tentativa de abrir, alterar ou executar alguma coisa passa por uma verificação: "este usuário pode fazer isto com este arquivo?". A proteção entre usuários é uma das funções centrais de qualquer sistema operacional moderno, e o modelo de usuários e grupos é a forma como a família Unix resolve o problema [@silberschatz2015].

Hoje o computador costuma ser pessoal, mas o desenho continua valioso. Um servidor que hospeda o site de uma prefeitura, por exemplo, executa o servidor web com uma conta, o banco de dados com outra e as tarefas de manutenção com uma terceira. Se alguém conseguir explorar uma falha no servidor web, terá em mãos apenas os poderes daquela conta limitada, e não o controle da máquina inteira. O mesmo raciocínio protege o seu notebook: o navegador em que você abre páginas desconhecidas roda com a sua conta comum, que não tem permissão para alterar os arquivos do sistema.

### Os três tipos de conta

Em um sistema Linux convivem três categorias de conta, e é importante saber reconhecê-las:

- **O superusuário, `root`**. É a conta de administração, com poder para fazer qualquer coisa: ler e apagar qualquer arquivo, instalar e remover programas, criar e excluir outras contas, formatar discos. Para o `root`, as verificações de permissão simplesmente não se aplicam.
- **As contas de sistema**. São contas criadas pela distribuição e pelos pacotes instalados para executar serviços: o sistema de impressão, o serviço de sincronização de horário, o servidor web. Não pertencem a pessoas, não têm senha utilizável e, em geral, nem permitem login.
- **As contas de usuários comuns**. São as contas das pessoas: `maria`, `joao`, `ana`. Cada uma tem senha, diretório pessoal dentro de `/home` e poderes limitados aos próprios arquivos.

A figura a seguir resume as três categorias e o que distingue cada uma.

::: figura tipo=comparativo | titulo=Os três tipos de conta em um sistema Linux
Superusuário (root) | UID 0; poder total sobre o sistema; diretório pessoal em /root; usado só para administrar
Contas de sistema | UID baixo, em geral abaixo de 1000; executam serviços; sem login interativo; criadas pelos pacotes
Usuários comuns | UID a partir de 1000 no Debian e no Ubuntu; pertencem a pessoas; diretório em /home; poderes limitados
:::

### Privilégio mínimo: a regra de ouro

Se o `root` pode tudo, por que não usar sempre o `root` e acabar com as mensagens de "Permissão negada"? Porque um poder sem limites também não tem rede de proteção. Com a conta `root`, um comando digitado errado apaga o sistema inteiro sem pedir confirmação; um programa malicioso executado por engano ganha o controle total da máquina; e nenhuma barreira separa uma distração de um desastre.

Daí vem o **princípio do privilégio mínimo**: cada pessoa e cada programa devem ter apenas as permissões necessárias para a tarefa que estão executando, e nada além disso. No dia a dia, isso se traduz em uma prática simples: você trabalha o tempo todo com a sua conta comum e só assume poderes de administrador no instante em que precisa deles, para um comando específico, voltando a ser usuário comum logo em seguida. Os manuais de administração tratam esse hábito como a base de todo o resto da segurança do sistema [@nemeth2018].

::: atencao Não trabalhe logado como root
Entrar no ambiente gráfico como `root`, ou abrir um terminal de `root` e deixá-lo aberto o dia inteiro "para facilitar", elimina a principal proteção do sistema. Navegar na internet, abrir anexos de e-mail e testar programas baixados com poderes de administrador é o equivalente digital de deixar a chave de casa na porta, do lado de fora. Use a conta comum para tudo e eleve o privilégio apenas comando a comando.
:::

## Identidade no sistema: UID, GID e os comandos de consulta

### Nomes para as pessoas, números para o kernel

Você se identifica no sistema por um nome, como `maria`. O kernel, porém, não trabalha com nomes: internamente, cada usuário é um número inteiro, o **UID** (*user identifier*, identificador de usuário), e cada grupo é outro número, o **GID** (*group identifier*, identificador de grupo). O nome é apenas uma etiqueta amigável, traduzida para o número com a ajuda dos arquivos que estudaremos na próxima seção [@ward2021].

Esse detalhe explica alguns comportamentos curiosos. Quando você conecta um HD externo formatado em um sistema de arquivos do Linux e que foi gravado em outro computador, o `ls -l` pode mostrar como dono dos arquivos um número, ou o nome de outra pessoa. É que o disco guarda apenas o UID; se no outro computador o UID 1001 era de `carlos` e, no seu, o 1001 é de `joao`, o sistema mostrará `joao`. Se não existir ninguém com aquele número, mostrará o número puro.

As faixas de numeração seguem convenções. O UID 0 é sempre do `root`: é o número zero, e não o nome, que dá os superpoderes. No Debian e no Ubuntu, os UIDs de 1 a 999 são reservados às contas de sistema, e as contas de pessoas começam em 1000; por isso a primeira conta criada na instalação quase sempre tem o UID 1000 [@debian_reference]. Outras famílias de distribuições adotam faixas parecidas, definidas no arquivo `/etc/login.defs`.

### Grupos: primário e suplementares

Um **grupo** é um conjunto de usuários. Serve para conceder a várias pessoas, de uma só vez, o mesmo acesso a arquivos e recursos: o grupo `financeiro` pode ler a pasta de planilhas do setor; o grupo `lpadmin` pode gerenciar impressoras; o grupo `sudo` pode administrar o sistema.

Todo usuário tem exatamente um **grupo primário** e pode participar de vários **grupos suplementares** (ou secundários). O grupo primário é aquele que fica associado, por padrão, aos arquivos que o usuário cria. No Debian e no Ubuntu vigora o esquema de **grupo privado de usuário**: ao criar a conta `maria`, o sistema cria também um grupo chamado `maria`, do qual ela é a única integrante, e faz dele o seu grupo primário [@hertzog2022]. Parece redundante, mas esse esquema facilita muito o trabalho com pastas compartilhadas, como veremos na próxima aula.

### Quem sou eu? `whoami`, `id` e `groups`

Três comandos respondem a perguntas sobre a sua identidade. O primeiro você já conhece do Módulo 5:

```
$ whoami
maria
```

O `id` é o mais completo. Sem argumentos, mostra o UID, o GID do grupo primário e todos os grupos de que você participa:

```
$ id
uid=1000(maria) gid=1000(maria) grupos=1000(maria),24(cdrom),27(sudo),
29(audio),30(dip),44(video),46(plugdev),100(users),106(netdev)
```

Leia a saída em três partes. Em `uid=1000(maria)`, o número é o UID e o nome entre parênteses é a etiqueta correspondente. Em `gid=1000(maria)`, aparece o grupo primário. Em `grupos=...`, aparece a lista completa de grupos, primário e suplementares. A lista do seu computador pode ser diferente: ela depende da distribuição, da versão e do modo como a conta foi criada. No exemplo, a presença do grupo `sudo` indica que `maria` pode administrar o sistema; `audio`, `video` e `plugdev` são grupos que, tradicionalmente, dão acesso a dispositivos de som, de vídeo e a mídias removíveis.

O `id` também aceita o nome de outro usuário, o que é útil para conferir uma conta que você acabou de criar:

```
$ id joao
uid=1001(joao) gid=1001(joao) grupos=1001(joao),100(users)
```

Opções úteis: `id -u` mostra só o UID, `id -g` só o GID primário, `id -un` só o nome do usuário e `id -Gn` só os nomes dos grupos [@coreutils_manual]. O comando `groups` é um atalho para essa última forma:

```
$ groups
maria cdrom sudo audio dip video plugdev users netdev
$ groups joao
joao : joao users
```

### Quem está conectado? `who`, `w` e `last`

Como o sistema é multiusuário, faz sentido perguntar quem está usando a máquina neste momento. O `who` lista as sessões abertas:

```
$ who
maria    tty2         2026-12-04 08:12 (tty2)
maria    pts/0        2026-12-04 08:15 (:0)
joao     pts/1        2026-12-04 09:40 (192.168.0.25)
```

Cada linha é uma sessão. A primeira coluna traz o usuário; a segunda, o terminal (`tty` indica um console local e `pts`, um terminal virtual, como uma janela de terminal ou uma conexão remota); depois vêm a data e a hora de entrada e, entre parênteses, a origem. No exemplo, `joao` está conectado a partir de outro computador da rede, cujo endereço aparece no fim da linha. Dependendo da distribuição e do ambiente gráfico, a sessão gráfica pode aparecer de formas diferentes nessa lista, ou até não aparecer; isso é normal.

O `w` mostra as mesmas sessões com mais detalhes: há quanto tempo o computador está ligado, a carga do sistema e o que cada pessoa está executando.

```
$ w
 10:02:31 up  1:50,  3 users,  load average: 0,15, 0,10, 0,09
USUÁRIO  TTY      DE               LOGIN@   OCIOSO JCPU   PCPU  O QUÊ
maria    tty2     tty2             08:12    1:50m  2:10   0.05s gnome-session
maria    pts/0    :0               08:15    1.00s  0.08s  0.01s w
joao     pts/1    192.168.0.25     09:40    5:12   0.03s  0.03s -bash
```

A coluna OCIOSO informa há quanto tempo a sessão não recebe digitação, e a última coluna mostra o comando em execução. Em um laboratório de escola, por exemplo, o `w` permite descobrir rapidamente quem esqueceu uma sessão aberta. Já o comando `last` consulta o histórico e lista as entradas e saídas mais recentes, o que ajuda a responder perguntas como "alguém usou este computador no fim de semana?".

::: exemplo Conferindo a identidade antes de agir
Você recebeu a tarefa de organizar arquivos em um computador do escritório e quer ter certeza de que está na conta certa e com os grupos certos. Uma sequência de verificação rápida:

```
$ whoami
maria
$ id -Gn
maria cdrom sudo audio dip video plugdev users netdev
$ who
maria    tty2         2026-12-04 08:12 (tty2)
```

Em três comandos você confirmou o usuário atual, viu que ele pertence ao grupo `sudo` (logo, pode administrar a máquina) e verificou que ninguém mais está conectado. Vale transformar essa conferência em hábito sempre que for trabalhar em um computador que não é o seu.
:::

## Os arquivos que guardam as contas

No Linux, as contas locais não ficam em um banco de dados misterioso: ficam em arquivos de texto dentro de `/etc`, que você pode ler com as ferramentas do Módulo 5. São três os arquivos principais: `/etc/passwd`, `/etc/shadow` e `/etc/group`. Saber lê-los é uma habilidade básica de diagnóstico. Editá-los diretamente, por outro lado, é desnecessário e arriscado: para alterar contas, use sempre os comandos próprios, que veremos adiante [@nemeth2018].

### `/etc/passwd`: a lista de contas

Apesar do nome, o `/etc/passwd` não guarda mais senhas. Ele é a lista de todas as contas do sistema, uma por linha, e pode ser lido por qualquer usuário. Veja um trecho:

```
$ head -n 3 /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
$ grep maria /etc/passwd
maria:x:1000:1000:Maria Souza,,,:/home/maria:/bin/bash
```

Cada linha tem sete campos separados por dois-pontos. O quadro a seguir explica cada um, usando a linha da usuária `maria` como exemplo [@manpages].

::: quadro titulo=Campos de uma linha do arquivo /etc/passwd | fonte=@manpages
| Campo | Exemplo | Significado |
|---|---|---|
| 1. Nome de login | `maria` | nome usado para entrar no sistema |
| 2. Senha | `x` | um `x` indica que a senha está no `/etc/shadow` |
| 3. UID | `1000` | número que identifica o usuário |
| 4. GID | `1000` | número do grupo primário |
| 5. Comentário | `Maria Souza,,,` | nome completo e dados opcionais (campo GECOS) |
| 6. Diretório pessoal | `/home/maria` | onde a sessão começa e onde ficam os arquivos |
| 7. Shell | `/bin/bash` | programa iniciado quando o usuário faz login |
:::

Alguns detalhes merecem comentário. O quinto campo, historicamente chamado GECOS, pode conter subcampos separados por vírgulas (nome completo, sala, telefones); é por isso que aparecem vírgulas sobrando quando só o nome foi preenchido. O sétimo campo, o *shell*, diz muito sobre o tipo da conta: contas de pessoas costumam ter `/bin/bash`; contas de sistema têm `/usr/sbin/nologin` (ou `/bin/false`), um programa que apenas recusa a entrada, de modo que ninguém consegue abrir uma sessão interativa com elas.

Para contar quantas contas existem e ver quais são de pessoas, combine o que você já sabe:

```
$ wc -l /etc/passwd
38 /etc/passwd
$ grep -c nologin /etc/passwd
29
$ grep bash /etc/passwd
root:x:0:0:root:/root:/bin/bash
maria:x:1000:1000:Maria Souza,,,:/home/maria:/bin/bash
joao:x:1001:1001:Joao Lima,,,:/home/joao:/bin/bash
```

Os números do seu sistema serão outros, mas o padrão se repete: de dezenas de contas, só duas ou três pertencem a pessoas.

### `/etc/shadow`: as senhas protegidas

Nos primeiros sistemas Unix, a senha cifrada ficava no próprio `/etc/passwd`, legível por todos. Com o tempo isso se tornou um risco, pois qualquer usuário podia copiar o arquivo e tentar adivinhar as senhas alheias com calma, em outro computador. A solução foi mover as senhas para um arquivo separado, o `/etc/shadow`, que só o `root` consegue ler [@nemeth2007]. Tente abri-lo como usuária comum:

```
$ cat /etc/shadow
cat: /etc/shadow: Permissão negada
$ sudo grep maria /etc/shadow
maria:$y$j9T$Wq8...texto longo...:20420:0:99999:7:::
```

A linha tem nove campos, também separados por dois-pontos. O primeiro é o nome de login. O segundo é o mais importante: não é a senha, mas um ***hash*** dela, isto é, o resultado de um cálculo matemático de mão única feito a partir da senha. O sistema nunca guarda a senha original; quando você a digita, ele refaz o cálculo e compara os resultados. O prefixo entre cifrões (no exemplo, `$y$`) indica o algoritmo empregado, que varia conforme a distribuição e a versão.

Os demais campos controlam o **envelhecimento** da senha: a data da última troca (contada em dias desde 1º de janeiro de 1970), o intervalo mínimo e o máximo entre trocas, a antecedência do aviso de expiração, o prazo de tolerância depois de expirada e a data de expiração da própria conta. Você não precisa decorar essas posições: o comando `chage -l` traduz tudo para uma leitura confortável.

```
$ sudo chage -l maria
Última mudança de senha                         : nov 28, 2025
Senha expira                                    : nunca
Senha inativa                                   : nunca
Conta expira                                    : nunca
Número mínimo de dias entre troca de senhas     : 0
Número máximo de dias entre troca de senhas     : 99999
Número de dias de aviso antes da expiração      : 7
```

Dois valores especiais podem aparecer no campo do *hash*. Um asterisco (`*`) ou um ponto de exclamação (`!`) no lugar do *hash* significam que não existe senha válida: ninguém consegue entrar naquela conta digitando uma senha. É o caso de todas as contas de sistema. Um `!` colocado na frente de um *hash* existente indica que a conta foi **bloqueada** pelo administrador, como veremos adiante.

::: saiba Por que o hash não pode ser "desfeito"
Um bom algoritmo de *hash* de senhas tem duas propriedades. A primeira é ser de mão única: a partir do resultado não se calcula a senha de volta; só resta ao atacante testar palpites, um a um. A segunda é ser propositalmente lento e usar um ingrediente aleatório chamado *salt*, diferente para cada conta, de modo que duas pessoas com a mesma senha tenham *hashes* diferentes e que testar milhões de palpites custe caro. É por isso que senhas curtas e óbvias continuam sendo um problema mesmo com o `/etc/shadow` protegido: se o arquivo vazar, os palpites mais prováveis são testados primeiro.
:::

### `/etc/group`: os grupos e seus integrantes

O terceiro arquivo lista os grupos, com quatro campos por linha:

```
$ grep -E "^(sudo|maria|users)" /etc/group
sudo:x:27:maria
users:x:100:maria,joao
maria:x:1000:
```

O primeiro campo é o nome do grupo; o segundo, um `x` (senhas de grupo existem, mas quase nunca são usadas); o terceiro, o GID; e o quarto, a lista de integrantes separados por vírgulas, sem espaços. Repare que a linha do grupo `maria` termina vazia. Isso não significa que o grupo não tenha ninguém: a usuária `maria` pertence a ele por ser o seu **grupo primário**, informação que está no quarto campo do `/etc/passwd`. O último campo do `/etc/group` lista apenas quem tem aquele grupo como suplementar. Esse desencontro confunde muita gente; na dúvida, confie no comando `id`, que junta as duas fontes.

### `getent`: a consulta mais segura

Em vez de usar `grep` diretamente nos arquivos, você pode pedir a informação ao sistema com o `getent`:

```
$ getent passwd joao
joao:x:1001:1001:Joao Lima,,,:/home/joao:/bin/bash
$ getent group sudo
sudo:x:27:maria
```

O formato da resposta é o mesmo, mas há uma vantagem: em redes de empresas e universidades, as contas podem vir de um servidor central, e não dos arquivos locais. O `getent` consulta todas as fontes configuradas, enquanto o `grep` enxerga apenas o arquivo local. Em um computador doméstico o resultado é idêntico, mas o hábito correto já fica formado.

::: atencao Não edite esses arquivos com um editor comum
Uma linha malformada no `/etc/passwd` ou no `/etc/shadow` pode impedir todos os logins, inclusive o seu. Para criar, alterar e remover contas, use os comandos apresentados nesta aula. Nos raros casos em que a edição direta é necessária, existem os comandos `vipw` e `vigr`, que travam o arquivo durante a edição e verificam a consistência ao salvar. Como iniciante, limite-se a ler.
:::

## O superusuário na prática: `sudo` e `su`

Já sabemos que o trabalho de administração exige os poderes do `root` e que não devemos usar essa conta diretamente. Como, então, executar um comando administrativo? Existem dois caminhos tradicionais: o `su` e o `sudo`.

### `su`: tornar-se outro usuário

O `su` (*substitute user*, substituir usuário) abre um novo *shell* com a identidade de outra conta. Sem argumentos, a conta é a do `root`, e a senha pedida é **a senha do root**:

```
$ su -
Senha:
# whoami
root
# exit
$
```

O hífen depois de `su` faz diferença: com ele, o sistema prepara um ambiente de login completo, como se o `root` tivesse acabado de entrar (diretório `/root`, variável `PATH` de administrador). Sem ele, você vira `root`, mas carrega o ambiente do usuário anterior, o que causa erros estranhos, como comandos de administração "não encontrados". Repare também no *prompt*: ele muda de `$` para `#`, o aviso visual de que tudo o que for digitado ali terá poder total. O comando `exit` devolve você à sua conta.

O `su` também serve para assumir a identidade de um usuário comum, o que é útil para testar uma conta recém-criada: `su - joao` pede a senha de `joao` e abre uma sessão em nome dele.

O modelo do `su` tem dois inconvenientes. Primeiro, todas as pessoas que administram a máquina precisam conhecer a senha do `root`; se uma delas deixa a equipe, a senha tem de ser trocada e redistribuída. Segundo, depois de entrar, tudo é feito como `root`, sem registro de quem fez o quê e com o risco de a sessão ficar aberta.

### `sudo`: um comando de cada vez

O `sudo` resolve esses dois problemas. Ele executa **um único comando** com privilégios de outro usuário (por padrão, o `root`) e pede **a sua própria senha**, não a do `root`. Só funciona para quem foi autorizado, e cada uso fica registrado nos *logs* do sistema, com o nome de quem executou [@ward2021].

```
$ apt update
E: Não foi possível abrir arquivo de trava ... Permissão negada
$ sudo apt update
[sudo] senha para maria:
Atingido:1 http://deb.debian.org/debian trixie InRelease
...
```

Não se preocupe com o `apt` agora; ele é o assunto do Módulo 7. Observe apenas o mecanismo: sem `sudo`, o comando falha por falta de permissão; com `sudo`, o sistema pede a senha de `maria`, confere se ela está autorizada e executa o comando como `root`. Terminado o comando, você continua sendo `maria`.

Alguns comportamentos do `sudo` que convém conhecer:

- **A digitação da senha pode não mostrar nada.** Tradicionalmente, o terminal não exibe nem asteriscos enquanto você digita a senha, para não revelar o seu tamanho; algumas versões recentes exibem asteriscos. Nos dois casos, basta digitar e pressionar Enter.
- **A autorização fica guardada por alguns minutos.** Depois de acertar a senha, o `sudo` não volta a pedi-la durante um intervalo curto (o padrão tradicional é de 15 minutos) no mesmo terminal. O comando `sudo -k` descarta essa autorização na hora, o que é prudente antes de se afastar do computador.
- **`sudo -l` mostra o que você pode fazer.** Ele lista os comandos que a sua conta está autorizada a executar com `sudo`.
- **`sudo -i` abre um shell de root.** Equivale ao `su -`, mas usando a sua senha. Deve ser reservado a sequências longas de administração e encerrado com `exit` assim que possível.
- **`sudo -u joao comando`** executa o comando em nome de outro usuário que não o `root`.

Quem pode usar o `sudo`? No Debian e no Ubuntu, os integrantes do grupo `sudo`. No Ubuntu, a conta criada durante a instalação já entra nesse grupo, e a conta `root` vem com a senha bloqueada: toda a administração é feita por `sudo` [@ubuntu_docs]. No Debian, o resultado depende de uma escolha feita no instalador: se você definiu uma senha para o `root`, a sua conta comum não é colocada no grupo `sudo` e a administração começa pelo `su -`; se deixou a senha do `root` em branco, o instalador bloqueia a conta `root` e configura o `sudo` para o primeiro usuário [@debian_install]. Em distribuições da família Red Hat, como o Fedora, o grupo equivalente chama-se `wheel`.

::: exemplo "maria não está no arquivo sudoers"
Em um Debian instalado com senha de `root`, a usuária tenta usar o `sudo` e recebe uma recusa:

```
$ sudo apt update
[sudo] senha para maria:
maria não está no arquivo sudoers.
```

A mensagem não indica defeito: apenas informa que `maria` não foi autorizada. A correção é entrar como `root` com o `su -`, incluir a conta no grupo `sudo` e encerrar a sessão de `root`:

```
$ su -
Senha:
# adduser maria sudo
# exit
```

Como a lista de grupos é lida no momento do login, `maria` precisa encerrar a sessão e entrar de novo. A partir daí, o `sudo` funcionará com a senha dela.
:::

O quadro a seguir compara os dois comandos.

::: quadro titulo=Comparação entre su e sudo | fonte=@nemeth2018
| Aspecto | `su -` | `sudo comando` |
|---|---|---|
| Senha pedida | a da conta de destino (root) | a do próprio usuário |
| Duração do privilégio | até digitar `exit` | apenas um comando |
| Quem pode usar | quem conhece a senha do root | quem foi autorizado no sudoers |
| Registro de uso | registra só a troca de usuário | registra cada comando e seu autor |
| Uso típico | sistemas sem sudo configurado | administração do dia a dia |
:::

::: atencao O sudo não é uma palavra mágica
Na internet é comum o conselho "se deu erro, coloque `sudo` na frente". É um péssimo hábito. Uma mensagem de "Permissão negada" quase sempre é o sistema avisando que você está tentando mexer em algo que não é seu, e a pergunta certa é "eu deveria estar fazendo isto?". Usar `sudo` para criar arquivos dentro da sua própria pasta pessoal, por exemplo, deixa lá arquivos pertencentes ao `root`, que depois você não consegue alterar. Use `sudo` somente para tarefas genuinamente administrativas e só execute comandos que você entende.
:::

## Criando e administrando contas

Chegou a hora de criar contas. No Debian e no Ubuntu existem duas famílias de comandos para isso, e a diferença entre elas é uma fonte clássica de confusão.

### `adduser` e `useradd`: parecidos no nome, diferentes no uso

O `useradd` é a ferramenta de baixo nível, presente em praticamente todas as distribuições. Ele faz exatamente o que as opções mandam e nada mais: executado sem opções em um sistema Debian, cria a conta, mas não cria o diretório pessoal nem define a senha. O `adduser` é um programa mais amigável, próprio da família Debian, que chama o `useradd` por baixo e cuida do roteiro completo: escolhe o próximo UID livre, cria o grupo privado, cria o diretório pessoal, copia os arquivos iniciais, pede a senha e os dados do usuário [@hertzog2022]. Para o trabalho manual em Debian e Ubuntu, a recomendação é usar o `adduser`.

Vamos criar a conta do `joao`:

```
$ sudo adduser joao
info: Adicionando o usuário `joao' ...
info: Adicionando novo grupo `joao' (1001) ...
info: Adicionando novo usuário `joao' (1001) com grupo `joao (1001)' ...
info: Criando diretório pessoal `/home/joao' ...
info: Copiando arquivos de `/etc/skel' ...
Nova senha:
Redigite a nova senha:
passwd: senha atualizada com sucesso
Modificando as informações de usuário para joao
Informe o novo valor ou pressione ENTER para aceitar o padrão
        Nome Completo []: Joao Lima
        Número da Sala []:
        Fone de Trabalho []:
        Fone Residencial []:
        Outro []:
A informação está correta? [S/n] S
```

O texto exato das mensagens muda conforme a versão do programa e o idioma do sistema, mas o roteiro é sempre esse. Acompanhe cada etapa: o programa cria o grupo privado `joao`, cria o usuário com o mesmo número, cria `/home/joao`, copia para lá os arquivos-modelo de `/etc/skel`, pede a senha duas vezes e pergunta os dados do campo de comentário (basta o nome; nos demais, pressione Enter). Confira o resultado:

```
$ id joao
uid=1001(joao) gid=1001(joao) grupos=1001(joao),100(users)
$ getent passwd joao
joao:x:1001:1001:Joao Lima,,,:/home/joao:/bin/bash
$ ls -ld /home/joao
drwx------ 2 joao joao 4096 dez  4 10:30 /home/joao
```

A última linha mostra que o diretório pessoal pertence a `joao` e que, neste sistema, só ele pode entrar na pasta (o significado exato de `drwx------` é assunto da próxima aula). As permissões iniciais do diretório pessoal variam entre distribuições e versões; em algumas, outros usuários conseguem ao menos listar o conteúdo.

A título de comparação, o mesmo resultado com o `useradd` exigiria informar tudo explicitamente e definir a senha em um segundo passo:

```
$ sudo useradd -m -s /bin/bash -c "Joao Lima" joao
$ sudo passwd joao
```

A opção `-m` manda criar o diretório pessoal, `-s` define o *shell* e `-c`, o comentário. Sem `-m`, o usuário fica "sem casa", e a sessão gráfica dele nem chega a abrir. Esse é o erro mais comum de quem usa `useradd` copiando comandos de tutoriais feitos para outras distribuições. Em *scripts* e em outras famílias de distribuições, o `useradd` é o caminho padrão; no terminal do seu Debian ou Ubuntu, prefira o `adduser` [@negus2020].

A figura a seguir resume o que acontece nos bastidores quando uma conta é criada.

::: figura tipo=fluxo | titulo=O que o adduser faz ao criar uma conta
Escolha de identificadores: seleciona o próximo UID e GID livres na faixa de usuários comuns
Grupo privado: cria um grupo com o mesmo nome do usuário e o registra em /etc/group
Registro da conta: acrescenta uma linha em /etc/passwd e outra em /etc/shadow
Diretório pessoal: cria /home/usuario e copia para ele o conteúdo de /etc/skel
Senha e dados: pede a senha e o nome completo, gravando o hash em /etc/shadow
Grupos adicionais: inclui o usuário nos grupos extras definidos na configuração
:::

### O diretório pessoal e o `/etc/skel`

O **diretório pessoal** (a "*home*") é o território de cada usuário: o único lugar do sistema, além de áreas temporárias como `/tmp`, em que ele pode criar e apagar arquivos livremente. É lá que ficam os documentos e também as configurações pessoais dos programas, guardadas em arquivos e pastas ocultos, cujo nome começa com ponto, como você viu no Módulo 5.

De onde vêm os arquivos ocultos que já existem em uma conta nova? Do diretório `/etc/skel` (de *skeleton*, esqueleto). Tudo o que estiver ali é copiado para a *home* de cada conta criada:

```
$ ls -a /etc/skel
.  ..  .bash_logout  .bashrc  .profile
```

Esse mecanismo é útil para padronizar contas. Imagine o telecentro de uma associação de moradores: o responsável pode colocar em `/etc/skel` um arquivo `LEIA-ME.txt` com as regras de uso e uma pasta `Documentos` já criada. Toda conta nova nascerá com esse conteúdo. Atenção para um limite: o `/etc/skel` só vale para contas criadas dali em diante; contas já existentes não são alteradas.

### `passwd`: definir e trocar senhas

O comando `passwd` troca senhas. Usado sem argumentos por um usuário comum, troca a própria senha, pedindo antes a senha atual:

```
$ passwd
Mudando senha para maria.
Senha atual:
Nova senha:
Redigite a nova senha:
passwd: senha atualizada com sucesso
```

Com `sudo` e o nome de uma conta, o administrador define a senha de outra pessoa sem precisar conhecer a anterior, que é o procedimento para o clássico "esqueci a minha senha":

```
$ sudo passwd joao
```

O `passwd` tem ainda opções de administração que vale conhecer [@manpages]:

- `sudo passwd -l joao` bloqueia (*lock*) a senha da conta, colocando um `!` na frente do *hash*; `sudo passwd -u joao` desbloqueia.
- `sudo passwd -e joao` expira a senha imediatamente: no próximo login, `joao` será obrigado a escolher uma nova. É o complemento ideal da senha provisória.
- `sudo passwd -S joao` mostra a situação da senha: `P` para senha utilizável, `L` para bloqueada, `NP` para sem senha.

::: exemplo Senha provisória com troca obrigatória
Ana começa a trabalhar no escritório na segunda-feira. A administradora cria a conta, define uma senha provisória, entregue pessoalmente em um papel, e força a troca no primeiro acesso:

```
$ sudo adduser ana
$ sudo passwd -e ana
passwd: informação de expiração de senha alterada.
$ sudo passwd -S ana
ana P 1970-01-01 0 99999 7 -1
```

A data zerada na saída (1º de janeiro de 1970) é a forma como o sistema marca a troca obrigatória. No primeiro login, o sistema avisará Ana de que a senha expirou e exigirá uma nova. Com isso, a administradora deixa de conhecer a senha em uso, como deve ser: senha é pessoal, e nem quem administra a máquina precisa sabê-la.
:::

### `usermod`: alterar uma conta existente

O `usermod` modifica atributos de uma conta. As opções mais usadas por quem está começando são estas:

```
$ sudo usermod -c "Joao Pedro Lima" joao
$ sudo usermod -s /bin/bash joao
$ sudo usermod -L joao
$ sudo usermod -U joao
$ sudo usermod -aG financeiro joao
```

Na ordem: `-c` corrige o campo de comentário (o nome completo); `-s` troca o *shell*; `-L` bloqueia e `-U` desbloqueia a conta; `-aG` acrescenta o usuário a um grupo suplementar, uso tão importante que será detalhado na próxima seção. Existem ainda `-l`, para trocar o nome de login, e `-d` com `-m`, para mudar o diretório pessoal movendo o conteúdo. Essas duas operações exigem que o usuário não esteja conectado e, por mexerem em muita coisa de uma vez, devem ser precedidas de um *backup*.

Bloquear em vez de apagar é uma prática recomendada quando alguém se afasta temporariamente: a conta e os arquivos ficam intactos, mas ninguém consegue entrar. Tenha em mente que o bloqueio atua sobre a senha; outras formas de acesso, como chaves de SSH (Módulo 8), precisam ser tratadas à parte.

### `deluser` e `userdel`: remover contas

Para remover contas vale a mesma dupla: `deluser` é o comando amigável da família Debian; `userdel` é o comando de baixo nível, universal.

```
$ sudo deluser joao
info: Removendo o usuário `joao' ...
$ ls /home
joao  maria
```

Repare que, por padrão, o `deluser` remove a conta, mas **preserva o diretório pessoal**. É um comportamento prudente: os arquivos da pessoa podem ser necessários. O diretório, porém, fica "órfão": o `ls -l` passará a mostrar um número no lugar do nome do dono, pois o UID 1001 não corresponde mais a ninguém. E há um efeito colateral sutil: se uma nova conta receber futuramente o UID 1001, ela se tornará dona daqueles arquivos. Por isso, depois de remover uma conta, decida logo o destino dos dados: arquive-os (veremos como na Aula 3) e apague a pasta, ou transfira a propriedade para outra pessoa.

Para remover a conta junto com o diretório pessoal:

```
$ sudo deluser --remove-home joao
```

O equivalente de baixo nível é `sudo userdel -r joao`. Nos dois casos, não existe lixeira: o conteúdo de `/home/joao` é apagado em definitivo.

::: atencao Antes de remover uma conta
Confirme três coisas: se a pessoa não está conectada (`who`); se os arquivos dela foram copiados para um local seguro; e se não há tarefas agendadas ou serviços rodando em nome daquela conta. Em ambientes de trabalho, prefira um roteiro em duas etapas: primeiro bloqueie a conta (`sudo usermod -L`) e, somente depois de um prazo combinado e do *backup* conferido, remova-a.
:::

O quadro a seguir reúne os comandos de gerenciamento de contas vistos até aqui.

::: quadro titulo=Comandos de gerenciamento de contas no Debian e no Ubuntu | fonte=@debian_reference
| Tarefa | Comando amigável | Baixo nível |
|---|---|---|
| Criar conta | `adduser joao` | `useradd -m -s /bin/bash joao` |
| Definir ou trocar senha | `passwd joao` | `passwd joao` |
| Alterar atributos | não se aplica | `usermod` com opções |
| Bloquear conta | `passwd -l joao` | `usermod -L joao` |
| Remover conta | `deluser joao` | `userdel joao` |
| Remover conta e pasta | `deluser --remove-home joao` | `userdel -r joao` |
:::

## Trabalhando com grupos

### Criar grupos e incluir pessoas

Grupos são a ferramenta para organizar o acesso por função, e não por pessoa. Em vez de liberar a pasta de planilhas para `joao`, depois para `ana`, depois para quem mais chegar, você libera a pasta para o grupo `financeiro` e passa a administrar apenas quem entra e quem sai do grupo.

Para criar um grupo, use o `addgroup` (o equivalente de baixo nível é o `groupadd`):

```
$ sudo addgroup financeiro
info: Adicionando grupo `financeiro' (GID 1003) ...
$ getent group financeiro
financeiro:x:1003:
```

Para incluir um usuário em um grupo existem três formas equivalentes; conheça todas, porque você as encontrará em tutoriais e manuais:

```
$ sudo adduser joao financeiro
$ sudo gpasswd -a ana financeiro
$ sudo usermod -aG financeiro carlos
```

A primeira é a mais legível na família Debian: `adduser usuário grupo`. A segunda usa o `gpasswd`, ferramenta específica de administração de grupos, com `-a` de *add*. A terceira usa o `usermod` e esconde uma armadilha famosa.

::: atencao O perigo de esquecer o -a no usermod
A opção `-G` do `usermod` **define a lista completa** de grupos suplementares do usuário. Só com o `-a` (*append*, acrescentar) ela passa a **somar** o novo grupo aos existentes. Se você digitar `sudo usermod -G financeiro maria`, sem o `-a`, `maria` será retirada de todos os outros grupos suplementares, inclusive do `sudo`, e perderá o poder de administrar a máquina. Se ela for a única administradora e o `root` estiver bloqueado, o conserto exigirá iniciar o sistema em modo de recuperação. Escreva sempre `-aG`, ou use `adduser usuário grupo`, que não tem esse risco.
:::

Conferindo o resultado:

```
$ getent group financeiro
financeiro:x:1003:joao,ana,carlos
```

### A mudança só vale no próximo login

Este é o detalhe que mais gera perguntas de iniciantes: você inclui a pessoa no grupo, o `/etc/group` mostra a alteração, mas ela continua sem acesso. O motivo é que a lista de grupos de uma sessão é montada no momento do login e acompanha todos os programas abertos a partir dali. Alterar o arquivo não altera as sessões em andamento [@shotts2019].

```
$ sudo adduser maria financeiro
$ id -Gn
maria cdrom sudo audio dip video plugdev users netdev
$ id -Gn maria
maria cdrom sudo audio dip video plugdev users netdev financeiro
```

Veja a diferença entre as duas consultas: `id` sem argumentos mostra os grupos **da sessão atual**, ainda sem `financeiro`; `id maria` consulta os arquivos e mostra a situação **já gravada**. A solução é encerrar a sessão e entrar de novo. No ambiente gráfico, isso significa sair da sessão (não basta fechar e reabrir o terminal). Para um teste rápido sem sair, o comando `newgrp financeiro` abre um novo *shell* já com o grupo ativo, mas o efeito se limita àquele terminal.

### Retirar pessoas e remover grupos

Para tirar alguém de um grupo:

```
$ sudo gpasswd -d carlos financeiro
Removendo usuário carlos do grupo financeiro
```

Na família Debian, `sudo deluser carlos financeiro` faz o mesmo. Para apagar o grupo inteiro, use `sudo delgroup financeiro` (ou `groupdel`). O sistema recusa a remoção de um grupo que seja o grupo primário de algum usuário, uma proteção contra contas inconsistentes. Arquivos que pertenciam ao grupo removido passam a exibir o GID numérico, do mesmo modo que ocorre com usuários removidos.

### Grupos que já vêm no sistema

Assim como há contas de sistema, há grupos criados pela distribuição para controlar o acesso a recursos. O quadro a seguir lista alguns que você encontrará no Debian e no Ubuntu; a lista completa e a função de cada um são documentadas pelo próprio projeto Debian [@debian_reference].

::: quadro titulo=Alguns grupos predefinidos em sistemas Debian e Ubuntu | fonte=@debian_reference
| Grupo | Para que serve |
|---|---|
| `sudo` | seus integrantes podem executar comandos como root via sudo |
| `adm` | permite ler arquivos de log do sistema |
| `lpadmin` | permite administrar impressoras |
| `cdrom` | acesso direto a unidades ópticas |
| `audio` e `video` | acesso direto a dispositivos de som e vídeo |
| `plugdev` | acesso a dispositivos removíveis |
| `users` | grupo genérico de usuários comuns |
:::

Incluir alguém no grupo `sudo` equivale a entregar a chave mestra da máquina. Antes de fazê-lo, pergunte-se se a pessoa realmente precisa administrar o sistema ou apenas usá-lo.

## Senhas fortes e política básica

A conta é a fechadura; a senha é a chave. De pouco adianta toda a estrutura que estudamos se a senha for `123456`, o nome do time ou a data de aniversário. A Cartilha de Segurança para Internet, do CERT.br, traz orientações que valem para qualquer sistema e que adaptamos aqui para as contas do Linux [@certbr]:

- **Prefira senhas longas.** O comprimento pesa mais do que a complicação. Uma frase de várias palavras, que só faça sentido para você, é mais difícil de adivinhar e mais fácil de lembrar do que uma sequência curta cheia de símbolos.
- **Evite o previsível.** Nomes, datas, placas, sequências do teclado e palavras isoladas de dicionário são os primeiros palpites de qualquer atacante.
- **Não reutilize senhas.** A senha do computador do trabalho não deve ser a mesma do e-mail pessoal nem a da rede social. Se uma delas vazar, as outras continuam protegidas.
- **Não compartilhe.** Se duas pessoas precisam usar o computador, a solução é criar duas contas, e não dividir uma senha.
- **Use um gerenciador de senhas** para as dezenas de senhas da vida digital, e ative a verificação em duas etapas nos serviços que a oferecem.
- **Troque a senha se houver suspeita de vazamento**, e não apenas por calendário.

Do lado de quem administra, três medidas simples formam uma política básica. Primeiro, cada pessoa tem a sua conta, sem contas genéricas do tipo "recepção" com senha conhecida por todos. Segundo, senhas provisórias são sempre criadas com troca obrigatória no primeiro acesso (`passwd -e`). Terceiro, contas de quem saiu são bloqueadas no mesmo dia. Se for necessário impor prazos de validade, o comando `chage` configura o envelhecimento da senha conta a conta; por exemplo, `sudo chage -M 180 joao` exige troca a cada 180 dias. Regras de complexidade e de comprimento mínimo podem ser impostas pelo sistema de autenticação, mas essa configuração foge ao escopo de um curso introdutório.

::: saiba A senha do computador e a criptografia do disco
A senha da conta protege contra quem tenta entrar no sistema em funcionamento. Ela não protege os arquivos de quem retira o disco do computador ou inicia a máquina por um *pendrive*: nesse caso, o invasor lê o disco sem passar pelo login. A defesa contra esse cenário, importante sobretudo em notebooks, é a criptografia de disco, que pode ser ativada na instalação e será situada na aula de segurança do Módulo 8.
:::

Em ambientes que guardam dados de clientes, alunos ou pacientes, contas individuais e senhas pessoais deixam de ser apenas boa prática: são parte das medidas de segurança que a Lei Geral de Proteção de Dados Pessoais espera de quem trata dados pessoais, pois permitem limitar o acesso a quem precisa e saber quem fez o quê [@brasil2018].

## O arquivo `sudoers` e o comando `visudo`

Dissemos que os integrantes do grupo `sudo` podem usar o `sudo`. Onde isso está escrito? No arquivo `/etc/sudoers`, que define quem pode executar o quê, em nome de quem. Veja as linhas essenciais (o arquivo só pode ser lido pelo `root`):

```
$ sudo grep -v "^#" /etc/sudoers | grep -v "^$"
Defaults        env_reset
Defaults        mail_badpass
Defaults        secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:..."
root    ALL=(ALL:ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
@includedir /etc/sudoers.d
```

O conteúdo exato varia entre versões, mas a estrutura é essa. As linhas `Defaults` ajustam o comportamento geral. As duas linhas seguintes são regras, e a leitura é: "quem, em qual máquina, pode agir como quais usuários e grupos, executando quais comandos". Assim, `root ALL=(ALL:ALL) ALL` diz que o `root` pode, em qualquer máquina, executar qualquer comando como qualquer usuário. Em `%sudo ALL=(ALL:ALL) ALL`, o sinal de porcentagem indica que se trata de um grupo: todos os integrantes do grupo `sudo` têm o mesmo poder. A última linha manda ler também os arquivos da pasta `/etc/sudoers.d`, que é o lugar indicado para regras adicionais.

A figura a seguir decompõe uma regra do `sudoers`.

::: figura tipo=camadas | titulo=Leitura de uma regra do arquivo sudoers
Quem (%sudo): o usuário ou, com o sinal de porcentagem, o grupo ao qual a regra se aplica
Onde (ALL): em quais máquinas a regra vale, pois o mesmo arquivo pode servir a vários computadores
Como quem (usuário e grupo entre parênteses): em nome de quais usuários e grupos os comandos podem ser executados
O quê (ALL): quais comandos são permitidos, de todos a uma lista específica com caminho completo
:::

O formato permite regras bem mais finas, como autorizar uma pessoa a executar somente um comando específico. Por exemplo, um arquivo em `/etc/sudoers.d` com a linha abaixo permitiria que `joao` reiniciasse o serviço de impressão, e nada mais:

```
joao ALL=(root) /usr/bin/systemctl restart cups
```

Montar regras desse tipo com segurança exige cuidado, porque muitos programas oferecem maneiras indiretas de executar outros comandos; trate o exemplo como ilustração do recurso, e não como receita [@nemeth2018].

O ponto mais importante desta seção é outro: **nunca edite o `sudoers` com um editor comum**. Um erro de sintaxe nesse arquivo faz o `sudo` parar de funcionar para todo mundo; se a conta `root` estiver bloqueada, como no Ubuntu, você fica sem nenhum caminho normal para corrigir o problema. Use sempre o comando `visudo`:

```
$ sudo visudo
$ sudo visudo -f /etc/sudoers.d/impressao
```

O `visudo` abre uma cópia temporária do arquivo no editor de texto padrão, impede edições simultâneas e, ao salvar, **verifica a sintaxe**. Se houver erro, ele avisa, mostra a linha e pergunta o que fazer, em vez de gravar um arquivo quebrado. Os editores de texto do terminal serão estudados na Aula 4; até lá, limite-se a ler o arquivo. Para o cotidiano, lembre-se de que a forma mais simples e segura de dar ou retirar o poder de administração é incluir ou excluir a pessoa do grupo `sudo`, sem tocar no `sudoers`.

## Atividades de aprendizagem

### Atividade prática

**Cenário.** O escritório de contabilidade (fictício) Contábil Aurora tem um computador com Debian usado por três pessoas: Maria, a proprietária, que administra a máquina; João, contador; e Ana, estagiária. Você vai criar as contas, organizar os grupos e conferir tudo. Use uma máquina virtual (Módulo 3) ou o seu próprio computador; todas as contas criadas serão removidas no final. Tempo estimado: 1 hora e 30 minutos. Anote em um arquivo de texto a saída dos comandos indicados.

**Passo 1. Reconhecimento.** Antes de alterar qualquer coisa, registre a situação inicial.

```
$ whoami
$ id
$ who
$ wc -l /etc/passwd /etc/group
$ grep -c nologin /etc/passwd
```

Anote: qual é o seu UID? A quais grupos você pertence? Quantas contas existem no sistema e quantas não permitem login?

**Passo 2. Leitura dos arquivos.** Localize a sua linha em cada arquivo e identifique os campos.

```
$ getent passwd $USER
$ getent group $USER
$ sudo grep $USER /etc/shadow
$ sudo chage -l $USER
```

Escreva, com as suas palavras, o que significa cada um dos sete campos da sua linha no `/etc/passwd`.

**Passo 3. Preparação do `/etc/skel`.** Crie um arquivo de boas-vindas que todas as contas novas receberão.

```
$ echo "Bem-vindo ao Contábil Aurora." | sudo tee /etc/skel/LEIA-ME.txt
$ ls -la /etc/skel
```

O comando `tee`, usado aqui para gravar um arquivo com privilégio de administrador, será explicado em detalhe na Aula 5.

**Passo 4. Criação das contas.** Crie as contas de João e de Ana, preenchendo o nome completo. Para Ana, force a troca de senha no primeiro acesso.

```
$ sudo adduser joao
$ sudo adduser ana
$ sudo passwd -e ana
$ sudo passwd -S joao
$ sudo passwd -S ana
```

Confira com `id joao`, `id ana` e `ls -la /home/ana`. O arquivo `LEIA-ME.txt` está lá? Quem é o dono dele?

**Passo 5. Grupos de trabalho.** Crie os grupos `contabil` e `estagio` e distribua as pessoas: Maria e João no `contabil`; Ana no `estagio`.

```
$ sudo addgroup contabil
$ sudo addgroup estagio
$ sudo adduser $USER contabil
$ sudo adduser joao contabil
$ sudo gpasswd -a ana estagio
$ getent group contabil estagio
```

Compare a saída de `id -Gn` com a de `id -Gn $USER`. Por que são diferentes? O que é preciso fazer para igualá-las?

**Passo 6. Teste das contas.** Assuma a identidade de João com `su - joao`, confira `whoami`, `pwd` e `id`, tente ler `/etc/shadow` e tente executar `sudo -l`. Anote as mensagens e volte com `exit`. Repita com `su - ana` e observe o pedido de troca de senha.

**Passo 7. Promoção e rebaixamento.** Maria vai viajar e João precisará administrar a máquina por uma semana. Inclua-o no grupo `sudo`, confira e, simulando o retorno de Maria, retire-o.

```
$ sudo adduser joao sudo
$ id -Gn joao
$ sudo gpasswd -d joao sudo
$ id -Gn joao
```

**Passo 8. Bloqueio.** O estágio de Ana terminou. Bloqueie a conta, confira a situação e veja como a linha do `/etc/shadow` mudou.

```
$ sudo usermod -L ana
$ sudo passwd -S ana
$ sudo grep ana /etc/shadow
```

Tente `su - ana` a partir da conta de João (`su - joao` primeiro). O que acontece?

**Passo 9. Limpeza.** Remova as contas de teste com os diretórios pessoais, os grupos e o arquivo do `/etc/skel`.

```
$ sudo deluser --remove-home ana
$ sudo deluser --remove-home joao
$ sudo delgroup contabil
$ sudo delgroup estagio
$ sudo rm /etc/skel/LEIA-ME.txt
$ ls /home
```

**Produto da atividade.** Um relatório curto (uma página) com: a lista de comandos usados, a saída de `id` de cada conta depois do Passo 5, a explicação da diferença observada no Passo 5 e as mensagens obtidas nos Passos 6 e 8.

### Exercícios de fixação

**Questão 1.** Em um sistema Linux, o que confere a uma conta os poderes de superusuário?
a) Ter o nome `root` escrito no primeiro campo do `/etc/passwd`.
b) Ter o UID igual a 0.
c) Pertencer ao grupo `users`.
d) Ter o diretório pessoal em `/root`.
e) Usar o *shell* `/bin/bash`.

**Questão 2.** Considere a linha `ana:x:1002:1002:Ana Reis,,,:/home/ana:/bin/bash`. Indique o que representa cada um dos sete campos e em qual arquivo essa linha se encontra.

**Questão 3.** Explique, com as suas palavras, por que o `/etc/shadow` foi separado do `/etc/passwd` e o que exatamente fica guardado no segundo campo de cada linha do `/etc/shadow`.

**Questão 4.** Um administrador digitou `sudo usermod -G impressao maria` para incluir Maria em um novo grupo. Logo depois, Maria não conseguiu mais usar o `sudo`. O que aconteceu?
a) O grupo `impressao` é incompatível com o grupo `sudo`.
b) O comando bloqueou a senha de Maria.
c) Sem a opção `-a`, a lista de grupos suplementares foi substituída, e Maria saiu do grupo `sudo`.
d) O `usermod` só funciona com usuários desconectados.
e) O comando trocou o grupo primário de Maria.

**Questão 5.** Descreva duas diferenças entre `su -` e `sudo comando` e explique por que o segundo é considerado mais adequado para a administração do dia a dia.

**Questão 6.** Você incluiu o usuário `carlos` no grupo `projetos`, mas ele afirma que continua sem acesso à pasta do grupo. O comando `id carlos`, executado por você, já mostra o novo grupo. Qual é a causa mais provável e qual é a solução?

**Questão 7.** Qual é a função do diretório `/etc/skel`?
a) Guardar as senhas provisórias das contas novas.
b) Armazenar os arquivos apagados pelos usuários.
c) Servir de modelo: seu conteúdo é copiado para o diretório pessoal de cada conta criada.
d) Registrar o histórico de logins do sistema.
e) Manter cópias de segurança do `/etc/passwd`.

**Questão 8.** Por que o arquivo `/etc/sudoers` deve ser editado com o `visudo`, e não diretamente com um editor de texto? O que pode acontecer se houver um erro de sintaxe no arquivo?

### Pesquisa complementar orientada

1. Consulte as páginas de manual `passwd(5)`, `shadow(5)` e `group(5)` (com `man 5 passwd`, por exemplo, ou no sítio do projeto Linux man-pages) e monte um quadro com todos os campos dos três arquivos, o significado de cada um e um exemplo retirado do seu próprio sistema.
2. Na Cartilha de Segurança para Internet do CERT.br, localize os materiais sobre contas, senhas e verificação em duas etapas. Produza uma lista de dez recomendações, escrita em linguagem simples, para ser afixada ao lado de um computador compartilhado.
3. Na Referência Debian, procure a parte que descreve os grupos predefinidos do sistema. Escolha cinco grupos que existam no seu computador (veja em `/etc/group`), descreva a finalidade de cada um e informe se a sua conta pertence a eles.

## Resumo da aula

O Linux é um sistema multiusuário: tudo o que acontece nele acontece em nome de uma conta. Existem o superusuário `root`, de UID 0 e poder total; as contas de sistema, que executam serviços e não permitem login; e as contas de usuários comuns, que pertencem a pessoas. O kernel identifica usuários e grupos por números (UID e GID), e os nomes são traduzidos a partir de três arquivos de texto: `/etc/passwd` (a lista de contas), `/etc/shadow` (os *hashes* das senhas e as regras de validade) e `/etc/group` (os grupos e seus integrantes).

O princípio do privilégio mínimo orienta o uso do sistema: trabalha-se com a conta comum e eleva-se o privilégio apenas quando necessário, de preferência com o `sudo`, que executa um comando por vez, pede a senha do próprio usuário e registra o uso. Contas são criadas, alteradas e removidas com comandos próprios, nunca pela edição direta dos arquivos, e os grupos permitem conceder acesso por função.

Pontos-chave:

- `whoami`, `id` e `groups` mostram a sua identidade; `who`, `w` e `last` mostram quem está ou esteve conectado.
- O `/etc/passwd` tem sete campos; o `/etc/shadow`, nove; o `/etc/group`, quatro. O `getent` consulta essas bases de forma segura.
- No Debian e no Ubuntu, prefira `adduser` e `deluser`; `useradd` e `userdel` são as ferramentas de baixo nível.
- `passwd` troca senhas, bloqueia (`-l`), desbloqueia (`-u`) e expira (`-e`) senhas.
- Para incluir alguém em um grupo: `adduser usuário grupo`, `gpasswd -a` ou `usermod -aG` (nunca sem o `-a`).
- Mudanças de grupo só valem depois de um novo login.
- O `/etc/skel` é o modelo dos diretórios pessoais das contas novas.
- O `sudoers` define quem pode usar o `sudo` e só deve ser editado com o `visudo`.
- Senhas longas, pessoais e não reutilizadas, com uma conta para cada pessoa, formam a política básica.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Pessoas e instituições citadas não existem.*

**Contexto.** A Associação Comunitária Vila Esperança, em uma cidade do interior do Ceará, mantém um telecentro com seis computadores doados, todos com Debian, instalados por um voluntário. O espaço atende moradores que precisam emitir documentos, estudar para concursos e fazer cursos a distância. Quem cuida do telecentro no dia a dia é dona Francisca, a coordenadora, auxiliada por dois monitores adolescentes, Rafael e Bianca.

**Problema.** Para "simplificar", o voluntário criou em cada máquina uma única conta, chamada `telecentro`, com uma senha escrita em um papel colado no monitor, e colocou essa conta no grupo `sudo`. Durante alguns meses tudo funcionou. Depois começaram os incidentes. Uma moradora salvou na área de trabalho a cópia dos seus documentos pessoais e do comprovante de residência; dias depois, outro frequentador os encontrou. O trabalho de conclusão de um aluno de curso técnico, guardado na pasta de documentos, foi apagado por alguém que "limpava" o computador. Em uma das máquinas, um usuário seguiu um tutorial da internet, colou no terminal uma sequência de comandos com `sudo` e o sistema deixou de iniciar. Por fim, ninguém sabia dizer quem tinha feito cada uma dessas coisas: nos registros, todas as ações pertenciam ao mesmo usuário, `telecentro`.

**Análise.** Dona Francisca pediu ajuda a Rafael, que estava fazendo um curso de Linux. Ele identificou três falhas de origem. A primeira era a conta única: sem contas separadas, não há privacidade (todos leem os arquivos de todos), não há proteção (qualquer um apaga o que é do outro) e não há responsabilização (os registros não distinguem as pessoas). A segunda era o privilégio excessivo: a conta de uso geral podia administrar a máquina, de modo que qualquer comando colado da internet rodava com poder total. A terceira era a senha pública, que anulava o próprio sentido de haver uma senha.

Rafael propôs uma reorganização em quatro medidas. Primeira: uma conta de administração, de uso exclusivo de dona Francisca e dos monitores, única com participação no grupo `sudo`, com senha conhecida apenas pelos três e guardada em envelope lacrado na secretaria da associação. Segunda: contas individuais, criadas com `adduser`, para os frequentadores assíduos, como os alunos de cursos a distância, com senha provisória e troca obrigatória no primeiro acesso. Terceira: uma conta `visitante`, sem privilégios, para atendimentos rápidos, acompanhada de um aviso bem visível de que nada deve ser deixado salvo ali e de uma rotina de limpeza diária do diretório pessoal dessa conta. Quarta: um arquivo de orientações colocado em `/etc/skel`, para que toda conta nova nascesse com as regras de uso do espaço e as recomendações de senha.

Na reunião em que apresentou o plano, surgiu uma objeção: criar contas dá trabalho, e parte dos frequentadores tem dificuldade para memorizar senhas. Rafael respondeu que o trabalho de criar uma conta leva dois minutos, enquanto o de reinstalar uma máquina leva uma tarde; e que, para quem tem dificuldade com senhas, frases longas e pessoais funcionam melhor do que códigos. Ficou decidido também que as contas sem uso por mais de seis meses seriam bloqueadas e, depois de um aviso afixado no mural, removidas, com os arquivos entregues ao titular, se ele os solicitasse.

Como o telecentro recebe cópias de documentos pessoais dos moradores, a associação passou a tratar o assunto também como proteção de dados: cada pessoa acessa apenas os próprios arquivos, e a coordenação sabe dizer quem administra as máquinas.

**Questões para reflexão**

1. Quais dos incidentes relatados teriam sido evitados apenas com contas separadas, mesmo que todas continuassem no grupo `sudo`? E quais dependiam da retirada do privilégio de administração?
2. A conta `visitante` é um meio-termo entre praticidade e segurança. Que riscos ela ainda apresenta e que cuidados adicionais você recomendaria?
3. Rafael sugeriu guardar a senha de administração em envelope lacrado. Que vantagens e desvantagens você vê nessa prática em uma organização pequena?
4. Escreva a sequência de comandos que você usaria para criar a conta de um novo aluno, com senha provisória e troca obrigatória, e para bloqueá-la ao final do curso.
5. Se um frequentador pedir para ser incluído no grupo `sudo` porque "precisa instalar um programa", como a coordenação deveria responder?
