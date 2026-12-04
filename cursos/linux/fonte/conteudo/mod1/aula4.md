# Licenças de software livre e a GPL

## Objetivos de aprendizagem

- Explicar como o direito autoral brasileiro protege o programa de computador e qual é o papel da licença de uso.
- Identificar, em uma licença, as permissões concedidas, as condições impostas e as limitações de responsabilidade.
- Diferenciar licenças permissivas (MIT, BSD, Apache 2.0) de licenças recíprocas (GPL, LGPL, AGPL, MPL).
- Descrever as principais obrigações da GPL nas versões 2 e 3, especialmente na distribuição de programas.
- Localizar e interpretar os arquivos de licença de um projeto e os registros de licença em uma distribuição.
- Aplicar critérios para escolher a licença de um projeto próprio e evitar os erros de cumprimento mais comuns.

## Introdução

Na Aula 1, você aprendeu que o que define um software como livre não é o preço nem a boa vontade do autor, e sim a **licença**. Nas aulas seguintes, a palavra apareceu várias vezes: a troca de licença feita por Torvalds em 1992, o aviso sobre a GPL no manual de um roteador, o custo das licenças no cálculo de uma migração. Chegou a hora de abrir esse assunto com calma.

Muita gente foge de licenças porque elas parecem "coisa de advogado". É verdade que são documentos jurídicos, mas as licenças de software livre mais usadas foram escritas para serem compreendidas por programadores, e suas ideias centrais cabem em poucas frases. Quem trabalha com tecnologia precisa entendê-las tanto quanto um motorista precisa entender as placas de trânsito: não para se tornar especialista em legislação, mas para não causar acidentes.

E acidentes acontecem. Empresas já tiveram de recolher produtos, refazer sistemas e negociar acordos por terem usado código livre sem cumprir as condições da licença. Do lado oposto, há quem deixe de usar software livre por medo infundado, acreditando que será "obrigado a abrir tudo". As duas situações nascem da mesma causa: não ter lido a licença.

Nesta aula, começamos pela base legal brasileira, vemos o que toda licença contém, conhecemos as duas grandes famílias de licenças livres e depois nos detemos na GPL, a licença do *kernel* Linux e das ferramentas GNU. Ao final, você aprenderá a ler um arquivo de licença, a escolher uma para um projeto seu e a reconhecer os erros mais frequentes. Um aviso necessário: este material tem finalidade educativa e não substitui orientação jurídica. Em situações que envolvam contratos, produtos comerciais ou litígios, consulte um profissional do Direito.

## Direito autoral e programa de computador no Brasil

### O programa como obra protegida

No Brasil, o programa de computador é tratado pela lei como uma obra intelectual, ao lado de livros, músicas e pinturas. A Lei de Direitos Autorais inclui expressamente os programas de computador entre as obras protegidas e determina que eles sejam objeto de legislação específica [@brasil1998b]. Essa legislação específica é a chamada Lei do Software, que estabelece que o regime de proteção do programa de computador é o mesmo conferido às obras literárias pela legislação de direitos autorais [@brasil1998a].

Dessa regra decorrem consequências práticas que todo profissional deve conhecer:

- **A proteção nasce com a criação.** O autor de um programa tem direitos sobre ele a partir do momento em que o escreve. A lei declara que a proteção independe de registro; o registro existe, mas é facultativo.
- **O que se protege é a expressão, não a ideia.** A lei protege o código tal como foi escrito, e não a ideia de "fazer um programa de agenda". Duas pessoas podem escrever programas com a mesma função sem que uma viole o direito da outra.
- **Os direitos têm prazo.** A Lei do Software assegura a tutela dos direitos por cinquenta anos, contados a partir de 1º de janeiro do ano seguinte ao da publicação ou, na falta desta, ao da criação.
- **Por padrão, tudo é reservado.** Se o autor não disser nada, ninguém mais pode copiar, modificar ou distribuir o programa. O silêncio do autor não é permissão.

Esse último ponto é o mais importante da aula e contraria a intuição de muita gente. Um código publicado em um site, sem licença alguma, **não é livre**. Pode ser lido, pois está à vista, mas quem o copiar para dentro do seu projeto estará usando uma obra alheia sem autorização.

::: saiba Quem é o titular quando o programa é feito no trabalho?
A Lei do Software prevê que, salvo estipulação em contrário, pertencem ao empregador ou contratante os direitos sobre o programa desenvolvido durante a vigência do contrato, quando a atividade do empregado ou contratado é justamente a de desenvolver programas ou quando isso decorre da natureza do serviço [@brasil1998a]. Na prática: se você escreve código como parte do seu emprego, é provável que quem decida a licença seja a empresa, e não você. Antes de publicar como software livre algo feito no trabalho, verifique o que diz o seu contrato.
:::

### A licença como contrato de uso

Se tudo é reservado por padrão, como alguém pode usar um programa legalmente? A resposta está na Lei do Software: o uso de programa de computador no país é objeto de **contrato de licença** [@brasil1998a]. A licença é o instrumento pelo qual o titular dos direitos autoriza outras pessoas a fazer coisas que, sem ela, seriam proibidas.

Isso vale para qualquer software. Quando você instala um programa proprietário e clica em "Li e aceito os termos", está aderindo a um contrato de licença. Esse contrato costuma autorizar apenas o uso, em condições restritas, e proibir todo o resto. A licença de software livre é o mesmo tipo de instrumento, com conteúdo oposto: em vez de autorizar o mínimo, autoriza as quatro liberdades.

Perceba a elegância da solução. O software livre não é uma negação do direito autoral, nem uma "terra sem lei". Ao contrário: ele **depende** do direito autoral. É porque o autor tem, por lei, o direito exclusivo de autorizar cópias e modificações que ele pode autorizá-las para todos, sob as condições que escolher. O *copyleft*, como você viu na Aula 1, leva essa lógica um passo adiante, usando o direito autoral para exigir que a liberdade seja repassada [@stallman2015].

::: atencao
Usar programa de computador sem licença, ou fora dos limites dela, é violação de direitos autorais, com consequências civis e penais previstas na Lei do Software [@brasil1998a]. Isso vale tanto para a cópia irregular de um programa proprietário quanto para o descumprimento das condições de uma licença livre. Software livre também tem regras, e elas também são exigíveis.
:::

## Anatomia de uma licença

### Permissões, condições e limitações

Toda licença de software, livre ou não, pode ser lida fazendo-se três perguntas. O que ela **permite**? O que ela **exige** em troca? O que ela **exclui**?

As **permissões** são os direitos concedidos a quem recebe o programa. Em uma licença livre, sempre estarão presentes: usar para qualquer finalidade, copiar, modificar e distribuir, com ou sem modificações. Algumas licenças acrescentam uma permissão expressa de uso das patentes que os autores eventualmente tenham sobre o código.

As **condições** são as obrigações que acompanham as permissões. É aqui que as licenças livres se diferenciam umas das outras. As condições mais comuns são: manter os avisos de direito autoral e o texto da licença; informar que o programa foi modificado; disponibilizar o código-fonte ao distribuir; licenciar as versões derivadas sob os mesmos termos.

As **limitações** são as ressalvas do autor. Quase todas as licenças livres declaram que o programa é fornecido "no estado em que se encontra", sem garantia de funcionamento ou de adequação a um fim específico, e que os autores não respondem por danos decorrentes do uso. Muitas também esclarecem que a licença não autoriza o uso das marcas do projeto.

O quadro a seguir organiza essas três partes.

::: quadro titulo=As três partes de uma licença de software livre
| Parte | Pergunta que responde | Exemplos típicos |
|---|---|---|
| Permissões | O que posso fazer? | Usar, copiar, modificar, distribuir |
| Condições | O que devo fazer em troca? | Manter avisos, fornecer o código-fonte |
| Limitações | O que o autor não assume? | Garantia, responsabilidade, uso de marca |
:::

### O gatilho das obrigações: a distribuição

Um detalhe decisivo para interpretar qualquer licença livre: as condições, em regra, só são acionadas quando você **distribui** o programa a terceiros. Enquanto você apenas usa o software, ainda que o modifique, dentro de casa ou dentro da sua organização, as licenças livres tradicionais não exigem nada. É por isso que uma empresa pode adaptar um programa sob a GPL para uso interno sem publicar a adaptação.

"Distribuir" significa entregar uma cópia a outra pessoa ou organização: publicar para baixar, enviar a um cliente, vender um equipamento com o programa gravado dentro. A situação em que o usuário apenas acessa o programa pela rede, sem receber cópia, como ocorre nos serviços *web*, é um caso particular que veremos ao tratar da licença AGPL.

::: exemplo Usar, modificar e distribuir: três situações
Uma transportadora fictícia de Uberlândia, em Minas Gerais, usa um programa de roteirização de entregas licenciado sob a GPL.

1. **Apenas usa.** Instala o programa em seus servidores e planeja as rotas. Nenhuma obrigação além de respeitar a licença.
2. **Modifica para uso próprio.** A equipe interna altera o código para considerar as restrições de circulação de caminhões em certas cidades. A versão modificada roda apenas na transportadora. Continua sem obrigação de publicar.
3. **Distribui.** A transportadora resolve vender a versão modificada, instalada em computadores de bordo, a outras empresas do setor. Agora há distribuição: ela deve entregar aos compradores o código-fonte correspondente, sob a mesma GPL.

O programa e a licença são os mesmos nas três situações. O que muda é o ato praticado.
:::

### Compatibilidade entre licenças

Programas raramente são escritos do zero. Um projeto típico reúne dezenas de bibliotecas de terceiros, cada uma com a sua licença. Para que o conjunto possa ser distribuído, é preciso que as condições de todas as licenças possam ser cumpridas **ao mesmo tempo**. Quando isso é possível, diz-se que as licenças são **compatíveis**; quando uma exige algo que a outra proíbe, são incompatíveis, e o código de uma não pode ser combinado com o da outra em um mesmo programa distribuído.

A FSF mantém uma lista comentada em que indica, para cada licença conhecida, se é livre e se é compatível com a GPL [@fsf_licencas]. Consultar essa lista antes de incorporar código de terceiros é um hábito profissional barato e que evita muita dor de cabeça.

## Licenças permissivas

### A ideia geral

As **licenças permissivas** concedem as quatro liberdades e impõem pouquíssimas condições, em geral apenas a de preservar os créditos e o texto da licença. Não exigem que as versões modificadas continuem livres. Quem recebe um código sob licença permissiva pode incorporá-lo a um programa proprietário, fechado, desde que mantenha os avisos exigidos.

Quem escolhe uma licença permissiva costuma ter como objetivo a adoção mais ampla possível: quer que o código seja usado por todos, inclusive por empresas que não pretendem abrir seus produtos. É a escolha frequente para bibliotecas, linguagens de programação e implementações de padrões.

### Licença MIT

Criada no MIT, é uma das licenças mais curtas e populares. Cabe em três parágrafos. Permite usar, copiar, modificar, fundir, publicar, distribuir, sublicenciar e vender cópias do software, com uma única condição: o aviso de direito autoral e o aviso de permissão devem constar de todas as cópias ou partes substanciais do software. Encerra-se com a declaração de ausência de garantia. A simplicidade é a sua maior virtude; a ausência de qualquer cláusula sobre patentes é a limitação mais apontada.

### Licenças BSD

Originárias da Universidade da Califórnia em Berkeley, de cuja história você se lembra da Aula 2, as licenças BSD são muito parecidas com a MIT em efeito. Existem em variantes, identificadas pelo número de cláusulas. A de duas cláusulas exige manter o aviso de direito autoral nas redistribuições em código-fonte e reproduzi-lo na documentação das redistribuições em binário. A de três cláusulas acrescenta a proibição de usar o nome dos autores para promover produtos derivados sem autorização. A versão original, de quatro cláusulas, continha ainda uma exigência de menção em materiais publicitários, que causava problemas práticos e a tornava incompatível com a GPL; por isso foi abandonada.

### Licença Apache 2.0

Mantida pela *Apache Software Foundation* e publicada em 2004, é uma licença permissiva mais longa e detalhada. Além de conceder as liberdades de uso, modificação e distribuição, ela traz três elementos que as anteriores não têm:

- uma **concessão expressa de patentes**: cada contribuidor licencia aos usuários as patentes próprias que sejam necessariamente infringidas pela sua contribuição;
- uma cláusula de **retaliação**: quem mover ação judicial alegando que o software infringe uma patente perde as licenças de patente recebidas;
- regras de **documentação das mudanças**: os arquivos modificados devem trazer aviso de que foram alterados, e, se o projeto tiver um arquivo `NOTICE` com atribuições, ele deve ser preservado.

Por essa proteção adicional, a Apache 2.0 é bastante usada por empresas. Um ponto a guardar para a discussão de compatibilidade: segundo a FSF, a Apache 2.0 é compatível com a versão 3 da GPL, mas não com a versão 2 [@fsf_licencas].

O quadro a seguir compara as três licenças permissivas estudadas.

::: quadro titulo=Comparação entre licenças permissivas | fonte=@fsf_licencas
| Aspecto | MIT | BSD de 3 cláusulas | Apache 2.0 |
|---|---|---|---|
| Extensão do texto | Muito curta | Curta | Longa |
| Manter avisos de autoria | Sim | Sim | Sim |
| Indicar arquivos alterados | Não | Não | Sim |
| Concessão expressa de patentes | Não | Não | Sim |
| Permite uso em produto fechado | Sim | Sim | Sim |
:::

## Licenças recíprocas

### A ideia geral

As **licenças recíprocas**, ou com *copyleft*, concedem as mesmas quatro liberdades, mas com uma condição adicional de fundo: quem distribui o programa, modificado ou não, deve fazê-lo sob a mesma licença e dar acesso ao código-fonte. A lógica é a da reciprocidade: recebi com liberdade, repasso com liberdade.

O alcance dessa condição varia de uma licença para outra. Fala-se em *copyleft* **forte** quando a exigência atinge todo programa derivado, e em *copyleft* **fraco** quando atinge apenas o próprio componente licenciado, permitindo que ele seja usado por programas sob outras licenças. A figura a seguir ordena as principais licenças livres nesse espectro, da mais permissiva à de alcance mais amplo.

::: figura tipo=camadas | titulo=Espectro das licenças livres, da mais permissiva à de copyleft mais amplo | fonte=@fsf_licencas
MIT e BSD: exigem apenas manter os avisos de autoria
Apache 2.0: permissiva, com cláusulas sobre patentes
MPL 2.0: copyleft fraco, por arquivo
LGPL: copyleft fraco, voltado a bibliotecas
GPL: copyleft forte, alcança a obra derivada distribuída
AGPL: copyleft forte, alcança também o uso pela rede
:::

### GPL: a licença geral

A **GNU General Public License** (GPL) é a licença recíproca mais conhecida e uma das mais usadas no mundo. É a licença do *kernel* Linux, do compilador GCC, do Bash e de boa parte do sistema que você vai instalar. Dedicaremos a próxima seção inteira a ela.

### LGPL: a licença para bibliotecas

Uma **biblioteca** é um conjunto de funções prontas que outros programas utilizam. Se uma biblioteca estiver sob a GPL, entende-se, na interpretação da FSF, que os programas que a incorporam formam com ela uma obra combinada e, ao serem distribuídos, devem seguir a GPL. Isso afasta os desenvolvedores de software proprietário.

Em alguns casos, o Projeto GNU considerou que seria mais útil permitir o uso de certas bibliotecas por qualquer programa. Para isso criou a **GNU Lesser General Public License** (LGPL), a "GPL menor". Seu funcionamento, em resumo: a biblioteca em si continua com *copyleft*, de modo que, se alguém a modificar e distribuir, deve liberar as modificações; mas um programa que apenas **usa** a biblioteca pode ter qualquer licença, inclusive proprietária. Em contrapartida, o distribuidor deve permitir que o usuário substitua a biblioteca por uma versão modificada dela. A biblioteca C do Projeto GNU, usada por praticamente todos os programas de um sistema GNU/Linux, é distribuída sob a LGPL, e é por isso que programas proprietários podem rodar em Linux sem conflito de licença.

### AGPL: a licença para serviços em rede

Com a popularização dos serviços *web*, surgiu uma situação que a GPL não previa. Uma empresa pode pegar um programa sob a GPL, modificá-lo e oferecê-lo ao público como serviço, pela internet. Os usuários interagem com o programa, mas nunca recebem uma cópia dele. Como não há distribuição, a obrigação de fornecer o código modificado não é acionada.

A **GNU Affero General Public License** (AGPL) foi criada para fechar essa brecha. Ela é igual à GPL versão 3, com uma cláusula a mais: quem modifica o programa e permite que usuários interajam com ele remotamente, por uma rede de computadores, deve oferecer a esses usuários o código-fonte correspondente da versão em execução. É a licença escolhida por projetos que querem impedir que suas versões melhoradas fiquem trancadas dentro de serviços fechados.

### MPL: reciprocidade por arquivo

A **Mozilla Public License** (MPL), na versão 2.0, usada pelo navegador Firefox, adota um meio-termo. Seu *copyleft* vale **por arquivo**: se você modificar um arquivo coberto pela MPL e distribuir o resultado, deve disponibilizar o código daquele arquivo sob a MPL. Arquivos novos, escritos por você, podem ter outra licença, inclusive proprietária, mesmo que façam parte do mesmo programa. A versão 2.0 foi redigida para ser compatível com as licenças GNU.

A figura a seguir resume as diferenças entre as duas famílias de licenças.

::: figura tipo=comparativo | titulo=Licenças permissivas e licenças recíprocas, lado a lado
Permissivas | MIT, BSD, Apache 2.0; Poucas condições; Derivado pode ser fechado; Favorecem adoção ampla; Comuns em bibliotecas
Recíprocas | GPL, LGPL, AGPL, MPL; Exigem código-fonte na distribuição; Derivado continua livre; Protegem o bem comum; Comuns em sistemas e aplicativos
:::

Qual família é "melhor"? Não há resposta única, e a discussão é antiga. Os defensores das permissivas dizem que elas oferecem mais liberdade a quem desenvolve, por não imporem condições. Os defensores das recíprocas respondem que a liberdade que importa é a do usuário final, e que só o *copyleft* a protege ao longo de toda a cadeia. Estudos sobre o tema mostram que os dois modelos sustentam comunidades bem-sucedidas, com dinâmicas diferentes [@weber2004]. Para o seu trabalho, o importante é reconhecer cada tipo e saber o que ele exige.

## A GPL em detalhe

### As versões e o que mudou

A GPL teve três versões. A primeira, de 1989, unificou licenças que o Projeto GNU usava separadamente em cada programa. A **versão 2**, de 1991, é a mais célebre: é a licença adotada pelo *kernel* Linux. A **versão 3**, de 2007, atualizou o texto para lidar com problemas que surgiram depois. A figura a seguir situa essas e outras licenças no tempo.

::: figura tipo=linha_tempo | titulo=Publicação de algumas licenças livres importantes
1989 | GNU GPL versão 1
1991 | GNU GPL versão 2
1999 | GNU LGPL versão 2.1
2004 | Licença Apache versão 2.0
2007 | GNU GPL, LGPL e AGPL versão 3
2012 | Mozilla Public License versão 2.0
:::

Ao licenciar um programa, o autor indica a versão. É comum a fórmula "versão 2 da licença ou, a seu critério, qualquer versão posterior", que permite a quem recebe o programa optar pelas condições de uma versão mais nova. Alguns projetos preferem fixar uma versão. O *kernel* Linux é o caso mais notório: é distribuído apenas sob a versão 2, sem a opção de versões posteriores [@kernel_org].

### O que a GPL permite

As permissões da GPL correspondem diretamente às quatro liberdades. Qualquer pessoa pode executar o programa para qualquer fim; estudar e modificar o código; redistribuir cópias exatas; e distribuir versões modificadas. A licença também deixa claro que é permitido **cobrar** pela entrega de cópias e pela oferta de garantia ou suporte. Nada na GPL proíbe o uso comercial.

### As obrigações na distribuição

As condições da GPL aplicam-se a quem distribui o programa. São, em essência, quatro:

1. **Manter os avisos.** Os avisos de direito autoral, de ausência de garantia e as referências à licença devem ser preservados, e cada destinatário deve receber uma cópia do texto da licença.
2. **Identificar as modificações.** Quem altera o programa deve indicar, de forma visível, que o alterou e quando.
3. **Licenciar o todo sob a GPL.** A obra que contenha o programa ou seja derivada dele deve ser licenciada, como um todo, sob a mesma GPL, sem cobrança pela licença e sem restrições adicionais.
4. **Fornecer o código-fonte correspondente.** Quem distribui o programa em forma binária deve dar acesso ao código-fonte completo daquela versão.

A quarta obrigação pode ser cumprida de mais de uma maneira. A mais simples é entregar o código-fonte junto com o binário, no mesmo meio ou no mesmo local de onde se baixa o binário. A alternativa é acompanhar o binário de uma **oferta por escrito**, válida por pelo menos três anos, de fornecer o código-fonte a quem o solicitar, cobrando no máximo o custo de fazer a cópia [@fsf_gpl2]. É essa oferta que você encontra no manual de roteadores e de *smart TVs*: o fabricante distribui o Linux dentro do aparelho e informa como obter o código.

::: exemplo O aviso no manual do roteador
No manual de um roteador doméstico, é comum haver um parágrafo com este teor: "Este produto contém software licenciado sob a GNU General Public License. Você pode obter o código-fonte correspondente, por um período de três anos a contar da última remessa deste produto, enviando uma solicitação ao endereço indicado ou acessando a página de código aberto do fabricante".

Agora você sabe ler esse aviso. O fabricante **distribui** binários de programas sob a GPL, o *kernel* Linux entre eles, gravados na memória do aparelho. Como não entrega o código-fonte na caixa, opta pela oferta por escrito. O prazo de três anos não é escolha do fabricante: é o mínimo exigido pela licença.
:::

### O que é "código-fonte correspondente"

Não basta entregar qualquer código parecido. A licença exige o código-fonte **daquela versão exata** que foi distribuída em binário, na forma preferida para fazer modificações, acompanhado do que for necessário para gerar o executável, como os arquivos de definição de interfaces e os *scripts* que controlam a compilação e a instalação. A versão 3 detalha ainda mais esse conceito e o chama de *Corresponding Source*. O objetivo é que o destinatário consiga, de fato, reconstruir o programa e modificá-lo, exercendo a liberdade 1, e não apenas olhar um código de enfeite.

### Obra derivada: o ponto mais delicado

A obrigação de licenciar "o todo" sob a GPL depende de saber quando um programa é **obra derivada** de outro, ou forma com ele uma única obra. Alguns casos são claros. Se você pega o código de um programa sob a GPL e o altera, o resultado é derivado. Se copia trechos dele para dentro do seu programa, também.

No outro extremo, a própria licença esclarece que a simples reunião de programas independentes em um mesmo meio de armazenamento ou de distribuição não estende a GPL aos demais. Ela chama isso de **mera agregação** [@fsf_gpl2]. É por essa razão que uma distribuição Linux pode trazer, no mesmo repositório, programas sob dezenas de licenças diferentes, e que você pode rodar um programa proprietário em um sistema cujo núcleo é GPL: executar um programa sobre o sistema operacional não o torna derivado do *kernel*.

Entre os dois extremos há uma zona cinzenta, a dos programas que se **ligam** a bibliotecas ou que carregam módulos uns dos outros. A FSF sustenta que ligar um programa a uma biblioteca sob a GPL cria uma obra combinada sujeita à GPL; foi por isso que criou a LGPL para os casos em que queria permitir a ligação. Outros juristas têm leituras diferentes, e a resposta pode variar conforme a técnica usada e a legislação de cada país. Para o profissional, a recomendação prudente é: em caso de dúvida sobre combinar código proprietário com código GPL em um produto a ser distribuído, trate como derivado ou busque orientação jurídica antes de distribuir.

::: atencao
Dois erros opostos e igualmente comuns. Primeiro: achar que "usar GPL contamina tudo", inclusive documentos produzidos com o programa ou sistemas que apenas rodam sobre Linux. Não é assim: um texto escrito em um editor GPL é seu, e um programa que roda sobre o *kernel* não é derivado dele. Segundo: achar que basta "não mexer no código" para ficar livre de obrigações. Também não: quem distribui o binário de um programa GPL, ainda que sem alteração alguma, deve oferecer o código-fonte e o texto da licença.
:::

### Tivoização

No início dos anos 2000, um fabricante de gravadores digitais de TV usou o Linux em seus aparelhos e, cumprindo a GPL versão 2, publicou o código-fonte modificado. Porém, o hardware do aparelho verificava uma assinatura digital e recusava-se a executar qualquer versão do sistema que não fosse a assinada pelo fabricante. O usuário recebia o código, podia modificá-lo, mas não conseguia fazer a versão modificada funcionar no próprio aparelho que havia comprado. A liberdade 1 existia no papel e era anulada na prática.

A FSF batizou a prática de **tivoização**, a partir do nome do fabricante, e a versão 3 da GPL foi redigida para impedi-la. Ela determina que, quando o programa é distribuído dentro de um produto de consumo, o código-fonte correspondente deve vir acompanhado das **informações de instalação**: os métodos, procedimentos e chaves necessários para instalar e executar versões modificadas naquele produto [@fsf_gpl3]. A exigência não se aplica quando nem o próprio fabricante consegue modificar o software depois de gravado, como no caso de uma memória somente de leitura.

Essa cláusula é uma das razões pelas quais o *kernel* Linux permaneceu na versão 2: Torvalds e outros desenvolvedores do núcleo discordaram dela, por entenderem que a licença deve tratar do software, e não do que os fabricantes fazem com o hardware. O episódio mostra que há divergências legítimas dentro da própria comunidade.

### Patentes

Uma patente de software, nos países que a admitem, pode impedir terceiros de usar uma determinada técnica, independentemente de quem escreveu o código. Isso cria um risco para o software livre: uma empresa poderia distribuir um programa sob licença livre e, depois, cobrar dos usuários pelo uso de uma patente sua embutida nele.

A versão 2 da GPL trata do assunto de forma indireta: se alguém, por causa de uma patente ou de uma decisão judicial, não puder distribuir o programa respeitando todas as condições da licença, então não pode distribuí-lo de modo algum. A versão 3 é explícita: cada contribuidor concede aos destinatários uma licença sobre as patentes que detém e que são necessárias ao uso da sua contribuição, e a licença contém regras contra acordos que protejam apenas parte dos usuários [@fsf_gpl3].

### Outras novidades da versão 3

A versão 3 trouxe ainda mudanças de ordem prática. Foi reescrita com vocabulário próprio, para funcionar melhor em diferentes sistemas jurídicos. Tornou-se compatível com a licença Apache 2.0. E abrandou a regra de **extinção**: na versão 2, quem viola a licença perde automaticamente os direitos concedidos; na versão 3, quem corrige a violação tem os direitos restabelecidos, de forma provisória e depois definitiva, se o titular não se manifestar em determinado prazo, e o infrator de primeira viagem que corrige o problema em até trinta dias após ser notificado os recupera de modo permanente [@fsf_gpl3]. A intenção foi dar a quem errou de boa-fé a chance de se regularizar.

O quadro a seguir reúne as principais diferenças entre as duas versões.

::: quadro titulo=GPL versão 2 e GPL versão 3, principais diferenças | fonte=@fsf_gpl3
| Aspecto | GPL versão 2 | GPL versão 3 |
|---|---|---|
| Ano de publicação | 1991 | 2007 |
| Patentes | Tratamento indireto | Concessão expressa |
| Bloqueio por hardware | Não previsto | Exige informações de instalação |
| Compatível com Apache 2.0 | Não | Sim |
| Violação da licença | Extinção automática | Prevê regularização |
:::

### Compatibilidade entre as versões

Um ponto que surpreende: as versões 2 e 3 da GPL, tomadas isoladamente, **não são compatíveis entre si**. Cada uma exige que a obra combinada seja licenciada sob ela mesma, e as condições não são idênticas. Um código licenciado "apenas sob a versão 2" não pode ser combinado com um código licenciado sob a versão 3. O problema desaparece quando o código da versão 2 traz a fórmula "ou qualquer versão posterior", pois aí se pode optar pela versão 3 para o conjunto [@fsf_licencas]. Esse é um bom exemplo de por que anotar a **versão exata** e a presença ou não da expressão "ou posterior" faz diferença.

## Como ler os arquivos de licença de um projeto

### Onde a licença fica

Em um projeto de software livre, a informação de licenciamento aparece em lugares convencionais. Saber onde procurar poupa tempo:

- um arquivo na pasta principal chamado `LICENSE`, `LICENCE`, `COPYING` (nome tradicional nos projetos GNU) ou `COPYING.LESSER` (para a LGPL), contendo o texto integral da licença;
- às vezes, uma pasta `LICENSES`, com um arquivo para cada licença, quando o projeto combina várias;
- um arquivo `NOTICE` ou `AUTHORS`, com atribuições e créditos;
- o arquivo `README`, que costuma ter uma seção resumindo o licenciamento;
- o **cabeçalho** de cada arquivo de código, com o aviso de direito autoral e a indicação da licença.

Nos cabeçalhos, tornou-se comum o uso de identificadores padronizados e curtos, em uma linha que começa com `SPDX-License-Identifier`. Por exemplo, `GPL-2.0-only` significa "apenas a versão 2 da GPL", `GPL-3.0-or-later` significa "versão 3 ou qualquer posterior", e `MIT` e `Apache-2.0` dispensam explicação. O *kernel* Linux adota essa convenção em seus arquivos. Esses identificadores resolvem de forma inequívoca justamente a questão da versão, que acabamos de ver ser tão importante.

### Um roteiro de leitura

A figura a seguir mostra a usuária `maria` examinando um projeto fictício, `agenda-escolar`, que ela baixou para avaliar. Os comandos usados (`ls`, `head` e `grep`) serão ensinados nos Módulos 5 e 6; concentre-se no que eles revelam.

::: figura tipo=terminal | titulo=Examinando o licenciamento de um projeto fictício
$ cd agenda-escolar
$ ls
AUTHORS  COPYING  README.md  doc  src
$ head -n 5 COPYING
                    GNU GENERAL PUBLIC LICENSE
                       Version 3, 29 June 2007

 Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
 Everyone is permitted to copy and distribute verbatim copies
$ head -n 3 src/agenda.c
/* SPDX-License-Identifier: GPL-3.0-or-later */
/* Copyright (C) 2025 Coletivo Agenda Escolar */

$ grep -r -h "SPDX-License-Identifier" src | sort | uniq -c
     14 /* SPDX-License-Identifier: GPL-3.0-or-later */
      2 /* SPDX-License-Identifier: MIT */
:::

Vamos interpretar. O comando `ls` mostra que existe um arquivo `COPYING`. As cinco primeiras linhas dele identificam o texto: é a GPL versão 3. O aviso de direito autoral que aparece ali, em nome da FSF, refere-se ao **texto da licença**, e não ao programa; esse é um engano frequente de principiante. Quem é titular do programa aparece no cabeçalho do arquivo de código: o fictício Coletivo Agenda Escolar. O identificador `GPL-3.0-or-later` informa a versão e a opção por versões posteriores. O último comando conta os identificadores em todos os arquivos da pasta `src`: quatorze arquivos estão sob a GPL e dois sob a MIT. Como a MIT é compatível com a GPL, a combinação é válida, e o programa como um todo é distribuído sob a GPL.

Ao ler qualquer licença, siga sempre a mesma ordem de perguntas:

1. Qual é o **nome** e a **versão** da licença? Há a opção "ou posterior"?
2. Quem é o **titular** dos direitos sobre o programa?
3. Quais são as **permissões**? Estão presentes as quatro liberdades?
4. Quais são as **condições** para distribuir? Exige código-fonte? Exige a mesma licença?
5. Há cláusula sobre **patentes**? Sobre **marcas**?
6. Há componentes de terceiros com **outras licenças**? São compatíveis?

### Licenças em uma distribuição instalada

Em um sistema Debian ou Ubuntu, você não precisa sair procurando. Cada pacote instalado registra suas informações de autoria e licenciamento no arquivo `/usr/share/doc/NOME-DO-PACOTE/copyright`, como vimos de passagem na Aula 1. Para não repetir milhares de vezes os mesmos textos, as licenças mais comuns ficam guardadas uma única vez no diretório `/usr/share/common-licenses`, e os arquivos `copyright` apenas apontam para lá. Essa organização decorre do compromisso do projeto com as suas diretrizes de software livre [@debian_contrato].

```
$ ls /usr/share/common-licenses
Apache-2.0  CC0-1.0   GFDL-1.3  GPL-2  LGPL-2    MPL-1.1
Artistic    GFDL      GPL       GPL-3  LGPL-2.1  MPL-2.0
BSD         GFDL-1.2  GPL-1     LGPL   LGPL-3
$ grep -i "license:" /usr/share/doc/coreutils/copyright | sort -u
License: GPL-3+
```

O primeiro comando lista os textos de licença disponíveis no sistema; a lista exata pode variar um pouco conforme a versão da distribuição. O segundo procura, no arquivo `copyright` do pacote `coreutils` (que contém `ls`, `cp`, `mv` e companhia), as linhas que declaram a licença: `GPL-3+` é a forma abreviada, usada pelo Debian, de "GPL versão 3 ou posterior". O resultado mostrado é o de um sistema de exemplo; conforme a versão do pacote, podem aparecer outras linhas, pois um mesmo pacote pode reunir arquivos sob licenças diferentes, como a documentação e o código.

::: saiba Por que o texto das licenças fica em inglês?
As licenças GNU têm traduções não oficiais para vários idiomas, inclusive o português, publicadas para ajudar na compreensão. O texto com valor jurídico, porém, é apenas o original em inglês, e é ele que deve acompanhar o programa. A FSF adota essa posição porque não tem como garantir que cada tradução seja juridicamente equivalente ao original. Para estudar, leia a tradução; para distribuir, inclua o original.
:::

## Como escolher uma licença para um projeto próprio

### Antes de tudo: escolha alguma

Um dia você pode escrever algo que valha a pena compartilhar: um *script* que automatiza uma tarefa (Módulo 8), um modelo de planilha, um pequeno programa. Se publicar sem licença, como vimos, ninguém poderá usá-lo legalmente além de ler. Portanto, a primeira regra é: **todo projeto publicado precisa de uma licença explícita**. A segunda é: **não invente a sua**. Licenças caseiras, do tipo "pode usar à vontade, só não vale para fins ruins", são ambíguas, incompatíveis com as demais e, muitas vezes, nem sequer são livres. Use uma licença conhecida, já analisada pela FSF e pela OSI.

### Perguntas que orientam a escolha

A decisão pode ser organizada em poucas perguntas, mostradas na figura a seguir.

::: figura tipo=fluxo | titulo=Perguntas para escolher a licença de um projeto próprio
Dependências: que licenças têm os códigos de terceiros que meu projeto usa?
Derivados fechados: aceito que usem meu código em produtos proprietários?
Tipo de projeto: é um programa completo, uma biblioteca ou um serviço em rede?
Patentes: preciso de proteção expressa contra reivindicações de patentes?
Comunidade: que licença usam os projetos com os quais quero colaborar?
:::

**Dependências.** Se o seu projeto incorpora código sob a GPL, a escolha já está feita: o conjunto terá de ser distribuído sob a GPL. Comece sempre verificando o que você está usando.

**Derivados fechados.** Esta é a pergunta central. Se você aceita, ou até deseja, que seu código vá parar em produtos proprietários, escolha uma licença permissiva. Se quer garantir que as melhorias feitas por terceiros e distribuídas voltem a ser livres, escolha uma recíproca.

**Tipo de projeto.** Para um programa completo, com *copyleft*: GPL. Para uma biblioteca que você quer ver usada também por programas proprietários, mantendo livres as modificações da biblioteca: LGPL ou MPL. Para um serviço acessado pela rede, se quiser que as versões modificadas em operação tenham o código aberto: AGPL.

**Patentes.** Se a questão for relevante para o seu contexto e você optar por uma permissiva, a Apache 2.0 oferece mais proteção do que a MIT ou a BSD.

**Comunidade.** Projetos vivem em ecossistemas. Usar a mesma licença do ecossistema em que você quer se inserir evita problemas de compatibilidade e facilita contribuições.

### Como aplicar a licença

Escolhida a licença, aplicá-la é simples. Copie o texto integral e oficial para um arquivo `LICENSE` ou `COPYING` na pasta principal. Coloque no início de cada arquivo de código o aviso de direito autoral, com o ano e o nome do titular, e a identificação da licença. Mencione a licença no `README`. Se usar componentes de terceiros, preserve os avisos deles e liste-os.

::: exemplo Três projetos, três escolhas
**Projeto 1.** Bruno, professor de Física em Campina Grande, na Paraíba (personagem fictício), escreveu um simulador de lançamento de projéteis para suas aulas. Quer que qualquer colega use, adapte e redistribua, e faz questão de que as versões melhoradas continuem disponíveis a outros professores. Escolha coerente: **GPL versão 3 ou posterior**.

**Projeto 2.** Uma pequena empresa de Recife criou uma biblioteca para validar CPF e CNPJ e quer vê-la adotada pelo maior número possível de sistemas, inclusive comerciais, para se tornar conhecida no mercado. Escolha coerente: **MIT** ou **Apache 2.0**.

**Projeto 3.** Uma cooperativa de desenvolvedores mantém um sistema *web* de agendamento para postos de saúde. Teme que uma empresa pegue o sistema, melhore-o e o ofereça como serviço fechado, sem devolver nada. Escolha coerente: **AGPL versão 3**.

Nos três casos, a pergunta decisiva foi a mesma: o que eu quero que aconteça com as versões derivadas?
:::

### E o que não é programa? Creative Commons

Textos, imagens, músicas, vídeos e materiais didáticos também são obras protegidas pela Lei de Direitos Autorais, e também podem ser compartilhados por meio de licenças públicas. As mais usadas para esse fim são as licenças **Creative Commons** (CC), montadas a partir da combinação de alguns elementos: atribuição de autoria (BY), compartilhamento pela mesma licença (SA, um *copyleft* para conteúdo), proibição de uso comercial (NC) e proibição de obras derivadas (ND).

Dois cuidados. Primeiro, as licenças Creative Commons foram pensadas para conteúdo, e não para programas; para código, use as licenças de software estudadas nesta aula. Segundo, nem toda licença Creative Commons corresponde ao espírito das quatro liberdades: as que contêm os elementos NC ou ND restringem o uso comercial ou a modificação. Ao usar uma imagem ou um texto de terceiros em um projeto seu, leia a licença com a mesma atenção que dedicaria a uma licença de software. Para a documentação de programas, o Projeto GNU tem ainda uma licença própria, a GNU Free Documentation License.

## Erros comuns de cumprimento

Para encerrar o desenvolvimento, reunimos os erros que mais aparecem na prática. Quase todos resultam de pressa ou desconhecimento, e não de má-fé, mas as consequências são as mesmas.

**Distribuir o binário sem o código-fonte nem a oferta.** É a violação clássica da GPL: a empresa entrega um equipamento ou um instalador contendo programas GPL e não disponibiliza o código correspondente. A correção é simples e conhecida: publicar o código ou incluir a oferta por escrito.

**Não incluir o texto da licença e os avisos.** Mesmo as licenças permissivas exigem que o aviso de direito autoral e o texto de permissão acompanhem as cópias. Aplicativos que usam bibliotecas MIT ou BSD e não trazem a tela de "licenças de terceiros" estão em falta. Aquela tela do celular e da TV que você visitou na atividade da Aula 1 existe por esse motivo.

**Remover ou alterar os créditos originais.** Apagar o nome dos autores e pôr o próprio é violação tanto da licença quanto do direito do autor de ter a paternidade da obra reconhecida, que a Lei do Software preserva expressamente.

**Copiar código sem licença.** Trechos encontrados em fóruns, repositórios sem arquivo de licença ou páginas pessoais não podem ser presumidos livres. Sem licença, vale a regra geral: todos os direitos reservados.

**Combinar licenças incompatíveis.** Juntar em um mesmo programa distribuído código "apenas GPL versão 2" com código Apache 2.0, por exemplo. Verifique a compatibilidade antes de incorporar.

**Entregar um código-fonte que não corresponde ao binário.** Publicar uma versão antiga, incompleta ou sem os *scripts* de compilação não cumpre a exigência.

**Supor que "uso interno" e "distribuição" são a mesma coisa.** Esse erro tem duas faces: há quem publique sem necessidade, por medo, e há quem distribua a clientes, filiais de outras empresas do grupo ou parceiros acreditando que ainda é uso interno. Entregar cópia a outra pessoa jurídica é distribuição.

**Ignorar a cláusula de rede da AGPL.** Modificar um sistema AGPL e colocá-lo no ar para usuários externos sem oferecer o código da versão em execução.

**Usar conteúdo com restrição NC em contexto comercial.** Ícones, fotos e fontes sob Creative Commons com proibição de uso comercial acabam, com frequência, em sites e aplicativos de empresas.

O quadro a seguir associa cada erro a uma medida preventiva simples.

::: quadro titulo=Erros comuns de cumprimento de licenças e como evitá-los
| Erro | Prevenção |
|---|---|
| Binário GPL sem código-fonte | Publicar o código ou incluir a oferta por escrito |
| Avisos e licença ausentes | Manter tela ou arquivo de licenças de terceiros |
| Código copiado sem licença | Só incorporar código com licença identificada |
| Licenças incompatíveis | Consultar a lista de compatibilidade antes |
| Código-fonte desatualizado | Publicar o código junto com cada versão |
:::

A melhor prevenção é manter, desde o início de qualquer projeto, um **inventário de componentes**: uma lista simples com o nome de cada biblioteca ou programa de terceiros utilizado, a versão, a licença e o endereço de origem. É o mesmo hábito de "ler o rótulo" que recomendamos na Aula 1, agora aplicado a quem produz e distribui.

## Atividades de aprendizagem

### Atividade prática

**Leitura dirigida de licenças e inventário de um projeto real**

Nesta atividade você vai ler licenças de verdade, compará-las e examinar o licenciamento de um projeto de software livre conhecido. Reserve cerca de uma hora e meia. Você precisará de acesso à internet e de um editor de textos. Não é necessário ter Linux instalado; se já tiver, há um passo opcional ao final.

1. **Leia a licença MIT.** No site da *Open Source Initiative* (opensource.org), localize a página da licença MIT. O texto é curto. Leia-o inteiro e sublinhe, com três cores diferentes, as permissões, as condições e as limitações.
2. **Preencha a primeira ficha.** Em seu documento, monte um quadro com as linhas: nome e versão; permissões; condições para distribuir; trata de patentes?; exige o código-fonte?; exige a mesma licença nos derivados? Preencha a coluna da MIT.
3. **Leia o preâmbulo da GPL.** No site do Projeto GNU (gnu.org), abra o texto da GPL versão 3 e a tradução não oficial para o português, se disponível. Leia o preâmbulo e as definições iniciais. Anote, com suas palavras, o objetivo declarado da licença.
4. **Localize as obrigações.** Ainda na GPL versão 3, encontre a seção que trata da distribuição em forma não-fonte (binária). Liste as maneiras previstas para fornecer o código-fonte correspondente. Identifique a que corresponde ao aviso encontrado em manuais de roteadores.
5. **Preencha a segunda ficha.** Acrescente ao quadro a coluna da GPL versão 3 e complete todas as linhas.
6. **Acrescente uma terceira licença.** Escolha entre Apache 2.0, LGPL versão 3 e MPL 2.0, leia o resumo oficial ou o texto e preencha a terceira coluna.
7. **Examine um projeto real.** Escolha um programa livre que você conhece (por exemplo, o VLC, o GIMP ou o LibreOffice). No site oficial do projeto, encontre a página de licenciamento ou o repositório de código. Registre: nome do arquivo de licença; licença e versão; se há a opção "ou posterior"; se o projeto usa componentes sob outras licenças.
8. **Verifique a classificação.** Na página "Várias licenças e comentários sobre elas", no site do Projeto GNU, localize cada licença encontrada no passo anterior e anote se é considerada livre e se é compatível com a GPL.
9. **Faça uma escolha fundamentada.** Imagine que você vai publicar uma coleção de planilhas e *scripts* para controle financeiro de microempreendedores. Responda às cinco perguntas da figura de escolha de licença e indique a licença que adotaria, justificando em cinco linhas.
10. **Redija os avisos.** Escreva o cabeçalho que colocaria em cada arquivo do seu projeto: linha de direito autoral com o ano e o seu nome, e a identificação da licença escolhida.
11. **Passo opcional, para quem já tem um sistema Debian ou Ubuntu.** Abra o terminal e execute `ls /usr/share/common-licenses`. Em seguida, execute `less /usr/share/doc/bash/copyright` e percorra o arquivo com as setas (saia com a tecla `q`). Anote que licenças aparecem.

Guarde o quadro comparativo. Ele será um bom material de consulta sempre que você encontrar uma licença nova.

### Exercícios de fixação

**Questão 1.** De acordo com a legislação brasileira, um programa publicado na internet sem nenhuma indicação de licença:
a) está em domínio público.
b) é automaticamente software livre.
c) pode ser copiado, desde que sem fins lucrativos.
d) continua protegido por direito autoral, e seu uso depende de autorização do titular.
e) só é protegido se estiver registrado.

**Questão 2.** Explique por que se afirma que o software livre depende do direito autoral, em vez de negá-lo.

**Questão 3.** Classifique cada licença como permissiva, de *copyleft* fraco ou de *copyleft* forte: MIT, GPL, LGPL, Apache 2.0, AGPL, MPL 2.0.

**Questão 4.** Uma empresa modifica um programa licenciado sob a GPL e utiliza a versão modificada apenas em seus próprios servidores, sem entregar cópias a ninguém. Ela é obrigada a publicar o código modificado? Justifique. A resposta mudaria se a licença fosse a AGPL e o programa fosse acessado por clientes pela internet?

**Questão 5.** Assinale a alternativa que descreve corretamente a "tivoização".
a) Venda de software livre por preço abusivo.
b) Uso de hardware que impede a execução de versões modificadas do software, embora o código-fonte seja fornecido.
c) Combinação de licenças incompatíveis no mesmo programa.
d) Distribuição de binários sem o texto da licença.
e) Registro de patente sobre um programa livre.

**Questão 6.** Cite duas formas, previstas na GPL, de cumprir a obrigação de fornecer o código-fonte ao distribuir um programa em forma binária.

**Questão 7.** O que significa o identificador `GPL-2.0-only` no cabeçalho de um arquivo? Em que ele difere de `GPL-2.0-or-later`, e por que essa diferença importa para a compatibilidade com a GPL versão 3?

**Questão 8.** Uma desenvolvedora quer publicar uma biblioteca de funções e deseja que ela possa ser usada inclusive por programas proprietários, mas quer que qualquer melhoria feita na própria biblioteca e distribuída continue livre. Que licença é mais adequada? Por quê?

### Pesquisa complementar orientada

1. No Portal da Legislação (planalto.gov.br), localize a Lei nº 9.609, de 1998. Leia os artigos iniciais, que tratam da proteção e do registro, e o artigo que trata do contrato de licença. Produza um resumo de até quinze linhas respondendo: o que é protegido, por quanto tempo, se o registro é obrigatório e como se comprova a regularidade do uso de um programa.
2. No site do Projeto GNU (gnu.org), consulte a página de perguntas frequentes sobre as licenças GNU. Escolha três perguntas que tratem de situações do cotidiano (por exemplo, sobre cobrar por software GPL, sobre uso interno em empresas ou sobre bibliotecas) e escreva, para cada uma, a resposta resumida com suas palavras.
3. No site da Creative Commons (creativecommons.org), localize a explicação sobre os tipos de licença. Elabore um quadro com as seis combinações principais, indicando, para cada uma, se permite uso comercial e se permite obras derivadas. Assinale quais se aproximam do espírito das quatro liberdades.

## Resumo da aula

Esta aula tratou do instrumento que torna o software livre juridicamente possível: a licença. Vimos que, no Brasil, o programa de computador é protegido como obra intelectual, que a proteção independe de registro e que, na ausência de autorização do titular, todos os direitos estão reservados. A licença é o contrato pelo qual o titular autoriza o uso; nas licenças livres, ela concede as quatro liberdades, sob certas condições.

Aprendemos a ler qualquer licença em três partes (permissões, condições e limitações) e vimos que as condições, em regra, são acionadas pela distribuição. Conhecemos as duas famílias: as licenças permissivas, como MIT, BSD e Apache 2.0, que exigem pouco mais do que manter os créditos e permitem derivados fechados; e as recíprocas, como GPL, LGPL, AGPL e MPL, que exigem, em graus variados, que as versões distribuídas continuem livres.

Estudamos a GPL em detalhe: as obrigações de manter avisos, identificar modificações, licenciar o todo sob a mesma licença e fornecer o código-fonte correspondente; a noção de obra derivada e de mera agregação; e as novidades da versão 3, com as regras contra a tivoização, a concessão expressa de patentes, a compatibilidade com a Apache 2.0 e a possibilidade de regularização. Por fim, vimos onde encontrar e como ler os arquivos de licença, como escolher uma licença para um projeto próprio, o papel das licenças Creative Commons para conteúdos e os erros de cumprimento mais comuns.

Pontos-chave:

- Sem licença, um programa publicado não é livre: todos os direitos estão reservados.
- O software livre usa o direito autoral como base; o *copyleft* o usa para manter a liberdade.
- As obrigações das licenças livres recaem, em regra, sobre quem distribui.
- Permissivas (MIT, BSD, Apache 2.0) permitem derivados fechados; recíprocas (GPL, LGPL, AGPL, MPL) exigem reciprocidade.
- Quem distribui binário GPL deve fornecer o código-fonte correspondente ou a oferta por escrito.
- Rodar um programa sobre o Linux não o torna derivado do *kernel*.
- A GPL versão 3 trata de patentes e de bloqueios por hardware; o *kernel* Linux permanece na versão 2.
- Anote sempre o nome, a versão e a expressão "ou posterior" de cada licença.
- Mantenha um inventário de componentes de terceiros e de suas licenças.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e as empresas citadas não existem.

**O totem de autoatendimento da Sabiá Automação**

A Sabiá Automação é uma empresa de onze funcionários, sediada em Joinville, Santa Catarina, que fabrica totens de autoatendimento para lanchonetes e pequenas redes de alimentação. O cliente toca na tela, monta o pedido, paga com cartão, e o pedido aparece na cozinha. A empresa vende o equipamento completo: gabinete, tela, computador embarcado e o programa.

O produto foi desenvolvido em oito meses por dois programadores, Jonas e Kelly. Para ganhar tempo, eles tomaram decisões comuns em projetos desse tipo. O computador embarcado roda uma distribuição Linux mínima, com o *kernel* levemente ajustado por Jonas para reconhecer a tela sensível ao toque. A interface gráfica do aplicativo de pedidos usa uma biblioteca licenciada sob a LGPL. A leitura de códigos de barras dos cupons de desconto foi feita com uma biblioteca sob a licença MIT. Para gerar os relatórios de vendas em PDF, Kelly encontrou em um repositório público um programa completo, sob a GPL versão 3, e copiou cerca de mil linhas dele para dentro do aplicativo de pedidos, adaptando-as. Por fim, os ícones dos produtos vieram de um conjunto publicado sob uma licença Creative Commons com restrição a uso comercial.

O aplicativo de pedidos é o orgulho da empresa e seu principal diferencial. O dono, Sr. Gilberto, sempre o tratou como segredo comercial: o código não sai da empresa, e os totens são entregues apenas com os binários. Não há tela de licenças no totem nem menção a software de terceiros no manual.

Com sessenta totens vendidos, a Sabiá recebeu uma mensagem de um cliente, dono de três lanchonetes em Blumenau, cujo filho estuda Sistemas de Informação. O rapaz havia notado, pela tela de inicialização, que o totem usava Linux e pedia, em nome do pai, "o código-fonte dos programas sob GPL contidos no equipamento, conforme a licença". Na mesma semana, uma rede de vinte lojas interessada em comprar duzentos totens enviou um questionário de homologação de fornecedores que incluía a pergunta: "Liste todos os componentes de software de terceiros do produto, com as respectivas licenças, e declare a conformidade com cada uma".

Sr. Gilberto reuniu a equipe. Sua primeira reação foi: "Ninguém vai ver nosso código. Se o problema é o Linux, a gente responde que o Linux é grátis e pronto". Jonas ponderou que o *kernel* modificado por ele estava sendo distribuído dentro de cada totem. Kelly admitiu, constrangida, que não tinha lido a licença do gerador de PDF antes de copiar o código, e que só então percebera o que "GPL versão 3" implicava para o aplicativo no qual o trecho fora incorporado. Ninguém sabia dizer sob que condições a biblioteca da interface podia ser usada por um programa fechado. E a pessoa responsável pelo visual do produto lembrou que os ícones tinham uma restrição que ela nunca havia verificado.

A equipe listou as alternativas. Para o *kernel* e os demais programas GPL da distribuição: publicar o código-fonte correspondente em uma página da empresa e incluir o aviso no manual. Para o gerador de PDF: ou licenciar o aplicativo de pedidos inteiro sob a GPL versão 3 e entregar seu código aos clientes, ou remover o trecho copiado e reescrever a função, ou substituí-lo por uma biblioteca de licença permissiva, ou ainda transformá-lo em um programa separado, chamado pelo aplicativo, solução cuja validade exigiria análise jurídica. Para a biblioteca da interface: verificar as condições da LGPL, em especial a possibilidade de o cliente substituir a biblioteca. Para os ícones: trocar por um conjunto de licença adequada ou contratar um ilustrador. E, para todos os componentes: montar o inventário que o questionário pedia, acrescentar ao totem uma tela de licenças de terceiros e, antes de responder à rede de lojas, ouvir um advogado.

Sr. Gilberto perguntou quanto tempo levaria. Jonas estimou seis semanas. O pedido de duzentos totens tinha prazo de resposta de trinta dias.

**Questões para reflexão**

1. Monte o inventário de componentes de terceiros do totem, indicando, para cada um, a licença, o tipo (permissiva, *copyleft* fraco, *copyleft* forte ou licença de conteúdo) e a obrigação que a Sabiá deixou de cumprir.
2. O pedido do cliente de Blumenau é legítimo? Com base no que você estudou sobre a GPL, o que a empresa deve entregar a ele e o que não é obrigada a entregar?
3. A resposta sugerida por Sr. Gilberto, "o Linux é grátis e pronto", confunde quais conceitos vistos neste módulo?
4. Compare as alternativas levantadas para o trecho do gerador de PDF quanto a custo, prazo e risco. Qual você recomendaria, considerando que a empresa trata o aplicativo como segredo comercial?
5. Que práticas a Sabiá deveria adotar daqui em diante para que o problema não se repita em novos produtos?
