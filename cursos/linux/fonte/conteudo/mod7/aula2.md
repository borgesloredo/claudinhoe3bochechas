# Instalando e removendo pacotes com o APT

## Objetivos de aprendizagem

- Atualizar os índices de pacotes com `apt update` e interpretar a saída do comando.
- Localizar programas e obter informações sobre eles com `apt search`, `apt show` e `apt list`.
- Instalar um ou vários pacotes com `apt install`, lendo com atenção a tela de confirmação.
- Diferenciar `apt remove`, `apt purge` e `apt autoremove`, removendo programas sem danificar o sistema.
- Instalar um arquivo `.deb` local resolvendo dependências automaticamente.
- Investigar pacotes instalados com `dpkg` e consultar o histórico de operações em `/var/log/apt/`.

## Introdução

Na aula anterior você montou o mapa: pacotes, dependências, repositórios, índices, assinaturas, e a dupla formada pelo APT e pelo `dpkg`. Agora vamos percorrer esse mapa com as mãos no teclado. Esta é a aula em que você passa a instalar e a remover programas pelo terminal com a mesma naturalidade com que hoje cria diretórios e copia arquivos.

O roteiro segue a ordem em que as coisas acontecem na vida real. Primeiro, você renova a lista do que existe nos repositórios. Depois, procura o programa de que precisa e lê a ficha dele antes de decidir. Então instala, prestando atenção ao que o APT propõe. Mais tarde, quando o programa não for mais necessário, remove, escolhendo entre manter ou apagar as configurações. E, quando ficar em dúvida sobre o que há na máquina, interroga o banco de dados de pacotes e o histórico.

Há uma atitude que vale mais do que todos os comandos desta aula somados: **ler antes de confirmar**. O APT sempre diz o que vai fazer antes de fazer. Ele lista os pacotes que serão instalados, os que serão atualizados e, principalmente, os que serão removidos, e só prossegue depois da sua resposta. Quem lê essa tela nunca é surpreendido; quem aperta Enter no automático, cedo ou tarde, remove o que não devia.

Use uma máquina virtual ou um computador em que você possa instalar e remover programas livremente. Os comandos que alteram o sistema exigem privilégios de administrador e, por isso, aparecem precedidos de `sudo`, como você aprendeu no Módulo 6. Os comandos de consulta dispensam o `sudo`, e é bom hábito não usá-lo quando não é necessário.

## Antes de tudo: atualizar os índices com apt update

Você viu na Aula 1 que o APT trabalha sobre cópias locais dos índices dos repositórios, guardadas em `/var/lib/apt/lists/`. O comando que renova essas cópias é o `apt update`:

```
$ sudo apt update
Atingido:1 http://deb.debian.org/debian trixie InRelease
Obter:2 http://deb.debian.org/debian trixie-updates InRelease [47,3 kB]
Obter:3 http://security.debian.org/debian-security trixie-security InRelease
Obter:4 http://security.debian.org/debian-security trixie-security/main
 amd64 Packages [98,5 kB]
Baixados 193 kB em 1s (164 kB/s)
Lendo listas de pacotes... Pronto
Construindo árvore de dependências... Pronto
Lendo informação de estado... Pronto
7 pacotes podem ser atualizados. Execute 'apt list --upgradable' para vê-los.
```

O nome do comando engana muita gente. **O `apt update` não atualiza nenhum programa.** Ele atualiza apenas a lista do que existe nos repositórios [@debian_apt]. Pense no cardápio de um restaurante: `apt update` é pedir o cardápio do dia; nenhum prato chega à mesa por causa disso. A atualização dos programas propriamente dita é feita por `apt upgrade`, assunto da Aula 3.

Vale a pena aprender a ler a saída, linha a linha:

- **Atingido** (*Hit*, em sistemas em inglês): o APT consultou o repositório e constatou que o índice local já está em dia; nada foi baixado.
- **Obter** (*Get*): havia um índice mais novo, e ele foi baixado. O tamanho aparece entre colchetes.
- **Ign** (*Ignored*): um arquivo opcional não existe naquele repositório. Em geral, não é problema.
- **Err**: houve falha ao acessar o repositório. É o tipo de linha que merece atenção e que estudaremos na Aula 4.

A última linha resume o resultado: informa quantos pacotes instalados têm versão mais nova disponível, ou diz que todos os pacotes estão atualizados.

Por que o comando exige `sudo`, se apenas baixa listas? Porque ele grava em `/var/lib/apt/lists/`, um diretório do sistema que pertence ao root. Sem `sudo`, o APT responde com um erro de permissão negada ao tentar abrir o arquivo de trava.

Quando executar `apt update`? A regra prática é: **sempre antes de instalar ou atualizar qualquer coisa**, se o último `update` não tiver sido feito há pouco. Em um sistema recém-instalado, ou em uma máquina que ficou semanas desligada, pular essa etapa produz erros típicos: "impossível encontrar o pacote", porque o índice local nem sequer conhece o programa, ou erros 404 no *download*, porque o índice aponta para uma versão que o repositório já substituiu.

::: saiba Encadeando o update com a instalação
Você estudou no Módulo 6 o operador `&&`, que executa o segundo comando apenas se o primeiro terminar com sucesso. Ele é muito usado aqui:

```
$ sudo apt update && sudo apt install tree
```

Se o `update` falhar (por falta de rede, por exemplo), a instalação nem começa, e você fica com a mensagem de erro do primeiro comando bem visível na tela.
:::

## Pesquisar e conhecer pacotes antes de instalar

Instalar bem começa por escolher bem. Encontrar, instalar, remover e consultar são as tarefas básicas de qualquer sistema de pacotes [@shotts2019]. O APT oferece três comandos de consulta que não exigem `sudo` e não alteram nada: `apt search` para encontrar, `apt show` para ler a ficha e `apt list` para listar com filtros.

### apt search: encontrar pelo nome ou pela descrição

O `apt search` procura o termo informado nos nomes e nas descrições de todos os pacotes dos índices locais:

```
$ apt search htop
bashtop/stable 0.9.25-1 all
  Resource monitor that shows usage and stats

htop/stable 3.4.1-5 amd64
  visualizador de processos interativo
```

Cada resultado ocupa duas linhas: a primeira traz o nome do pacote, a suíte de origem, a versão e a arquitetura; a segunda, a descrição curta. Se o pacote já estiver instalado, a palavra `[instalado]` aparece ao final da primeira linha.

Como a busca inclui as descrições, termos genéricos devolvem centenas de resultados. Três recursos ajudam a domar a lista:

- a opção `--names-only` restringe a busca aos nomes dos pacotes: `apt search --names-only htop`;
- vários termos são combinados com "e": `apt search editor markdown` devolve apenas pacotes que contêm as duas palavras;
- o resultado pode ser encaminhado a um paginador ou a um filtro, com os *pipes* que você já domina: `apt search pdf | less`.

O termo de busca é interpretado como expressão regular, a mesma linguagem de padrões que você conheceu com o `grep` no Módulo 5 [@debian_apt]. Assim, `apt search --names-only '^vim'` lista apenas os pacotes cujo nome começa com `vim`.

::: exemplo Procurando um programa quando você não sabe o nome
Maria precisa de um programa para juntar e dividir arquivos PDF, mas não sabe como ele se chama no Linux. Ela pesquisa pela função, em inglês, que é o idioma da maioria das descrições:

```
$ apt search pdf merge split
pdfarranger/stable 1.11.1-1 all
  merge, split and re-arrange PDF documents

pdftk-java/stable 3.3.3-2 all
  pdftk port to java - a tool for manipulating PDF documents

qpdf/stable 12.2.0-1 amd64
  tools for transforming and inspecting PDF files
```

A saída foi resumida e as versões são ilustrativas. Em poucos segundos, sem abrir o navegador, ela tem três candidatos mantidos pela distribuição. O próximo passo é ler a ficha de cada um com `apt show`.
:::

### apt show: a ficha completa do pacote

O `apt show` exibe os metadados do pacote, os mesmos campos do arquivo `control` que você conheceu na Aula 1, acrescidos de informações sobre o repositório:

```
$ apt show htop
Package: htop
Version: 3.4.1-5
Priority: optional
Section: utils
Installed-Size: 434 kB
Depends: libc6 (>= 2.38), libncursesw6 (>= 6), libnl-3-200
Suggests: lm-sensors, lsof, strace
Homepage: https://htop.dev/
Download-Size: 152 kB
APT-Sources: http://deb.debian.org/debian trixie/main amd64 Packages
Description: visualizador de processos interativo
 O htop é um visualizador de processos baseado em ncurses, semelhante
 ao top, mas permite rolar a lista vertical e horizontalmente.
```

A saída foi abreviada. Os campos que mais interessam na hora de decidir são:

- `Version`: a versão que seria instalada;
- `Installed-Size` e `Download-Size`: quanto o pacote ocupa depois de instalado e quanto será baixado. Lembre-se de que as dependências somam espaço a esses números;
- `Depends`, `Recommends` e `Suggests`: o que virá junto, o que virá por padrão e o que é apenas sugerido;
- `Section`: a categoria (utilitários, editores, jogos, rede e assim por diante);
- `APT-Sources`: de qual repositório e de qual componente o pacote vem. Confira esse campo sempre que tiver dúvida sobre a origem;
- `Description`: a descrição longa, que costuma explicar bem para que serve o programa.

Ler o campo `Homepage` e a descrição leva um minuto e evita instalar o programa errado. É um hábito de quem administra com cuidado [@hertzog2022].

### apt list: listar com filtros

O `apt list` lista pacotes por nome, aceitando os mesmos caracteres curinga do shell (`*` e `?`), que devem vir entre aspas para que o shell não tente expandi-los, como você viu no Módulo 5. O seu valor está nas opções de filtro:

```
$ apt list --installed | head -5
$ apt list --installed | wc -l
$ apt list --upgradable
$ apt list 'libreoffice*'
$ apt list -a tree
```

A opção `--installed` mostra apenas o que está instalado; `--upgradable`, apenas os pacotes instalados para os quais há versão mais nova; e `-a` (ou `--all-versions`) mostra todas as versões disponíveis de um pacote nos repositórios configurados. A saída tem este formato:

```
$ apt list --installed 'vim*'
vim-common/stable,now 2:9.1.1230-2 all [instalado, automático]
vim-tiny/stable,now 2:9.1.1230-2 amd64 [instalado]
```

Entre colchetes aparece o estado: `instalado` para pacotes que alguém pediu explicitamente, e `instalado, automático` para os que vieram como dependência de outro. Essa distinção, como veremos adiante, é o que permite ao APT limpar dependências que ficaram sem uso.

O quadro a seguir resume os comandos de consulta.

::: quadro titulo=Comandos de consulta do apt | fonte=@debian_apt
| Comando | O que faz | Precisa de sudo |
|---|---|---|
| `apt search TERMO` | procura em nomes e descrições | não |
| `apt show PACOTE` | exibe a ficha do pacote | não |
| `apt list --installed` | lista os pacotes instalados | não |
| `apt list --upgradable` | lista os que têm atualização | não |
| `apt policy PACOTE` | mostra versões e origem | não |
| `apt depends PACOTE` | mostra as dependências | não |
:::

::: atencao
Os comandos de consulta leem os índices locais. Se você pesquisar sem ter executado `apt update` recentemente, verá o retrato do repositório na data da última atualização dos índices. Um programa "que não existe" pode simplesmente ainda não constar na sua cópia do índice, e uma versão exibida pode já ter sido substituída.
:::

## Instalando pacotes com apt install

A sintaxe da instalação é direta: `sudo apt install` seguido do nome de um ou mais pacotes. O que exige aprendizado é a leitura do que o APT responde.

### A primeira instalação, passo a passo

Vamos instalar o `tree`, o utilitário que desenha a árvore de diretórios:

```
$ sudo apt install tree
Lendo listas de pacotes... Pronto
Construindo árvore de dependências... Pronto
Lendo informação de estado... Pronto
Os NOVOS pacotes a seguir serão instalados:
  tree
0 pacotes atualizados, 1 pacotes novos instalados, 0 a serem removidos
 e 0 não atualizados.
É preciso baixar 56,1 kB de arquivos.
Depois desta operação, 115 kB adicionais de espaço em disco serão usados.
Obter:1 http://deb.debian.org/debian trixie/main amd64 tree amd64 2.2.1-1
Baixados 56,1 kB em 0s (402 kB/s)
Selecionando pacote tree previamente não selecionado.
Preparando para desempacotar .../tree_2.2.1-1_amd64.deb ...
Desempacotando tree (2.2.1-1) ...
Configurando tree (2.2.1-1) ...
Processando gatilhos para man-db (2.13.1-1) ...
```

Acompanhe as etapas, que correspondem ao fluxo estudado na Aula 1. Nas três primeiras linhas, o APT lê os índices e o estado atual do sistema. Em seguida, anuncia o plano: um pacote novo, nenhum atualizado, nenhum removido. Informa o tamanho do *download* e o espaço que será ocupado. Baixa o arquivo. A partir daí, as mensagens são do `dpkg`: selecionar, desempacotar e configurar. A última linha mostra um gatilho (*trigger*): o sistema de páginas de manual foi avisado de que há um manual novo para indexar.

Como o `tree` não tem dependências além das que já estavam instaladas, o APT não pediu confirmação: quando o plano se resume exatamente ao que você digitou, ele prossegue direto. A pergunta aparece quando há algo a mais.

::: saiba A aparência muda entre versões do APT
As versões da série 3 do APT, presentes no Debian 13 e nas versões recentes do Ubuntu, reorganizaram a saída em blocos com títulos e colunas, usam cores e destacam em vermelho o que será removido. Em vez da frase "Os NOVOS pacotes a seguir serão instalados", você pode ver algo como:

```
Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
  Download size: 56.1 kB
  Space needed: 115 kB / 20.5 GB available
```

O conteúdo é o mesmo, e os textos podem aparecer traduzidos. Aprenda a localizar as quatro contagens (atualizados, instalados, removidos e não atualizados) e a lista de cada grupo, qualquer que seja o formato.
:::

### Lendo a tela de confirmação

Vejamos agora uma instalação com dependências. O `htop` é um monitor de processos interativo, que você usará no Módulo 8:

```
$ sudo apt install htop
Os pacotes adicionais seguintes serão instalados:
  libnl-3-200 libnl-genl-3-200
Pacotes sugeridos:
  lm-sensors lsof strace
Os NOVOS pacotes a seguir serão instalados:
  htop libnl-3-200 libnl-genl-3-200
0 pacotes atualizados, 3 pacotes novos instalados, 0 a serem removidos
 e 0 não atualizados.
É preciso baixar 241 kB de arquivos.
Depois desta operação, 748 kB adicionais de espaço em disco serão usados.
Você quer continuar? [S/n]
```

Essa tela é o ponto de decisão. A figura a seguir destaca o que conferir em cada trecho.

::: figura tipo=fluxo | titulo=Roteiro de leitura da tela de confirmação
Pacotes adicionais: dependências que virão junto com o que você pediu
Pacotes sugeridos: dicas que não serão instaladas
Novos pacotes: a lista completa do que será instalado
Pacotes removidos: se esta lista existir, leia nome por nome
Contagens: confira principalmente o número de removidos
Espaço em disco: veja se cabe na partição
Resposta: S para aceitar ou n para desistir
:::

O grupo que exige mais atenção é o dos **pacotes que serão removidos**. Em uma instalação normal, ele não aparece. Quando aparece, significa que o programa pedido conflita com algo instalado. Pode ser legítimo (trocar um programa por outro que cumpre a mesma função), mas pode ser o prenúncio de um desastre. Se a lista de removidos for longa ou contiver nomes que você não reconhece, responda `n`.

Sobre a pergunta final: a letra maiúscula entre colchetes indica a resposta padrão. Em `[S/n]`, pressionar Enter equivale a "sim". Em sistemas configurados em inglês, a pergunta é `[Y/n]`.

### Vários pacotes, resposta automática e simulação

Para instalar vários pacotes de uma vez, liste os nomes separados por espaço. O APT calcula uma solução única para o conjunto, o que é mais rápido e mais seguro do que instalar um a um:

```
$ sudo apt install tree htop vim
```

A opção `-y` (ou `--yes`) responde "sim" automaticamente à pergunta de confirmação. Ela é útil em scripts e em roteiros de preparação de máquinas, mas elimina justamente a sua oportunidade de ler o plano. No uso interativo, evite-a. O próprio APT se protege contra os casos mais graves: mesmo com `-y`, ele aborta se a operação exigir a remoção de pacotes essenciais ao sistema.

Mais valiosa para quem está aprendendo é a opção `-s` (ou `--simulate`), que mostra tudo o que seria feito sem fazer nada. Como nada é alterado, nem precisa de `sudo`:

```
$ apt install -s gimp
```

Use a simulação sempre que quiser saber o tamanho do impacto de uma instalação ou de uma remoção antes de se comprometer com ela.

### Versão específica e reinstalação

Normalmente o APT instala a **versão candidata**, isto é, a mais nova disponível nos repositórios configurados, respeitadas as prioridades. Para ver quais versões existem, use `apt list -a PACOTE` ou `apt policy PACOTE`. Para pedir uma versão determinada, acrescente o sinal de igual e a versão ao nome:

```
$ apt list -a nginx
$ sudo apt install nginx=1.26.3-3+deb13u1
```

Esse recurso serve, por exemplo, para voltar à versão anterior de um programa cuja atualização trouxe um defeito, desde que a versão antiga ainda esteja em algum repositório configurado. Use com parcimônia: uma versão fixada à mão pode exigir versões específicas das dependências, e o APT avisará se não conseguir satisfazê-las.

Para reinstalar um pacote já instalado (porque um arquivo dele foi apagado ou corrompido, por exemplo), use `apt reinstall`, ou a forma equivalente `apt install --reinstall`:

```
$ sudo apt reinstall tree
```

A reinstalação baixa o pacote de novo e reescreve os seus arquivos. Os arquivos de configuração que você tiver alterado em `/etc` são preservados.

::: exemplo Instalando o Vim completo
Em muitas instalações do Debian, o comando `vi` é atendido pelo pacote `vim-tiny`, uma versão reduzida do editor. Para ter o Vim completo, com realce de sintaxe e os recursos que você praticou no Módulo 6, instale o pacote `vim`:

```
$ sudo apt install vim
Os pacotes adicionais seguintes serão instalados:
  vim-runtime
Pacotes sugeridos:
  ctags vim-doc vim-scripts
Os NOVOS pacotes a seguir serão instalados:
  vim vim-runtime
0 pacotes atualizados, 2 pacotes novos instalados, 0 a serem removidos
 e 0 não atualizados.
É preciso baixar 8.900 kB de arquivos.
Depois desta operação, 41,5 MB adicionais de espaço em disco serão usados.
Você quer continuar? [S/n] S
```

Os números são ilustrativos. Repare que o pacote `vim-runtime`, com os arquivos de apoio do editor, é uma dependência e vem automaticamente. O `vim-tiny` não foi removido: os dois podem coexistir, e o sistema passa a usar o mais completo como padrão.
:::

### Quando o pacote não é encontrado

A mensagem de erro mais comum para quem começa é esta:

```
$ sudo apt install libreofice
E: Impossível encontrar o pacote libreofice
```

Antes de concluir que o programa não existe, percorra uma pequena lista de verificação:

1. **O nome está correto?** No exemplo, falta uma letra. Nomes de pacotes usam apenas letras minúsculas, algarismos, hífen, ponto e sinal de mais. Use `apt search` para confirmar a grafia.
2. **Os índices estão atualizados?** Execute `sudo apt update` e tente de novo.
3. **O componente está habilitado?** Um programa do componente `contrib` ou `non-free` do Debian, ou do `universe` do Ubuntu, só aparece se o componente constar nos arquivos de fontes.
4. **O nome do pacote é diferente do nome do programa?** Às vezes o comando se chama de um jeito e o pacote de outro. O `apt search` com uma palavra da descrição costuma resolver.

No Ubuntu, quando você digita um comando que não está instalado, o próprio shell costuma sugerir o pacote que o contém e a linha de instalação correspondente. É uma ajuda conveniente, fornecida por um pacote chamado `command-not-found`.

## Pacotes recomendados, sugeridos e automáticos

Você viu na Aula 1 que os metadados distinguem dependências, recomendações e sugestões. Agora veremos como controlar esse comportamento na prática e como o APT mantém registro do motivo pelo qual cada pacote foi instalado.

### Instalando sem os recomendados

Por padrão, o `apt install` traz os pacotes recomendados. Na maioria das situações, esse é o comportamento desejável: as recomendações existem porque, sem elas, o programa funciona de modo incompleto para o usuário típico. Em máquinas com pouco espaço em disco, em servidores e em contêineres, porém, é comum querer apenas o mínimo. A opção `--no-install-recommends` atende a esse caso:

```
$ sudo apt install --no-install-recommends gimp
```

Compare o plano de instalação com e sem a opção, usando a simulação (`-s`), e você verá a diferença no número de pacotes e no espaço ocupado. Se depois sentir falta de um recurso, basta instalar pelo nome o pacote recomendado que ficou de fora.

O caminho inverso também existe: a opção `--install-suggests` instala, além dos recomendados, os sugeridos. Raramente é uma boa ideia, porque as sugestões costumam puxar suas próprias sugestões, e o volume cresce depressa.

::: tabela titulo=Comportamento do apt install diante de cada tipo de relação
| Relação | Padrão | Com `--no-install-recommends` | Com `--install-suggests` |
|---|---|---|---|
| Depende | instala | instala | instala |
| Recomenda | instala | não instala | instala |
| Sugere | só informa | só informa | instala |
:::

### Manual ou automático: por que isso importa

Para cada pacote instalado, o APT guarda uma marca: **manual**, se você pediu o pacote pelo nome, ou **automático**, se ele entrou apenas para satisfazer a dependência de outro [@debian_reference]. A marca aparece no `apt list --installed` e no campo `APT-Manual-Installed` do `apt show`.

Essa contabilidade é o que permite a limpeza inteligente. Quando você remove um programa, as bibliotecas que só existiam por causa dele continuam no disco, marcadas como automáticas e agora sem ninguém que dependa delas. O comando `apt autoremove`, que veremos a seguir, localiza e remove exatamente esses pacotes órfãos.

O comando `apt-mark` consulta e altera as marcas:

```
$ apt-mark showmanual | head
$ apt-mark showauto | wc -l
$ sudo apt-mark manual libnl-3-200
$ sudo apt-mark auto libnl-3-200
```

A lista de `apt-mark showmanual` é um retrato útil do que você escolheu ter na máquina. Guardá-la em um arquivo é uma forma simples de documentar a instalação e de reproduzi-la em outro computador. Uma observação: os pacotes instalados pelo instalador da distribuição também costumam aparecer como manuais, de modo que a lista inclui mais do que aquilo que você digitou.

::: exemplo Instalando o LibreOffice em português
A suíte de escritório é um bom exemplo de programa dividido em muitos pacotes. O metapacote `libreoffice` traz todos os componentes; quem quer só o editor de textos e a planilha pode pedir os componentes pelo nome. Os pacotes de idioma são separados:

```
$ apt search --names-only 'libreoffice.*pt-br'
libreoffice-help-pt-br/stable 4:25.2.3-2 all
  office productivity suite -- Brazilian Portuguese help

libreoffice-l10n-pt-br/stable 4:25.2.3-2 all
  office productivity suite -- Brazilian Portuguese language package

$ sudo apt install libreoffice-writer libreoffice-calc \
  libreoffice-l10n-pt-br libreoffice-help-pt-br
```

A barra invertida ao final da linha apenas continua o comando na linha seguinte. O APT apresentará uma lista longa de pacotes adicionais (o núcleo da suíte, bibliotecas, fontes tipográficas) e pedirá confirmação. Leia as contagens: muitos pacotes novos, nenhum removido. É uma instalação grande, de algumas centenas de megabytes, mas sem nada de anormal.
:::

## Removendo pacotes: remove, purge e autoremove

Remover programas é tão rotineiro quanto instalar, e é na remoção que acontecem os acidentes mais sérios. O APT oferece três comandos, com propósitos diferentes. Entender a diferença entre eles é um dos objetivos centrais desta aula.

### apt remove: tira o programa, guarda a configuração

O `apt remove` desinstala o pacote, apagando os seus executáveis, bibliotecas e dados, mas **preserva os arquivos de configuração de sistema**, aqueles que ficam em `/etc`. A lógica é permitir que você reinstale o programa depois e o encontre configurado como estava [@hertzog2022].

```
$ sudo apt remove htop
Os pacotes a seguir foram instalados automaticamente e já não são
 necessários:
  libnl-3-200 libnl-genl-3-200
Utilize 'sudo apt autoremove' para os remover.
Os pacotes a seguir serão REMOVIDOS:
  htop
0 pacotes atualizados, 0 pacotes novos instalados, 1 a serem removidos
 e 0 não atualizados.
Depois desta operação, 434 kB de espaço em disco serão liberados.
Você quer continuar? [S/n]
```

Dois detalhes nessa saída. Primeiro, o APT lembra que há pacotes automáticos que ficarão sem uso e indica o comando para removê-los. Segundo, a palavra REMOVIDOS vem em maiúsculas (e, nas versões recentes, em vermelho) para chamar a sua atenção.

### apt purge: tira o programa e a configuração

O `apt purge` faz tudo o que o `remove` faz e apaga também os arquivos de configuração de sistema do pacote. É a escolha quando você não pretende voltar a usar o programa ou quando quer reinstalá-lo "do zero", porque suspeita de que a configuração está estragada.

```
$ sudo apt purge htop
```

Na tela de confirmação, os pacotes que serão expurgados aparecem com um asterisco ao lado do nome. Se o pacote já tiver sido removido com `remove`, você ainda pode executar `apt purge` sobre ele para eliminar a configuração que ficou.

Um ponto que confunde muita gente: **nem `remove` nem `purge` tocam nos arquivos do seu diretório pessoal**. As preferências que um programa grava em `~/.config`, `~/.local/share` ou em arquivos ocultos na sua pasta pessoal pertencem a você, e não ao pacote. O sistema de pacotes só gerencia o que ele próprio instalou. Se quiser apagar essas preferências, faça-o à mão, com os comandos do Módulo 5 e com a cautela de sempre.

::: quadro titulo=Diferenças entre remove, purge e autoremove | fonte=@debian_apt
| Comando | Programa | Configuração em /etc | Dependências órfãs |
|---|---|---|---|
| `apt remove PACOTE` | apaga | mantém | mantém |
| `apt purge PACOTE` | apaga | apaga | mantém |
| `apt autoremove` | não se aplica | mantém | apaga |
| `apt autoremove --purge` | não se aplica | apaga | apaga |
:::

### apt autoremove: a faxina das dependências

O `apt autoremove` remove os pacotes marcados como automáticos dos quais nenhum pacote instalado depende mais:

```
$ sudo apt autoremove
Os pacotes a seguir serão REMOVIDOS:
  libnl-3-200 libnl-genl-3-200
0 pacotes atualizados, 0 pacotes novos instalados, 2 a serem removidos
 e 0 não atualizados.
Depois desta operação, 314 kB de espaço em disco serão liberados.
Você quer continuar? [S/n]
```

É possível combinar as operações: `sudo apt remove --autoremove htop` (ou `sudo apt autoremove htop`) remove o programa e, na mesma passada, as dependências que ficariam órfãs. Com `--purge`, apaga também as configurações.

O `autoremove` também é responsável por eliminar versões antigas do núcleo do sistema que se acumulam após as atualizações, assunto da Aula 3.

::: atencao
O `apt autoremove` é seguro quando as marcas de manual e automático refletem a realidade, mas não é infalível. Se, por algum motivo, um pacote que você usa diretamente estiver marcado como automático, ele entrará na lista de remoção assim que perder o último pacote que dependia dele. Por isso, a regra vale também aqui: leia a lista antes de confirmar. Se reconhecer nela um programa que você usa, responda `n` e marque-o como manual com `sudo apt-mark manual NOME`.
:::

### Remover com segurança: o caso das bibliotecas

A armadilha clássica da remoção é pedir a retirada de um pacote do qual muitos outros dependem. O APT não deixa o sistema inconsistente: para remover uma biblioteca, ele precisa remover todos os programas que precisam dela, e é isso que propõe.

::: exemplo O que acontece ao remover um pacote central
Imagine que alguém, querendo "limpar" o sistema, decide remover o pacote `libreoffice-core`. Antes de fazer de verdade, vale simular:

```
$ apt remove -s libreoffice-core
Os pacotes a seguir serão REMOVIDOS:
  libreoffice-base-core libreoffice-calc libreoffice-core
  libreoffice-draw libreoffice-gnome libreoffice-gtk3
  libreoffice-impress libreoffice-math libreoffice-writer
0 pacotes atualizados, 0 pacotes novos instalados, 9 a serem removidos
 e 0 não atualizados.
```

Um pedido de remoção de um pacote resultou em nove remoções: a suíte inteira. Com bibliotecas do ambiente gráfico, a lista pode chegar a centenas de pacotes e incluir o próprio ambiente de trabalho. A simulação mostrou o estrago sem causá-lo. Moral: se a lista de removidos for maior do que você esperava, a resposta é `n`.
:::

Três práticas resumem a remoção segura. A primeira: na dúvida, simule com `-s`. A segunda: remova aplicativos, não bibliotecas; as bibliotecas saem sozinhas com o `autoremove` quando deixam de ser necessárias. A terceira: não remova pacotes cuja função você desconhece só porque o nome parece estranho. Consulte antes com `apt show` e com `apt rdepends`, que mostra quem depende dele.

### Restos de configuração

Depois de um `apt remove`, o pacote fica em um estado intermediário: removido, mas com arquivos de configuração presentes. Na listagem do `dpkg`, que veremos a seguir, esse estado aparece com as letras `rc`. Para listar e expurgar esses restos:

```
$ dpkg -l | grep '^rc'
$ sudo apt purge NOME-DO-PACOTE
```

Não há prejuízo em deixar esses resíduos; eles ocupam pouquíssimo espaço. A limpeza é uma questão de organização.

## Instalando um arquivo .deb local

Há situações em que o programa não está no repositório e o fabricante oferece um arquivo `.deb` para *download* no site oficial. É o caso de alguns programas proprietários de videoconferência, de alguns navegadores e de aplicativos de certos órgãos e bancos. Você já sabe, pela Aula 1, que o `dpkg` instala arquivos `.deb`, mas não busca dependências. A boa notícia é que o `apt` também aceita arquivos locais e, nesse caso, resolve as dependências consultando os repositórios [@debian_apt]:

```
$ cd ~/Downloads
$ sudo apt install ./programa_1.4.2_amd64.deb
```

O `./` no início é indispensável. É ele que diz ao APT que o argumento é um caminho de arquivo, e não o nome de um pacote a ser procurado nos repositórios. Sem ele, o APT procura um pacote chamado `programa_1.4.2_amd64.deb` nos índices e responde que não o encontrou. Um caminho absoluto, como `/home/maria/Downloads/programa_1.4.2_amd64.deb`, também funciona.

Antes de instalar um `.deb` avulso, faça três verificações, usando os comandos da Aula 1:

1. **Origem.** O arquivo veio do site oficial do fabricante, acessado por endereço digitado ou por favorito, e não por um resultado patrocinado de busca? A cartilha do CERT.br recomenda obter programas somente de fontes confiáveis [@certbr]. Se o site publica o resumo SHA-256 do arquivo, compare-o com o resultado de `sha256sum`, como você fez no Módulo 6.
2. **Conteúdo.** Execute `dpkg --info ./arquivo.deb` para ler os metadados e `dpkg -c ./arquivo.deb` para listar os arquivos. Um programa comum não deveria, por exemplo, sobrescrever arquivos centrais do sistema.
3. **Arquitetura e distribuição.** Confira se o pacote é para a sua arquitetura (`amd64`, na maioria dos computadores pessoais) e se o fabricante indica compatibilidade com a sua distribuição e versão.

::: atencao
Um pacote `.deb` avulso não recebe atualizações automáticas, a menos que ele próprio configure um repositório do fabricante durante a instalação (alguns fazem isso; verifique o diretório `/etc/apt/sources.list.d/` depois de instalar). Se não configurar, caberá a você voltar ao site periodicamente para baixar versões novas. Programas desatualizados que acessam a internet são um risco de segurança. Sempre que houver alternativa equivalente no repositório oficial, prefira-a.
:::

Nas interfaces gráficas, dar dois cliques em um arquivo `.deb` costuma abrir a loja de aplicativos ou um instalador próprio, que faz o mesmo trabalho. O resultado é idêntico ao do comando; a vantagem do terminal é mostrar com clareza o que será instalado junto.

## Investigando o que está instalado com o dpkg

O APT é a ferramenta para conversar com os repositórios. Para interrogar o que **já está na máquina**, a ferramenta mais direta é o `dpkg`, que consulta o banco de dados local. Quatro opções resolvem a maior parte das dúvidas e não exigem `sudo` [@hertzog2022].

### dpkg -l: a lista de pacotes e seus estados

```
$ dpkg -l 'vim*'
Desejado=Desconhecido/Instalar/Remover/Expurgar/Manter
| Status=Não/Inst/Arqs-conf/Desempac/Meio-conf/Meio-inst/Aguard/Pend
|/ Erro?=(nenhum)/Reinst-requerido (Status,Erro: maiúsculas=ruim)
||/ Nome          Versão          Arquitet. Descrição
+++-=============-===============-=========-==========================
ii  vim           2:9.1.1230-2    amd64     Vi IMproved - enhanced vi
ii  vim-common    2:9.1.1230-2    all       Vi IMproved - Common files
ii  vim-runtime   2:9.1.1230-2    all       Vi IMproved - Runtime files
rc  vim-tiny      2:9.1.1230-2    amd64     Vi IMproved - compact
```

As duas primeiras letras de cada linha formam um código. A primeira letra é o **estado desejado** (o que se pediu ao sistema) e a segunda é o **estado atual**. As combinações mais comuns, descritas na documentação de referência do Debian [@debian_reference], são:

- `ii`: instalar e instalado. É o estado normal de um pacote em uso;
- `rc`: remover e arquivos de configuração. O pacote foi removido, mas a configuração permanece;
- `un`: desconhecido e não instalado. O sistema conhece o nome, mas o pacote não está presente;
- `hi`: manter e instalado. O pacote está "segurado" contra atualizações, recurso da Aula 3;
- `iU` ou `iF`: instalar e desempacotado, ou instalar e meio configurado. São sinais de instalação interrompida, tratados na Aula 4.

Sem argumento, `dpkg -l` lista tudo, e convém paginar com `less` ou filtrar com `grep`. A figura a seguir mostra um exemplo de consulta filtrada.

::: figura tipo=terminal | titulo=Consultando pacotes instalados com dpkg -l e grep
maria@notebook:~$ dpkg -l | grep -i libreoffice | head -5
ii  libreoffice-calc      4:25.2.3-2  amd64  office productivity suite
ii  libreoffice-common    4:25.2.3-2  all    office productivity suite
ii  libreoffice-core      4:25.2.3-2  amd64  office productivity suite
ii  libreoffice-writer    4:25.2.3-2  amd64  office productivity suite
ii  libreoffice-l10n-pt-br 4:25.2.3-2 all    office productivity suite
maria@notebook:~$ dpkg -l | grep -c '^ii'
1874
:::

### dpkg -L: que arquivos este pacote instalou?

A opção `-L` (maiúscula) lista todos os arquivos que pertencem a um pacote instalado:

```
$ dpkg -L tree
/.
/usr
/usr/bin
/usr/bin/tree
/usr/share
/usr/share/doc
/usr/share/doc/tree
/usr/share/doc/tree/changelog.Debian.gz
/usr/share/doc/tree/copyright
/usr/share/man/man1/tree.1.gz
```

É a resposta para perguntas como: "instalei o programa, mas como se chama o comando?" (procure o que está em `/usr/bin`), "onde fica o arquivo de configuração?" (procure em `/etc`) e "há documentação?" (procure em `/usr/share/doc`). Um filtro ajuda: `dpkg -L htop | grep bin`.

### dpkg -S: a que pacote pertence este arquivo?

A opção `-S` faz o caminho inverso: dado um arquivo, informa o pacote que o instalou.

```
$ dpkg -S /usr/bin/tree
tree: /usr/bin/tree
$ dpkg -S /bin/ls
coreutils: /usr/bin/ls
```

Combinada com o comando `which`, que você conheceu no Módulo 5, ela responde à pergunta "de onde veio este comando?": `dpkg -S $(which htop)`. Se o arquivo não pertencer a nenhum pacote, o `dpkg` diz que não encontrou caminho correspondente; é o que ocorre com arquivos criados por você ou por programas instalados fora do sistema de pacotes.

### dpkg -s: o estado e a ficha de um pacote instalado

A opção `-s` (minúscula) mostra o estado e os metadados de um pacote instalado, de modo parecido com o `apt show`, mas lendo o banco de dados local:

```
$ dpkg -s tree | head -4
Package: tree
Status: install ok installed
Priority: optional
Section: utils
```

A linha `Status: install ok installed` é a forma por extenso do código `ii`.

::: saiba Arquivos que não estão instalados
O `dpkg -S` só conhece arquivos de pacotes instalados. Para descobrir que pacote **disponível no repositório** contém determinado arquivo ou comando, existe a ferramenta `apt-file`, que precisa ser instalada (`sudo apt install apt-file`) e ter o seu índice próprio baixado (`sudo apt-file update`). Depois disso, `apt-file search bin/pdfunite` informa em que pacote está o comando procurado.
:::

## O histórico das operações em /var/log/apt

Tudo o que o APT faz fica registrado. Esse registro é precioso em duas situações: quando algo parou de funcionar e você quer saber o que mudou no sistema, e quando você precisa lembrar o que instalou há três semanas.

O arquivo principal é `/var/log/apt/history.log`. Cada operação gera um bloco como este:

```
$ less /var/log/apt/history.log

Start-Date: 2026-12-04  10:15:32
Commandline: apt install htop
Requested-By: maria (1000)
Install: htop:amd64 (3.4.1-5), libnl-3-200:amd64 (3.11.0-2, automatic),
 libnl-genl-3-200:amd64 (3.11.0-2, automatic)
End-Date: 2026-12-04  10:15:38
```

Os campos dizem quando a operação começou e terminou, qual foi a linha de comando, qual usuário a solicitou por meio do `sudo` e o que foi instalado, atualizado, removido ou expurgado, com as versões. Os pacotes que entraram como dependência trazem a palavra `automatic`.

Como se trata de um arquivo de texto, as ferramentas dos módulos anteriores se aplicam diretamente. Alguns exemplos:

```
$ grep 'Commandline' /var/log/apt/history.log | tail
$ grep -B3 -A3 'Remove:' /var/log/apt/history.log
$ zgrep 'Commandline' /var/log/apt/history.log.*.gz
```

O primeiro comando lista as últimas linhas de comando registradas. O segundo mostra as remoções, com três linhas de contexto antes e depois. O terceiro pesquisa nos arquivos antigos: os logs são rotacionados periodicamente, e as versões anteriores ficam compactadas, com nomes como `history.log.1.gz`. O `zgrep` é um `grep` que lê arquivos compactados com `gzip`.

Existem dois registros complementares. O arquivo `/var/log/apt/term.log` guarda a saída de terminal de cada operação, isto é, as mensagens do `dpkg` e dos scripts de manutenção; é onde se procura a mensagem de erro exata de uma instalação que falhou. E o arquivo `/var/log/dpkg.log` registra, linha a linha e com horário, cada mudança de estado de cada pacote, inclusive as feitas diretamente com o `dpkg`, que não passam pelo histórico do APT [@nemeth2018].

::: exemplo Descobrindo o que mudou ontem
O navegador de Maria passou a apresentar um comportamento estranho hoje de manhã. Antes de procurar culpados, ela verifica o que foi alterado no sistema nas últimas horas:

```
$ grep -A4 'Start-Date: 2026-12-03' /var/log/apt/history.log
Start-Date: 2026-12-03  19:02:11
Commandline: apt upgrade
Requested-By: maria (1000)
Upgrade: firefox-esr:amd64 (140.5.0esr-1~deb13u1, 140.6.0esr-1~deb13u1)
End-Date: 2026-12-03  19:02:40
```

O histórico mostra que o navegador foi atualizado na noite anterior, com a versão antiga e a nova entre parênteses. Agora ela tem uma hipótese concreta para investigar e os números de versão exatos para pesquisar na documentação da distribuição. As versões do exemplo são ilustrativas.
:::

A figura a seguir resume o ciclo de vida de um pacote na sua máquina, do momento em que você o descobre até a remoção.

::: figura tipo=ciclo | titulo=Ciclo de vida de um pacote no sistema
Atualizar índices: apt update
Pesquisar e avaliar: apt search e apt show
Instalar: apt install
Usar e investigar: dpkg -L e dpkg -S
Remover: apt remove ou apt purge
Limpar: apt autoremove
:::

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** percorrer o ciclo completo de pesquisa, instalação, investigação e remoção de programas, registrando o que o APT informa em cada etapa. Tempo estimado: 1 hora e 30 minutos. Use, de preferência, a sua máquina virtual. Registre comandos e observações em `~/curso/mod7/aula2.txt`.

1. Atualize os índices com `sudo apt update`. Anote quantas linhas começaram com "Atingido" e quantas com "Obter", e copie a última linha da saída.
2. Antes de instalar qualquer coisa, salve um retrato do sistema: `apt-mark showmanual > ~/curso/mod7/manuais-antes.txt` e `dpkg -l | grep -c '^ii'`. Anote o número de pacotes instalados.
3. Pesquise um monitor de sistema com `apt search --names-only htop` e leia a ficha com `apt show htop`. Anote a versão, o tamanho instalado, as dependências e as sugestões.
4. Simule a instalação com `apt install -s htop`. Anote quantos pacotes seriam instalados e quais são dependências.
5. Instale de verdade: `sudo apt install htop`. Compare a tela de confirmação com a simulação. Execute `htop`, observe a tela e saia com a tecla `q`.
6. Descubra o que foi instalado: `dpkg -L htop | grep bin`, depois `dpkg -S $(which htop)`. Anote o caminho do executável e o nome do pacote que o contém.
7. Verifique as marcas com `apt list --installed 'libnl*' htop`. Quais pacotes estão como automáticos?
8. Instale três programas de uma vez: `sudo apt install tree cowsay sl`. Teste cada um (`tree ~/curso`, `cowsay "Aprendendo APT"`, `sl`). Se algum comando não for encontrado, use `dpkg -L` para descobrir onde o executável foi instalado; em algumas distribuições, jogos e brincadeiras ficam em `/usr/games`.
9. Compare o plano de instalação de um programa grande com e sem recomendados, apenas simulando: `apt install -s inkscape | tail -5` e `apt install -s --no-install-recommends inkscape | tail -5`. Anote a diferença no número de pacotes.
10. Consulte o histórico: `tail -30 /var/log/apt/history.log`. Localize os blocos das instalações que você acabou de fazer e identifique os campos estudados.
11. Remova o `sl` com `sudo apt remove sl` e depois verifique o estado com `dpkg -l sl`. Qual é o código de duas letras? Se for `rc`, expurgue com `sudo apt purge sl` e consulte de novo.
12. Remova o `htop` com `sudo apt remove htop`. Leia o aviso sobre pacotes que não são mais necessários. Em seguida, execute `sudo apt autoremove`, lendo a lista antes de confirmar.
13. Simule uma remoção perigosa, sem executá-la: `apt remove -s libc6 | head -30`. Observe o tamanho da lista e a reação do APT. Não execute esse comando sem o `-s`.
14. Baixe um pacote sem instalar (`cd ~/curso/mod7 && apt download cowsay`), remova o programa (`sudo apt purge cowsay`) e reinstale-o a partir do arquivo local com `sudo apt install ./cowsay_*.deb`. Confirme que voltou a funcionar.
15. Refaça o retrato: `apt-mark showmanual > ~/curso/mod7/manuais-depois.txt` e compare os dois arquivos com `diff manuais-antes.txt manuais-depois.txt`, comando que você conheceu no Módulo 6. A diferença corresponde ao que você instalou e manteve?

Ao final, escreva no arquivo de registro um parágrafo respondendo: em qual dos passos a leitura da tela de confirmação foi mais importante, e por quê?

### Exercícios de fixação

**Questão 1.** Um colega diz que executou `sudo apt update` e que, portanto, o sistema dele "está atualizado". O que está errado nessa afirmação?

**Questão 2.** Qual comando mostra a descrição longa, as dependências e o repositório de origem de um pacote, sem instalá-lo?
a) `apt list PACOTE`
b) `apt show PACOTE`
c) `dpkg -L PACOTE`
d) `apt update PACOTE`
e) `dpkg -S PACOTE`

**Questão 3.** Explique a diferença entre `apt remove` e `apt purge`. O que nenhum dos dois apaga?

**Questão 4.** Ao tentar instalar um programa, o APT exibe uma lista de 85 pacotes sob o título "Os pacotes a seguir serão REMOVIDOS". O que isso provavelmente indica e qual deve ser a sua resposta?

**Questão 5.** Por que o comando `sudo apt install programa.deb`, executado no diretório em que o arquivo está, responde que não encontrou o pacote? Como corrigir?

**Questão 6.** Relacione cada pergunta ao comando que a responde: (I) que arquivos o pacote `nano` instalou?; (II) a que pacote pertence o arquivo `/usr/bin/passwd`?; (III) o pacote `vim` está instalado e em que estado?
a) I: `dpkg -S`; II: `dpkg -L`; III: `dpkg -l`
b) I: `dpkg -l`; II: `dpkg -S`; III: `dpkg -L`
c) I: `dpkg -L`; II: `dpkg -S`; III: `dpkg -l`
d) I: `dpkg -L`; II: `dpkg -l`; III: `dpkg -S`
e) I: `dpkg -S`; II: `dpkg -l`; III: `dpkg -L`

**Questão 7.** O que é um pacote marcado como "automático" e que comando remove os pacotes automáticos que ficaram sem uso?

**Questão 8.** Em qual arquivo você procuraria para descobrir em que data e com que comando um programa foi removido do sistema?

### Pesquisa complementar orientada

1. Leia, na página de manual `apt(8)` (com `man apt` ou em manpages.debian.org), as descrições dos comandos `install`, `remove`, `purge` e `autoremove`. Produza uma ficha de consulta de uma página, com a sintaxe de cada comando e um exemplo seu.
2. No livro *The Debian Administrator's Handbook*, disponível em debian-handbook.info, localize o capítulo sobre o sistema de empacotamento e a parte que trata das consultas ao banco de dados do `dpkg`. Liste três opções de consulta que não foram vistas nesta aula e explique para que serve cada uma.
3. Consulte o site de pesquisa de pacotes da sua distribuição (packages.debian.org ou packages.ubuntu.com) e procure um programa da sua área de interesse. Anote em quais versões da distribuição ele existe, em qual componente está e qual é a versão em cada uma. Compare com o que o `apt policy` mostra na sua máquina.

## Resumo da aula

Você aprendeu o ciclo completo de trabalho com pacotes no terminal. Tudo começa com `sudo apt update`, que renova os índices locais e não instala nem atualiza programa algum. Com os índices em dia, `apt search` encontra candidatos, `apt show` exibe a ficha de cada um e `apt list` filtra por estado.

A instalação é feita com `sudo apt install`, que aceita um ou vários nomes, uma versão específica (com `=`) e um arquivo local (com `./`). O APT apresenta o plano e aguarda a confirmação; as opções `-s`, para simular, e `--no-install-recommends`, para instalações enxutas, dão a você controle sobre o resultado. A remoção tem três comandos com papéis distintos: `remove` preserva as configurações de sistema, `purge` as apaga e `autoremove` elimina dependências órfãs.

Para investigar o que está na máquina, o `dpkg` responde com precisão: `-l` lista pacotes e estados, `-L` lista os arquivos de um pacote, `-S` identifica o pacote dono de um arquivo e `-s` mostra a ficha local. E o histórico em `/var/log/apt/history.log` guarda a memória de tudo o que foi feito.

Pontos-chave:

- `apt update` atualiza a lista de pacotes disponíveis, e não os programas.
- Pesquise e leia a ficha antes de instalar: `apt search` e `apt show` não exigem `sudo`.
- Leia a tela de confirmação, em especial a lista de pacotes a remover; na dúvida, responda `n` e simule com `-s`.
- `remove` mantém a configuração em `/etc`; `purge` apaga; nenhum dos dois mexe no seu diretório pessoal.
- `autoremove` limpa dependências automáticas sem uso; confira a lista antes de aceitar.
- Arquivos `.deb` locais são instalados com `sudo apt install ./arquivo.deb`, que resolve as dependências.
- `dpkg -l`, `-L`, `-S` e `-s` consultam o banco de dados local; `/var/log/apt/history.log` registra o histórico.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de empresas são inventados.*

**Contexto.** O escritório Contábil Nogueira & Prado, em Uberlândia, Minas Gerais, tem seis computadores. Há dois anos, por sugestão do sobrinho de um dos sócios, as quatro máquinas da recepção e do arquivo passaram a usar Ubuntu, enquanto as duas que rodam o sistema fiscal continuaram com Windows. Quem cuida da informática é Davi Prado, auxiliar administrativo de 23 anos, que aprendeu o básico de Linux por conta própria.

**Problema.** Em uma segunda-feira, a recepcionista Lúcia Barros avisou que o disco do computador dela estava quase cheio e que o sistema mostrava alertas de pouco espaço. Davi decidiu "fazer uma limpeza". Executou `dpkg -l`, viu centenas de pacotes com nomes iniciados por `lib` que ninguém ali tinha pedido e concluiu que eram "lixo". Escolheu alguns e executou `sudo apt remove` com a opção `-y`, para não ter de responder a cada vez. No terceiro comando, a tela encheu-se de linhas. Quando terminou, o ambiente gráfico havia desaparecido: ao reiniciar, a máquina mostrou apenas uma tela preta com um pedido de usuário e senha em modo texto.

**Análise.** Davi telefonou para Elaine Nogueira, filha de um dos sócios e estudante de sistemas de informação, que foi ao escritório no fim da tarde. Em vez de sair instalando coisas, ela começou pela pergunta certa: o que exatamente foi feito? Entrou com o usuário de Davi no modo texto e abriu o histórico com `less /var/log/apt/history.log`. O último bloco mostrava a linha de comando usada, o horário e, no campo de remoções, mais de duzentos pacotes, entre eles o metapacote do ambiente gráfico e o gerenciador de janelas. A biblioteca escolhida por Davi era usada por quase todos os programas gráficos; para removê-la mantendo o sistema coerente, o APT precisou remover todos eles. A tela de confirmação teria mostrado isso, mas a opção `-y` respondeu "sim" no lugar dele.

A recuperação foi mais simples do que Davi temia, justamente porque o histórico existia. Como a rede cabeada funcionava no modo texto, Elaine executou `sudo apt update` e reinstalou o metapacote do ambiente gráfico da distribuição, que trouxe de volta, como dependências, a maior parte do que havia sido removido. Em seguida, usou a lista de pacotes do campo de remoções do histórico para conferir se algum aplicativo usado no escritório tinha ficado de fora, e reinstalou dois deles pelo nome. Os documentos de Lúcia, guardados no diretório pessoal, não haviam sido tocados em nenhum momento: a remoção de pacotes não alcança os arquivos dos usuários.

Resolvida a emergência, faltava o problema original: o disco cheio. Elaine mostrou que as bibliotecas não eram a causa. Com `du -sh`, verificou que o grande consumo estava em arquivos pessoais duplicados e no cache de pacotes baixados, assunto da próxima aula. Ensinou também o caminho correto para a faxina de pacotes: `sudo apt autoremove`, lendo a lista, em vez de escolher bibliotecas pelo nome.

**Desfecho.** Davi adotou três regras: nunca usar `-y` em comandos de remoção digitados à mão; simular com `-s` qualquer remoção que envolva pacotes desconhecidos; e consultar `apt rdepends` antes de mexer em bibliotecas. O escritório passou a manter uma planilha simples com a data e o motivo de cada instalação ou remoção feita nas máquinas.

**Questões para reflexão**

1. Qual foi o erro de raciocínio de Davi ao classificar os pacotes iniciados por `lib` como "lixo"? Que conceito da Aula 1 ele ignorou?
2. Que informações da tela de confirmação teriam evitado o acidente, se a opção `-y` não tivesse sido usada?
3. Por que o arquivo `/var/log/apt/history.log` foi decisivo para a recuperação? O que teria sido diferente sem ele?
4. Por que os documentos da recepcionista não foram afetados? O que isso ensina sobre a separação entre arquivos do sistema e arquivos dos usuários?
5. Elabore um procedimento de cinco passos para o escritório seguir sempre que for necessário liberar espaço em disco.
