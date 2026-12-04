# Debian e Ubuntu

## Objetivos de aprendizagem

- Descrever a origem, a organização e os compromissos do Projeto Debian, com base no Contrato Social e nas Diretrizes Debian para o Software Livre.
- Diferenciar os ramos estável, de teste e instável do Debian e interpretar seus codinomes.
- Identificar os componentes dos repositórios do Debian e do Ubuntu e o que cada um contém.
- Explicar a cadência de lançamentos do Ubuntu, distinguindo versões LTS de versões intermediárias.
- Reconhecer os sabores oficiais, as edições do Ubuntu e as principais distribuições derivadas.
- Comparar Debian e Ubuntu e indicar, com justificativa, qual é mais adequado a um cenário dado.

## Introdução

Na aula anterior montamos o mapa geral: o que é uma distribuição, quais são as famílias e como funcionam os modelos de lançamento. Agora começamos a visitar as famílias de perto, e é natural começar pela que servirá de referência para todos os exemplos práticos desta apostila. Debian e Ubuntu são, respectivamente, a distribuição-mãe e a derivada mais conhecida da maior família do mundo Linux. O que você aprender sobre elas se aplica, com poucos ajustes, a dezenas de outras distribuições.

As duas têm personalidades bem diferentes, apesar do parentesco. O Debian é um projeto de voluntários, sem dono, que caminha no seu próprio ritmo e só publica uma versão quando a considera pronta. O Ubuntu é conduzido por uma empresa, tem calendário rígido — você pode marcar na agenda o mês em que sairá cada versão — e nasceu com a proposta declarada de ser fácil para quem nunca usou Linux. Uma boa comparação é a de uma cooperativa de produtores e uma indústria que compra da cooperativa: a matéria-prima é em grande parte a mesma, mas a embalagem, o calendário e a forma de atendimento mudam.

Se você pesquisar tutoriais em português sobre "como fazer tal coisa no Linux", verá que a maioria foi escrita para Ubuntu ou para Debian. Não é acaso: são distribuições muito usadas em computadores pessoais, em servidores de pequenas e grandes organizações e em serviços de nuvem. Conhecer bem a dupla é, portanto, um investimento com retorno garantido.

Nesta aula, vamos primeiro entender o Debian: como ele se organiza, que compromissos assume por escrito, como funcionam seus ramos e seus repositórios. Depois faremos o mesmo percurso com o Ubuntu e veremos as distribuições que nasceram dele. No final, colocaremos as duas lado a lado para que você saiba quando escolher cada uma. Os detalhes de instalação ficam para o Módulo 3, e o gerenciamento de pacotes com o APT, para o Módulo 7; aqui, o foco é compreender o que cada distribuição é e como funciona por dentro como projeto.

## Debian: um projeto comunitário

### Origem e organização

O Debian foi anunciado em agosto de 1993 por Ian Murdock, então estudante universitário nos Estados Unidos. O nome vem da junção do nome de sua namorada na época, Debra, com o seu próprio. A proposta era nova para aquele momento: uma distribuição feita de forma aberta, por muitas pessoas trabalhando em colaboração pela internet, no mesmo espírito com que o kernel Linux e o sistema GNU vinham sendo desenvolvidos [@debian_sobre]. Trinta anos depois, o projeto continua fiel a essa ideia e é uma das raras distribuições de grande porte que não pertencem a nenhuma empresa.

Quem faz o Debian são pessoas voluntárias espalhadas pelo mundo — algumas contribuem no tempo livre, outras são pagas por seus empregadores para cuidar de pacotes que interessam à empresa. O projeto tem uma constituição que define como as decisões são tomadas: os desenvolvedores elegem anualmente um líder, existe um comitê técnico para arbitrar divergências e as questões mais importantes são decididas por votação geral. Os bens do projeto, como marcas e doações, são administrados por organizações sem fins lucrativos que lhe dão amparo jurídico [@hertzog2022].

Para o usuário, essa organização tem três efeitos práticos. O primeiro é a independência: não há uma empresa que possa, por razões comerciais, encerrar o projeto ou mudar suas regras de uma hora para outra. O segundo é a transparência: discussões, votações e relatos de falhas são públicos. O terceiro é o ritmo: como não há departamento de marketing pressionando por datas, as versões saem quando o conjunto atinge a qualidade exigida, e não antes.

### O Debian como sistema operacional universal

O projeto costuma se apresentar com a expressão "o sistema operacional universal". A pretensão se apoia em dois números difíceis de igualar: a quantidade de programas empacotados, na casa das dezenas de milhares de pacotes, e a quantidade de arquiteturas de processador atendidas oficialmente em cada versão. Um mesmo Debian, com os mesmos comandos e a mesma organização, roda no notebook, no servidor, em uma placa ARM e em equipamentos de grande porte.

Outro traço marcante é o cuidado com a qualidade do empacotamento. O Debian mantém um manual de políticas técnicas que todo pacote deve seguir: onde instalar cada tipo de arquivo, como tratar arquivos de configuração alterados pelo usuário durante uma atualização, como declarar dependências. É esse rigor que permite atualizar um Debian de uma versão para a seguinte, e depois para a outra, por muitos anos, sem reinstalar — prática comum entre administradores de servidores.

::: saiba Por que tanta gente constrói sobre o Debian
Quem decide criar uma distribuição precisa de uma base grande, bem organizada, livre de dependência de uma empresa e com regras claras de licenciamento. O Debian oferece as quatro coisas. Por isso serve de alicerce para distribuições de finalidades muito diversas: de uso geral, como o Ubuntu; para testes de segurança, como o Kali Linux; para placas educacionais, como o Raspberry Pi OS; para privacidade, como o Tails. Quando você aprende Debian, aprende a base de todas elas.
:::

## O Contrato Social e as Diretrizes Debian para o Software Livre

### Os compromissos assumidos por escrito

Em 1997, o projeto publicou um documento curto, o **Contrato Social Debian**, no qual declara seus compromissos com a comunidade de software livre. A versão em vigor, numerada 1.2, foi ratificada em 2022 [@debian_contrato]. O texto tem cinco itens, que podem ser resumidos assim:

1. O Debian permanecerá integralmente livre. O sistema é composto apenas por software que atende às diretrizes de liberdade definidas pelo próprio projeto, e nenhum componente do sistema dependerá de algo não livre.
2. O projeto retribuirá à comunidade de software livre: o que for escrito para o Debian será licenciado como software livre, e correções e melhorias serão comunicadas aos autores originais dos programas.
3. O projeto não esconderá problemas. O banco de dados de relatos de falhas é público e pode ser consultado por qualquer pessoa.
4. As prioridades são os usuários e o software livre. As decisões são orientadas pelas necessidades de quem usa o sistema, inclusive de quem precisa utilizar programas não livres sobre ele.
5. Programas que não atendem aos padrões de software livre do projeto ficam em áreas separadas do repositório, que não fazem parte do sistema Debian propriamente dito, embora o projeto mantenha a infraestrutura para quem precisar deles.

Repare no equilíbrio entre os itens 1 e 5. O Debian não finge que o software proprietário não existe nem impede seu uso; ele o separa com clareza, para que o usuário saiba exatamente o que é livre e o que não é em sua máquina. Essa separação se materializa nos componentes do repositório, que veremos adiante.

### As diretrizes que definem o que é livre

Junto com o Contrato Social, o projeto publicou as **Diretrizes Debian para o Software Livre**, conhecidas pela sigla em inglês **DFSG**. Elas são o critério objetivo que uma licença precisa satisfazer para que um programa possa entrar na parte principal da distribuição. Em resumo, as diretrizes exigem que a licença permita a redistribuição livre; que o código-fonte esteja disponível; que trabalhos derivados sejam permitidos; que não haja discriminação contra pessoas, grupos ou áreas de atuação; que os direitos acompanhem o programa a quem quer que ele seja redistribuído; que a licença não seja específica para o Debian nem imponha restrições a outros programas distribuídos junto.

Se você se lembrar das quatro liberdades estudadas no Módulo 1, perceberá que o espírito é o mesmo, expresso em forma de lista de verificação. As diretrizes do Debian tiveram importância histórica: serviram de base para a definição de código aberto publicada pela Open Source Initiative [@osi_osd]. Na prática, licenças como a GPL, a BSD e a MIT atendem às diretrizes; licenças que proíbem uso comercial ou modificação não atendem.

::: exemplo Aplicando as diretrizes a três casos
Um voluntário quer empacotar três programas para o Debian e precisa decidir em que componente cada um pode entrar.

O primeiro é um editor de textos distribuído sob a GPL versão 3. A licença permite usar, estudar, modificar e redistribuir. Atende às diretrizes: vai para o componente principal.

O segundo é um *driver* de impressora fornecido pelo fabricante apenas em formato binário, com licença que permite redistribuir, mas não modificar, e sem código-fonte. Não atende às diretrizes: se for aceito, ficará em um componente separado, de software não livre.

O terceiro é um programa livre, com código-fonte e licença adequada, mas que só funciona se o tal *driver* binário estiver instalado. O programa em si é livre, porém depende de algo que não é. O Debian tem um componente intermediário exatamente para esse caso.

O raciocínio mostra que a classificação não é um juízo sobre a utilidade do programa, e sim sobre a licença e as dependências.
:::

## Ramos, codinomes e ciclo de versões do Debian

### Estável, teste e instável

O Debian mantém, ao mesmo tempo, três ramos principais de sua distribuição, e entender a relação entre eles explica muita coisa sobre o comportamento do sistema [@debian_releases].

O ramo **instável** (*unstable*) é a porta de entrada. É nele que os mantenedores publicam as versões novas dos pacotes assim que as preparam. O nome não quer dizer que o sistema trave o tempo todo; quer dizer que o conteúdo muda diariamente e pode, de vez em quando, conter um pacote com defeito.

O ramo de **teste** (*testing*) recebe automaticamente os pacotes do instável depois que eles permanecem ali por alguns dias sem que apareçam falhas graves e desde que suas dependências também estejam prontas. É o rascunho permanente da próxima versão estável.

O ramo **estável** (*stable*) é a versão oficialmente publicada, recomendada para uso em produção. Seu conteúdo não muda de versão: recebe apenas correções de segurança e de falhas importantes. Quando uma nova versão estável é lançada, a anterior passa a ser chamada de *oldstable* e continua recebendo correções por um período.

O caminho de um pacote, portanto, é: instável, teste e, no momento do lançamento, estável. Alguns meses antes de cada lançamento ocorre o **congelamento** (*freeze*): o ramo de teste deixa de aceitar novidades e passa a receber somente correções, até que o número de falhas críticas chegue a zero. Só então a versão é publicada. A figura a seguir mostra esse percurso.

::: figura tipo=fluxo | titulo=Caminho de um pacote até a versão estável do Debian | fonte=@debian_releases
Projeto original: os autores publicam uma nova versão do programa
Instável: o mantenedor empacota e envia ao ramo de entrada
Teste: após alguns dias sem falhas graves, o pacote migra
Congelamento: o ramo de teste recebe apenas correções
Estável: a versão é publicada e passa a receber só correções
Estável antiga: mantida por um período após a versão seguinte
:::

Essa esteira explica a fama de solidez do Debian estável: quando um programa chega ao usuário, já passou meses sendo usado por quem acompanha os ramos de desenvolvimento. Explica também a queixa mais comum: as versões dos programas na versão estável são mais antigas do que as encontradas em distribuições de ciclo curto. É a escolha consciente do projeto pela previsibilidade.

### Codinomes

Cada versão do Debian tem um número e um codinome, e os codinomes vêm de personagens da série de filmes de animação Toy Story. A versão 11 chama-se bullseye; a 12, bookworm; a 13, que é a estável vigente quando esta apostila foi escrita, chama-se trixie; e a versão em preparação, a 14, tem o codinome forky. O ramo instável tem um codinome permanente, sid — no filme, o menino que quebra os brinquedos —, que nunca muda.

Os codinomes não são mera curiosidade: eles aparecem nos arquivos de configuração dos repositórios. Uma máquina pode apontar para os repositórios pelo codinome, como `trixie`, ou pelo nome do ramo, como `stable`. Há uma diferença importante entre as duas formas. Quem aponta para `trixie` permanece na versão 13 até decidir migrar. Quem aponta para `stable` será levado para a versão seguinte no dia em que ela for lançada, quer esteja preparado, quer não. Por isso a recomendação da documentação é usar o codinome, o que torna a troca de versão um ato deliberado [@debian_reference].

Depois do lançamento, a versão estável recebe **atualizações pontuais** a intervalos de alguns meses, que apenas reúnem as correções já publicadas. Elas acrescentam um segundo número à versão: 13.1, 13.2 e assim por diante. Não se trata de versões novas; quem mantém o sistema atualizado já tem o mesmo conteúdo.

::: exemplo Lendo a versão de um Debian
Em uma máquina com Debian, dois arquivos respondem rapidamente qual é a versão instalada:

```
$ cat /etc/debian_version
13.2
$ grep VERSION_CODENAME /etc/os-release
VERSION_CODENAME=trixie
```

A primeira saída mostra o número completo, com a atualização pontual: versão 13, segunda atualização. A segunda mostra o codinome. Com essas duas informações você sabe que tutoriais procurar ("Debian 13" ou "Debian trixie") e pode consultar na página oficial de versões até quando essa versão recebe correções.
:::

### Quanto tempo dura uma versão

Uma nova versão estável do Debian sai, em média, a cada dois anos, sem data marcada com antecedência. Cada versão é mantida por cerca de três anos pela equipe de segurança do projeto e, em seguida, por mais cerca de dois anos por uma equipe de suporte de longo prazo, que cobre um conjunto mais restrito de arquiteturas e pacotes; no total, aproximadamente cinco anos. Como os prazos podem ser ajustados, o correto é consultar a página oficial de versões sempre que for planejar uma instalação ou uma migração.

::: atencao
Os ramos de teste e instável não recebem o mesmo acompanhamento de segurança da versão estável e podem ficar temporariamente com pacotes incompatíveis entre si. Eles existem para quem ajuda a desenvolver a distribuição ou sabe lidar com imprevistos. Em um computador de trabalho, em um servidor ou na máquina de alguém que você atende, use a versão estável.
:::

## Repositórios, imagens e público do Debian

### Os componentes do repositório

O repositório do Debian é dividido em áreas chamadas **componentes**, que refletem diretamente o Contrato Social:

- **main**: o sistema Debian propriamente dito. Só contém software que atende às diretrizes de software livre e que não depende de nada fora deste componente.
- **contrib**: programas livres que dependem, para compilar ou funcionar, de algo que não é livre.
- **non-free**: programas que não atendem às diretrizes, mas cuja licença permite ao Debian redistribuí-los.
- **non-free-firmware**: criado a partir do Debian 12, reúne especificamente os *firmwares* não livres — pequenos programas que certos dispositivos, como placas de rede sem fio e placas de vídeo, precisam receber do sistema para funcionar.

O último componente merece explicação. Durante muitos anos, as imagens oficiais de instalação do Debian traziam apenas software livre. Como grande parte das placas de rede sem fio de notebooks depende de *firmware* proprietário, era comum o instalador não reconhecer o Wi-Fi, e o iniciante ficava sem rede logo na primeira tela. Em 2022, os desenvolvedores decidiram, em votação geral, incluir esses *firmwares* nas imagens oficiais e separá-los em um componente próprio, e o Contrato Social foi atualizado para refletir a mudança. Desde a versão 12, o instalador carrega automaticamente o *firmware* necessário quando detecta o hardware [@debian_install]. Foi uma decisão pragmática, coerente com o item do contrato que coloca o usuário entre as prioridades.

Em uma instalação recente do Debian, a configuração dos repositórios fica em um arquivo no diretório `/etc/apt/sources.list.d/`. Para ver apenas as linhas que indicam o ramo e os componentes habilitados, pode-se filtrar o arquivo:

```
$ grep -E '^(Suites|Components)' /etc/apt/sources.list.d/debian.sources
Suites: trixie trixie-updates
Components: main non-free-firmware
Suites: trixie-security
Components: main non-free-firmware
```

A leitura é simples: esta máquina busca pacotes da versão trixie, de suas atualizações e do repositório de segurança, e tem habilitados os componentes main e non-free-firmware. Os componentes contrib e non-free não estão ativos; o usuário que precisar de um programa dali deverá habilitá-los. O formato desses arquivos e a forma correta de editá-los são assunto do Módulo 7.

O quadro a seguir resume os componentes.

::: quadro titulo=Componentes do repositório do Debian | fonte=@debian_contrato
| Componente | O que contém | Faz parte do sistema Debian? | Exemplo de conteúdo |
|---|---|---|---|
| main | Software livre sem dependências não livres | Sim | Bash, LibreOffice, Firefox ESR |
| contrib | Software livre que depende de algo não livre | Não | Instaladores de componentes externos |
| non-free | Software não livre redistribuível | Não | Alguns *drivers* de vídeo |
| non-free-firmware | *Firmware* não livre de dispositivos | Não | *Firmware* de placas Wi-Fi |
:::

### Outros repositórios oficiais

Além do repositório principal de cada versão, o Debian mantém alguns repositórios auxiliares que você encontrará citados na documentação. O repositório de **segurança** publica as correções urgentes. O de **atualizações** antecipa correções que entrarão na próxima atualização pontual. E o de ***backports*** oferece versões mais novas de alguns programas, recompiladas para a versão estável, para quem precisa de um programa específico mais recente sem abrir mão da base estável. O uso de *backports* será discutido no Módulo 7.

### Imagens de instalação

Na página de download, o Debian oferece mais de um tipo de imagem, e a variedade costuma confundir quem chega. A imagem pequena, conhecida como *netinst*, contém apenas o instalador e o sistema mínimo; o restante é baixado da internet durante a instalação. É a opção recomendada para quem tem conexão razoável, porque já instala tudo atualizado. As imagens completas trazem uma grande seleção de pacotes e servem para instalar sem internet. E as imagens *live* permitem iniciar o sistema diretamente do pendrive para experimentar; existem em versões separadas para cada ambiente gráfico.

O instalador tradicional do Debian pergunta, a certa altura, quais conjuntos de programas você deseja: um ambiente gráfico — GNOME é a sugestão padrão, com KDE Plasma, Xfce, Cinnamon, MATE, LXDE e LXQt como alternativas —, servidor web, servidor de acesso remoto e utilitários padrão. Essa flexibilidade é típica do Debian: o mesmo instalador produz desde um servidor mínimo, sem interface gráfica, até uma estação de trabalho completa.

::: atencao
No instalador do Debian há uma pergunta que muda o comportamento do sistema: a definição de senha para o usuário root. Se você definir essa senha, a conta de administrador fica ativa e o seu usuário comum não recebe permissão para usar o `sudo`. Se deixar a senha de root em branco, a conta root fica bloqueada e o usuário criado na instalação passa a administrar o sistema com `sudo`, como ocorre no Ubuntu. Muitos iniciantes definem a senha de root sem saber disso e depois estranham a mensagem de que seu usuário não pode executar o `sudo`. As duas formas são válidas; o importante é escolher sabendo a consequência. Usuários, root e `sudo` são estudados no Módulo 6.
:::

### Para quem o Debian é indicado

O Debian estável é escolha natural para servidores, para máquinas que precisam funcionar por anos com o mínimo de intervenção e para quem valoriza um sistema enxuto, sem acréscimos comerciais. É também excelente escola: por não esconder as engrenagens, obriga a entender o que se está fazendo. [@!nemeth2018] incluem o Debian entre as distribuições de referência de seu manual de administração justamente pela solidez e pela ampla adoção em servidores.

Para o usuário doméstico iniciante, o Debian de hoje é bem mais acessível do que sua fama sugere, sobretudo depois da inclusão dos *firmwares* nas imagens. Ainda assim, ele supõe um pouco mais de autonomia: há mais perguntas na instalação, menos assistentes gráficos e programas em versões mais antigas. Quem precisa de hardware muito recente funcionando, ou das últimas versões de aplicativos, talvez se sinta melhor atendido pelo Ubuntu ou por uma de suas derivadas.

## Ubuntu: origem, Canonical e cadência de versões

### Uma distribuição com proposta de facilidade

O Ubuntu foi lançado em outubro de 2004 pela Canonical, empresa fundada pelo empreendedor sul-africano Mark Shuttleworth. A palavra *ubuntu* vem de línguas do sul da África e expressa a ideia de humanidade compartilhada, algo como "sou o que sou por causa do que todos somos". A proposta era pegar a base técnica do Debian e resolver os dois pontos que mais afastavam o público comum naquela época: a instalação trabalhosa e o intervalo longo e imprevisível entre versões [@negus2020].

A receita adotada foi simples de enunciar. A cada ciclo, a equipe do Ubuntu parte dos pacotes dos ramos de desenvolvimento do Debian, seleciona um conjunto, acrescenta suas próprias modificações, testa e publica em data marcada. O instalador faz poucas perguntas; um único ambiente gráfico vem configurado por padrão; *drivers* e *codecs* proprietários podem ser instalados com poucos cliques. O sistema é gratuito, e a empresa obtém receita com serviços para organizações: suporte, gerenciamento de máquinas, soluções de nuvem.

O resultado foi uma distribuição que se popularizou muito rapidamente e que levou o Linux a pessoas que jamais o instalariam de outra forma. Hoje o Ubuntu é presença forte em computadores pessoais, em servidores e, de modo especial, em provedores de nuvem, onde costuma estar entre as primeiras opções de sistema ao se criar uma máquina virtual.

### Números de versão e codinomes

O Ubuntu numera suas versões pelo ano e pelo mês de lançamento. A versão 26.04 foi lançada em abril de 2026; a 25.10, em outubro de 2025. A convenção é útil: basta olhar o número para saber a idade da versão. Cada versão recebe também um codinome formado por um adjetivo e um nome de animal com a mesma inicial, em inglês, seguindo a ordem alfabética de uma versão para a seguinte. A 24.04 chama-se Noble Numbat, e a 26.04, Resolute Raccoon [@m2_ubuntu_2604]. Nos arquivos de configuração aparece apenas a primeira palavra, em minúsculas: `noble`, `resolute`.

Para consultar a versão em uma máquina com Ubuntu, além do arquivo `/etc/os-release` que você já conhece, existe um comando dedicado:

```
$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 26.04 LTS
Release:        26.04
Codename:       resolute
```

A primeira linha é apenas um aviso que pode ser ignorado. As demais informam o distribuidor, a descrição completa — note a sigla LTS —, o número da versão e o codinome. O mesmo comando existe no Debian e em derivadas.

### LTS e versões intermediárias

A cadência do Ubuntu é a característica que mais o distingue do Debian. Uma nova versão é publicada a cada seis meses, em abril e em outubro. A cada dois anos, a versão de abril dos anos pares é uma versão **LTS**, de suporte de longo prazo. As versões LTS recebem cinco anos de manutenção padrão, com correções de segurança e de falhas. As demais, chamadas **versões intermediárias** (*interim releases*), recebem apenas nove meses de manutenção [@ubuntu_ciclo].

A consequência prática é direta. Quem instala uma versão intermediária assume o compromisso de migrar para a versão seguinte em poucos meses; se não o fizer, ficará sem correções. Quem instala uma LTS pode permanecer nela por anos e migrar diretamente para a LTS seguinte, quando julgar conveniente. As versões intermediárias são, na prática, etapas de preparação da próxima LTS, úteis para quem quer novidades ou tem hardware muito recente.

A figura a seguir situa no tempo os marcos das duas distribuições mencionados até aqui.

::: figura tipo=linha_tempo | titulo=Marcos do Debian e do Ubuntu
1993 | Ian Murdock anuncia o Projeto Debian
1997 | Publicação do Contrato Social Debian e das diretrizes de software livre
2004 | Canonical lança a primeira versão do Ubuntu
2006 | Primeira versão LTS do Ubuntu
2022 | Debian decide incluir firmwares não livres nas imagens oficiais
2023 | Debian 12 bookworm, primeiro com o componente non-free-firmware
2025 | Debian 13 trixie torna-se a versão estável
2026 | Ubuntu 26.04 LTS é publicado em abril
:::

::: exemplo Qual versão do Ubuntu instalar
O professor Anselmo vai instalar o Ubuntu no computador da secretaria de uma escola estadual, em novembro. Na página de download ele encontra duas opções: a versão LTS, lançada em abril, e uma versão intermediária, lançada em outubro, com número maior. A tentação é escolher o número maior, por parecer "a mais nova".

O raciocínio correto considera o prazo de manutenção. A versão intermediária de outubro será mantida por nove meses, ou seja, até julho do ano seguinte; antes disso, alguém terá de atualizar a máquina para a versão seguinte, e depois para a outra. A versão LTS de abril será mantida por cinco anos a contar do lançamento. Para uma máquina de secretaria, que precisa funcionar sem sobressaltos e não tem técnico de plantão, a LTS é a escolha adequada. A versão intermediária faria sentido apenas se o computador tivesse algum componente tão novo que só funcionasse com o kernel mais recente.
:::

### Atualizações do kernel nas versões LTS

Uma dificuldade das versões de longo prazo é o hardware lançado depois delas. O Ubuntu trata o problema de duas maneiras. Periodicamente publica atualizações pontuais da LTS, com números como 26.04.1 e 26.04.2, que reúnem as correções acumuladas em novas imagens de instalação. E, durante os primeiros anos do ciclo, oferece para a LTS versões mais novas do kernel e dos componentes gráficos, vindas das versões intermediárias, em um mecanismo de habilitação de hardware descrito na documentação [@ubuntu_docs]. Assim, quem instala a LTS dois anos depois do lançamento não fica preso ao kernel do dia do lançamento.

## Componentes, sabores, edições e serviços do Ubuntu

### Os componentes do repositório

O repositório do Ubuntu também é dividido em quatro componentes, mas com critérios diferentes dos do Debian. No Ubuntu, os critérios são dois ao mesmo tempo: se o software é livre e quem se responsabiliza por mantê-lo.

- **main**: software livre mantido e suportado pela Canonical.
- **restricted**: software proprietário necessário ao funcionamento de dispositivos, como certos *drivers*, mantido com apoio da Canonical dentro do que os fabricantes permitem.
- **universe**: software livre mantido pela comunidade. É, de longe, o maior componente, e nele está a maior parte dos programas herdados do Debian.
- **multiverse**: software com restrições de licença ou de uso, mantido pela comunidade.

A diferença em relação ao Debian tem efeito sobre a segurança. No Debian, a equipe de segurança cuida de todo o componente main, que é enorme. No Ubuntu, a manutenção padrão garantida pela empresa cobre o main e o restricted; os pacotes de universe e multiverse dependem de voluntários, e a cobertura de segurança ampliada para eles faz parte de um serviço à parte, o Ubuntu Pro, comentado mais adiante.

Em um Ubuntu recente, o arquivo que define os repositórios pode ser examinado do mesmo modo que fizemos no Debian:

```
$ grep -E '^(Suites|Components)' /etc/apt/sources.list.d/ubuntu.sources
Suites: resolute resolute-updates resolute-backports
Components: main restricted universe multiverse
Suites: resolute-security
Components: main restricted universe multiverse
```

Note o codinome `resolute` no lugar do `trixie` e os quatro componentes habilitados por padrão. O quadro a seguir coloca os componentes das duas distribuições lado a lado.

::: quadro titulo=Correspondência aproximada entre componentes do Debian e do Ubuntu
| Critério | Debian | Ubuntu |
|---|---|---|
| Livre, mantido pelo núcleo do projeto | main | main |
| Livre, mantido pela comunidade | main | universe |
| Livre com dependência não livre | contrib | multiverse |
| Não livre para dispositivos | non-free-firmware | restricted |
| Não livre em geral | non-free | multiverse |
:::

A correspondência é aproximada porque os critérios não são os mesmos. O que importa guardar é a pergunta a fazer diante de um pacote: em que componente ele está? A resposta diz se ele é livre e quem responde pelas correções.

### Sabores oficiais

O Ubuntu padrão usa o ambiente gráfico GNOME, com ajustes próprios. Para quem prefere outro ambiente, existem os **sabores oficiais** (*flavours*): distribuições reconhecidas pelo projeto, que usam os mesmos repositórios e o mesmo calendário, mas trazem outro ambiente gráfico e outra seleção de programas. Entre os sabores publicados com a versão 26.04 estão o Kubuntu, com KDE Plasma; o Xubuntu, com Xfce; o Lubuntu, com LXQt; o Ubuntu Budgie; o Ubuntu Cinnamon; o Ubuntu Unity; o Ubuntu Studio, voltado à produção de áudio, vídeo e imagem; o Edubuntu, voltado à educação; e o Ubuntu Kylin, voltado ao público chinês.

Dois cuidados ao lidar com sabores. Primeiro, a lista não é fixa: a cada ciclo, um sabor pode deixar de participar ou voltar, conforme a disponibilidade da equipe de voluntários que o mantém; confira sempre a lista vigente nas notas de lançamento. Segundo, o prazo de manutenção dos sabores em uma versão LTS é menor do que o do Ubuntu padrão: três anos, contra cinco. Como a base é a mesma, a máquina continua recebendo as correções dos pacotes comuns, mas os pacotes específicos do sabor deixam de ter garantia depois desse prazo.

Do ponto de vista técnico, um sabor não é "outro sistema". Quem instala o Ubuntu padrão pode instalar depois o ambiente do Kubuntu pelos repositórios, e vice-versa. O sabor apenas entrega o conjunto já montado e testado. A escolha entre ambientes gráficos será tema do Módulo 4.

### Ubuntu Desktop, Server e outras edições

Além dos sabores, a Canonical publica **edições** do Ubuntu para finalidades diferentes. O **Ubuntu Desktop** é a edição para computadores pessoais, com ambiente gráfico e aplicativos de uso geral. O **Ubuntu Server** é a edição para servidores: não tem ambiente gráfico, usa um instalador em modo texto e vem preparado para ser administrado por linha de comando e a distância. Existem ainda imagens próprias para provedores de nuvem, uma edição mínima para dispositivos embarcados, chamada Ubuntu Core, e uma edição para ser executada dentro do Windows.

É comum o iniciante pensar que Desktop e Server são sistemas distintos. Não são: usam os mesmos repositórios e o mesmo kernel de base. A diferença está no que vem instalado e configurado por padrão. Um Ubuntu Server pode receber um ambiente gráfico, e um Ubuntu Desktop pode ser transformado em servidor de arquivos. A edição Server apenas parte do mínimo, o que é o desejável em um servidor: quanto menos programas instalados, menos coisas para atualizar e menor a superfície exposta a falhas.

A figura a seguir organiza a "família interna" do Ubuntu.

::: figura tipo=arvore | titulo=Edições e sabores oficiais do Ubuntu
Ubuntu
  Edições da Canonical
    Ubuntu Desktop  # GNOME
    Ubuntu Server  # sem ambiente gráfico
    Ubuntu Core  # embarcados
    Imagens de nuvem
  Sabores oficiais
    Kubuntu  # KDE Plasma
    Xubuntu  # Xfce
    Lubuntu  # LXQt
    Ubuntu Budgie
    Ubuntu Cinnamon
    Ubuntu Studio  # multimídia
    Edubuntu  # educação
:::

### Snap

O Ubuntu é o principal promotor de um formato de pacote chamado **Snap**, desenvolvido pela Canonical. Um pacote Snap traz o programa junto com as bibliotecas de que ele precisa, é executado com certo isolamento em relação ao resto do sistema e se atualiza automaticamente a partir de uma loja central [@snap_docs]. A ideia é permitir que o desenvolvedor de um programa publique uma única vez e alcance várias distribuições, e que o usuário receba versões novas de aplicativos mesmo estando em uma versão LTS.

No Ubuntu atual, alguns programas importantes, como o navegador Firefox, são entregues nesse formato por padrão. O formato tem defensores e críticos, e você vai encontrar opiniões fortes a respeito. Para esta aula, basta saber que ele existe, que convive com os pacotes `.deb` tradicionais e que é uma das diferenças visíveis entre o Ubuntu e o Debian. O funcionamento do Snap, seus comandos e a comparação com outros formatos são conteúdo do Módulo 7.

### Ubuntu Pro

**Ubuntu Pro** é o nome do serviço de assinatura da Canonical. Ele estende a cobertura de segurança de uma versão LTS de cinco para dez anos e amplia essa cobertura para os pacotes do componente universe, além de incluir recursos voltados a empresas. Segundo a página oficial do serviço, a assinatura é gratuita para uso pessoal em até cinco máquinas, e paga para uso comercial em maior escala [@m2_ubuntu_pro]. Condições comerciais mudam com o tempo; antes de contar com o serviço, leia a página oficial.

Para o estudante, o que interessa é entender o lugar do serviço no ciclo de vida: quando se diz que uma LTS tem cinco anos de manutenção, fala-se da manutenção padrão; o prazo maior depende da adesão ao serviço. Em um Ubuntu recente, o próprio sistema informa a situação da máquina:

```
$ pro status
SERVICE          ENTITLED  STATUS    DESCRIPTION
esm-apps         no        disabled  Expanded Security Maintenance for Apps
esm-infra        no        disabled  Expanded Security Maintenance for Infra
This machine is not attached to an Ubuntu Pro subscription.
```

A saída, aqui abreviada, mostra que a máquina não está vinculada a uma assinatura e que os serviços de manutenção estendida estão desativados. Isso não é um erro nem significa que o sistema esteja desprotegido: dentro do prazo padrão, as correções dos componentes main e restricted chegam normalmente.

::: saiba Mensagens sobre o Ubuntu Pro no terminal
Ao atualizar um Ubuntu pela linha de comando, é comum aparecer um aviso informando que há atualizações adicionais disponíveis por meio do Ubuntu Pro. Muitos iniciantes interpretam o aviso como falha na atualização. Não é: trata-se apenas de um informe sobre pacotes do componente universe cuja correção é distribuída pelo serviço. As atualizações padrão foram aplicadas normalmente.
:::

## Distribuições derivadas do Ubuntu e do Debian

### Linux Mint

A derivada do Ubuntu mais conhecida entre usuários domésticos é o **Linux Mint**. O projeto declara como propósito produzir um sistema moderno, elegante e confortável, ao mesmo tempo poderoso e fácil de usar [@m2_mint]. A edição principal é construída sobre as versões LTS do Ubuntu e oferecida com três ambientes gráficos: Cinnamon, desenvolvido pelo próprio projeto, MATE e Xfce. O Cinnamon tem organização semelhante à do Windows tradicional — painel na parte inferior, menu no canto esquerdo, área de notificação à direita —, o que reduz o estranhamento de quem está migrando.

O Mint acrescenta ferramentas próprias, como um gerenciador de atualizações que classifica e explica as atualizações disponíveis, e toma decisões diferentes das do Ubuntu em alguns pontos; por exemplo, não adota o formato Snap por padrão. O projeto mantém ainda uma edição alternativa baseada diretamente no Debian, conhecida pela sigla LMDE, cuja função declarada é garantir que o Mint possa continuar existindo caso o Ubuntu deixe de ser uma base adequada. É um bom exemplo do que vimos na Aula 1 sobre derivadas: o Mint depende do Ubuntu para a maior parte dos pacotes, concentra seu esforço no que lhe é próprio e mantém um plano alternativo.

### Outras derivadas e o cuidado ao escolhê-las

Há muitas outras distribuições construídas sobre o Ubuntu ou diretamente sobre o Debian, com propostas variadas: interfaces inspiradas em outros sistemas, foco em computadores fabricados por uma empresa específica, foco em máquinas antigas, em jogos, em educação. Algumas das especializadas — Kali Linux, Tails, Raspberry Pi OS — serão vistas na Aula 4.

Ao considerar uma derivada, aplique as perguntas da aula passada: de onde vêm as atualizações de segurança? Em que versão da distribuição-mãe ela se baseia, e essa versão ainda é mantida? Quantas pessoas cuidam dos pacotes exclusivos? Há calendário público de versões? Uma derivada baseada em uma LTS do Ubuntu herda o prazo de manutenção dos pacotes do Ubuntu, mas os pacotes que ela acrescenta dependem da própria equipe. Derivadas pequenas podem ser excelentes, e podem também ser abandonadas sem aviso; por isso, em máquinas de terceiros, prefira projetos com histórico e organização conhecidos.

::: exemplo Descobrindo a base de uma derivada
Maria recebeu um notebook com Linux Mint e quer saber em qual versão do Ubuntu ele se baseia, para conferir o prazo de manutenção. O arquivo de identificação responde:

```
$ grep -E '^(NAME|ID_LIKE|UBUNTU_CODENAME)=' /etc/os-release
NAME="Linux Mint"
ID_LIKE="ubuntu debian"
UBUNTU_CODENAME=noble
```

O campo `ID_LIKE` confirma o parentesco com Ubuntu e Debian. O campo `UBUNTU_CODENAME` informa o codinome da versão do Ubuntu usada como base: noble, isto é, a 24.04 LTS. Com isso, Maria sabe que os tutoriais escritos para o Ubuntu 24.04 se aplicam, em grande parte, à sua máquina, e pode conferir na página de ciclo de versões do Ubuntu até quando os pacotes de base recebem correções.
:::

## Debian ou Ubuntu: comparação e critérios de escolha

### Semelhanças

Antes das diferenças, vale reforçar o que as duas têm em comum, porque é isso que torna possível estudá-las juntas. Ambas usam pacotes `.deb` e o gerenciador APT, com os mesmos comandos [@debian_apt]. Ambas usam o systemd. A estrutura de diretórios, os arquivos de configuração e a maior parte dos nomes de pacotes coincidem. A documentação de uma serve muito frequentemente para a outra. Um administrador que domina uma delas trabalha na outra sem dificuldade.

### Diferenças

As diferenças estão resumidas no quadro a seguir e comentadas na sequência.

::: quadro titulo=Comparação entre Debian e Ubuntu
| Aspecto | Debian | Ubuntu |
|---|---|---|
| Quem mantém | Comunidade de voluntários | Canonical, com a comunidade |
| Calendário | Sem data fixa, cerca de 2 anos | Semestral, LTS a cada 2 anos |
| Manutenção | Cerca de 5 anos no total | 5 anos na LTS, 9 meses nas demais |
| Versões dos programas | Mais conservadoras | Mais recentes |
| Administração inicial | `sudo` ou root, à escolha | `sudo`, com root bloqueado |
:::

**Calendário e previsibilidade.** O Ubuntu permite planejar com anos de antecedência, porque as datas são conhecidas. O Debian permite planejar de outro modo: sabe-se que a versão estável não mudará e que haverá uma longa sobreposição entre versões, mas não se sabe o dia exato em que sairá a próxima.

**Idade dos programas.** Em uma mesma data, o Ubuntu LTS mais recente e o Debian estável mais recente podem trazer versões diferentes dos mesmos programas, conforme o momento em que cada um foi congelado. As versões intermediárias do Ubuntu são sempre mais novas do que o Debian estável.

**Hardware recente.** O mecanismo de atualização do kernel nas versões LTS e a facilidade para instalar *drivers* proprietários dão vantagem ao Ubuntu em máquinas muito novas. No Debian, a alternativa para kernel mais recente é o repositório de *backports*.

**O que vem por padrão.** O Ubuntu Desktop entrega um conjunto fechado e uniforme; o Debian pergunta o que você quer. O Ubuntu inclui o Snap e serviços da Canonical; o Debian não inclui nada que dependa de uma empresa.

**Software proprietário.** No Debian, com exceção dos *firmwares*, o que não é livre precisa ser habilitado de forma explícita. No Ubuntu, os quatro componentes vêm habilitados e há um assistente para *drivers* adicionais.

**Suporte comercial.** O Ubuntu tem um fornecedor único que vende suporte e extensão de manutenção. Para o Debian, o suporte comercial é prestado por empresas e profissionais independentes.

A figura a seguir sintetiza a comparação em forma visual.

::: figura tipo=comparativo | titulo=Perfis do Debian e do Ubuntu
Debian estável | Projeto comunitário independente; Versão sai quando está pronta; Sistema enxuto e configurável; Forte em servidores; Exige um pouco mais de autonomia
Ubuntu LTS | Mantido por empresa com comunidade; Calendário fixo e previsível; Pronto para uso após instalar; Forte em desktops e nuvem; Serviços comerciais opcionais
:::

### Quando escolher cada um

Não existe resposta única, mas alguns critérios ajudam.

Prefira o **Ubuntu LTS**, ou uma derivada bem estabelecida dele, quando se tratar do primeiro contato com Linux em um computador pessoal; quando o hardware for recente; quando o usuário final quiser tudo funcionando logo após a instalação; quando o fornecedor de um programa ou o provedor de nuvem indicar o Ubuntu como plataforma homologada; ou quando a organização precisar de um contrato de suporte com o fabricante do sistema.

Prefira o **Debian estável** quando a máquina for um servidor que deve permanecer igual por anos; quando a organização tiver como política usar apenas software livre e quiser controlar com precisão as exceções; quando você quiser um sistema mínimo para construir em cima; quando a independência em relação a fornecedores for um valor; ou quando o objetivo for aprender administração entendendo cada escolha.

Em muitos cenários, as duas atendem bem, e a decisão acaba dependendo de fatores humanos: qual delas a pessoa que vai dar manutenção conhece melhor, para qual delas há mais material em português para aquele uso, qual é adotada pela escola ou empresa. [@!hertzog2022] lembram que uma distribuição é também a comunidade à sua volta; escolher uma distribuição é escolher a quem você vai pedir ajuda.

::: exemplo Dois cenários, duas escolhas
Um escritório de contabilidade em Campina Grande vai trocar o sistema de quatro estações de trabalho. As funcionárias usam navegador, planilhas e um sistema contábil acessado pela web. As máquinas foram compradas no ano passado. O técnico que atende o escritório aparece uma vez por mês. Aqui pesam o hardware recente, a necessidade de que tudo funcione de imediato e a familiaridade das usuárias com interfaces tradicionais. Uma versão LTS do Ubuntu, ou uma derivada como o Linux Mint, é escolha defensável.

Uma organização não governamental de Belém precisa de um servidor de arquivos e de cópias de segurança em uma máquina doada, que ficará ligada em uma sala, sem monitor. O voluntário responsável tem experiência com linha de comando e quer mexer na máquina o mínimo possível. Aqui pesam a longevidade, o sistema mínimo e a ausência de interface gráfica. O Debian estável atende com folga; o Ubuntu Server LTS também atenderia, e a decisão pode considerar qual dos dois o voluntário conhece melhor.
:::

## Atividades de aprendizagem

### Atividade prática

**Objetivo**: explorar as páginas oficiais do Debian e do Ubuntu até conseguir localizar, sem ajuda, as informações necessárias para planejar uma instalação, e produzir um quadro comparativo próprio. Tempo estimado: 1 hora e 30 minutos. Use o documento iniciado na atividade da Aula 1.

1. No site oficial do Debian, localize o texto do Contrato Social. Leia os cinco itens e as diretrizes de software livre. Escreva, com suas palavras, uma frase resumindo cada item do contrato.
2. Ainda no site do Debian, localize a página de versões. Anote: o número e o codinome da versão estável; o codinome da versão de teste; a data de lançamento da versão estável; e o que a página informa sobre a versão estável anterior.
3. Vá à página de download do Debian e identifique os tipos de imagem oferecidos. Para cada tipo que encontrar, registre em uma linha para que situação ele é indicado.
4. No site oficial do Ubuntu, localize a página de ciclo de versões. Anote: qual é a LTS vigente e até quando vai sua manutenção padrão; qual é a versão intermediária vigente, se houver, e até quando ela é mantida.
5. Localize, a partir do site do Ubuntu, a lista de sabores oficiais. Escolha dois sabores, visite o site de cada um e anote o ambiente gráfico utilizado e o público a que se destina.
6. Localize a página oficial do Ubuntu Pro e registre, com a data da consulta, o que ela informa sobre uso pessoal e sobre o prazo total de cobertura.
7. Monte um quadro com duas colunas, Debian e Ubuntu, e pelo menos oito linhas de comparação preenchidas com as informações que você mesmo coletou: organização responsável, calendário, prazo de manutenção, componentes do repositório, ambiente gráfico padrão, política para software não livre, tipos de imagem e canais de suporte.
8. Etapa opcional, para quem tem acesso a uma máquina com Debian, Ubuntu ou derivada: execute `lsb_release -a` e o comando `grep` mostrado nesta aula para listar ramos e componentes habilitados. Copie as saídas e explique cada linha.
9. Conclua com um parágrafo: considerando o seu computador e o uso que você pretende fazer durante o curso, qual das duas você instalaria e por quê?

Critério de autoavaliação: você deve ser capaz de refazer os passos 2 e 4 em menos de cinco minutos, daqui a um ano, para descobrir as versões vigentes naquele momento.

### Exercícios de fixação

**Questão 1.** Resuma os cinco compromissos do Contrato Social Debian e explique como o último deles se relaciona com a existência dos componentes contrib, non-free e non-free-firmware.

**Questão 2.** No Debian, o ramo que recebe automaticamente os pacotes vindos do ramo de entrada, depois de alguns dias sem falhas graves, e que serve de preparação para a próxima versão publicada, é o:
a) estável.
b) estável antigo.
c) de teste.
d) instável.
e) de *backports*.

**Questão 3.** Explique a diferença entre configurar os repositórios de um Debian usando o codinome da versão e usando o nome do ramo `stable`. Qual forma é recomendada e por quê?

**Questão 4.** Sobre a cadência do Ubuntu, assinale a alternativa correta.
a) Todas as versões recebem cinco anos de manutenção padrão.
b) As versões LTS são publicadas a cada seis meses.
c) As versões intermediárias recebem nove meses de manutenção.
d) As versões intermediárias são publicadas a cada dois anos.
e) O número da versão indica a quantidade de versões já lançadas.

**Questão 5.** Um pacote está no componente universe do Ubuntu. O que isso informa sobre a licença do programa e sobre quem o mantém?

**Questão 6.** Diferencie sabor oficial, edição e distribuição derivada, usando como exemplos o Kubuntu, o Ubuntu Server e o Linux Mint.

**Questão 7.** Um iniciante instalou o Debian, definiu uma senha para o root durante a instalação e agora recebe uma mensagem de erro ao tentar usar o `sudo` com seu usuário. Explique o que aconteceu.

**Questão 8.** Indique, com justificativa, qual das duas distribuições você recomendaria para: (a) um servidor de arquivos que deve funcionar por anos sem mudanças; (b) o notebook novo de uma pessoa que nunca usou Linux.

### Pesquisa complementar orientada

1. No site oficial do Debian, leia a página "Sobre o Debian" e o Contrato Social. Produza um texto de quinze a vinte linhas respondendo: de que maneira os compromissos do contrato aparecem em características concretas da distribuição, como a divisão do repositório em componentes e o sistema público de relato de falhas?
2. Na documentação oficial do Ubuntu e na página de ciclo de versões, levante as datas de lançamento e de fim de manutenção padrão das três últimas versões LTS. Produza uma tabela com essas datas e uma frase explicando o padrão que você observou.
3. No manual The Debian Administrator's Handbook, disponível gratuitamente no site indicado nas referências, leia o capítulo inicial sobre o Projeto Debian. Produza um esquema ou mapa mental com os papéis existentes no projeto e o percurso de um pacote até a versão estável.

## Resumo da aula

Nesta aula você conheceu de perto as duas distribuições que servem de referência para o curso. O Debian é um projeto comunitário, sem empresa proprietária, regido por documentos públicos: o Contrato Social, que estabelece os compromissos com os usuários e com o software livre, e as diretrizes que definem o que pode fazer parte do sistema. Sua produção é organizada em três ramos — instável, teste e estável —, e os pacotes percorrem essa esteira antes de chegar à versão publicada, identificada por número e por codinome. O repositório se divide em main, contrib, non-free e non-free-firmware, separando com clareza o que é livre do que não é.

O Ubuntu é desenvolvido pela Canonical a partir do Debian, com proposta de facilidade e calendário fixo: versões semestrais, com uma versão LTS a cada dois anos, mantida por cinco anos em regime padrão, e versões intermediárias mantidas por nove meses. Seu repositório se divide em main, restricted, universe e multiverse, combinando o critério de liberdade com o de responsabilidade pela manutenção. Em torno dele existem sabores oficiais, edições para desktop, servidor, nuvem e embarcados, o formato Snap e o serviço Ubuntu Pro. Dele nasceram derivadas populares, como o Linux Mint.

Comparando as duas, vimos que compartilham o essencial — pacotes `.deb`, APT, systemd, estrutura do sistema — e divergem em governança, calendário, idade dos programas, configuração inicial e postura diante do software proprietário. A escolha depende do cenário e das pessoas envolvidas.

Pontos-chave:

- O Debian é mantido por voluntários e orientado pelo Contrato Social e pelas diretrizes de software livre.
- Pacotes entram pelo ramo instável, migram para o de teste e chegam ao estável no lançamento; em máquinas de uso real, usa-se o estável.
- Codinomes identificam versões e aparecem na configuração dos repositórios; usar o codinome evita migração involuntária.
- Componentes do Debian: main, contrib, non-free e non-free-firmware. Componentes do Ubuntu: main, restricted, universe e multiverse.
- No Ubuntu, prefira a LTS vigente para uso real; versões intermediárias duram nove meses.
- Sabores mudam o ambiente gráfico; edições mudam a finalidade; derivadas são outros projetos construídos sobre a mesma base.
- Snap e Ubuntu Pro são particularidades do Ubuntu, detalhadas no Módulo 7 e na documentação oficial.
- Debian tende a servir melhor a servidores e a quem quer controle; Ubuntu tende a servir melhor a iniciantes, hardware recente e ambientes que exigem fornecedor.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a empresa citadas não existem.

A Gráfica Rápida Aurora, em Juiz de Fora, tem oito funcionários e uma rede pequena: cinco computadores no atendimento e na criação, um computador no financeiro e um servidor antigo que guarda os arquivos dos clientes. O servidor roda uma versão de Ubuntu instalada há muitos anos por um técnico que já não atende a empresa. Ninguém sabe a senha de administrador, as atualizações nunca foram aplicadas e, numa segunda-feira, o equipamento não ligou. Os arquivos foram recuperados do disco por uma assistência técnica, e o proprietário, Seu Honório, decidiu comprar um computador novo para servir de servidor e contratar Débora, técnica autônoma, para montar tudo de novo "do jeito certo".

Débora levantou a situação. O servidor antigo usava uma versão intermediária do Ubuntu, daquelas mantidas por nove meses; estava, portanto, havia anos sem nenhuma correção. As estações de trabalho usam Windows e continuarão assim por causa de um programa de impressão que só existe para esse sistema. O novo servidor precisa apenas compartilhar pastas na rede e fazer cópia de segurança diária para um disco externo. Seu Honório quer algo que "não dê trabalho" e que qualquer técnico da cidade consiga manter se Débora não estiver disponível.

Débora considerou três alternativas. A primeira era instalar a versão intermediária mais recente do Ubuntu, por ser a de número mais alto. A segunda, o Ubuntu Server LTS vigente. A terceira, o Debian estável.

A primeira foi descartada de imediato: repetiria exatamente o erro que levou ao problema, pois exigiria migrações de versão a cada poucos meses em uma empresa sem técnico fixo. Entre as outras duas, a análise foi mais fina. A favor do Debian pesavam o sistema mínimo, a independência de fornecedor e a tradição em servidores. A favor do Ubuntu Server pesavam o calendário conhecido — Débora poderia informar ao cliente, por escrito, a data exata até a qual a versão receberia manutenção padrão —, a possibilidade de extensão de cobertura caso a migração futura atrasasse e o fato de que, naquela cidade, a maioria dos técnicos que ela conhecia tinha mais familiaridade com Ubuntu.

Ela preparou para Seu Honório uma folha com a comparação, a recomendação e três compromissos: a versão instalada e a data de fim de manutenção ficariam anotadas em uma etiqueta no próprio gabinete e em um documento entregue ao proprietário; a senha de administrador seria guardada em envelope lacrado no cofre da empresa; e as atualizações de segurança seriam configuradas para aplicação automática, com uma visita trimestral de verificação. A escolha final ficou com o Ubuntu Server LTS, com o registro de que o Debian estável teria sido igualmente adequado do ponto de vista técnico.

Questões para reflexão:

1. Qual foi o erro de origem na instalação do servidor antigo, considerando o que você estudou sobre a cadência do Ubuntu?
2. Débora reconheceu que Debian e Ubuntu Server atenderiam tecnicamente. Que fatores não técnicos decidiram a escolha? Você concorda com o peso dado a eles?
3. Por que anotar a versão e a data de fim de manutenção em local visível é uma boa prática? Que outro registro você acrescentaria?
4. Se a política da empresa fosse usar exclusivamente software livre no servidor, a recomendação mudaria? Por quê?
5. Que perguntas você faria ao proprietário, além das que Débora fez, antes de fechar a recomendação?
