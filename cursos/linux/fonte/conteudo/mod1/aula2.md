# História: do Unix ao GNU e ao Linux

## Objetivos de aprendizagem

- Descrever a origem do Unix nos laboratórios Bell e a importância da linguagem C para a sua difusão.
- Explicar o que foi a cultura *hacker* e por que o software passou a ser fechado na década de 1980.
- Relatar a criação do Projeto GNU e da *Free Software Foundation* e identificar suas principais contribuições.
- Situar o Minix e o trabalho de Linus Torvalds no surgimento do *kernel* Linux.
- Diferenciar *kernel*, sistema operacional e distribuição, e compreender a discussão sobre o nome GNU/Linux.
- Comparar os modelos de desenvolvimento "catedral" e "bazar" e reconhecer os principais marcos do Linux até os dias atuais.

## Introdução

Na aula anterior, você aprendeu o que é software livre e conheceu as quatro liberdades. Ficou faltando uma pergunta: de onde veio essa ideia? Ninguém acorda um dia e decide, do nada, escrever um sistema operacional inteiro e entregá-lo ao mundo com permissão para copiar e modificar. Por trás do Linux há uma história de mais de meio século, com laboratórios de pesquisa, universidades, disputas comerciais, uma impressora que enguiçava e um estudante finlandês que queria aproveitar melhor o computador novo.

Conhecer essa história não é enfeite. Ela explica por que o Linux é do jeito que é. Explica por que os comandos têm nomes curtos e esquisitos, por que "tudo é arquivo", por que existe um usuário chamado `root`, por que há centenas de distribuições em vez de um produto único e por que tanta gente insiste em escrever GNU/Linux com uma barra no meio. Cada uma dessas características é uma herança, e quem conhece a origem entende o presente com muito mais facilidade.

Vamos percorrer o caminho em ordem cronológica. Começamos nos anos 1960, quando computadores ocupavam salas inteiras; passamos pelo nascimento do Unix e da linguagem C; vemos o momento em que o software, antes compartilhado com naturalidade, passou a ser tratado como segredo comercial; acompanhamos a reação de Richard Stallman e o Projeto GNU; e chegamos a 1991, quando Linus Torvalds publicou a primeira versão de seu *kernel*. Depois, seguimos até os dias de hoje.

Ao final, você terá também uma primeira visão de três palavras que serão usadas o tempo todo e que muita gente confunde: *kernel*, sistema operacional e distribuição. O Módulo 2 aprofunda as distribuições; aqui, o objetivo é que você saiba, sem hesitar, o que cada palavra designa.

## Antes do Unix: grandes máquinas e software compartilhado

### Os computadores dos anos 1960

Para entender a origem do Unix, é preciso imaginar um mundo sem computadores pessoais. Na década de 1960, um computador era uma máquina enorme e caríssima, comprada por universidades, governos e grandes empresas. Um único equipamento atendia a uma instituição inteira. No início, o uso era em lote: a pessoa entregava seu programa, muitas vezes em cartões perfurados, a um operador, e voltava horas depois para buscar o resultado impresso. Se houvesse um erro de digitação, era preciso corrigir e entrar na fila novamente.

Para aproveitar melhor essas máquinas, pesquisadores desenvolveram o conceito de **tempo compartilhado** (*time sharing*): várias pessoas, cada uma em um terminal com teclado, usam o mesmo computador ao mesmo tempo, e o sistema operacional alterna rapidamente entre elas, dando a cada uma a impressão de ter a máquina só para si [@tanenbaum2016]. Essa ideia, que hoje parece banal, foi uma revolução, e deixou marcas que você verá no Linux: o sistema nasceu **multiusuário** e **multitarefa**, com contas separadas, senhas e permissões, porque foi pensado para ser dividido entre muitas pessoas. É por isso que você terá um módulo inteiro, o sexto, dedicado a usuários e permissões.

### Software como acessório do hardware

Naquela época, quase ninguém vendia software separadamente. Os fabricantes ganhavam dinheiro com as máquinas, e os programas vinham junto, frequentemente com o código-fonte. Os usuários, em sua maioria cientistas e engenheiros, trocavam programas e correções entre si e com o fabricante. Compartilhar código era a prática normal, não um ato de militância. Guarde essa informação: quando o movimento do software livre surgiu, na década de 1980, ele não estava inventando um costume novo, e sim tentando preservar um costume que estava desaparecendo.

### O projeto Multics

Em meados da década de 1960, três instituições se uniram para criar um sistema de tempo compartilhado ambicioso: o MIT (Instituto de Tecnologia de Massachusetts), a General Electric, que fabricaria o computador, e os laboratórios Bell, o braço de pesquisa da companhia telefônica AT&T. O sistema chamava-se **Multics**. A meta era oferecer computação como um serviço público, à maneira da rede elétrica, para centenas de usuários simultâneos.

O Multics introduziu ideias importantes, mas o projeto ficou complexo, atrasou e custou mais do que o previsto. Em 1969, os laboratórios Bell decidiram sair. Os pesquisadores que haviam trabalhado nele voltaram às suas mesas sem o ambiente de trabalho confortável a que tinham se acostumado. Entre eles estavam Ken Thompson e Dennis Ritchie.

## O nascimento do Unix e da linguagem C

### Um sistema pequeno para uma máquina esquecida

Ken Thompson encontrou nos laboratórios Bell um minicomputador pouco usado e decidiu escrever para ele um sistema operacional mais simples do que o Multics, aproveitando as boas ideias e deixando de lado a complexidade. Dennis Ritchie e outros colegas logo se juntaram a ele. O ano era 1969. O nome do sistema surgiu como brincadeira com o do antecessor: se o Multics pretendia fazer muitas coisas, o novo sistema faria uma coisa de cada vez, e bem feita. Daí veio **Unix**.

O Unix trouxe um conjunto de escolhas de projeto que sobrevivem até hoje no Linux:

- um sistema de arquivos organizado em árvore, com diretórios dentro de diretórios, a partir de uma única raiz;
- o tratamento uniforme de dispositivos e arquivos, resumido na frase "tudo é arquivo", que você estudará no Módulo 5;
- um interpretador de comandos, o *shell*, que é um programa comum, e não parte fixa do sistema, podendo ser trocado;
- muitas ferramentas pequenas, cada uma com uma função, que podem ser combinadas entre si.

Esse último ponto ficou conhecido como **filosofia Unix**: em vez de programas gigantes que tentam fazer tudo, programas pequenos que fazem bem uma tarefa e conversam uns com os outros por meio de texto simples. No Módulo 6, quando você ligar um comando a outro com o símbolo `|`, estará aplicando uma ideia formulada nos laboratórios Bell há mais de cinquenta anos.

### A linguagem C e a portabilidade

Os primeiros sistemas operacionais eram escritos em linguagem de montagem, específica de cada modelo de processador. Mudar de computador significava reescrever tudo. No início da década de 1970, Dennis Ritchie criou a linguagem **C**, que permitia escrever programas de baixo nível, próximos da máquina, mas em uma forma que podia ser compilada para processadores diferentes. Em 1973, o Unix foi reescrito quase inteiramente em C [@silberschatz2015].

A consequência foi enorme. Pela primeira vez, um sistema operacional completo era **portável**: para levá-lo a um computador novo, bastava adaptar o compilador e uma pequena parte do sistema, em vez de começar do zero. O Unix deixou de estar preso a um fabricante. Essa mesma portabilidade explica por que o Linux, escrito em C, roda hoje em equipamentos tão diferentes quanto um supercomputador, um notebook e um roteador.

::: saiba Por que os comandos do Unix têm nomes tão curtos?
Os terminais da época eram máquinas eletromecânicas parecidas com máquinas de escrever, lentas e barulhentas, em que cada tecla exigia esforço. Nomes curtos poupavam tempo e energia: `ls` para listar, `cp` para copiar, `mv` para mover, `rm` para remover. O costume ficou. Quando você estranhar um comando de duas letras no Módulo 5, lembre-se de que ele foi batizado para ser digitado em um teclado duro, e não para ser bonito.
:::

### A difusão nas universidades

A AT&T era, nos Estados Unidos, uma empresa de telefonia sujeita a regras que restringiam sua atuação comercial fora desse setor. Por causa disso, durante vários anos ela não tratou o Unix como produto: licenciava o sistema a universidades por um valor baixo, com o código-fonte incluído. Para os departamentos de computação, foi um presente. Professores passaram a usar o Unix para ensinar sistemas operacionais, e os alunos podiam ler o código de um sistema real, modificá-lo e experimentar.

Uma geração inteira de profissionais se formou assim. E, como tinham o código, as universidades não apenas usavam o Unix: melhoravam-no.

### BSD: o Unix de Berkeley

A contribuição universitária mais importante veio da Universidade da Califórnia em Berkeley. Na segunda metade da década de 1970, um grupo de lá começou a distribuir seu próprio conjunto de melhorias e programas adicionais para o Unix, sob o nome **BSD**, sigla de *Berkeley Software Distribution*. Com o tempo, o BSD tornou-se uma variante completa do sistema, e trouxe avanços decisivos, entre eles a implementação dos protocolos de rede que formam a base da internet [@nemeth2018].

O BSD deixou dois legados para a nossa história. O primeiro são os sistemas livres que descendem dele e existem até hoje, como FreeBSD, NetBSD e OpenBSD; este último é o projeto de origem do OpenSSH, ferramenta de acesso remoto que você conhecerá no Módulo 8. O segundo é a **licença BSD**, uma das primeiras licenças permissivas, que estudaremos na Aula 4. A figura a seguir mostra, de forma simplificada, as principais linhagens que partem do Unix original.

::: figura tipo=arvore | titulo=Linhagens simplificadas a partir do Unix original
Unix (Bell Labs)  # 1969
  System V  # linha comercial da AT&T
    Unix comerciais  # de vários fabricantes
  BSD  # Universidade da Califórnia em Berkeley
    FreeBSD
    NetBSD
    OpenBSD
  Sistemas inspirados no Unix  # código próprio, mesmo desenho
    Minix  # sistema didático
    GNU  # projeto de sistema livre
    Linux  # kernel iniciado em 1991
:::

Repare que GNU e Linux aparecem no ramo dos sistemas **inspirados** no Unix. Eles não contêm o código original dos laboratórios Bell: foram escritos do zero para se comportar como o Unix. Por isso se diz que são sistemas "do tipo Unix" (*Unix-like*).

### Padronização: POSIX

Com tantas variantes, um programa escrito para um Unix muitas vezes não funcionava em outro. Para reduzir o problema, foi criado, no fim da década de 1980, um conjunto de normas chamado **POSIX**, que define como um sistema do tipo Unix deve se comportar: quais comandos básicos existem, quais opções aceitam, que serviços o sistema oferece aos programas [@posix2018]. O Linux segue essas normas em grande medida. Na prática, isso significa que boa parte do que você aprender neste curso sobre o terminal vale também para outros sistemas do tipo Unix, inclusive o macOS e os BSD.

## A cultura hacker e o fechamento do software

### O que era um hacker

Hoje, a palavra *hacker* aparece no noticiário associada a invasão de sistemas e roubo de dados. O sentido original é outro. Nos laboratórios de computação das universidades americanas, a partir dos anos 1960, *hacker* era a pessoa que gostava de explorar os limites do que um sistema podia fazer, que resolvia problemas com engenhosidade e que tinha prazer em programar. Para quem invade sistemas com má intenção, a própria comunidade propôs outra palavra: *cracker* [@raymond2001].

Essa comunidade tinha valores próprios, nunca escritos em um regulamento, mas praticados no cotidiano: a informação deve circular; um bom programa merece ser compartilhado; as pessoas são avaliadas pelo que fazem, e não por títulos; consertar o que está quebrado é melhor do que reclamar. No laboratório de inteligência artificial do MIT, onde Richard Stallman trabalhava desde o início da década de 1970, o sistema usado por todos era mantido pelos próprios pesquisadores, sem senhas e com todo o código à vista.

### O software vira produto

Entre o fim dos anos 1970 e o começo dos anos 1980, o cenário mudou. Os computadores ficaram menores e mais baratos, o mercado cresceu, e o software passou a ser visto como um produto com valor próprio, separado do hardware. Empresas descobriram que podiam ganhar mais vendendo apenas o binário e guardando o código-fonte como segredo industrial. Programadores passaram a assinar acordos de confidencialidade que os proibiam de mostrar o código a colegas de outras instituições.

Com o Unix aconteceu o mesmo. Na década de 1980, livre das restrições anteriores, a AT&T passou a explorá-lo comercialmente, com licenças caras e código restrito. Vários fabricantes lançaram suas próprias versões proprietárias, incompatíveis entre si em diversos detalhes. O sistema que tinha crescido graças ao código aberto nas universidades tornou-se um conjunto de produtos fechados e concorrentes.

### O episódio da impressora

Stallman costuma contar um episódio que, para ele, resumiu a mudança. O laboratório do MIT havia recebido uma impressora nova, que vivia atolando papel. Na impressora anterior, ele tinha modificado o programa de controle para que avisasse os usuários quando houvesse um atolamento, de modo que alguém fosse resolver. Quis fazer o mesmo na nova, mas o programa viera apenas em binário. Ao procurar um pesquisador de outra instituição que tinha o código-fonte, ouviu que ele não poderia entregá-lo, pois havia assinado um acordo de confidencialidade [@stallman2015].

O problema prático era pequeno: uma impressora. O problema de fundo era grande: uma comunidade inteira estava sendo impedida de consertar suas próprias ferramentas e de cooperar. Ao mesmo tempo, a comunidade do laboratório se desfazia, com vários colegas contratados por empresas que desenvolviam produtos fechados. Stallman se viu diante de uma escolha: aderir ao novo modelo, assinando acordos que o impediriam de compartilhar, abandonar a computação ou tentar reconstruir, de outra forma, o ambiente de cooperação que estava desaparecendo.

::: atencao
Ao contar essa história, evite transformá-la em uma disputa entre "mocinhos" e "vilões". As empresas que fecharam seu código agiam dentro da lei e de acordo com uma lógica comercial compreensível. O que o movimento do software livre questionou foi o efeito dessa prática sobre os usuários e sobre a cooperação. Entender os dois lados ajuda a avaliar com equilíbrio as vantagens e as limitações de cada modelo, assunto da próxima aula.
:::

## Richard Stallman, o Projeto GNU e a FSF

### O anúncio de 1983

Em setembro de 1983, Stallman publicou em grupos de discussão eletrônicos uma mensagem anunciando sua intenção de escrever um sistema operacional completo, compatível com o Unix, e entregá-lo livremente a quem quisesse usar. Chamou o sistema de **GNU**, sigla recursiva de *GNU's Not Unix* ("GNU não é Unix"), uma brincadeira típica da cultura *hacker*: o sistema se comportaria como o Unix, mas não conteria nenhuma linha do código proprietário dele. O trabalho começou efetivamente em janeiro de 1984, quando Stallman deixou seu emprego no MIT para que a instituição não pudesse reivindicar direitos sobre o resultado [@stallman_projeto].

Por que imitar o Unix, em vez de criar algo inteiramente novo? Por razões práticas. O Unix já era conhecido e respeitado, tinha um desenho modular, formado por muitas peças pequenas, e era portável. Um sistema compatível poderia ser adotado sem que as pessoas precisassem reaprender tudo. E a modularidade permitia construir o substituto **peça por peça**, com cada componente pronto podendo ser usado de imediato sobre os Unix existentes.

### Construindo um sistema inteiro

Um sistema operacional do tipo Unix é muito mais do que um núcleo. Ele precisa de um compilador, para transformar código-fonte em binário; de um editor de textos, para escrever o código; de um interpretador de comandos; de bibliotecas, que são coleções de funções prontas usadas por todos os programas; e de dezenas de utilitários para copiar arquivos, listar diretórios, procurar texto. O Projeto GNU foi escrevendo essas peças, uma a uma. O quadro a seguir lista algumas das mais importantes; várias delas você usará diretamente neste curso.

::: quadro titulo=Alguns componentes criados pelo Projeto GNU e sua função | fonte=@stallman_projeto
| Componente | Função | Onde aparece neste curso |
|---|---|---|
| GCC | Compilador de C e de outras linguagens | Citado na Aula 1 |
| GNU Emacs | Editor de textos extensível | Módulo 6 (situado) |
| Bash | Interpretador de comandos (*shell*) | Módulos 5 e 8 |
| Coreutils | `ls`, `cp`, `mv`, `rm`, `cat` e outros | Módulos 5 e 6 |
| Biblioteca C (glibc) | Funções básicas usadas pelos programas | Base do sistema |
:::

Além dos programas, o projeto produziu dois textos fundamentais. O primeiro foi o Manifesto GNU, que explicava os motivos do projeto e pedia colaboração. O segundo foi a **Licença Pública Geral GNU** (GNU GPL), cuja primeira versão é de 1989 e que colocou em prática a ideia de *copyleft* que você conheceu na aula passada. A GPL será estudada em detalhe na Aula 4.

### A Free Software Foundation

Em 1985, Stallman e colaboradores criaram a ***Free Software Foundation*** (FSF), uma organização sem fins lucrativos destinada a apoiar o desenvolvimento do GNU e a promover a liberdade dos usuários de software. A fundação passou a empregar programadores, a distribuir os programas, a cuidar das questões jurídicas e a manter a definição de software livre que estudamos na Aula 1.

É interessante notar como a FSF se financiava no início: entre outras fontes, vendendo fitas magnéticas com cópias dos programas GNU e manuais impressos. Isso ilustra, com um caso real, o que discutimos na aula anterior: software livre podia ser vendido desde o primeiro dia, e a venda nunca contradisse a liberdade.

### A peça que faltava

No começo da década de 1990, o sistema GNU estava quase completo. Havia compilador, editor, *shell*, bibliotecas e utilitários, todos livres e de boa qualidade, já usados por muita gente sobre sistemas Unix proprietários. Faltava um componente essencial: o **kernel**, o núcleo do sistema, a parte que conversa diretamente com o hardware.

O Projeto GNU havia começado a desenvolver seu próprio núcleo, chamado **Hurd**, com um desenho arrojado, baseado em um micronúcleo sobre o qual rodariam vários programas servidores. O desenho mostrou-se difícil de implementar e de depurar, e o desenvolvimento se arrastou por anos [@stallman_gnulinux]. O mundo tinha, então, um sistema operacional livre quase inteiro, mas sem o coração. Foi nesse ponto que a história tomou um rumo inesperado.

::: exemplo O que um sistema sem kernel consegue fazer?
Pense em uma oficina mecânica completa: há ferramentas de todos os tipos, bancadas, peças de reposição e mecânicos treinados. Falta apenas uma coisa: energia elétrica. Nenhuma ferramenta funciona. Era essa a situação do GNU por volta de 1990. Os programas existiam e eram bons, mas, para funcionar, precisavam ser instalados sobre o núcleo de um Unix proprietário, que fornecia a "energia". Quem queria um sistema inteiramente livre, do núcleo aos aplicativos, ainda não tinha como montá-lo.
:::

## Minix, Linus Torvalds e o kernel Linux

### Minix: um Unix para a sala de aula

Quando a AT&T restringiu o acesso ao código do Unix, os professores de sistemas operacionais perderam seu principal material didático: já não podiam mostrar aos alunos o código de um sistema real. O professor Andrew Tanenbaum, da Universidade Livre de Amsterdã, resolveu o problema escrevendo seu próprio sistema, do zero, compatível com o Unix do ponto de vista do usuário, mas pequeno o bastante para ser compreendido por um estudante em um semestre. Chamou-o de **Minix** e publicou-o em 1987, acompanhando um livro-texto [@tanenbaum2016].

O Minix rodava nos computadores pessoais da época e seu código-fonte podia ser estudado. Fez enorme sucesso entre estudantes. Tinha, porém, duas limitações para quem queria ir além da sala de aula. A primeira era de propósito: Tanenbaum queria mantê-lo simples, para fins de ensino, e resistia a acrescentar recursos que o tornassem complexo. A segunda era de licença: naquele momento, o Minix não era software livre, pois era vendido junto com o livro e sua redistribuição tinha restrições.

### Um estudante em Helsinque

Em 1991, Linus Torvalds era estudante de Ciência da Computação na Universidade de Helsinque, na Finlândia. Havia comprado um computador pessoal com processador 386, na época um modelo avançado, e instalado nele o Minix. Queria explorar os recursos do processador novo e, entre outras coisas, acessar de casa os computadores da universidade. Começou escrevendo um programa emulador de terminal, que foi crescendo: ganhou a capacidade de ler e gravar arquivos em disco, de alternar entre tarefas, de gerenciar memória. Em algum momento, ele percebeu que estava escrevendo um *kernel*.

Em 25 de agosto de 1991, Torvalds enviou uma mensagem ao grupo de discussão dos usuários de Minix. Contou que estava fazendo um sistema operacional livre para computadores com processador 386, descreveu-o como apenas um passatempo, que não seria grande nem profissional como o GNU, e perguntou que recursos as pessoas gostariam de ver [@torvalds2001]. A modéstia da mensagem contrasta com o que veio depois e virou parte do folclore da computação.

A primeira versão do código, numerada 0.01, foi colocada em um servidor da universidade em setembro daquele ano. O nome que Torvalds havia pensado para o projeto era outro; **Linux**, junção de Linus com Unix, foi o nome dado ao diretório no servidor pelo administrador que hospedou os arquivos, e acabou pegando.

### Três decisões que fizeram diferença

Muitos estudantes escreveram sistemas operacionais de brinquedo. O que fez o de Torvalds crescer? Três decisões, mais do que qualquer qualidade técnica isolada.

A primeira foi **publicar cedo e na internet**. O código saiu incompleto, com poucas funções, mas saiu, e em um lugar de onde qualquer pessoa conectada podia baixá-lo. Quem se interessou pôde testar no próprio computador, encontrar erros e mandar correções.

A segunda foi **usar as ferramentas do GNU**. O Linux era compilado com o GCC, e os primeiros programas a rodar sobre ele foram o Bash e os utilitários do GNU. Torvalds não precisou escrever um sistema inteiro: escreveu a peça que faltava e a encaixou em um conjunto que já existia.

A terceira foi **adotar a GNU GPL**. As primeiras versões saíram com uma licença própria, que proibia a distribuição comercial. No início de 1992, Torvalds trocou-a pela GPL do Projeto GNU. A partir daí, qualquer pessoa ou empresa podia distribuir o Linux, inclusive cobrando, desde que mantivesse o código aberto sob a mesma licença. Isso deu segurança a quem queria contribuir, pois ninguém poderia se apropriar do trabalho coletivo, e abriu caminho para as empresas que, mais tarde, criariam distribuições comerciais.

::: saiba O debate entre Tanenbaum e Torvalds
No começo de 1992, Tanenbaum publicou no grupo de discussão do Minix uma crítica ao desenho do Linux. Para ele, um *kernel* **monolítico**, em que todos os serviços do núcleo rodam juntos em um único programa grande, era um retrocesso em relação aos **micronúcleos**, que mantêm no núcleo apenas o mínimo e deixam o resto para programas separados. Torvalds respondeu defendendo suas escolhas com argumentos práticos de desempenho e simplicidade de implementação. O debate tornou-se um clássico, e os livros de sistemas operacionais ainda discutem as vantagens e desvantagens de cada arquitetura. O Linux continua monolítico, embora permita carregar e descarregar módulos com o sistema em funcionamento.
:::

### De passatempo a projeto mundial

Nos anos seguintes, o número de colaboradores cresceu de dezenas para centenas e depois para milhares. Em 1994 foi lançada a versão 1.0 do *kernel*, considerada estável para uso geral. O projeto ganhou suporte a outros processadores além do 386, a redes, a mais dispositivos. Em 1996 adotou como mascote o pinguim Tux.

Torvalds continua, até hoje, coordenando o desenvolvimento, mas o trabalho é distribuído: há mantenedores responsáveis por cada parte do *kernel*, que recebem e revisam as contribuições antes de encaminhá-las. O código e as versões são publicados no endereço kernel.org, onde qualquer pessoa pode acompanhar o que está em desenvolvimento, quais versões são estáveis e quais têm manutenção de longo prazo [@kernel_org]. A figura a seguir resume os marcos vistos até aqui.

::: figura tipo=linha_tempo | titulo=Do Unix ao Linux, marcos principais
1969 | Thompson e Ritchie iniciam o Unix nos laboratórios Bell
1973 | Unix é reescrito na linguagem C e torna-se portável
1978 | Berkeley distribui a primeira versão do BSD
1983 | Stallman anuncia o Projeto GNU
1985 | Criação da Free Software Foundation
1987 | Tanenbaum publica o Minix para ensino
1989 | Primeira versão da licença GNU GPL
1991 | Torvalds anuncia e publica o kernel Linux
1992 | Linux passa a ser distribuído sob a GPL
1994 | Lançamento do kernel Linux 1.0
:::

## GNU, Linux e a ideia de distribuição

### O encaixe das peças

Quando o *kernel* de Torvalds ficou minimamente utilizável, a combinação foi natural: de um lado, um núcleo livre sem o restante do sistema; de outro, um sistema livre quase completo sem núcleo. Juntos, formavam, pela primeira vez, um sistema operacional do tipo Unix inteiramente livre, que podia ser instalado em um computador pessoal comum.

A figura a seguir mostra, em camadas, como essas peças se organizam em um sistema em funcionamento. Leia de baixo para cima: o hardware é controlado pelo *kernel*; sobre o *kernel* ficam as bibliotecas e as ferramentas básicas; sobre elas, o *shell* e a interface gráfica; no topo, os aplicativos que o usuário vê.

::: figura tipo=camadas | titulo=Camadas de um sistema GNU/Linux em funcionamento | fonte=@ward2021
Aplicativos: navegador, editor de textos, reprodutor de mídia
Interface com o usuário: ambiente gráfico e shell
Ferramentas e bibliotecas do sistema: utilitários GNU, biblioteca C
Kernel Linux: gerencia processos, memória, arquivos e dispositivos
Hardware: processador, memória, disco, rede, periféricos
:::

### Kernel, sistema operacional e distribuição

Chegou a hora de separar três palavras que você ouvirá em todas as aulas.

O **kernel**, ou núcleo, é o programa central do sistema. Ele é carregado quando o computador liga e permanece em execução até o desligamento. Suas tarefas são: decidir qual programa usa o processador em cada instante, distribuir a memória entre os programas, organizar os dados nos discos e intermediar todo acesso aos dispositivos. Os aplicativos nunca falam diretamente com o hardware; pedem ao *kernel*, e ele executa [@ward2021]. Em sentido estrito, **Linux é o nome do kernel**.

O **sistema operacional** é o conjunto formado pelo *kernel* mais os programas básicos que tornam o computador utilizável: bibliotecas, *shell*, utilitários, serviços de inicialização. Um *kernel* sozinho não faz nada visível: não tem como receber um comando seu nem como mostrar um arquivo. A definição exata do que entra ou não na expressão "sistema operacional" varia entre os autores, e os livros da área reconhecem essa imprecisão.

A **distribuição** é o sistema operacional montado, testado e empacotado por alguém, pronto para instalar. Uma distribuição reúne o *kernel* Linux, as ferramentas GNU, um instalador, um sistema de gerenciamento de programas, ambientes gráficos e milhares de aplicativos, tudo ajustado para funcionar em conjunto. Debian, Ubuntu, Fedora, openSUSE e Linux Mint são exemplos. O Debian, por exemplo, apresenta-se como um sistema operacional livre completo, que vai muito além do núcleo [@debian_sobre].

O quadro a seguir resume os três termos, com um exemplo e uma analogia para cada um.

::: quadro titulo=Kernel, sistema operacional e distribuição
| Termo | O que é | Exemplo | Analogia |
|---|---|---|---|
| *Kernel* | Núcleo que controla o hardware | Linux | Motor do carro |
| Sistema operacional | Núcleo mais programas básicos | GNU com Linux | Carro montado, que anda |
| Distribuição | Sistema completo, pronto para instalar | Debian, Ubuntu, Fedora | Modelo vendido na concessionária |
:::

::: exemplo Quando alguém pergunta "qual Linux você usa?"
Na conversa do dia a dia, a pergunta "qual Linux você usa?" quer saber a **distribuição**, e a resposta esperada é algo como "Ubuntu" ou "Debian". Já em um chamado de suporte técnico, podem pedir a **versão do kernel**, que é outra informação. Em um sistema instalado, as duas são obtidas com comandos diferentes:

```
$ uname -r
6.12.48+deb13-amd64
$ grep PRETTY_NAME /etc/os-release
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
```

O primeiro comando mostra a versão do *kernel* em execução. O segundo lê, no arquivo `/etc/os-release`, o nome da distribuição: neste exemplo, o Debian 13. Os números exatos variam de uma máquina para outra e mudam a cada atualização; o importante é perceber que são duas informações distintas. Você praticará esses comandos a partir do Módulo 5.
:::

### A questão do nome: Linux ou GNU/Linux?

Se o sistema é formado por um *kernel* chamado Linux e por um conjunto de ferramentas vindas do Projeto GNU, como chamá-lo? Popularizou-se chamar o conjunto todo simplesmente de "Linux". Stallman e a FSF defendem o nome **GNU/Linux**, com dois argumentos: o sistema que as pessoas usam é, em essência, o sistema GNU com o Linux no lugar do núcleo que faltava; e mencionar o GNU faz justiça ao projeto que iniciou esse trabalho e lembra os ideais de liberdade que o motivaram [@stallman_gnulinux].

Quem prefere dizer apenas "Linux" argumenta que o nome é mais curto e já está consagrado, e que uma distribuição moderna contém software de muitíssimas origens além do GNU, de modo que seria impossível dar crédito a todos no nome. Há ainda sistemas que usam o *kernel* Linux quase sem componentes GNU, como o Android, e nesses casos falar em GNU/Linux seria incorreto.

Você encontrará as duas formas. O Projeto Debian chama oficialmente seu sistema de Debian GNU/Linux; muitas outras distribuições usam só Linux. Nesta apostila, adotamos a seguinte convenção: usamos "Linux" como nome corrente do sistema, por ser a forma mais difundida e a que consta no título do curso, e escrevemos "GNU/Linux" quando for importante destacar a combinação das duas origens. O essencial é que você saiba o que está por trás dos nomes e não confunda o núcleo com o sistema inteiro.

::: atencao
Erro comum em provas e entrevistas: afirmar que "Linus Torvalds criou o sistema operacional Linux inteiro" ou que "o Linux é uma versão do Unix". Torvalds criou o *kernel*; as demais partes vieram do Projeto GNU e de muitos outros projetos. E o Linux não deriva do código do Unix: foi escrito do zero para se comportar de maneira semelhante.
:::

## Catedral e bazar: um novo modo de fazer software

### Duas maneiras de organizar o trabalho

O crescimento do Linux surpreendeu até quem já acreditava em software livre. A sabedoria da engenharia de software dizia que sistemas grandes e complexos exigem equipes pequenas, coesas e rigidamente coordenadas, e que acrescentar gente a um projeto atrasado só o atrasa mais. Como um núcleo de sistema operacional, um dos tipos de programa mais difíceis de escrever, podia estar sendo construído por centenas de pessoas espalhadas pelo mundo, que mal se conheciam e se comunicavam por correio eletrônico?

O programador Eric Raymond estudou o fenômeno e, em 1997, apresentou um ensaio que ficou célebre. Nele, comparou dois modelos. No modelo **catedral**, o software é construído por um grupo fechado de especialistas, segundo um plano, e só é mostrado ao público quando está pronto, em lançamentos espaçados. No modelo **bazar**, o desenvolvimento acontece às claras, com versões publicadas com frequência, mesmo incompletas, e qualquer interessado pode examinar o código, testar, apontar erros e propor mudanças [@raymond2001]. Curiosamente, Raymond classificou como "catedral" não apenas o software proprietário, mas também parte dos projetos livres da época, que publicavam o código somente a cada versão acabada. A novidade do Linux estava no método, e não só na licença.

A figura a seguir coloca os dois modelos lado a lado.

::: figura tipo=comparativo | titulo=Modelos de desenvolvimento catedral e bazar | fonte=@raymond2001
Catedral | Equipe pequena e fechada; Planejamento centralizado; Lançamentos espaçados; Código visto só ao final; Testes feitos internamente
Bazar | Comunidade aberta; Coordenação distribuída; Lançamentos frequentes; Código sempre visível; Usuários testam e corrigem
:::

### As lições do bazar

Do ensaio de Raymond saíram algumas frases muito repetidas. A mais conhecida afirma que, havendo olhos suficientes, todos os erros são óbvios: com muita gente testando e lendo o código, alguém acaba encontrando cada defeito, e outra pessoa acaba vendo a solução. Outra recomenda lançar cedo e lançar com frequência, ouvindo os usuários. Outra, ainda, lembra que todo bom programa começa quando um desenvolvedor resolve um incômodo pessoal, como foi o caso de Torvalds com seu computador novo.

Essas ideias precisam ser lidas com senso crítico. O bazar não é anarquia: no Linux existe uma hierarquia clara de mantenedores, e Torvalds tem a palavra final sobre o que entra na versão oficial. E "muitos olhos" só funcionam se houver, de fato, gente olhando: projetos livres pouco conhecidos, mantidos por uma ou duas pessoas, podem carregar erros por muito tempo. Estudos posteriores sobre o fenômeno mostraram que a colaboração aberta depende de regras, de lideranças reconhecidas e de mecanismos de decisão, e não apenas de boa vontade [@weber2004].

### O impacto do ensaio

O texto de Raymond teve efeito concreto fora da comunidade técnica. Em 1998, a empresa Netscape decidiu abrir o código de seu navegador, decisão que deu origem ao projeto Mozilla e, mais tarde, ao Firefox. No mesmo ano, como você viu na Aula 1, foi criada a *Open Source Initiative*, que passou a apresentar o modelo aberto às empresas com ênfase nos benefícios práticos. Grandes fabricantes de hardware e de software começaram a apoiar o Linux e a contratar desenvolvedores para trabalhar nele.

Hoje, o método do bazar tornou-se o modo habitual de desenvolver software em colaboração: o código fica em repositórios públicos, as mudanças são propostas e revisadas à vista de todos, e os erros são registrados em sistemas abertos de acompanhamento. Em 2005, o próprio Torvalds criou uma ferramenta para organizar esse fluxo no desenvolvimento do *kernel*, o **Git**, um sistema de controle de versões que acabou adotado em projetos de todos os tipos. Na Aula 5, veremos como uma pessoa iniciante pode participar desse processo.

::: exemplo Como um erro é corrigido no modelo bazar
Considere um caso típico, com personagens fictícios. Tiago, técnico de uma cooperativa agrícola em Cascavel, no Paraná, percebe que um programa livre de planilhas fecha sozinho ao abrir certo arquivo.

1. Ele procura no site do projeto o sistema de registro de erros e verifica se alguém já relatou o problema.
2. Não encontrando, cria um relato: descreve a versão do programa, a distribuição que usa, os passos para reproduzir a falha e anexa um arquivo de exemplo.
3. Uma voluntária na Alemanha confirma que o erro também ocorre no computador dela e acrescenta detalhes.
4. Um desenvolvedor contratado por uma empresa que usa o programa localiza a causa e propõe uma correção, publicada para revisão.
5. Um mantenedor revisa, aprova e incorpora a mudança ao código.
6. A correção sai na versão seguinte e chega ao computador de Tiago por meio das atualizações da distribuição.

Ninguém nessa cadeia trabalha na mesma organização, e Tiago, que não sabe programar, foi peça essencial: sem o relato, o erro continuaria lá.
:::

## Da década de 1990 aos dias de hoje

### As primeiras distribuições

Nos primeiros tempos, instalar o Linux era trabalho para especialistas: era preciso baixar o *kernel*, compilar as ferramentas GNU, configurar cada peça à mão. Logo surgiram voluntários e empresas que faziam esse trabalho de montagem e entregavam o conjunto pronto. Nasciam as distribuições. Em 1993 apareceram duas que existem até hoje: o Slackware e o **Debian**, este criado por Ian Murdock como um projeto comunitário, aberto e sem dono comercial. Em meados da década surgiram distribuições mantidas por empresas, entre elas a Red Hat e a SUSE, que passaram a vender o sistema acompanhado de suporte.

Cada distribuição tomou decisões próprias sobre como instalar programas, com que frequência lançar versões e que público atender. O Módulo 2 é inteiramente dedicado a elas; por ora, basta saber que a variedade que tanto surpreende os iniciantes é consequência direta das liberdades 2 e 3: como qualquer um pode redistribuir e modificar, muitos o fizeram.

### A conquista dos servidores

A internet comercial cresceu na segunda metade da década de 1990, e com ela a demanda por servidores. Montar um servidor com Linux e software livre era barato, funcionava em computadores comuns e podia ser ajustado à vontade. Provedores de acesso, universidades e empresas iniciantes adotaram essa combinação em massa. Os administradores de sistemas formados em Unix sentiam-se em casa, pois os comandos e os conceitos eram os mesmos. Em poucos anos, o Linux deixou de ser curiosidade e passou a sustentar parte importante da rede.

### O computador de mesa

No computador pessoal, o caminho foi mais lento. Faltava uma interface gráfica amigável e integrada. Na segunda metade da década de 1990 surgiram os projetos KDE e GNOME, dois ambientes gráficos completos que você conhecerá no Módulo 4. Em 2004 foi lançado o Ubuntu, distribuição derivada do Debian com foco declarado na facilidade de uso para pessoas comuns, que atraiu um grande público novo [@negus2020]. O Linux nunca chegou a dominar o computador de mesa como dominou os servidores, mas tornou-se uma opção madura para uso doméstico, escolar e de escritório.

### Celulares, nuvem e contêineres

O passo seguinte levou o Linux ao bolso das pessoas. O Android, cujo primeiro aparelho comercial chegou ao mercado em 2008, usa o *kernel* Linux como base. Como vimos na aula anterior, o restante do sistema tem outra origem e inclui partes proprietárias, mas o núcleo é o mesmo.

Ao mesmo tempo, consolidou-se a computação em nuvem. Em vez de comprar servidores, empresas passaram a alugar máquinas virtuais em grandes centros de dados, pagando pelo uso. O Linux tornou-se o sistema mais comum nessas máquinas, e as próprias plataformas de nuvem foram construídas, em boa medida, com ele. Na década de 2010 popularizaram-se os **contêineres**, uma técnica que usa recursos do *kernel* Linux para isolar aplicações umas das outras de forma leve. Você terá uma visão geral da virtualização no Módulo 3; os contêineres ficam como tema de aprofundamento posterior.

### O que mudou e o que permaneceu

Em pouco mais de três décadas, o *kernel* iniciado por um estudante passou a ser desenvolvido por milhares de pessoas, grande parte delas contratada por empresas que dependem dele. Empresas que antes combatiam o software livre passaram a contribuir com código e a oferecer Linux em seus serviços. O modelo de colaboração aberta, antes visto com desconfiança, virou prática corrente da indústria.

E o que permaneceu? As ideias do Unix: a árvore de diretórios, o *shell*, as ferramentas pequenas que se combinam, o texto simples como forma de configuração. Permaneceu a licença: o *kernel* continua sob a GPL. E permaneceu o método: código público, revisão por pares, lançamentos frequentes. Quando você abrir o terminal pela primeira vez, no Módulo 5, estará usando um ambiente cujas raízes vêm de 1969 e cujos comandos básicos um programador daquela época reconheceria.

A figura a seguir completa a linha do tempo, de 1993 em diante.

::: figura tipo=linha_tempo | titulo=Marcos do Linux, das primeiras distribuições à nuvem
1993 | Surgem as distribuições Slackware e Debian
1996 | Início do projeto de ambiente gráfico KDE
1997 | Início do projeto GNOME e ensaio A catedral e o bazar
1998 | Netscape abre seu código e nasce a Open Source Initiative
2004 | Primeira versão do Ubuntu
2005 | Torvalds cria o Git para o desenvolvimento do kernel
2008 | Primeiro aparelho comercial com Android
:::

## Atividades de aprendizagem

### Atividade prática

**Arqueologia digital: encontrando o Linux e a história dele ao seu redor**

Nesta atividade você vai localizar o *kernel* Linux em aparelhos que já possui, consultar a fonte oficial das versões e montar sua própria linha do tempo. Reserve cerca de uma hora e meia. Você precisará de um celular ou outro aparelho conectado, de acesso à internet e de um editor de textos ou caderno. Ainda não é necessário ter Linux instalado no computador.

1. **Encontre o kernel no celular.** Se você tem um aparelho Android, abra "Configurações", entre em "Sobre o telefone" e procure "Informações do software" ou item parecido. Localize a linha "Versão do kernel". Anote o número completo. Se não tiver Android, peça para ver o aparelho de um familiar ou colega, ou pule para o passo 3.
2. **Interprete o que encontrou.** O número começa com dois ou três grupos separados por pontos, como em `5.15.148`. O primeiro e o segundo grupos identificam a série do *kernel*; o terceiro, a revisão de correções dentro da série. Anote a série do seu aparelho.
3. **Procure o Linux em outro equipamento.** Entre no menu de configurações da sua *smart TV*, do receptor de TV ou na página de administração do roteador de internet e procure telas chamadas "Sobre", "Informações legais" ou "Licenças de código aberto". Registre se há menção ao *kernel* Linux, à GPL ou a programas do Projeto GNU.
4. **Consulte a fonte oficial.** No navegador, acesse o endereço kernel.org. Na página inicial há uma tabela com as versões disponíveis. Copie para o seu documento: a versão indicada como *mainline* (a linha principal de desenvolvimento), a versão *stable* (estável) mais recente e as versões marcadas como *longterm* (manutenção de longo prazo).
5. **Compare.** A série do *kernel* do seu celular aparece entre as de longo prazo listadas no site? É mais antiga do que todas? Escreva duas ou três linhas com a sua conclusão sobre por que fabricantes de aparelhos costumam usar séries mais antigas e estáveis em vez da mais recente.
6. **Leia um documento histórico.** No site do Projeto GNU (gnu.org), localize, na seção sobre a história do projeto, o texto do anúncio inicial de 1983. Há tradução para o português. Leia-o e anote três componentes que Stallman dizia pretender escrever.
7. **Confronte o plano com o resultado.** Usando o quadro de componentes desta aula, marque quais dos itens anotados no passo anterior foram de fato concluídos pelo Projeto GNU e qual peça essencial acabou vindo de outro lugar.
8. **Monte sua linha do tempo.** Em uma folha ou em um documento, desenhe uma linha de 1965 até o ano atual. Posicione pelo menos doze marcos estudados nesta aula. Use cores ou símbolos diferentes para três trilhas: Unix e derivados, Projeto GNU e FSF, Linux e distribuições.
9. **Acrescente a sua história.** Na mesma linha do tempo, marque o ano em que você nasceu, o ano em que usou um computador pela primeira vez e o ano em que teve o primeiro celular. Observe quais marcos são anteriores a você.
10. **Registre uma síntese.** Escreva um parágrafo de dez linhas explicando, para alguém que nunca ouviu falar no assunto, como um sistema iniciado por um estudante em 1991 se apoiou em trabalhos começados em 1969 e em 1983.

Guarde o material. A linha do tempo será útil como consulta rápida nas próximas aulas e na avaliação do módulo.

### Exercícios de fixação

**Questão 1.** Qual foi a principal consequência de o Unix ter sido reescrito na linguagem C?
a) O sistema passou a ser proprietário.
b) O sistema tornou-se portável, podendo ser adaptado a computadores de fabricantes diferentes.
c) O sistema deixou de ser multiusuário.
d) O sistema passou a funcionar apenas em computadores pessoais.
e) O sistema passou a ser distribuído sob a GPL.

**Questão 2.** Explique o sentido original da palavra *hacker* e diferencie-o do sentido que costuma aparecer no noticiário.

**Questão 3.** O que significa a sigla GNU e por que o Projeto GNU decidiu criar um sistema compatível com o Unix, em vez de um sistema totalmente diferente?

**Questão 4.** No início da década de 1990, o sistema GNU estava quase completo. Que componente faltava?
a) O compilador.
b) O editor de textos.
c) O interpretador de comandos.
d) O *kernel*.
e) A licença.

**Questão 5.** Cite e explique duas das três decisões de Linus Torvalds que, segundo esta aula, favoreceram o crescimento do Linux.

**Questão 6.** Associe cada termo à sua descrição: I) *kernel*; II) sistema operacional; III) distribuição. Descrições: A) conjunto completo, montado e testado, pronto para instalar, com instalador e milhares de programas; B) núcleo que gerencia processador, memória e dispositivos; C) núcleo mais os programas básicos que tornam o computador utilizável.

**Questão 7.** Apresente um argumento usado por quem defende o nome GNU/Linux e um argumento usado por quem prefere apenas Linux.

**Questão 8.** Compare os modelos catedral e bazar quanto à frequência de lançamentos e à participação dos usuários. Em seguida, aponte uma limitação do modelo bazar.

### Pesquisa complementar orientada

1. No site do Projeto GNU (gnu.org), leia o texto "Linux e o sistema GNU", de Richard Stallman, disponível em português. Produza um resumo de até quinze linhas com os argumentos do autor e acrescente, em um parágrafo separado, a sua opinião fundamentada sobre a questão do nome.
2. No site do Projeto Debian (debian.org), acesse a página "Sobre o Debian" e localize a explicação sobre o que é o Debian e qual é a relação dele com o *kernel* Linux e com o Projeto GNU. Elabore um quadro com três colunas (componente, origem, função) contendo pelo menos cinco componentes de uma distribuição.
3. No site kernel.org, localize a página que explica as categorias de versões do *kernel* (*mainline*, *stable* e *longterm*). Escreva, com suas palavras, uma definição de duas linhas para cada categoria e indique qual delas você esperaria encontrar em um servidor de produção, justificando.

## Resumo da aula

Percorremos nesta aula mais de meio século de história. Vimos que, nos anos 1960, o software circulava livremente junto com as máquinas, e que o Unix nasceu em 1969, nos laboratórios Bell, como um sistema pequeno e elegante, cujas ideias de projeto continuam vivas. A reescrita em linguagem C tornou o Unix portável, e a distribuição do código às universidades formou uma geração de profissionais e deu origem ao BSD.

Na década de 1980, o software passou a ser tratado como produto fechado. Richard Stallman reagiu criando o Projeto GNU, em 1983, com o objetivo de construir um sistema completo e livre, compatível com o Unix, e fundou a *Free Software Foundation* em 1985. O projeto produziu o compilador, o *shell*, as bibliotecas e os utilitários, além da licença GPL, mas não conseguiu concluir o núcleo. Em 1991, Linus Torvalds, estudante em Helsinque e usuário do sistema didático Minix, publicou o *kernel* Linux, que, combinado às ferramentas GNU e licenciado sob a GPL, completou o primeiro sistema operacional livre do tipo Unix para computadores pessoais.

Aprendemos a separar *kernel*, sistema operacional e distribuição, conhecemos os argumentos sobre o nome GNU/Linux e estudamos os modelos catedral e bazar, que descrevem maneiras opostas de organizar o desenvolvimento. Por fim, acompanhamos a expansão do Linux: das primeiras distribuições aos servidores da internet, do computador de mesa aos celulares e à nuvem.

Pontos-chave:

- O Unix (1969) legou ao Linux a árvore de diretórios, o *shell*, o modelo multiusuário e a filosofia de ferramentas pequenas e combináveis.
- A linguagem C tornou os sistemas operacionais portáveis.
- O fechamento do software nos anos 1980 motivou o Projeto GNU (1983) e a FSF (1985).
- O GNU forneceu quase todo o sistema; o Linux (1991) forneceu o *kernel* que faltava.
- Linux, em sentido estrito, é o *kernel*; distribuição é o sistema completo pronto para instalar.
- GNU/Linux e Linux são nomes usados para o mesmo sistema, com justificativas diferentes.
- No modelo bazar, o código é público o tempo todo e os usuários participam da correção de erros.
- O Linux não contém código do Unix original: é um sistema do tipo Unix escrito do zero.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a empresa citadas não existem.

**A entrevista de estágio na Rede Serrana Telecom**

A Rede Serrana Telecom é um pequeno provedor de internet que atende três municípios da região serrana de Santa Catarina. Tem doze funcionários, cerca de quatro mil assinantes e uma sala de equipamentos com oito servidores, todos com Linux, além de centenas de roteadores instalados nas casas dos clientes. A empresa abriu uma vaga de estágio em suporte técnico e recebeu vários candidatos.

A responsável pela área técnica, Marlene, tem mais de vinte anos de experiência. Começou a carreira administrando um Unix proprietário em uma empresa de telefonia e migrou para o Linux no começo dos anos 2000. Ela costuma fazer, nas entrevistas, perguntas simples de conceito, porque acredita que quem entende os fundamentos aprende o resto depressa.

O primeiro candidato do dia foi Everton, de dezenove anos, aluno de um curso técnico em informática. Ele chegou confiante: usava Linux em casa havia um ano e tinha instalado o sistema em dois computadores da família. Marlene começou perguntando qual Linux ele usava. "A versão 24", respondeu. Ela pediu que explicasse melhor. Everton disse que era "o Linux da Canonical" e que, até onde sabia, o Linux tinha sido "criado pela Canonical a partir do Unix, que era da Microsoft antes".

Marlene não o corrigiu de imediato. Mostrou-lhe a tela de um dos servidores, em que aparecia a versão do *kernel*, e perguntou o que significava aquele número. Everton disse que devia ser "a versão do Ubuntu", estranhou que o número não batesse com o que conhecia e concluiu que o servidor estava "muito desatualizado". Em seguida, Marlene perguntou se ele saberia dizer por que os roteadores dos clientes, de um fabricante asiático, traziam no manual um aviso sobre a licença GPL e um endereço para baixar código-fonte. Everton respondeu que provavelmente era "coisa de garantia".

A segunda candidata, Raíssa, de vinte e dois anos, cursava o primeiro ano de Redes de Computadores e nunca tinha instalado Linux sozinha; usava-o apenas no laboratório da faculdade. À primeira pergunta, respondeu que no laboratório as máquinas tinham Debian, mas que não sabia dizer qual versão do *kernel*, porque nunca tinha precisado olhar. Sobre a origem do sistema, explicou que o *kernel* fora iniciado por Linus Torvalds em 1991 e que as ferramentas de linha de comando vinham, em boa parte, do Projeto GNU, mais antigo. Diante da tela do servidor, disse que aquele número parecia ser do *kernel*, e não da distribuição, e que para saber a distribuição seria preciso consultar outra informação. Sobre o aviso no manual do roteador, arriscou: "O roteador deve usar Linux por dentro. Como o *kernel* é GPL, o fabricante tem de oferecer o código".

Marlene ficou em dúvida. Everton tinha mais prática: sabia instalar, configurar a rede sem fio e resolver problemas comuns, coisas que Raíssa ainda não fazia. Raíssa tinha os conceitos no lugar, mas precisaria de treinamento para as tarefas do dia a dia. O dono da empresa, Sr. Valdir, que acompanhou as entrevistas, opinou que "história e nomenclatura não consertam a internet de ninguém" e que preferia quem já sabia mexer.

Marlene argumentou que os erros de Everton não eram apenas de história. Confundir versão do *kernel* com versão da distribuição poderia levá-lo a atualizar um servidor sem necessidade ou a dar informação errada a um fornecedor durante um chamado. Não entender por que o roteador traz um aviso de licença poderia fazê-lo ignorar obrigações da empresa, caso um dia ela resolvesse distribuir aos clientes um equipamento com sistema modificado. Por outro lado, reconheceu que a prática de Everton tinha valor e que conceitos podem ser ensinados.

A decisão ficou para o dia seguinte.

**Questões para reflexão**

1. Identifique pelo menos quatro erros conceituais nas respostas de Everton e corrija cada um com base no que foi estudado nesta aula.
2. Por que Raíssa concluiu que o número mostrado na tela do servidor era do *kernel*, e não da distribuição? Que informação adicional ela precisaria consultar?
3. A explicação de Raíssa para o aviso sobre a GPL no manual do roteador está de acordo com o que você aprendeu sobre *copyleft* na Aula 1? Justifique.
4. O Sr. Valdir tem razão ao dizer que "história e nomenclatura não consertam a internet de ninguém"? Apresente um argumento a favor e um contra.
5. Se você fosse Marlene, que plano de estudos de duas semanas proporia a cada candidato, caso fosse contratado, para suprir o que lhe falta?
