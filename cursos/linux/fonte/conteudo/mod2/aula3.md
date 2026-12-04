# Fedora, CentOS e a família Red Hat

## Objetivos de aprendizagem

- Descrever o papel da Red Hat e do Red Hat Enterprise Linux no mercado corporativo e o modelo de assinatura que sustenta o produto.
- Caracterizar o Fedora quanto à missão, às edições, ao ciclo de versões e ao público a que se destina.
- Explicar a relação entre Fedora, CentOS Stream e Red Hat Enterprise Linux no processo de desenvolvimento.
- Relatar o que foi o CentOS Linux, por que foi descontinuado e quais são as datas de fim de vida de suas últimas versões.
- Identificar as distribuições compatíveis com o Red Hat Enterprise Linux e os critérios para avaliá-las.
- Situar RPM, DNF e SELinux como particularidades técnicas da família e planejar a conduta diante de um servidor CentOS legado.

## Introdução

Se a família Debian é a mais numerosa em computadores pessoais e em tutoriais para iniciantes, a família Red Hat é a que você mais provavelmente encontrará ao entrar na sala de servidores de um banco, de uma operadora de telefonia, de um tribunal ou de uma universidade. Sistemas de gestão empresarial, bancos de dados comerciais e equipamentos de grande porte costumam ser homologados por seus fabricantes para um conjunto pequeno de distribuições corporativas, e o Red Hat Enterprise Linux quase sempre está nessa lista. Quem pretende trabalhar com administração de sistemas precisa, portanto, conhecer esse território, ainda que estude e pratique em Debian ou Ubuntu.

A boa notícia é que você já tem o mapa. Na Aula 1, vimos que as famílias se distinguem principalmente pelo formato de pacote e pelo gerenciador, e que os fundamentos são comuns. Na Aula 2, vimos uma distribuição comunitária e uma derivada conduzida por empresa. Agora vamos encontrar um arranjo diferente: uma empresa que vende uma distribuição por assinatura, patrocina uma distribuição comunitária gratuita onde as novidades são testadas e mantém, entre as duas, uma etapa intermediária aberta ao público.

Há também, nesta aula, uma história que todo profissional da área deve conhecer, porque ensina muito sobre ciclo de vida e sobre dependência de fornecedor. Durante mais de quinze anos, o CentOS foi a distribuição gratuita preferida para servidores em boa parte do mundo, inclusive no Brasil: hospedagens de sites, provedores de internet, laboratórios de universidades e pequenas empresas o adotavam por ser uma reconstrução fiel do produto da Red Hat, sem custo de assinatura. Em dezembro de 2020, o projeto anunciou uma mudança de rumo que encurtou em vários anos a vida da versão então vigente. Muita gente foi pega de surpresa, e ainda hoje há servidores CentOS antigos em funcionamento, sem correções, esperando que alguém cuide deles. É bem possível que, em algum momento, esse alguém seja você.

Vamos percorrer o assunto na ordem em que ele se construiu: primeiro a empresa e seu produto, depois o Fedora, depois a relação entre as peças, a história do CentOS, as alternativas que surgiram e, por fim, as particularidades técnicas da família e um roteiro prático para lidar com um servidor legado.

## A Red Hat e o Red Hat Enterprise Linux

### Da distribuição em caixinha ao produto corporativo

A Red Hat nasceu nos Estados Unidos na primeira metade dos anos 1990, na mesma época em que surgiam Debian e Slackware. Sua distribuição, chamada Red Hat Linux, popularizou-se por trazer um instalador amigável para os padrões da época e um sistema de pacotes próprio, o RPM, que tornava simples instalar, atualizar e remover programas. Era vendida em caixas, com manuais impressos, e podia também ser baixada gratuitamente [@negus2020].

No início dos anos 2000, a empresa percebeu que seus clientes corporativos queriam algo diferente do que queriam os entusiastas. Empresas não desejavam uma versão nova a cada seis meses; desejavam um sistema que permanecesse igual por muitos anos, com correções garantidas, certificação de hardware e de programas de terceiros, e alguém para atender o telefone em caso de problema. A Red Hat então dividiu sua linha em duas. De um lado, criou o **Red Hat Enterprise Linux**, vendido por assinatura e voltado a organizações. De outro, encerrou o antigo Red Hat Linux e passou a patrocinar um projeto comunitário, o **Fedora**, de ciclo rápido e gratuito, onde as novas tecnologias seriam desenvolvidas e amadurecidas. Em 2019, a Red Hat foi adquirida pela IBM e segue operando como unidade com marca e produtos próprios.

### O que se compra em uma assinatura

Um ponto que costuma causar estranheza a quem acabou de estudar software livre: como uma empresa pode cobrar por um sistema composto de programas livres? A resposta está na diferença, discutida no Módulo 1, entre liberdade e preço. O código dos programas que compõem o produto é livre, e a empresa cumpre as obrigações das licenças. O que a assinatura dá direito é ao **serviço**: acesso aos repositórios oficiais com os pacotes compilados, testados e assinados pela empresa; correções de segurança durante todo o ciclo de vida; suporte técnico com prazos de atendimento; documentação e base de conhecimento; e a garantia de que o conjunto foi certificado para funcionar com determinados equipamentos e programas comerciais [@nemeth2018].

Para organizações que rodam sistemas críticos, esse pacote de garantias vale mais do que o preço da assinatura. Um hospital que usa um banco de dados comercial, por exemplo, precisa que o fabricante do banco de dados aceite dar suporte à instalação; e o fabricante só aceita se o sistema operacional estiver na lista homologada. É esse mecanismo, mais do que qualquer superioridade técnica, que explica a presença da família Red Hat em ambientes corporativos.

A empresa mantém, ainda, programas de acesso sem custo para finalidades específicas, como uma assinatura para desenvolvedores individuais. As condições desses programas mudam com o tempo; quem tiver interesse em praticar com o produto original deve consultar as regras vigentes no site da empresa.

### Ciclo de vida longo

A característica técnica mais marcante do produto é a duração de cada versão principal. As versões 8, 9 e 10 seguem um ciclo de dez anos, dividido em uma fase de suporte completo, com cerca de cinco anos, e uma fase de suporte de manutenção, com outros cinco, à qual pode se seguir uma fase de vida estendida mediante contratação adicional [@m2_redhat_ciclo]. Dentro de uma versão principal, a empresa publica versões secundárias — 10.0, 10.1, 10.2 e assim por diante — que acrescentam suporte a hardware e melhorias selecionadas, sem quebrar a compatibilidade.

Dez anos é muito tempo em informática. Significa que um sistema instalado hoje pode permanecer em produção, com correções, por um período em que o Ubuntu terá publicado cinco versões LTS e o Debian, outras tantas versões estáveis. O preço dessa longevidade é o conservadorismo: as versões dos programas incluídos envelhecem, e a empresa se encarrega de aplicar a elas as correções de segurança escritas para versões mais novas, prática conhecida como *backporting*.

::: saiba O que significa "el" nos nomes de pacotes e repositórios
Ao lidar com a família Red Hat, você verá com frequência as marcas `el8`, `el9` e `el10` em nomes de pacotes e de repositórios. A sigla vem de *Enterprise Linux* e indica a geração do produto para a qual o pacote foi construído. Um pacote marcado como `el9` serve para o Red Hat Enterprise Linux 9 e para as distribuições compatíveis com ele. A marca ajuda a não misturar pacotes de gerações diferentes, erro que costuma quebrar dependências.
:::

## Fedora: onde as novidades chegam primeiro

### Missão e princípios

O Fedora é um projeto comunitário patrocinado pela Red Hat, com participação aberta a qualquer pessoa. Sua documentação o apresenta como uma plataforma inovadora, construída com software livre e de código aberto, e o projeto costuma resumir seus valores em quatro palavras em inglês que começam com a letra F: liberdade, amizade, recursos e pioneirismo — *freedom*, *friends*, *features* e *first* [@fedora_docs]. A última delas é a que melhor explica o lugar do Fedora no ecossistema: ser o primeiro a adotar tecnologias novas.

Esse pioneirismo é concreto. Vários componentes que hoje são padrão em quase todas as distribuições foram adotados cedo pelo Fedora, quando ainda geravam desconfiança: o sistema de inicialização systemd e o protocolo gráfico Wayland são dois exemplos conhecidos. Quem usa Fedora convive com as versões mais recentes do kernel, do ambiente GNOME e das ferramentas de desenvolvimento, o que o torna popular entre programadores e entre pessoas que gostam de acompanhar a evolução do sistema.

Outra marca do projeto é a política de software. Assim como o Debian, o Fedora inclui em seus repositórios oficiais apenas software livre, e evita também programas sujeitos a restrições de patentes em alguns países. A consequência prática para o usuário doméstico é que certos *codecs* de áudio e vídeo e alguns *drivers* proprietários não vêm na instalação padrão e precisam ser obtidos em repositórios mantidos por terceiros, seguindo as orientações da documentação.

### Edições, spins e variantes

O Fedora é publicado em mais de um formato, e a nomenclatura merece atenção.

As **edições** são os produtos principais do projeto, cada um voltado a um uso. O Fedora Workstation, com ambiente GNOME, é a edição para computadores pessoais e a porta de entrada mais comum. O Fedora KDE Plasma Desktop oferece o mesmo sistema com o ambiente KDE Plasma e passou a ter o estatuto de edição nas versões mais recentes. O Fedora Server é voltado a servidores e traz uma interface de administração pelo navegador. Completam a lista edições para nuvem, para dispositivos de internet das coisas e para execução de contêineres.

Os ***spins*** são variações da edição de desktop com outros ambientes gráficos, como Xfce, Cinnamon, MATE e LXQt, mantidas por grupos de interesse dentro do projeto. Cumprem papel parecido com o dos sabores do Ubuntu. Há também os ***labs***, seleções de programas para áreas específicas, como ciência, robótica ou criação de jogos, e as variantes chamadas *atomic desktops*, em que o sistema de base é montado somente para leitura e atualizado como um bloco único — conceito de distribuição imutável, ao qual voltaremos na Aula 4.

O quadro a seguir organiza essas opções.

::: quadro titulo=Principais formas de distribuição do Fedora | fonte=@fedora_docs
| Tipo | Exemplos | Finalidade |
|---|---|---|
| Edição para desktop | Workstation, KDE Plasma Desktop | Computadores pessoais |
| Edição para servidor | Server | Serviços em máquinas físicas ou virtuais |
| Edições especializadas | Cloud, IoT, CoreOS | Nuvem, dispositivos e contêineres |
| *Spins* | Xfce, Cinnamon, MATE, LXQt | Outros ambientes gráficos |
| Variantes imutáveis | Silverblue, Kinoite | Base somente leitura, atualizada em bloco |
:::

### Ciclo de versões

O Fedora publica uma nova versão aproximadamente a cada seis meses, com metas de lançamento em abril e em outubro, que podem escorregar algumas semanas quando falhas impeditivas são encontradas — a versão 45, por exemplo, foi publicada no início de novembro de 2026. Cada versão é mantida até quatro semanas depois do lançamento da segunda versão seguinte. Na prática, isso resulta em cerca de treze meses de manutenção por versão [@fedora_ciclo].

A regra tem uma lógica interessante: ela permite pular uma versão. Quem está na versão 44 pode esperar o lançamento da 46 e ir diretamente para ela, pois terá ainda quatro semanas de manutenção para fazer a transição. Não é possível, porém, ficar parado: em pouco mais de um ano, qualquer instalação de Fedora precisa ser atualizada para uma versão mais nova, sob pena de ficar sem correções. A atualização entre versões é feita com o próprio gerenciador de pacotes e costuma ser tranquila, mas é um compromisso que o usuário precisa conhecer antes de escolher a distribuição.

Existe ainda um ramo de desenvolvimento permanente, chamado Rawhide, equivalente em função ao ramo instável do Debian: recebe diariamente os pacotes em preparação e não é indicado para uso cotidiano.

::: exemplo Calculando até quando vale uma versão do Fedora
Rafael instalou o Fedora 44, publicado no primeiro semestre de 2026, e quer saber até quando poderá usá-lo com segurança. A regra diz: até quatro semanas após o lançamento da segunda versão seguinte. A versão seguinte é a 45; a segunda seguinte é a 46, cuja meta de lançamento, pelo calendário semestral, é abril de 2027. Somando quatro semanas, o Fedora 44 deve ser mantido até aproximadamente maio de 2027.

O cálculo dá uma estimativa; a data exata só é conhecida quando a versão 46 for efetivamente lançada, e fica publicada na página oficial de ciclo de vida. Rafael anotou na agenda um lembrete para março de 2027: conferir a página e planejar a atualização. Esse hábito de marcar com antecedência a revisão do ciclo de vida vale para qualquer distribuição.
:::

### Para quem o Fedora é indicado

O Fedora Workstation é uma excelente distribuição para desenvolvedores, para estudantes de tecnologia que querem conviver com o que há de mais recente e para quem pretende trabalhar com a família Red Hat e deseja se familiarizar com suas ferramentas no dia a dia. A instalação é simples, e o sistema é polido.

Para o iniciante absoluto em informática, dois pontos pedem atenção: a necessidade de atualizar de versão pelo menos uma vez por ano e a ausência, na instalação padrão, de alguns componentes proprietários de multimídia. Para servidores de produção, o ciclo curto costuma ser impeditivo; ali o lugar é do produto corporativo ou de uma distribuição compatível com ele.

::: atencao
Não instale o Fedora em um servidor que deva permanecer anos sem intervenção. Com cerca de treze meses de manutenção por versão, a máquina ficará sem correções de segurança muito antes do que ficaria com uma distribuição de ciclo longo. O Fedora Server é adequado para quem tem rotina de atualização frequente e quer recursos recentes; para o servidor "instalar e esquecer" de uma pequena organização, escolha uma distribuição de longo prazo.
:::

## A esteira Fedora, CentOS Stream e RHEL

### Três etapas de um mesmo processo

As três distribuições ligadas à Red Hat não são produtos concorrentes; são etapas de uma linha de produção. Entender a ordem dessas etapas é a chave para entender toda a família.

Tudo começa nos projetos originais de cada programa — o kernel, o GNOME, o servidor web e milhares de outros. O **Fedora** reúne as versões recentes desses programas e as integra em uma distribuição de ciclo rápido. A cada alguns anos, a Red Hat toma uma versão do Fedora como ponto de partida para uma nova versão principal do seu produto corporativo e inicia um longo trabalho de seleção, estabilização e testes.

Esse trabalho acontece, em público, no **CentOS Stream**. O projeto o define como uma distribuição de entrega contínua posicionada imediatamente antes do Red Hat Enterprise Linux no fluxo de desenvolvimento [@centos_stream]. Em outras palavras, o que entra no CentOS Stream hoje é o que a empresa pretende publicar na próxima versão secundária do produto. Cada versão do CentOS Stream acompanha uma versão principal do produto corporativo e é mantida até o fim da fase de suporte completo dessa versão.

Por fim, o **Red Hat Enterprise Linux** é o resultado estabilizado, certificado e coberto pela assinatura. A figura a seguir mostra a esteira completa.

::: figura tipo=fluxo | titulo=Do projeto original ao produto corporativo na família Red Hat
Projetos originais: kernel, GNOME e demais programas publicam versões
Fedora: integra versões recentes em ciclo de cerca de seis meses
Ponto de partida: uma versão do Fedora dá origem a uma versão principal
CentOS Stream: desenvolvimento público da próxima versão secundária
RHEL: produto estabilizado, certificado e mantido por dez anos
Compatíveis: Rocky Linux, AlmaLinux e outras reconstroem o resultado
:::

### O que cada etapa oferece ao usuário

Cada etapa serve a um público. O Fedora serve a quem quer novidade e aceita mudança frequente. O CentOS Stream serve a quem quer acompanhar de perto, ou influenciar, o que virá no produto corporativo: fabricantes de hardware, desenvolvedores de programas que precisam testar com antecedência, equipes que contribuem com correções. O produto corporativo serve a quem precisa de estabilidade contratada.

Uma dúvida comum é se o CentOS Stream é "instável" ou "versão beta". A resposta exige precisão. Os pacotes que chegam a ele já passaram por testes e são candidatos a entrar no produto; não se trata de um ramo experimental como o Rawhide do Fedora. Por outro lado, ele não tem versões secundárias congeladas: recebe mudanças continuamente, um pouco antes de elas chegarem ao produto. Para um servidor de produção que precisa de compatibilidade exata com uma versão secundária específica, exigida por um fornecedor de programa, isso pode ser um problema. Para um ambiente de testes e de integração, pode ser exatamente o desejado.

A figura a seguir compara os quatro tipos de distribuição que compõem a família.

::: figura tipo=comparativo | titulo=Perfis das distribuições da família Red Hat
Fedora | Comunitária com patrocínio; Ciclo de cerca de seis meses; Manutenção de cerca de treze meses; Novidades primeiro
CentOS Stream | Etapa pública anterior ao RHEL; Fluxo contínuo por versão principal; Gratuita; Indicada para testes e integração
RHEL | Produto por assinatura; Dez anos por versão principal; Suporte e certificações; Produção corporativa
Compatíveis | Reconstruções comunitárias; Acompanham as versões do RHEL; Gratuitas; Produção sem contrato com a Red Hat
:::

## CentOS Linux: o que foi e por que acabou

### A reconstrução gratuita do produto corporativo

Como o código-fonte do produto da Red Hat é software livre, qualquer grupo pode pegá-lo, retirar as marcas registradas da empresa, compilar e distribuir o resultado. Foi o que fez, a partir de 2004, o projeto **CentOS**, sigla de *Community Enterprise Operating System*. O CentOS Linux era, para todos os efeitos práticos, o mesmo sistema do produto corporativo: mesmas versões de pacotes, mesmos comandos, mesmo ciclo de vida longo — apenas sem a assinatura, sem o suporte da empresa e sem as certificações.

A fórmula era irresistível para quem tinha conhecimento técnico e orçamento apertado. Empresas de hospedagem, provedores, universidades, órgãos públicos e pequenas empresas adotaram o CentOS em massa. Era também a plataforma natural de estudo para quem queria aprender a administrar o produto corporativo sem pagar por ele. Em 2014, a própria Red Hat passou a patrocinar o projeto, o que foi recebido como sinal de continuidade.

### A mudança de 2020

Em dezembro de 2020, o projeto anunciou que deixaria de produzir o CentOS Linux como reconstrução do produto corporativo e concentraria seus esforços no CentOS Stream. O anúncio teve duas consequências de prazos, registradas na página oficial sobre o fim de vida [@centos_eol]:

- O **CentOS Linux 8**, lançado em 2019 e do qual se esperava manutenção por cerca de dez anos, teve o fim de vida antecipado para 31 de dezembro de 2021.
- O **CentOS Linux 7** foi mantido até a data originalmente prevista e chegou ao fim de vida em 30 de junho de 2024.

A antecipação do fim da versão 8 foi o ponto mais sentido. Organizações que haviam acabado de migrar para ela, contando com quase uma década de tranquilidade, descobriram que tinham pouco mais de um ano para encontrar outra solução. O quadro a seguir reúne as datas essenciais.

::: quadro titulo=Fim de vida das últimas versões do CentOS | fonte=@centos_eol
| Distribuição | Situação | Fim de vida |
|---|---|---|
| CentOS Linux 7 | Descontinuado | 30 de junho de 2024 |
| CentOS Linux 8 | Descontinuado | 31 de dezembro de 2021 |
| CentOS Stream 9 | Em manutenção | 31 de maio de 2027 |
| CentOS Stream 10 | Em manutenção | 31 de maio de 2030 |
:::

As datas do CentOS Stream constam do site do projeto e correspondem ao fim da fase de suporte completo da versão correspondente do produto corporativo. Como toda data futura, devem ser reconferidas na fonte oficial no momento do planejamento.

### O que mudou de fato

É importante entender com exatidão o que acabou e o que continuou, porque a confusão é frequente. O nome CentOS não desapareceu. O que deixou de existir foi o **CentOS Linux**, a reconstrução que vinha *depois* do produto corporativo e o reproduzia. O que existe hoje é o **CentOS Stream**, que vem *antes* do produto no fluxo de desenvolvimento. A posição na esteira se inverteu, e com ela o tipo de garantia oferecida. Um tutorial antigo que diga "instale o CentOS no seu servidor porque ele é idêntico ao produto da Red Hat" descreve uma realidade que não existe mais.

A linha do tempo a seguir resume a trajetória da família.

::: figura tipo=linha_tempo | titulo=Marcos da família Red Hat
1993 | Fundação da Red Hat
2003 | Fim do Red Hat Linux e criação do Projeto Fedora
2004 | Surge o CentOS como reconstrução comunitária do RHEL
2014 | Red Hat passa a patrocinar o CentOS
2019 | IBM conclui a aquisição da Red Hat
2020 | Anunciado o foco no CentOS Stream
2021 | Fim de vida do CentOS Linux 8 e surgimento de Rocky Linux e AlmaLinux
2024 | Fim de vida do CentOS Linux 7
:::

::: atencao
Um servidor com CentOS Linux 7 ou 8 em funcionamento hoje está sem correções de segurança há anos. Ele continua ligando, respondendo e "funcionando normalmente", e é exatamente por isso que o risco passa despercebido. Se a máquina está acessível pela internet, deve ser tratada como prioridade: toda falha descoberta nos programas instalados desde o fim de vida permanece aberta.
:::

### Lições do episódio

O caso do CentOS é estudado porque ilustra, com um exemplo real, três ideias desta apostila. A primeira é que **gratuidade não é garantia de continuidade**: o ciclo de vida de uma distribuição depende das decisões de quem a mantém, e essas decisões podem mudar. A segunda é que **o software livre oferece uma saída** que o software proprietário não ofereceria: como o código era livre, outras organizações puderam criar substitutos em poucos meses, e os usuários tiveram para onde ir. A terceira é que **toda organização precisa saber o que roda em seus servidores e até quando**: quem mantinha inventário e acompanhava as páginas oficiais teve tempo de se planejar; quem descobriu pela mensagem de erro do gerenciador de pacotes, não.

## Alternativas compatíveis com o RHEL

### Rocky Linux e AlmaLinux

O vazio deixado pelo CentOS Linux foi ocupado rapidamente. Ainda em dezembro de 2020, um dos fundadores do CentOS original anunciou a criação do **Rocky Linux**, e a empresa responsável por uma distribuição comercial derivada da mesma base anunciou o **AlmaLinux**. As primeiras versões de ambos saíram em 2021, e os dois projetos seguem ativos, acompanhando as versões 8, 9 e 10 do produto corporativo.

O Rocky Linux é mantido por uma fundação criada para esse fim e declara como objetivo ser um sistema operacional corporativo de código aberto totalmente compatível, falha por falha, com o Red Hat Enterprise Linux [@m2_rocky]. A expressão "falha por falha" (*bug-for-bug*) significa que o projeto pretende reproduzir o comportamento do original com exatidão, inclusive nos defeitos, de modo que um programa homologado para um funcione de forma idêntica no outro.

O AlmaLinux é mantido por uma fundação sem fins lucrativos com participação da comunidade. Em 2023, depois que a Red Hat alterou a forma de publicar o código-fonte de seu produto, passando a concentrá-lo no CentOS Stream, o projeto redefiniu sua meta: em vez de cópia exata, busca compatibilidade no nível da interface binária das aplicações, isto é, garantir que os programas feitos para o produto corporativo funcionem no AlmaLinux, admitindo pequenas diferenças internas. O projeto mantém ainda uma ferramenta de migração entre versões principais e entre distribuições da família, chamada ELevate [@m2_alma_elevate].

Existem outras distribuições da mesma linhagem, mantidas por empresas para acompanhar seus próprios produtos e serviços de nuvem. Para o iniciante, basta saber que Rocky Linux e AlmaLinux são hoje as herdeiras mais diretas do papel que o CentOS Linux desempenhava.

### Como avaliar uma distribuição compatível

A experiência do CentOS ensinou a fazer perguntas antes de adotar uma reconstrução. As principais são:

- **Governança**: quem é dono da marca e da infraestrutura? Uma fundação com estatuto público oferece mais garantia de continuidade do que um projeto controlado por uma única empresa ou pessoa.
- **Rapidez das correções**: quanto tempo o projeto leva para publicar uma correção de segurança depois que ela sai no produto original? E para publicar cada nova versão secundária?
- **Grau de compatibilidade**: a meta é cópia exata ou compatibilidade binária? O fornecedor do programa que você precisa rodar reconhece a distribuição?
- **Ciclo de vida declarado**: até quando cada versão será mantida? A informação está em página oficial?
- **Ferramentas de migração**: há caminho documentado para vir de outra distribuição e para passar de uma versão principal à seguinte?
- **Suporte comercial**: existem empresas que vendem suporte para aquela distribuição, caso a organização precise?

::: exemplo Identificando uma distribuição compatível
Um técnico acessa um servidor que lhe disseram ser "Red Hat". Antes de qualquer coisa, ele confere:

```
$ grep -E '^(NAME|VERSION_ID|ID_LIKE|PLATFORM_ID)=' /etc/os-release
NAME="Rocky Linux"
VERSION_ID="10.1"
ID_LIKE="rhel centos fedora"
PLATFORM_ID="platform:el10"
```

A máquina não tem o produto da Red Hat, e sim o Rocky Linux, na versão 10.1. O campo `ID_LIKE` confirma a família, e o campo `PLATFORM_ID` informa a geração: `el10`. Na prática, a documentação do produto corporativo na versão 10 se aplica quase integralmente, e os pacotes adicionais a procurar são os construídos para `el10`. O que não se aplica é o portal de suporte da Red Hat: como não há assinatura, as dúvidas devem ser levadas aos canais do projeto Rocky Linux ou a um prestador de serviços.
:::

## RPM, DNF e SELinux: particularidades técnicas

Esta seção apenas situa três elementos que você encontrará ao usar qualquer distribuição da família. O estudo detalhado de gerenciadores de pacotes fica no Módulo 7, onde há um quadro de equivalência completo entre APT, DNF, Zypper e Pacman.

### RPM e DNF

O **RPM** é o formato de pacote criado pela Red Hat nos anos 1990 e também o nome da ferramenta de baixo nível que instala, consulta e remove pacotes individuais. Ele ocupa, na família Red Hat, o lugar que o formato `.deb` e a ferramenta `dpkg` ocupam na família Debian. Assim como o `dpkg`, o comando `rpm` não busca dependências em repositórios; ele apenas trabalha com os arquivos que recebe.

O **DNF** é o gerenciador de alto nível, que consulta os repositórios, resolve dependências e conduz instalações e atualizações. Corresponde ao APT. Substituiu uma ferramenta mais antiga, o YUM, cujo nome ainda aparece em tutoriais e é mantido como apelido para o novo comando em várias distribuições da família. A semelhança de uso com o APT é grande, como mostra o quadro a seguir.

::: quadro titulo=Equivalência básica entre as famílias Debian e Red Hat
| Tarefa | Debian e Ubuntu | Fedora, RHEL e compatíveis |
|---|---|---|
| Formato de pacote | `.deb` | `.rpm` |
| Ferramenta de baixo nível | `dpkg` | `rpm` |
| Gerenciador de alto nível | `apt` | `dnf` |
| Atualizar o sistema | `apt update` e `apt upgrade` | `dnf upgrade` |
| Controle de acesso adicional | AppArmor | SELinux |
:::

Algumas diferenças de comportamento merecem registro. No APT, atualizar a lista de pacotes e aplicar as atualizações são dois passos; no DNF, um único comando verifica os repositórios e atualiza. Os nomes de pacotes nem sempre coincidem entre as famílias: o servidor web Apache, por exemplo, chama-se `apache2` no Debian e `httpd` na família Red Hat. E os pacotes com arquivos necessários para compilar programas têm sufixos diferentes: `-dev` em uma família, `-devel` na outra.

Outro elemento característico é o repositório complementar conhecido pela sigla EPEL, mantido no âmbito do Projeto Fedora, que oferece para as distribuições corporativas e compatíveis muitos programas que não fazem parte do produto oficial. É comum que tutoriais para a família comecem pedindo a habilitação desse repositório.

::: exemplo Consultando pacotes em uma máquina da família Red Hat
Para saber se um pacote está instalado e em que versão, usa-se o `rpm` com a opção de consulta:

```
$ rpm -q bash
bash-5.2.26-6.el10.x86_64
```

A resposta traz o nome do pacote, a versão do programa, o número de revisão do empacotamento, a geração da distribuição (`el10`) e a arquitetura (`x86_64`). Compare com o que você aprendeu na Aula 1: os mesmos elementos — versão, marca da distribuição e arquitetura — aparecem nos nomes de pacotes de qualquer família, apenas em ordem e formato diferentes. Para instalar um programa, o comando segue a lógica que você já conhece, com privilégio de administrador:

```
# dnf install httpd
```

O gerenciador mostrará o pacote, suas dependências e o espaço necessário, e pedirá confirmação antes de prosseguir.
:::

### SELinux

O **SELinux**, sigla de *Security-Enhanced Linux*, é um mecanismo de controle de acesso incorporado ao kernel e ativado por padrão no Fedora, no produto corporativo e nas distribuições compatíveis. Para entendê-lo, lembre-se do modelo tradicional de permissões, que você estudará no Módulo 6: cada arquivo tem um dono, um grupo e permissões de leitura, escrita e execução. Nesse modelo, um programa em execução pode fazer tudo o que o usuário que o iniciou pode fazer.

O SELinux acrescenta uma segunda camada, independente da primeira. Cada processo e cada arquivo recebem um rótulo, e uma política central define que tipo de processo pode acessar que tipo de arquivo, e de que modo. Um servidor web, por exemplo, é autorizado a ler apenas os arquivos rotulados como conteúdo web; se uma falha no servidor for explorada por um invasor, ele continuará confinado a esse conjunto, ainda que as permissões tradicionais permitissem mais [@ward2021]. É uma aplicação do princípio de conceder a cada programa apenas o acesso estritamente necessário.

O mecanismo opera em três modos: *enforcing*, em que as regras são aplicadas e as violações são bloqueadas e registradas; *permissive*, em que as violações são apenas registradas, sem bloqueio, útil para diagnóstico; e *disabled*, desligado. Um comando informa o modo atual:

```
$ getenforce
Enforcing
```

A situação típica em que o iniciante se depara com o SELinux é esta: ele configura um serviço, confere as permissões dos arquivos, tudo parece correto, e mesmo assim o serviço recebe "permissão negada". A causa costuma ser um arquivo colocado em local não previsto pela política ou com rótulo inadequado. Na família Debian, papel semelhante é desempenhado por outro mecanismo, o AppArmor, que vem ativo no Ubuntu e funciona com perfis por programa.

::: atencao
Muitos tutoriais na internet começam com a instrução de desativar o SELinux "para evitar problemas". Não siga essa orientação em servidores reais. Desligar o mecanismo elimina uma camada importante de proteção para contornar um erro de configuração que tem solução correta: ajustar o rótulo do arquivo ou a opção da política. Para diagnosticar, use temporariamente o modo *permissive*, consulte os registros para descobrir o que foi bloqueado, corrija e volte ao modo *enforcing*.
:::

::: saiba Firewall ativo por padrão
Além do SELinux, as distribuições da família costumam vir com o firewall ativo desde a instalação, gerenciado por um serviço próprio. Por isso, depois de instalar um servidor web ou de arquivos, é normal que ele não responda a outras máquinas até que a porta correspondente seja liberada. Não é defeito: é a configuração padrão conservadora. Firewall e portas são temas do Módulo 8.
:::

A figura a seguir reúne os comandos de reconhecimento que vimos, em uma sessão típica.

::: figura tipo=terminal | titulo=Reconhecendo uma máquina da família Red Hat
[maria@servidor ~]$ cat /etc/redhat-release
Rocky Linux release 10.1 (Red Quartz)
[maria@servidor ~]$ rpm -q bash
bash-5.2.26-6.el10.x86_64
[maria@servidor ~]$ getenforce
Enforcing
[maria@servidor ~]$ systemctl is-active firewalld
active
:::

O arquivo `/etc/redhat-release` existe em todas as distribuições da família e traz, em uma linha, o nome e a versão. Note também o formato do *prompt*, entre colchetes, padrão nessa família; é apenas uma diferença de aparência do shell.

## Quando esta família faz sentido

### Cenários favoráveis

Com o que vimos, é possível indicar com clareza as situações em que escolher uma distribuição da família Red Hat é a decisão mais sensata.

- **Exigência de homologação**: o sistema de gestão, o banco de dados ou o equipamento que a organização usa só tem suporte do fabricante em distribuições corporativas específicas. Nesse caso, a escolha está praticamente feita; resta decidir entre o produto com assinatura e uma distribuição compatível, conforme o que o fabricante aceita.
- **Padrão da organização**: a empresa ou o órgão já tem dezenas de servidores na família, equipe treinada e ferramentas de automação prontas. Introduzir outra família aumentaria o custo de manutenção.
- **Necessidade de ciclo muito longo**: sistemas que precisam permanecer inalterados por muitos anos, como os que controlam equipamentos industriais ou hospitalares.
- **Formação profissional**: quem busca vagas em ambientes corporativos ou certificações voltadas a essa família deve praticar nela. Fedora, no computador pessoal, e uma distribuição compatível, em máquina virtual, formam um bom laboratório.
- **Interesse em tecnologia de ponta no desktop**: o Fedora Workstation é uma das melhores vitrines das novidades do ecossistema.

### Cenários em que outra família costuma servir melhor

Para o usuário doméstico iniciante, as distribuições da família Debian voltadas a esse público tendem a oferecer caminho mais suave e mais material em português. Para o pequeno servidor de uma organização sem exigência de homologação, Debian estável ou Ubuntu Server LTS atendem com a mesma solidez. E para máquinas antigas, as edições leves de outras famílias costumam ter mais opções, sobretudo porque as gerações mais recentes das distribuições corporativas elevaram os requisitos mínimos de processador — antes de instalar em hardware antigo, confira os requisitos na documentação oficial da versão pretendida.

::: exemplo A decisão de uma clínica
Uma clínica de diagnóstico por imagem em Goiânia vai implantar um sistema de armazenamento de exames. O fabricante do sistema entrega um documento com os requisitos: o servidor deve usar o produto corporativo da Red Hat, em versão principal específica, ou uma das distribuições compatíveis listadas. O técnico da clínica prefere Debian, que conhece melhor.

A análise profissional não é de gosto. Se o sistema for instalado em distribuição fora da lista e apresentar problema, o fabricante pode recusar o atendimento, e a clínica ficará com exames inacessíveis e sem a quem recorrer. O custo de aprender a administrar outra família é pequeno diante desse risco. A decisão correta é seguir a lista do fabricante; entre o produto com assinatura e uma compatível, pesa o orçamento e a necessidade de suporte direto da empresa desenvolvedora do sistema operacional. O técnico usa o que aprendeu sobre fundamentos comuns e sobre as particularidades da família para se adaptar.
:::

## O que fazer se você herdou um servidor CentOS antigo

Esta é uma situação concreta no mercado de trabalho: você começa a atender uma empresa e descobre, em um canto, um servidor com CentOS Linux 7 ou 8 que ninguém atualiza há anos. O roteiro a seguir organiza a conduta. Ele vale, com adaptações, para qualquer sistema em fim de vida.

### Reconhecer e documentar

O primeiro passo é saber exatamente com o que se está lidando, sem alterar nada. Identifique a distribuição e a versão; descubra quais serviços a máquina oferece, para quem, e quais dados ela guarda; verifique se há cópias de segurança e se alguém já testou restaurá-las; anote quem tem senha de administrador. Em uma máquina desse tipo, a identificação aparece assim:

```
$ cat /etc/centos-release
CentOS Linux release 7.9.2009 (Core)
```

Com essa informação e a página oficial de fim de vida, confirma-se a situação: versão 7, sem manutenção desde 30 de junho de 2024. Registre tudo por escrito. Em muitas organizações, o simples ato de documentar o que o servidor faz já é um avanço enorme.

### Reduzir a exposição

Enquanto a migração não acontece, diminua o risco. Antes de qualquer outra coisa, garanta uma cópia de segurança completa e verificada dos dados e das configurações. Depois, avalie o que pode ser feito para limitar o acesso à máquina: retirar a exposição direta à internet quando ela não for indispensável, restringir no firewall quais endereços podem se conectar, desativar serviços que ninguém usa. São medidas paliativas, coerentes com a orientação geral de segurança de reduzir a superfície de ataque e manter sistemas atualizados [@certbr]; não substituem a migração.

Tenha em mente que, após o fim de vida, os repositórios da versão são retirados dos servidores principais e movidos para um arquivo histórico. Por isso, o gerenciador de pacotes de um CentOS antigo costuma exibir erros ao tentar instalar ou atualizar qualquer coisa. Apontar a máquina para o arquivo histórico permite instalar um pacote que falte para a migração, mas não traz correção alguma posterior ao fim de vida.

### Escolher o caminho de migração

Há, essencialmente, três caminhos, comparados no quadro a seguir.

::: quadro titulo=Caminhos para sair de um CentOS Linux em fim de vida
| Caminho | Como funciona | Vantagem | Risco ou custo |
|---|---|---|---|
| Instalação nova | Instala-se sistema vigente em outra máquina e migram-se dados e serviços | Resultado limpo e documentado | Exige planejamento e janela de troca |
| Conversão no local | Ferramenta troca os pacotes pelos de uma distribuição compatível | Mantém configurações e reduz parada | Pode falhar em sistemas muito alterados |
| Manutenção estendida | Contrata-se fornecedor que ainda publica correções | Ganha-se tempo para planejar | Custo recorrente e solução temporária |
:::

A **instalação nova** é, em geral, o caminho mais seguro: monta-se um servidor com uma distribuição vigente — uma compatível da mesma família, ou outra família, se não houver exigência de homologação —, configuram-se os serviços, copiam-se os dados, testa-se e, em data combinada, faz-se a troca. O servidor antigo fica guardado por algum tempo, desligado da rede, como garantia.

A **conversão no local** usa ferramentas publicadas pelos próprios projetos para transformar uma instalação existente em outra distribuição da família e para saltar entre versões principais. A ferramenta ELevate, por exemplo, documenta o caminho que parte do CentOS 7 em direção às versões seguintes de distribuições compatíveis. É uma operação delicada, que deve ser ensaiada antes em uma cópia da máquina, nunca diretamente no servidor em produção.

A **manutenção estendida** paga é uma ponte: fornecedores comerciais continuam produzindo correções para versões em fim de vida mediante contrato. Faz sentido quando um programa essencial só funciona na versão antiga e a substituição levará meses.

A figura a seguir organiza o roteiro completo.

::: figura tipo=fluxo | titulo=Roteiro para tratar um servidor em fim de vida
Identificar: distribuição, versão, serviços, dados e responsáveis
Proteger: cópia de segurança completa e testada
Isolar: reduzir a exposição da máquina à rede
Decidir: instalação nova, conversão ou manutenção estendida
Ensaiar: testar o caminho escolhido em uma cópia
Migrar: executar em janela combinada, com plano de retorno
Registrar: anotar versão nova e data de fim de manutenção
:::

### Erros comuns nesse tipo de trabalho

Três erros se repetem. O primeiro é tentar atualizar ou converter o servidor diretamente, sem cópia de segurança e sem ensaio, e transformar um risco latente em uma parada real. O segundo é migrar para outra versão que também está perto do fim de vida, por ser a "mais parecida"; ao escolher o destino, confira o prazo de manutenção restante. O terceiro é concluir a migração e não deixar registro: daqui a alguns anos, outra pessoa encontrará o servidor novo na mesma situação do antigo. A última etapa do roteiro — anotar a versão e a data de fim de manutenção e combinar quem acompanhará esse calendário — é o que impede a repetição da história.

## Atividades de aprendizagem

### Atividade prática

**Objetivo**: elaborar, a partir de fontes oficiais, um mapa da família Red Hat e um plano resumido de migração para um servidor fictício em fim de vida. Tempo estimado: 1 hora e 30 minutos. Continue no documento das aulas anteriores.

1. No site de documentação do Fedora, localize a página que descreve o ciclo de vida das versões. Anote o número da versão vigente, o número da versão anterior ainda mantida e a regra que define até quando cada versão recebe correções.
2. No site do Fedora, visite a página de downloads e liste as edições oferecidas, com uma frase sobre a finalidade de cada uma. Liste também três *spins* e o ambiente gráfico de cada um.
3. No site do Projeto CentOS, localize a página sobre o fim de vida do CentOS Linux e a página do CentOS Stream. Transcreva as datas de fim de vida do CentOS Linux 7 e 8 e anote como o projeto descreve a posição do CentOS Stream em relação ao produto corporativo.
4. No site da Red Hat, localize a página sobre o ciclo de vida do produto corporativo. Anote a duração total do ciclo e os nomes das fases.
5. Visite os sites oficiais do Rocky Linux e do AlmaLinux. Para cada um, anote: organização responsável, versão vigente e como o projeto descreve sua compatibilidade com o produto corporativo.
6. Com as informações coletadas, desenhe, à mão ou em editor, um diagrama com as quatro peças — Fedora, CentOS Stream, produto corporativo e distribuições compatíveis — e setas indicando o sentido em que o código flui.
7. Leia o cenário: "Uma escola de idiomas tem um servidor com CentOS Linux 7 que hospeda o sistema de matrículas, acessível pela internet. Não há documentação. A última cópia de segurança conhecida tem dois anos." Escreva um plano de uma página seguindo as sete etapas do roteiro estudado, indicando para cada etapa o que você faria, em que ordem e o que precisaria perguntar à direção da escola.
8. Etapa opcional, para quem tem acesso a uma máquina da família Red Hat ou pretende criar uma em máquina virtual após o Módulo 3: execute `cat /etc/redhat-release`, `rpm -q bash` e `getenforce`, copie as saídas e explique cada uma.

Critério de autoavaliação: o plano do passo 7 deve começar pela cópia de segurança e pela documentação, e não pela atualização; e deve terminar com o registro da nova versão e de seu prazo de manutenção.

### Exercícios de fixação

**Questão 1.** Explique como uma empresa pode vender uma distribuição composta de software livre. O que, exatamente, o cliente adquire ao contratar a assinatura?

**Questão 2.** Coloque em ordem, do início ao fim do processo de desenvolvimento, as etapas: Red Hat Enterprise Linux, projetos originais dos programas, CentOS Stream, Fedora. Em seguida, indique em que ponto se situam as distribuições compatíveis.

**Questão 3.** Sobre o ciclo de versões do Fedora, assinale a alternativa correta.
a) Cada versão é mantida por cinco anos.
b) Cada versão é mantida por cerca de treze meses, até quatro semanas após o lançamento da segunda versão seguinte.
c) Não há versões numeradas; o sistema é de atualização contínua.
d) Cada versão é mantida por dez anos, em fases.
e) Apenas as versões de números pares recebem correções.

**Questão 4.** Diferencie CentOS Linux de CentOS Stream quanto à posição em relação ao produto corporativo da Red Hat. Por que um tutorial antigo que recomenda "CentOS" para servidores precisa ser lido com cuidado?

**Questão 5.** Assinale a alternativa que apresenta corretamente as datas de fim de vida do CentOS Linux.
a) Versão 7 em 31 de dezembro de 2021 e versão 8 em 30 de junho de 2024.
b) Versão 7 em 30 de junho de 2024 e versão 8 em 31 de maio de 2027.
c) Versão 7 em 31 de dezembro de 2020 e versão 8 em 31 de dezembro de 2021.
d) Versão 7 em 31 de maio de 2027 e versão 8 em 31 de maio de 2030.
e) Versão 7 em 30 de junho de 2024 e versão 8 em 31 de dezembro de 2021.

**Questão 6.** O que é o SELinux e por que desativá-lo não é a forma adequada de resolver uma mensagem de "permissão negada" em um serviço?

**Questão 7.** Relacione os termos da família Debian aos equivalentes da família Red Hat: `.deb`, `dpkg`, `apt`, AppArmor.

**Questão 8.** Você encontrou um servidor com CentOS Linux 8 em uso. Liste, na ordem, as quatro primeiras ações que tomaria e justifique por que a atualização direta não é a primeira delas.

### Pesquisa complementar orientada

1. Na página oficial "CentOS Linux EOL" e na página do CentOS Stream, leia como o projeto explica a mudança e a posição atual da distribuição. Produza um texto de quinze linhas explicando a diferença para um colega que ainda usa o termo CentOS no sentido antigo.
2. Na documentação oficial do Fedora, localize a seção sobre as variantes de desktop com base somente leitura. Produza uma lista com três diferenças, do ponto de vista do usuário, entre uma dessas variantes e o Fedora Workstation tradicional. Guarde a lista: o tema reaparece na próxima aula.
3. Nas páginas oficiais do Rocky Linux e do AlmaLinux, procure as informações sobre governança e sobre o calendário de manutenção da versão vigente. Produza um quadro comparativo com quatro linhas: organização mantenedora, meta de compatibilidade, versão vigente e fim de manutenção declarado.

## Resumo da aula

Nesta aula você conheceu a segunda grande família de distribuições, organizada em torno da Red Hat. O produto corporativo, o Red Hat Enterprise Linux, é vendido por assinatura — que dá direito a repositórios, correções, suporte e certificações — e tem ciclo de vida de dez anos por versão principal, o que explica sua presença em ambientes que exigem estabilidade contratada e homologação de fornecedores. O Fedora é a distribuição comunitária patrocinada pela empresa, de ciclo rápido, com versões aproximadamente semestrais mantidas por cerca de treze meses, publicada em edições, *spins* e variantes, e reconhecida por adotar cedo as novas tecnologias.

Vimos que Fedora, CentOS Stream e o produto corporativo formam uma esteira de desenvolvimento, e que as distribuições compatíveis, como Rocky Linux e AlmaLinux, reconstroem o resultado final. Estudamos a história do CentOS Linux, reconstrução gratuita que foi descontinuada — a versão 8 em 31 de dezembro de 2021 e a versão 7 em 30 de junho de 2024 —, e a posição atual do CentOS Stream, anterior ao produto no fluxo. Situamos RPM, DNF e SELinux como marcas técnicas da família e fechamos com um roteiro para tratar servidores em fim de vida: identificar, proteger, isolar, decidir, ensaiar, migrar e registrar.

Pontos-chave:

- Na família Red Hat, o que se vende é serviço: repositórios oficiais, correções, suporte e certificação.
- O produto corporativo tem ciclo de dez anos por versão principal; o Fedora, de cerca de treze meses por versão.
- O fluxo é: projetos originais, Fedora, CentOS Stream, produto corporativo, distribuições compatíveis.
- CentOS Linux acabou; CentOS Stream é etapa de desenvolvimento, e não reconstrução do produto.
- Rocky Linux e AlmaLinux são as principais alternativas comunitárias compatíveis; avalie governança, rapidez de correções e ciclo declarado.
- RPM e DNF correspondem a `dpkg` e APT; SELinux é camada adicional de controle de acesso e não deve ser simplesmente desativado.
- A família é indicada quando há exigência de homologação, padrão corporativo ou necessidade de ciclo muito longo.
- Diante de um sistema em fim de vida, a primeira ação é a cópia de segurança e a documentação; a última é registrar o novo prazo de manutenção.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a organização citadas não existem.

A Prefeitura de Serra Branca, município de porte médio no interior, mantém no setor de tecnologia da informação três servidores que atendem a todas as secretarias. Um deles, conhecido internamente como "o servidor do protocolo", hospeda o sistema pelo qual os cidadãos acompanham pela internet o andamento de requerimentos. Foi instalado em 2019 por uma empresa contratada, com CentOS Linux 7, e desde o fim do contrato ninguém o atualiza.

Em 2026, a servidora concursada Marília assumiu a coordenação do setor. Na primeira semana, pediu a cada técnico um inventário das máquinas sob sua responsabilidade: sistema, versão, serviços, dados armazenados e data da última cópia de segurança. A ficha do servidor do protocolo voltou com várias lacunas. O técnico Edvaldo sabia a senha de administrador e sabia reiniciar o serviço quando travava; não sabia a versão exata, nem onde ficava o banco de dados, nem se a cópia de segurança agendada pela empresa antiga ainda funcionava.

Marília e Edvaldo sentaram-se diante do terminal. O arquivo de identificação mostrou CentOS Linux 7.9. A página oficial do projeto confirmou o fim de vida em 30 de junho de 2024: a máquina estava havia mais de dois anos sem correções, exposta à internet, guardando nomes, números de documentos e endereços de milhares de cidadãos. A rotina de cópia de segurança existia, mas gravava em um disco que estava cheio havia meses.

O setor considerou três propostas. Edvaldo sugeriu executar imediatamente uma ferramenta de conversão para uma distribuição compatível, direto no servidor, num fim de semana. Um fornecedor ofereceu um contrato de manutenção estendida para a versão antiga. E Marília propôs instalar um servidor novo, em máquina virtual, com uma distribuição compatível vigente, migrar o sistema e só então desligar o antigo.

A análise ponderou riscos e prazos. A conversão direta, sem cópia de segurança válida e sem ensaio, poderia transformar um risco em desastre; se falhasse, o sistema ficaria fora do ar sem caminho de volta. O contrato de manutenção estendida resolveria as correções, mas teria custo mensal e exigiria processo de contratação que levaria meses. A instalação nova era a solução mais limpa, porém dependia de a empresa desenvolvedora do sistema de protocolo confirmar em quais distribuições ele era homologado.

Marília organizou as ações em ordem. No mesmo dia: liberar espaço, executar uma cópia de segurança completa e testar a restauração em outra máquina. Na mesma semana: restringir no firewall o acesso administrativo ao servidor, mantendo aberto apenas o necessário ao sistema; consultar por escrito a empresa desenvolvedora sobre as distribuições homologadas. No mês seguinte: montar o novo servidor, ensaiar a migração com a cópia restaurada e marcar a troca para um sábado, com aviso prévio no site da prefeitura. Como a máquina guardava dados pessoais de cidadãos, ela também comunicou a situação ao encarregado pelo tratamento de dados pessoais do município, por entender que a segurança dessas informações é dever do órgão que as trata [@brasil2018].

A ficha do novo servidor foi preenchida por completo, com a versão instalada, a data de fim de manutenção declarada pelo projeto e o nome de quem deve conferir esse calendário a cada ano.

Questões para reflexão:

1. Que informações faltavam na ficha do servidor e por que cada uma delas era necessária para decidir o que fazer?
2. Por que a proposta de conversão imediata, embora bem-intencionada, era a mais arriscada naquele momento?
3. Em que condições o contrato de manutenção estendida seria a melhor escolha, ainda que temporária?
4. Por que a consulta à empresa desenvolvedora do sistema de protocolo precisava anteceder a escolha da distribuição de destino?
5. Que práticas de gestão, além das técnicas, teriam evitado que o servidor chegasse a essa situação?
