# Outras distribuições e usos específicos

## Objetivos de aprendizagem

- Caracterizar o openSUSE em suas duas linhas, Leap e Tumbleweed, e as ferramentas que distinguem a família SUSE.
- Descrever a proposta do Arch Linux, do Slackware e do Gentoo e o perfil de usuário a que se destinam.
- Indicar critérios e opções para reaproveitar computadores antigos com distribuições e ambientes leves.
- Explicar a finalidade do Kali Linux e do Tails e os limites éticos e legais de seu uso no Brasil.
- Reconhecer distribuições voltadas a contêineres, sistemas imutáveis, educação e placas Raspberry Pi.
- Situar Android e ChromeOS como sistemas que usam o kernel Linux sem serem distribuições tradicionais.

## Introdução

As duas últimas aulas foram dedicadas às famílias que você encontrará com mais frequência: Debian e Red Hat. Se o universo Linux terminasse nelas, já haveria bastante o que estudar. Mas a mesma liberdade que permitiu o surgimento do Ubuntu e do Rocky Linux produziu um conjunto muito variado de outras distribuições, algumas de uso geral, outras criadas para um único propósito. Esta aula é um passeio guiado por esse território.

O objetivo não é que você instale todas, nem que decore suas características. É que, ao ouvir um nome — no trabalho, em uma vaga de emprego, em um vídeo, na conversa com um colega —, você saiba situá-lo: de que família é, para que serve, que tipo de usuário pressupõe e que cuidados exige. Um mecânico não precisa ter dirigido todos os modelos de carro, mas precisa reconhecer um utilitário, um carro de passeio e um veículo de competição, e saber que não se usa um no lugar do outro.

Vamos organizar o passeio por finalidade. Começamos pelas distribuições de uso geral que ficaram de fora das aulas anteriores: openSUSE, Arch, Slackware e Gentoo. Em seguida, tratamos de um tema muito presente na realidade brasileira, o reaproveitamento de computadores antigos. Depois visitamos distribuições especializadas: as de segurança e privacidade, que pedem uma conversa séria sobre ética e legislação; as pensadas para servidores, contêineres e sistemas imutáveis; as voltadas à educação e às placas Raspberry Pi. Fechamos com dois sistemas que quase todo mundo usa sem saber que têm o kernel Linux por baixo: Android e ChromeOS.

Um aviso antes de começar. Versões, prazos e até ferramentas das distribuições mudam com frequência. O que apresentamos aqui é o retrato confirmado no momento em que a apostila foi escrita, com a indicação de onde conferir. Diante de qualquer divergência entre este texto e a página oficial de um projeto, vale a página oficial.

## openSUSE: Leap e Tumbleweed

### A família SUSE

A SUSE é uma empresa de origem alemã, fundada no início dos anos 1990, contemporânea da Red Hat e com trajetória parecida: começou vendendo uma distribuição para o público geral e depois se concentrou em um produto corporativo por assinatura, o SUSE Linux Enterprise, com forte presença na Europa e em setores como indústria e varejo. Assim como a Red Hat patrocina o Fedora, a SUSE patrocina um projeto comunitário, o **openSUSE** [@negus2020].

O openSUSE se diferencia por publicar, lado a lado, duas distribuições com modelos de lançamento opostos. Isso permite ao usuário escolher o ritmo sem trocar de família, de ferramentas ou de comunidade.

### Leap: versões fixas alinhadas ao produto corporativo

O **openSUSE Leap** é a linha de versões fixas. Sua particularidade é compartilhar a base com o produto corporativo da SUSE: os pacotes centrais são os mesmos, o que dá ao Leap uma solidez de nível empresarial em uma distribuição gratuita. A versão 16.0, publicada em outubro de 2025, inaugurou uma nova geração da linha [@m2_opensuse_leap16]. Segundo as notas de lançamento, a partir dela o projeto prevê uma versão secundária por ano, e cada uma é mantida por vinte e quatro meses, com sobreposição entre versões consecutivas para dar tempo à migração.

A geração 16 trouxe também mudanças de ferramentas que merecem registro, porque contradizem muito material antigo. Durante décadas, a marca registrada da SUSE foi o **YaST**, um centro de controle que reunia em um só lugar a instalação do sistema e praticamente toda a administração: discos, rede, usuários, serviços, programas. No Leap 16, o instalador passou a ser um programa novo, chamado Agama, e a administração gráfica passou a ser feita por uma interface acessada pelo navegador, com um gerenciador gráfico de programas separado; o YaST deixou de fazer parte da instalação padrão. Se você encontrar um tutorial de openSUSE todo baseado em telas do YaST, saiba que ele descreve versões anteriores.

### Tumbleweed: atualização contínua com testes automatizados

O **openSUSE Tumbleweed** é a linha de atualização contínua, definida pelo projeto como uma versão puramente *rolling release* da distribuição [@m2_opensuse_tw]. O que o distingue de outras distribuições do mesmo modelo é o processo de publicação. As atualizações não chegam pacote a pacote, à medida que ficam prontas; são reunidas em conjuntos chamados *snapshots*, e cada conjunto só é liberado depois de passar por uma bateria de testes automatizados, em que o sistema é instalado e usado por programas que simulam um usuário. Se os testes falham, o conjunto é retido.

Há ainda uma rede de segurança do lado do usuário. O openSUSE usa por padrão, na partição do sistema, um sistema de arquivos capaz de registrar o estado do disco em instantes determinados. Antes e depois de cada atualização, o sistema guarda automaticamente um desses registros. Se uma atualização causar problema, é possível reiniciar a máquina escolhendo, no menu de inicialização, o estado anterior, e desfazer a mudança. Para uma distribuição de atualização contínua, essa possibilidade de voltar atrás reduz bastante o risco apontado na Aula 1.

A figura a seguir compara as duas linhas.

::: figura tipo=comparativo | titulo=As duas linhas do openSUSE
Leap | Versões fixas numeradas; Base comum ao produto corporativo; Versão secundária anual; Indicado para trabalho e servidores
Tumbleweed | Atualização contínua; Programas sempre recentes; Conjuntos testados antes de liberar; Indicado para desenvolvedores e entusiastas
:::

### Zypper e o formato RPM

Como vimos na Aula 1, a família SUSE usa o formato de pacote `.rpm`, o mesmo da família Red Hat, mas com gerenciador próprio, o **Zypper**. Os pacotes de uma família não devem ser instalados na outra, apesar da extensão igual: nomes, dependências e organização diferem. O uso do Zypper lembra o dos gerenciadores que você já viu:

```
# zypper refresh
# zypper install gimp
# zypper update
```

O primeiro comando atualiza as informações dos repositórios; o segundo instala um programa; o terceiro aplica atualizações. No Tumbleweed, a atualização do sistema é feita com um comando específico, `zypper dup`, que trata a passagem de um conjunto para o seguinte como uma atualização completa da distribuição. O quadro de equivalência entre gerenciadores está no Módulo 7.

::: saiba Por que o openSUSE aparece pouco em tutoriais brasileiros
O openSUSE tem comunidade grande na Europa e menor no Brasil, o que se reflete na quantidade de material em português. Isso não diz nada sobre sua qualidade técnica, que é alta. Diz respeito a um critério de escolha que estudaremos na próxima aula: a disponibilidade de documentação e de pessoas a quem perguntar no seu idioma. Para quem lê bem em inglês, a documentação oficial do projeto é completa.
:::

## Arch Linux e derivadas

### Simplicidade no sentido do Arch

O **Arch Linux** é uma distribuição independente, de atualização contínua, mantida por uma comunidade de voluntários. O projeto se apresenta como uma distribuição leve e flexível, que procura manter as coisas simples [@m2_arch]. A palavra "simples", aqui, não significa "fácil para iniciantes". Significa ausência de camadas: os programas são empacotados praticamente como seus autores os publicam, sem modificações da distribuição, e o sistema não traz assistentes que tomem decisões pelo usuário. Quem instala decide tudo — e precisa saber o que está decidindo.

A instalação tradicional ilustra essa filosofia. A imagem do Arch inicia em uma linha de comando. A partir dela, seguindo o guia oficial, o usuário particiona o disco, formata, monta as partições, instala o sistema básico, configura idioma, fuso horário e rede, instala o carregador de inicialização e, só então, escolhe se quer um ambiente gráfico e qual. A imagem inclui também um instalador guiado em modo texto, que automatiza esses passos, mas o caminho manual continua sendo o descrito como referência. Fazer essa instalação uma vez, com calma, é um dos melhores exercícios de aprendizado que existem — depois de concluir os Módulos 3, 5 e 6 desta apostila, e em uma máquina virtual.

### Pacman, repositório de usuários e a wiki

O gerenciador de pacotes do Arch é o **Pacman**, conhecido pela rapidez. Além dos repositórios oficiais, existe o **AUR**, sigla de *Arch User Repository*: um acervo mantido pelos próprios usuários, que não contém pacotes prontos, e sim receitas para construir pacotes a partir do código-fonte ou de arquivos baixados de terceiros. O AUR é um dos grandes atrativos do Arch, pois praticamente qualquer programa tem uma receita ali. É também um ponto de atenção: as receitas não passam pela revisão dos mantenedores oficiais, e cabe ao usuário ler o que cada uma faz antes de usá-la.

O outro patrimônio do projeto é a sua wiki, uma documentação colaborativa extensa e muito cuidada. Ela é tão completa que usuários de outras distribuições a consultam com frequência, já que grande parte do conteúdo — configuração de rede, de áudio, de placas de vídeo, de serviços — vale para qualquer sistema com os mesmos componentes. Guarde essa dica: quando a documentação da sua distribuição não cobrir um assunto, a wiki do Arch provavelmente cobre, e basta adaptar os comandos de instalação de pacotes.

### Derivadas com instalador gráfico

Como a instalação manual afasta muita gente, surgiram distribuições derivadas que oferecem a base do Arch com instalador gráfico, ambiente de desktop configurado e ferramentas de apoio. Algumas usam diretamente os repositórios do Arch; outras mantêm repositórios próprios e retêm as atualizações por um tempo, para testes adicionais. A diferença importa: uma derivada que usa repositórios próprios não é "Arch com instalador", e sim outra distribuição, com outro ritmo e outra equipe responsável, e nem tudo o que vale para o Arch vale para ela.

::: atencao
Distribuições de atualização contínua da família Arch exigem um hábito: atualizar o sistema inteiro com regularidade e ler os avisos publicados na página do projeto antes de fazê-lo, pois algumas atualizações pedem intervenção manual. Atualizar parcialmente — instalar um programa novo sem atualizar o restante — é causa clássica de sistema quebrado. Se você não pode dedicar essa atenção, escolha outro modelo de lançamento.
:::

::: exemplo O perfil certo para o Arch
Bruna concluiu um curso técnico, trabalha com suporte e quer se aprofundar em administração de sistemas. Já usa Ubuntu há um ano, lê bem em inglês e gosta de entender por que as coisas funcionam. Para ela, instalar o Arch em uma máquina virtual, seguindo o guia oficial passo a passo, é um projeto de estudo valioso: cada comando da instalação corresponde a um conceito — partição, sistema de arquivos, ponto de montagem, carregador de inicialização — que ela passará a dominar.

O pai de Bruna, Seu Osvaldo, usa o computador para ler notícias, acessar o banco e falar com os netos por vídeo. Para ele, a mesma distribuição seria fonte de aborrecimento: ele não tem interesse em ler avisos antes de atualizar nem em resolver conflitos de pacotes. A distribuição é a mesma; o que muda é o encontro entre a proposta do sistema e a expectativa de quem usa.
:::

## Slackware e Gentoo

### Slackware: tradição e sobriedade

O **Slackware**, criado em 1993 por Patrick Volkerding, é a distribuição mais antiga ainda mantida, e seu criador continua à frente do projeto. Não tem calendário fixo: uma versão nova sai quando é considerada pronta, e o intervalo entre versões pode ser de vários anos — a versão 15.0 foi publicada em 2022, depois de longa espera. Entre uma versão e outra, existe um ramo de desenvolvimento permanente, usado por quem quer programas mais recentes.

A filosofia do Slackware é manter o sistema o mais próximo possível do Unix tradicional e interferir o mínimo no que os autores dos programas publicam. O instalador é em modo texto. Os scripts de inicialização são arquivos simples, editáveis diretamente. E o gerenciamento de pacotes tem uma característica que surpreende quem vem de outras famílias: as ferramentas oficiais instalam, atualizam e removem pacotes, mas não resolvem dependências automaticamente. O administrador é quem deve saber de que cada programa precisa. Na prática, a instalação completa recomendada já traz tudo o que os pacotes oficiais exigem, e a questão só aparece ao acrescentar programas de fora.

O Slackware é hoje uma distribuição de nicho, com usuários fiéis que valorizam justamente a previsibilidade e a ausência de automatismos. Para o estudante, ele tem valor histórico e didático: mostra como era o Linux antes das camadas de conveniência e ajuda a entender o que essas camadas fazem.

### Gentoo: compilando sob medida

O **Gentoo** leva a ideia de controle a outro patamar. Nele, os programas não são distribuídos prontos; em regra, são compilados na própria máquina do usuário, a partir do código-fonte, por um sistema de gerenciamento chamado Portage. Antes de compilar, o usuário define um conjunto de opções que determinam que recursos cada programa terá. Quem não usa impressora pode construir o sistema inteiro sem suporte a impressão; quem só usa um ambiente gráfico pode eliminar as bibliotecas dos outros.

O resultado é um sistema feito sob medida. O custo é o tempo: compilar um navegador ou uma suíte de escritório leva de muitos minutos a horas, conforme a máquina, e a instalação inicial é um projeto de dias. O projeto oferece alguns pacotes já compilados para amenizar isso. O Gentoo interessa a quem quer entender como os programas são construídos, a quem precisa de sistemas muito específicos e a quem gosta do processo. Não é escolha para quem precisa do computador funcionando amanhã cedo.

O quadro a seguir resume as distribuições de uso geral vistas até aqui nesta aula.

::: quadro titulo=Distribuições de uso geral fora das famílias Debian e Red Hat
| Distribuição | Modelo de lançamento | Gerenciador | Perfil de usuário |
|---|---|---|---|
| openSUSE Leap | Versão fixa | Zypper | Trabalho, servidores, quem quer estabilidade |
| openSUSE Tumbleweed | Atualização contínua | Zypper | Desenvolvedores e entusiastas |
| Arch Linux | Atualização contínua | Pacman | Intermediário a avançado, gosta de configurar |
| Slackware | Versão fixa sem calendário | Ferramentas próprias | Quem valoriza o Unix tradicional |
| Gentoo | Atualização contínua | Portage | Avançado, quer compilar sob medida |
:::

## Distribuições leves e o reaproveitamento de computadores antigos

### O que torna um sistema leve

Uma das promessas mais repetidas sobre o Linux é a de dar vida nova a computadores antigos. A promessa é verdadeira, com condições, e convém entendê-las para não gerar frustração — sua ou de quem você atende.

O kernel e as ferramentas básicas consomem poucos recursos em qualquer distribuição. O que pesa é o que vem acima: o ambiente gráfico, os serviços que iniciam com o sistema e, principalmente, os aplicativos. Uma distribuição é "leve" quando faz escolhas econômicas nessas camadas: um ambiente gráfico de baixo consumo, poucos serviços em segundo plano, aplicativos enxutos. O ambiente Xfce, por exemplo, define-se como um ambiente de desktop leve, rápido e de baixo consumo de recursos, sem abrir mão de ser visualmente agradável e fácil de usar [@xfce_docs]. O LXQt segue proposta semelhante, com consumo ainda menor.

Por isso, muitas vezes não é preciso procurar uma distribuição exótica. As grandes distribuições oferecem edições com ambientes leves: o Xubuntu e o Lubuntu, sabores oficiais do Ubuntu com Xfce e LXQt [@m2_ubuntu_2604]; a edição Xfce do Linux Mint [@m2_mint]; o próprio Debian, que permite escolher um desses ambientes no instalador. Com isso, a máquina antiga recebe um sistema com repositórios grandes, correções de segurança regulares e documentação abundante. Existem também projetos independentes dedicados especificamente a hardware muito limitado, que reduzem ainda mais o consumo trocando o ambiente gráfico por gerenciadores de janelas mínimos; são úteis em casos extremos, e devem ser avaliados com as perguntas de sempre sobre quem mantém e por quanto tempo.

### Os limites reais

Três limites precisam ser ditos com honestidade.

O primeiro é o **navegador**. Hoje, grande parte do uso do computador acontece dentro do navegador, e os sites modernos consomem muita memória independentemente do sistema operacional. Uma máquina com pouca memória ficará lenta ao abrir várias abas, seja qual for a distribuição. Um sistema leve ajuda porque deixa mais memória livre para o navegador, mas não faz milagre.

O segundo é o **disco**. Em computadores antigos com disco rígido mecânico, a troca por uma unidade de estado sólido costuma trazer ganho maior do que qualquer troca de sistema. Quando houver algum orçamento, essa é quase sempre a primeira recomendação.

O terceiro é a **arquitetura de 32 bits**. Como vimos na Aula 1, as grandes distribuições vêm encerrando as edições para processadores que só operam em 32 bits; o Debian 13 já não oferece instalação nova para eles [@m2_debian_trixie]. Para essas máquinas, restam poucas distribuições, e programas importantes, como navegadores, também vêm deixando de ser publicados em 32 bits. É preciso avaliar se o esforço compensa ou se o equipamento deve ter outro destino, como servir de terminal simples ou ser encaminhado à reciclagem adequada.

O quadro a seguir ajuda a calibrar a expectativa. Ele não traz números de requisitos, que variam a cada versão e devem ser consultados na documentação oficial; traz a lógica da escolha.

::: quadro titulo=Orientação para escolher sistema em máquinas modestas
| Situação da máquina | Caminho sugerido | Observação |
|---|---|---|
| 64 bits, memória razoável, disco SSD | Edição padrão de distribuição LTS | Não precisa de edição leve |
| 64 bits, pouca memória, disco mecânico | Edição com Xfce ou LXQt | Trocar o disco, se possível |
| 64 bits, memória mínima | Ambiente mínimo e poucos aplicativos | Uso limitado a tarefas simples |
| Somente 32 bits | Projetos que ainda atendem a arquitetura | Avaliar se compensa |
:::

::: exemplo Medindo antes de decidir
Uma lan house em Feira de Santana quer reaproveitar seis computadores de 64 bits com pouca memória para oferecer acesso à internet e edição de documentos. O responsável, Jailson, testa duas opções em modo *live*, a partir de pendrives, em uma das máquinas: a edição padrão de uma distribuição popular e a edição com ambiente Xfce da mesma distribuição. Em cada teste, logo após a tela inicial carregar, ele abre o terminal e executa:

```
$ free -h
          total     usada     livre  compart.  buff/cache  disponível
Mem.:     3,7Gi     1,1Gi     1,4Gi      58Mi       1,2Gi       2,4Gi
Swap:        0B        0B        0B
```

A coluna que interessa é a última, "disponível": quanto de memória resta para abrir programas. Jailson anota o valor para cada edição e repete o teste com o navegador aberto em três abas. A edição com Xfce deixa mais memória disponível logo após a inicialização, e a diferença se mantém com o navegador aberto. Com números medidos nas próprias máquinas, e não com opiniões de fórum, ele decide. O comando `free` e a comparação de consumo entre ambientes serão estudados no Módulo 4.
:::

### Linux Mint como porta de entrada

Entre as distribuições para computadores pessoais, o Linux Mint, apresentado na Aula 2 como derivada do Ubuntu, merece ser lembrado aqui por outro motivo: seu foco em quem está chegando de outro sistema. Além da interface de organização tradicional, o projeto desenvolve um conjunto de ferramentas gráficas próprias — para atualizações, para *drivers*, para cópias do estado do sistema — pensadas para que o usuário resolva as tarefas comuns sem recorrer à linha de comando. Com três opções de ambiente gráfico, do mais completo ao mais leve, a mesma distribuição atende tanto a máquinas atuais quanto a máquinas modestas, o que simplifica a vida de quem dá suporte a parques heterogêneos, como os de escolas e associações.

## Segurança e privacidade: Kali Linux e Tails

### Kali Linux: ferramenta de trabalho de quem testa a segurança

O **Kali Linux** é uma distribuição baseada no Debian, voltada a testes de invasão e auditoria de segurança [@m2_kali]. Ela reúne, já instaladas e configuradas, centenas de ferramentas usadas por profissionais para avaliar a segurança de redes, sistemas e aplicações: programas que varrem redes em busca de serviços expostos, que testam a força de senhas, que analisam o tráfego, que procuram falhas conhecidas em sites. O profissional de segurança, contratado por uma organização, usa essas ferramentas para encontrar as fraquezas antes que um criminoso as encontre, e entrega um relatório para que sejam corrigidas.

Por aparecer em filmes, séries e vídeos como "o sistema dos hackers", o Kali atrai muitos iniciantes, e aqui cabem dois esclarecimentos. O primeiro é técnico. A própria documentação do projeto afirma que a distribuição é talhada para profissionais experientes e pressupõe familiaridade prévia com Linux. Ela não foi pensada para ser o sistema de uso diário de quem está aprendendo: as escolhas de configuração priorizam o trabalho de teste, e não o conforto ou a proteção do usuário comum. Quem instala o Kali como primeiro Linux costuma ter mais dificuldade do que teria em uma distribuição de uso geral, e não aprende mais por isso. O caminho sensato é o inverso: primeiro os fundamentos, que são o conteúdo deste curso; depois, em máquina virtual, a distribuição especializada.

O segundo esclarecimento é ético e legal, e é mais importante.

### Uso ético e legal

As ferramentas de teste de segurança são como as de um chaveiro: servem para abrir fechaduras, e o que separa o profissional do criminoso é a autorização do dono da porta. No Brasil, a Lei nº 12.737, de 2012, incluiu no Código Penal o crime de invasão de dispositivo informático, que alcança quem invade dispositivo de outra pessoa com o fim de obter, adulterar ou destruir dados sem autorização, ou de instalar vulnerabilidades para obter vantagem ilícita [@m2_lei12737]. A redação e as penas desse dispositivo foram alteradas por legislação posterior; para qualquer finalidade prática, consulte o texto atualizado no portal da legislação federal.

Em termos de conduta, as regras para quem estuda segurança são claras:

- **Só teste o que é seu ou o que você foi autorizado, por escrito, a testar.** A autorização deve vir de quem tem poder para concedê-la e deve dizer o que pode ser testado, como e quando.
- **Monte um laboratório próprio.** Máquinas virtuais em rede isolada, com sistemas instalados por você, são o ambiente correto para praticar. Existem sistemas preparados de propósito com falhas, feitos para treino.
- **Rede "aberta" não é rede autorizada.** O Wi-Fi do vizinho, da escola, do trabalho ou de um estabelecimento comercial não pode ser testado sem autorização formal, ainda que esteja mal protegido.
- **Curiosidade não é justificativa.** "Só queria ver se dava" não afasta a responsabilidade.
- **Encontrou uma falha por acaso?** Não a explore. Comunique ao responsável pelo sistema.

A Cartilha de Segurança para Internet lembra que o comportamento ético e responsável no uso da rede é parte da segurança de todos [@certbr]. Para quem pretende seguir carreira em segurança da informação, a reputação de agir dentro dos limites é o ativo mais valioso.

::: atencao
Executar ferramentas de varredura ou de teste de senhas contra redes, sites ou dispositivos de terceiros sem autorização formal pode configurar crime, além de violar regras da escola, do provedor de internet e do empregador. Não faça isso nem "para aprender". Pratique exclusivamente em laboratório próprio, isolado, com sistemas instalados por você.
:::

### Tails: anonimato e ausência de rastros

O **Tails** tem finalidade bem diferente: proteger a privacidade de quem o usa. É um sistema baseado no Debian, feito para ser iniciado a partir de um pendrive, em modo *live*, e que parte de dois princípios descritos em sua página oficial [@m2_tails]. O primeiro é a amnésia: o sistema sempre inicia do mesmo estado limpo, e tudo o que foi feito desaparece ao desligar, sem deixar vestígios no computador utilizado. O segundo é o anonimato na rede: todas as conexões com a internet passam pela rede Tor, que embaralha o caminho dos dados por vários servidores intermediários, dificultando a identificação da origem.

O público a que se destina é o de pessoas que têm razões legítimas para proteger sua identidade e suas fontes: jornalistas, pesquisadores, defensores de direitos humanos, vítimas de perseguição ou de violência doméstica que precisam buscar ajuda sem deixar rastros no computador da casa. O sistema traz ferramentas para comunicação e para guardar arquivos de forma cifrada em uma área persistente opcional do pendrive.

Convém ter expectativas corretas. O Tails não torna ninguém invisível nem protege contra descuidos do próprio usuário, como identificar-se em um site durante a sessão. A navegação pela rede Tor é mais lenta. E, como qualquer ferramenta, pode ser mal utilizada; o anonimato não torna lícito o que é ilícito. A figura a seguir contrasta as duas distribuições, que costumam ser confundidas por tratarem de "segurança".

::: figura tipo=comparativo | titulo=Kali Linux e Tails têm finalidades diferentes
Kali Linux | Testar a segurança de sistemas; Usado por profissionais autorizados; Reúne ferramentas de auditoria; Não é para uso diário
Tails | Proteger a privacidade do usuário; Inicia pelo pendrive sem deixar rastros; Conexões pela rede Tor; Uso pontual em situações sensíveis
:::

## Servidores, contêineres e sistemas imutáveis

### Alpine Linux: pequena por princípio

Na Aula 1, mencionamos que algumas distribuições trocam as ferramentas GNU e a biblioteca C tradicional por alternativas mais enxutas. O exemplo mais conhecido é o **Alpine Linux**, que se define como uma distribuição independente, não comercial e de uso geral, projetada para usuários avançados que valorizam segurança, simplicidade e eficiência no uso de recursos; é construída em torno de uma biblioteca C compacta e de um conjunto de utilitários reunidos em um único programa, tem gerenciador de pacotes próprio e usa um sistema de inicialização simples no lugar do systemd [@m2_alpine].

O resultado é um sistema básico que ocupa uma fração do espaço de uma distribuição tradicional. Essa característica o tornou muito popular em um contexto específico: os **contêineres**. Um contêiner é uma forma de empacotar um programa junto com tudo de que ele precisa para rodar — bibliotecas, arquivos, configurações — e executá-lo de modo isolado sobre o kernel do sistema hospedeiro. Cada contêiner é construído a partir de uma imagem de base, que nada mais é do que o conjunto mínimo de arquivos de uma distribuição. Quanto menor a base, mais rápido o contêiner é baixado e iniciado, e menos programas desnecessários ele carrega. Daí a popularidade do Alpine como base de imagens, ao lado de versões reduzidas do Debian e do Ubuntu.

Há uma contrapartida. Por usar uma biblioteca C diferente da habitual, o Alpine pode apresentar incompatibilidades com programas escritos pensando na biblioteca tradicional, sobretudo os distribuídos apenas em formato binário. É por isso que a documentação de muitos programas oferece imagens em mais de uma base. A diferença entre contêineres e máquinas virtuais será situada no Módulo 3.

::: exemplo O que muda ao entrar em um sistema Alpine
Uma desenvolvedora acostumada ao Ubuntu abre um terminal dentro de um contêiner baseado em Alpine e estranha três coisas. Ao digitar `apt install`, recebe a resposta de que o comando não existe; ali o gerenciador é outro, e o pedido equivalente é:

```
# apk add nano
```

Ao tentar usar o `systemctl`, descobre que também não existe, pois o sistema de inicialização é diferente. E percebe que o shell padrão não é o Bash, e sim um shell mais simples, de modo que alguns recursos de seus scripts não funcionam. Nenhum dos três pontos é defeito: são as escolhas que tornam a distribuição pequena. O arquivo `/etc/os-release`, que você já conhece, é o primeiro lugar a consultar para saber em que base se está: ali o campo de identificação traz `alpine`.
:::

### Distribuições imutáveis

Nos últimos anos ganhou força um modelo diferente de organizar o sistema, conhecido como **distribuição imutável** ou atômica. Em uma distribuição tradicional, o gerenciador de pacotes altera os arquivos do sistema um a um, a cada instalação ou atualização. Em uma distribuição imutável, a parte central do sistema é montada somente para leitura; nem o administrador a altera diretamente. As atualizações são preparadas como uma nova imagem completa do sistema, que fica ao lado da atual. Ao reiniciar, a máquina passa a usar a nova; se algo der errado, basta escolher a anterior no menu de inicialização.

A documentação das variantes desse tipo do Fedora descreve o desenho: a raiz do sistema é montada somente para leitura, de modo que todas as instalações de uma mesma versão são idênticas; os aplicativos do usuário são instalados preferencialmente em formatos isolados, como o Flatpak, ou em contêineres, sem tocar na base; e é possível reverter para a implantação anterior com um comando [@fedora_docs @flatpak_docs]. Outros projetos seguem ideias semelhantes, como as variantes imutáveis do openSUSE e a edição do Ubuntu para dispositivos embarcados mencionada na Aula 2.

As vantagens são a robustez — uma atualização não fica pela metade, e sempre há como voltar —, a uniformidade — útil para quem administra muitas máquinas iguais, como em laboratórios e quiosques — e a segurança de ter a base protegida contra alterações. As limitações são a mudança de hábitos — instalar um programa do repositório tradicional exige um passo adicional e, em geral, reinicialização — e a dependência de formatos de aplicativos isolados, que nem sempre cobrem tudo. A figura a seguir resume a diferença de funcionamento.

::: figura tipo=fluxo | titulo=Atualização em uma distribuição imutável
Sistema em uso: base somente leitura, na imagem atual
Nova imagem: a atualização é baixada e preparada ao lado
Reinicialização: a máquina passa a usar a nova imagem
Verificação: o usuário confere se tudo funciona
Retorno: em caso de falha, escolhe-se a imagem anterior
:::

Para o iniciante, as distribuições imutáveis são uma tendência a acompanhar, e não o ponto de partida recomendado: a maior parte dos tutoriais, inclusive os desta apostila, pressupõe o modelo tradicional, em que os pacotes são instalados diretamente no sistema.

## Educação e Raspberry Pi

### Distribuições para a escola

O uso de Linux em laboratórios de escolas tem longa história, e várias distribuições foram criadas para esse contexto. A lógica é a mesma do exemplo da secretaria de educação que demos na Aula 1: partir de uma base sólida e acrescentar programas educacionais, configurações adequadas a máquinas compartilhadas por muitos alunos e ferramentas para o professor acompanhar a turma.

Entre os sabores oficiais do Ubuntu há um dedicado à educação, o Edubuntu, que acrescenta ao sistema uma seleção de programas para diferentes faixas etárias. O Debian mantém um conjunto de pacotes e uma variante de instalação voltados a redes escolares. No Brasil, a experiência mais documentada é a da distribuição Linux Educacional, levada a laboratórios de escolas públicas; [@!m2_lemos2011] estudaram a chegada dessa distribuição às escolas municipais de São Leopoldo, no Rio Grande do Sul, e a forma como os professores se apropriaram dela. A conclusão de pesquisas desse tipo interessa a qualquer projeto de implantação: o sucesso depende menos do sistema escolhido e mais da formação e do apoio dados às pessoas que vão usá-lo.

Ao avaliar uma distribuição educacional, sobretudo as criadas por programas governamentais em anos anteriores, aplique com rigor o critério do ciclo de vida: verifique se o projeto continua ativo, em que versão da distribuição-mãe se baseia e se essa versão ainda recebe correções. Uma alternativa frequentemente mais sustentável é usar uma distribuição de uso geral, com suporte de longo prazo vigente, e instalar por cima os programas educacionais desejados, quase todos disponíveis nos repositórios.

### Raspberry Pi e o Raspberry Pi OS

O **Raspberry Pi** é uma família de computadores de placa única, do tamanho aproximado de um cartão de crédito, criada com propósito educacional e hoje usada também em automação, projetos de eletrônica, pequenos servidores domésticos e equipamentos comerciais. Usa processadores de arquitetura ARM, o que exige sistemas compilados para essa arquitetura, como vimos na Aula 1.

O sistema recomendado pelo fabricante é o **Raspberry Pi OS**, baseado no Debian; segundo a documentação, a versão mais recente acompanha o Debian trixie, e o sistema é oferecido em versões de 64 e de 32 bits, para atender aos diferentes modelos de placa [@m2_rpi]. A instalação difere da que se faz em um PC: em vez de iniciar um instalador, grava-se a imagem do sistema já pronto em um cartão de memória, usando um programa fornecido pelo fabricante, que permite inclusive predefinir nome de usuário, rede sem fio e acesso remoto antes do primeiro uso.

Para quem estuda Linux, a placa é um laboratório barato e silencioso: serve para praticar linha de comando, montar um servidor de arquivos caseiro, aprender sobre serviços e rede. E, por ser Debian por baixo, tudo o que você aprende nesta apostila sobre a família Debian se aplica. Outras distribuições, como o Ubuntu e o Fedora, também publicam imagens para essas placas.

::: saiba Um mesmo sistema, do bolso à sala de servidores
Repare na amplitude do que vimos nesta aula. O mesmo kernel e, em muitos casos, a mesma distribuição-mãe estão em uma placa que cabe na palma da mão, no notebook, no servidor da empresa e em contêineres de poucos megabytes. Essa capacidade de adaptação, apontada pelos manuais de sistemas operacionais como uma das razões do sucesso do Linux [@tanenbaum2016], é consequência direta do código aberto: quem precisa de uma variação pode construí-la.
:::

## Android, ChromeOS e as distribuições brasileiras

### Android: kernel Linux, sistema diferente

O sistema operacional mais usado em celulares tem o kernel Linux em sua base. A documentação do projeto de código aberto do **Android** explica que os kernels usados nos aparelhos derivam das versões de longo prazo do kernel Linux, às quais o Google acrescenta modificações específicas [@m2_android]. Nesse sentido, quem usa um celular Android usa Linux todos os dias.

Apesar disso, o Android não é uma distribuição no sentido que estudamos neste módulo. Acima do kernel, quase tudo é diferente: a biblioteca C não é a do Projeto GNU, não há o conjunto habitual de ferramentas de linha de comando à disposição do usuário, os aplicativos rodam sobre um ambiente de execução próprio e são distribuídos em formato e loja específicos, e a interface gráfica é exclusiva. Um programa feito para Debian não roda no Android, e vice-versa, sem camadas de adaptação. É um bom exemplo para fixar a distinção da Aula 1: o kernel é o mesmo; o sistema operacional construído sobre ele é outro.

Há ainda uma diferença de ciclo de vida que vale a comparação. Em um computador com distribuição Linux, as atualizações vêm da distribuição e independem do fabricante da máquina. No celular, dependem do fabricante do aparelho, que decide por quanto tempo cada modelo será atendido. É a mesma questão de fim de vida que discutimos, com outro responsável.

### ChromeOS

O **ChromeOS**, sistema dos notebooks conhecidos como Chromebooks, comuns em redes de ensino, também é construído sobre o kernel Linux. Sua proposta é centrada no navegador e em aplicações web, com administração simplificada e atualizações automáticas conduzidas pelo fabricante do sistema. O usuário comum não tem contato com a linha de comando nem com um gerenciador de pacotes. A figura a seguir compara a estrutura de uma distribuição tradicional com a do Android, para destacar onde estão as diferenças.

::: figura tipo=comparativo | titulo=Distribuição tradicional e Android sobre o mesmo kernel
Distribuição GNU/Linux | Aplicativos em pacotes da distribuição; Ambiente gráfico à escolha; Shell e ferramentas GNU; Biblioteca C tradicional; Kernel Linux
Android | Aplicativos em formato e loja próprios; Interface exclusiva do sistema; Ambiente de execução próprio; Biblioteca C própria; Kernel Linux com modificações
:::

### Distribuições brasileiras

O Brasil tem tradição na criação de distribuições: houve projetos comerciais, comunitários e governamentais que marcaram a difusão do software livre no país a partir dos anos 1990, tema tratado por [@!silveira2004] ao discutir o movimento do software livre no contexto brasileiro. Vários desses projetos foram encerrados; outros surgiram, e há distribuições nacionais em atividade, em geral derivadas de alguma das famílias que estudamos, com idioma, programas e configurações voltados ao público local.

Optamos por não listar nomes de projetos em atividade, porque essa relação muda com rapidez e porque o que importa, do ponto de vista do aprendizado, é saber avaliá-los. Uma distribuição nacional oferece vantagens reais: sistema e documentação em português, comunidade próxima, atenção a necessidades locais, como programas exigidos por órgãos públicos. Deve passar, como qualquer outra, pelo mesmo crivo: de qual distribuição deriva; se usa os repositórios da distribuição-mãe ou próprios; quantas pessoas a mantêm; se há calendário público de versões e de fim de manutenção; há quanto tempo o projeto existe e com que regularidade publica. Com essas respostas, você poderá decidir com segurança se ela serve ao seu caso.

::: exemplo Avaliando uma distribuição que você não conhece
Um colega recomenda a Maria uma distribuição da qual ela nunca ouviu falar. Em vez de aceitar ou recusar pela aparência, ela dedica quinze minutos a uma verificação no site oficial do projeto e anota:

1. Base: deriva de qual distribuição e de qual versão dela? Essa versão ainda é mantida?
2. Atualizações: os pacotes vêm dos repositórios da distribuição-mãe, de repositórios próprios ou de ambos?
3. Equipe: há uma organização, um grupo identificado ou uma única pessoa?
4. Regularidade: quando saiu a última versão? E a penúltima? Há calendário?
5. Fim de manutenção: a data da versão vigente está publicada?
6. Download: as imagens são oferecidas no site oficial, com meios de verificar a integridade?
7. Ajuda: existe documentação e canal de suporte, de preferência em português?

Se a maior parte das respostas for satisfatória, vale testar em modo *live* ou em máquina virtual. Se o site não permitir responder às perguntas de 2 a 5, a prudência recomenda escolher outra, ao menos para máquinas de uso real. Esse roteiro será retomado e ampliado na próxima aula.
:::

O quadro a seguir fecha a aula com um mapa das distribuições por finalidade.

::: quadro titulo=Mapa de distribuições por finalidade
| Finalidade | Exemplos | Base | Cuidado principal |
|---|---|---|---|
| Uso geral, versão fixa | openSUSE Leap, Linux Mint | SUSE; Ubuntu | Conferir o fim de manutenção |
| Uso geral, contínua | Tumbleweed, Arch Linux | SUSE; independente | Atualizar com regularidade |
| Máquinas modestas | Xubuntu, Lubuntu, Mint Xfce | Ubuntu | Limites de memória e de 32 bits |
| Testes de segurança | Kali Linux | Debian | Somente com autorização |
| Privacidade | Tails | Debian | Não elimina descuidos do usuário |
| Contêineres | Alpine Linux | Independente | Compatibilidade da biblioteca C |
| Placas ARM | Raspberry Pi OS | Debian | Imagem certa para o modelo |
:::

## Atividades de aprendizagem

### Atividade prática

**Objetivo**: construir um catálogo comentado de distribuições por finalidade, a partir das páginas oficiais dos projetos, e redigir orientações de uso responsável. Tempo estimado: 1 hora e 30 minutos. Continue no documento das aulas anteriores.

1. Abra uma nova seção no documento, com o título "Catálogo por finalidade", e prepare uma ficha para cada uma destas distribuições: openSUSE Leap, openSUSE Tumbleweed, Arch Linux, Linux Mint, Kali Linux, Tails, Alpine Linux e Raspberry Pi OS.
2. Para cada uma, visite o site oficial e preencha: como o projeto se descreve, em uma frase; família ou base; modelo de lançamento; gerenciador de pacotes; público a que se destina; e um cuidado que você destacaria para quem pretende usá-la.
3. No site do openSUSE, localize as notas de lançamento da versão vigente do Leap e anote o que elas informam sobre o prazo de manutenção e sobre as ferramentas de instalação e de administração.
4. No site do Arch Linux, abra o guia de instalação oficial e apenas leia os títulos das etapas. Liste as etapas na ordem e, ao lado de cada uma, escreva em qual módulo desta apostila o assunto correspondente será estudado, consultando o sumário do curso.
5. Na documentação do Kali Linux, localize a página que explica o que é a distribuição e a quem ela se destina. Transcreva, com suas palavras, o que o projeto diz sobre o público-alvo.
6. Redija um texto de dez a quinze linhas, em linguagem simples, intitulado "Regras para estudar segurança sem infringir a lei", como se fosse afixá-lo no laboratório de uma escola técnica. Use as cinco regras apresentadas nesta aula como base.
7. Escolha, entre os cenários a seguir, dois, e indique para cada um qual distribuição do seu catálogo você consideraria, justificando em três linhas: (a) notebook de 64 bits com pouca memória, para uma pessoa idosa; (b) placa Raspberry Pi para servir arquivos em casa; (c) estudante de administração de sistemas que quer aprender cada etapa da instalação; (d) base para empacotar uma aplicação em contêiner.
8. Etapa opcional, para quem tem acesso a uma máquina com Linux: execute `free -h` logo após iniciar a sessão, anote a memória disponível e repita com o navegador aberto em três abas. Registre a diferença.

Critério de autoavaliação: cada ficha deve permitir que outra pessoa entenda, em um minuto, para que a distribuição serve e para quem não serve.

### Exercícios de fixação

**Questão 1.** Compare o openSUSE Leap e o openSUSE Tumbleweed quanto ao modelo de lançamento e ao perfil de usuário. Que mecanismos reduzem o risco de uma atualização problemática no Tumbleweed?

**Questão 2.** No vocabulário do Arch Linux, dizer que a distribuição é "simples" significa que:
a) a instalação é feita com poucos cliques, por assistente gráfico.
b) o sistema traz poucas modificações próprias e deixa as decisões para o usuário.
c) ela é a mais indicada para o primeiro contato com Linux.
d) os programas são sempre compilados na máquina do usuário.
e) ela não possui gerenciador de pacotes.

**Questão 3.** O que é o AUR e por que seu uso exige atenção do usuário?

**Questão 4.** Um cliente pede que você instale "um Linux leve" em um computador antigo e espera que ele fique tão rápido quanto um computador novo. Que três limites você precisa explicar a ele antes de começar?

**Questão 5.** Sobre o Kali Linux e o Tails, assinale a alternativa correta.
a) Ambos são indicados como sistema de uso diário para iniciantes.
b) O Kali protege a privacidade apagando os rastros ao desligar, e o Tails reúne ferramentas de teste de invasão.
c) O Kali reúne ferramentas de auditoria para profissionais autorizados, e o Tails busca preservar privacidade e anonimato.
d) O uso de qualquer um deles é proibido pela legislação brasileira.
e) Ambos pertencem à família Red Hat.

**Questão 6.** Explique por que testar a segurança da rede sem fio de um estabelecimento comercial, sem autorização, é conduta inadequada, ainda que a rede esteja mal protegida. Cite a legislação brasileira mencionada na aula.

**Questão 7.** O que caracteriza uma distribuição imutável? Aponte uma vantagem e uma limitação desse modelo.

**Questão 8.** O Android usa o kernel Linux. Por que, ainda assim, não o classificamos como uma distribuição no sentido estudado neste módulo?

### Pesquisa complementar orientada

1. Na página oficial "How Tails works", leia a descrição dos princípios do sistema. Produza um texto de dez linhas explicando, para uma pessoa leiga, o que o sistema faz e o que ele não faz, e liste duas situações legítimas de uso.
2. No portal de legislação da Presidência da República, localize a Lei nº 12.737, de 2012, e verifique, na página do Código Penal, a redação vigente do artigo que trata da invasão de dispositivo informático. Produza um resumo de cinco linhas com suas palavras e anote a data da consulta.
3. Na documentação oficial do Raspberry Pi, leia a página sobre o Raspberry Pi OS. Produza um roteiro em tópicos com as etapas para preparar um cartão de memória e iniciar a placa pela primeira vez, indicando em cada etapa que conceito do Módulo 2 ou do Módulo 3 está envolvido.

## Resumo da aula

Esta aula percorreu as distribuições que ficam fora das duas famílias mais comuns e as que foram criadas para finalidades específicas. No openSUSE, vimos duas linhas sob o mesmo projeto: o Leap, de versões fixas e base compartilhada com o produto corporativo da SUSE, e o Tumbleweed, de atualização contínua, com conjuntos de pacotes testados automaticamente e possibilidade de retorno ao estado anterior. No Arch Linux, encontramos a proposta de simplicidade como ausência de camadas, o Pacman, o repositório de usuários e uma wiki de referência. Slackware e Gentoo mostraram dois caminhos de controle total: a sobriedade tradicional e a compilação sob medida.

Tratamos do reaproveitamento de computadores antigos com realismo: ambientes leves ajudam, mas navegador, disco e arquitetura de 32 bits impõem limites. Discutimos Kali Linux e Tails, distinguindo auditoria de segurança de proteção da privacidade, e estabelecemos as regras éticas e legais para estudar segurança. Conhecemos o Alpine e seu papel em contêineres, o modelo das distribuições imutáveis, as distribuições educacionais e o Raspberry Pi OS. Por fim, situamos Android e ChromeOS como sistemas com kernel Linux que não são distribuições tradicionais e indicamos como avaliar distribuições nacionais.

Pontos-chave:

- openSUSE oferece versão fixa (Leap) e atualização contínua (Tumbleweed) com as mesmas ferramentas; material antigo baseado no YaST não descreve a geração atual do Leap.
- Arch, Slackware e Gentoo pressupõem usuário disposto a configurar e a ler documentação; são ótimos para aprender, depois dos fundamentos.
- Sistema leve se faz com ambiente gráfico e aplicativos econômicos; as grandes distribuições têm edições assim.
- Kali é ferramenta profissional de auditoria e só deve ser usada com autorização; Tails protege privacidade e não deixa rastros no computador.
- Invadir dispositivo alheio sem autorização é crime no Brasil; pratique apenas em laboratório próprio.
- Alpine é base enxuta comum em contêineres; distribuições imutáveis atualizam o sistema em bloco e permitem retorno.
- Raspberry Pi OS é Debian para placas ARM; o que se aprende na família Debian vale nele.
- Android e ChromeOS usam o kernel Linux, mas constroem sobre ele sistemas diferentes do GNU/Linux tradicional.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a instituição citadas não existem.

A Escola Estadual Professora Dalva Queiroz, no interior do Ceará, tem um laboratório com dezoito computadores comprados em lotes diferentes ao longo de doze anos. Dez são máquinas de 64 bits com pouca memória e disco mecânico; seis são mais recentes; duas são muito antigas, com processadores que só operam em 32 bits. O sistema instalado em cada lote é diferente, vários estão sem atualização, e os professores evitam o laboratório porque "cada máquina é de um jeito". A diretora, professora Socorro, pediu ao professor de matemática, Gilberto, que tem algum conhecimento de informática, uma proposta para padronizar a sala. Ele terá a ajuda de três alunos do grêmio.

Entre os alunos, as opiniões divergiam. Kauã queria instalar em todas as máquinas a distribuição de testes de segurança que tinha visto em vídeos, "porque é a mais avançada", e sugeriu usar o laboratório para "testar a rede da escola". Lívia defendia uma distribuição de atualização contínua, que usa em casa, por ter sempre os programas mais novos. Samuel propôs uma distribuição educacional que encontrou em um material antigo da secretaria, sem saber se ainda era mantida.

Gilberto conduziu a discussão com perguntas. Quem vai cuidar das máquinas no ano que vem, quando os três alunos tiverem se formado? Os professores de outras disciplinas conseguirão usar o laboratório sem ajuda? O que acontece se uma atualização mudar a tela na véspera de uma aula? A escola tem autorização de alguém para testar a própria rede — e os alunos, têm?

A proposta de Kauã foi a primeira a ser afastada, por dois motivos. A distribuição que ele sugeria é uma ferramenta profissional, não um sistema para uso geral de alunos e professores; e testar a rede da escola sem autorização formal da direção e da secretaria, além de inadequado, poderia trazer consequências legais. Gilberto aproveitou para combinar com a diretora uma atividade futura, em rede isolada montada com máquinas virtuais, para os alunos interessados em segurança.

A proposta de Lívia esbarrou na manutenção: uma distribuição de atualização contínua exigiria acompanhamento semanal de dezoito máquinas por alguém experiente, que a escola não tem. A de Samuel foi verificada no site do projeto; a última versão publicada baseava-se em uma versão da distribuição-mãe já fora de manutenção.

O grupo então mediu. Em modo *live*, testou em uma das dez máquinas modestas a edição padrão e a edição com ambiente leve de uma mesma distribuição de suporte de longo prazo, anotando a memória disponível após a inicialização e com o navegador aberto. A edição leve teve desempenho aceitável; a padrão, não. Nas seis máquinas mais recentes, as duas funcionaram bem.

A decisão foi instalar a mesma distribuição e a mesma edição leve nas dezesseis máquinas de 64 bits, para que todas ficassem idênticas aos olhos dos professores, ainda que as mais novas pudessem suportar algo mais pesado. As duas máquinas de 32 bits foram retiradas do laboratório: uma virou terminal de consulta ao acervo da biblioteca, com sistema mínimo; a outra foi encaminhada ao descarte adequado. Gilberto redigiu uma folha com o nome da distribuição, a versão, a data de fim de manutenção e o passo a passo da instalação, e deixou cópias na secretaria.

Questões para reflexão:

1. Por que a uniformidade entre as máquinas pesou mais do que aproveitar ao máximo o desempenho das seis mais novas?
2. Que argumentos técnicos e legais afastaram a proposta de Kauã? Como o interesse dele por segurança pode ser aproveitado de forma adequada?
3. O que a verificação feita na proposta de Samuel ensina sobre distribuições educacionais criadas em anos anteriores?
4. Você concorda com o destino dado às duas máquinas de 32 bits? Que alternativa proporia?
5. Que informações da folha redigida por Gilberto serão mais úteis a quem assumir o laboratório daqui a três anos?
