# Dispositivos compatíveis com Linux

## Objetivos de aprendizagem

- Reconhecer as principais categorias de equipamentos em que o Linux é utilizado, do notebook doméstico ao supercomputador.
- Diferenciar as arquiteturas de processador mais comuns e identificar qual imagem de instalação corresponde a cada uma.
- Explicar como o kernel reconhece o hardware por meio de *drivers*, módulos e *firmware*.
- Identificar os componentes que costumam exigir atenção especial antes de uma instalação.
- Comparar requisitos mínimos e recomendados usando a documentação oficial da distribuição escolhida.
- Utilizar comandos de inventário para levantar e interpretar as características de um computador.

## Introdução

No Módulo 2 você conheceu as principais distribuições e aprendeu um método para escolher a mais adequada a cada situação. Agora chegou a hora de olhar para o outro lado da equação: a máquina. De nada adianta escolher uma distribuição excelente se o computador em que ela vai morar não tem memória suficiente, ou se a placa de rede sem fio do notebook só funciona depois de uma tarde inteira de pesquisa. A boa notícia é que esses tropeços são, na imensa maioria dos casos, previsíveis. Quem aprende a examinar o hardware antes de instalar evita quase todas as surpresas desagradáveis.

Talvez você já tenha ouvido frases como "Linux não funciona no meu computador" ou "Linux é só para máquina velha". As duas são exageros que nascem da mesma falta de informação. O kernel Linux é um dos programas mais portáteis já escritos: o mesmo projeto que faz funcionar um roteador de internet de poucos reais também faz funcionar os maiores computadores científicos do planeta. Entre esses dois extremos estão o notebook que você usa para estudar, o servidor da empresa, o celular Android no seu bolso e a televisão da sala.

Nesta aula vamos fazer um passeio organizado por esse território. Primeiro você vai entender onde o Linux roda e por quê. Depois vamos abrir o capô e ver como o kernel "conversa" com cada peça do computador, o que são *drivers*, módulos e *firmware*, e por que algumas peças dão mais trabalho que outras. Em seguida, você aprenderá a conferir requisitos na documentação oficial e, por fim, a usar seis comandos de inventário que funcionam como um raio X da máquina.

Um aviso importante sobre o modo de estudar: você ainda não instalou o Linux, e só fará isso na Aula 3. Por isso, os comandos desta aula podem ser lidos agora e praticados de verdade a partir da Aula 2, quando você iniciará o sistema em modo *live*, sem alterar nada no disco. Se você já tem acesso a um computador com Linux, melhor ainda: execute cada comando enquanto lê. O uso do terminal em profundidade é assunto do Módulo 5; aqui você só precisa digitar o comando exatamente como aparece e observar a resposta.

## Onde o Linux roda

Comecemos com uma pergunta simples: em que tipo de equipamento existe um kernel Linux trabalhando? A resposta curta é "em quase todos". A resposta completa merece ser organizada por categoria, porque cada uma tem necessidades diferentes e ajuda a entender por que o sistema foi construído do jeito que foi.

### Computadores de mesa e notebooks

É o cenário que mais interessa a este curso. Praticamente qualquer computador pessoal fabricado nos últimos quinze anos, com processador Intel ou AMD de 64 bits, é capaz de executar uma distribuição Linux atual. Isso inclui os computadores "de marca" vendidos no varejo brasileiro, as máquinas montadas em lojas de informática e os notebooks de entrada. Alguns fabricantes chegam a vender modelos com Linux pré-instalado, e é comum encontrar no comércio brasileiro notebooks que saem de fábrica com alguma distribuição Linux simples justamente para reduzir o preço final, já que não há custo de licença do sistema operacional.

Nos computadores de mesa, a compatibilidade costuma ser muito tranquila, porque as peças seguem padrões abertos e consolidados. Nos notebooks, o quadro geral também é bom, mas há mais componentes específicos de cada fabricante: teclas de função, controle de brilho, leitor de digitais, câmeras com sensores especiais, placas de rede sem fio soldadas na placa-mãe. São justamente esses itens que vamos aprender a verificar com antecedência.

### Servidores

Servidor é o computador que oferece serviços a outros computadores: hospeda sites, guarda bancos de dados, distribui arquivos, entrega e-mails. Nesse segmento o Linux é presença dominante há muito tempo, e os motivos são os que você estudou no Módulo 1: estabilidade, ausência de custo de licença por máquina, possibilidade de auditoria e uma enorme oferta de software de servidor livre. Os manuais clássicos de administração de sistemas tratam o Linux como plataforma natural para servidores [@nemeth2018].

Um servidor não precisa ser uma máquina enorme em uma sala refrigerada. Em uma pequena empresa, o "servidor" muitas vezes é um computador comum, sem monitor, encostado em um canto do escritório, compartilhando arquivos e fazendo backup. E, cada vez mais, o servidor nem é uma máquina física: é uma máquina virtual alugada em um provedor de nuvem, assunto que situaremos na Aula 5.

### Placas ARM e computadores de placa única

Nos últimos anos popularizaram-se os computadores de placa única, como o Raspberry Pi: uma placa do tamanho de um cartão de crédito com processador, memória, portas USB, saída de vídeo e rede. Eles usam processadores da arquitetura ARM, a mesma família dos celulares, consomem pouquíssima energia e custam bem menos que um computador convencional. O sistema recomendado pelo fabricante do Raspberry Pi é uma distribuição derivada do Debian, e outras distribuições conhecidas também publicam imagens para esse tipo de placa.

Essas plaquinhas são usadas em projetos escolares de robótica, em painéis de avisos de comércios, em centrais de mídia domésticas, em automação residencial e como pequenos servidores caseiros. Para quem está aprendendo, são um excelente laboratório: se algo der errado, basta regravar o cartão de memória e começar de novo.

### Celulares e tablets

O sistema Android, presente na grande maioria dos celulares vendidos no Brasil, utiliza o kernel Linux. Como você viu no Módulo 2, o Android não é uma distribuição GNU/Linux tradicional: sobre o kernel há um conjunto de bibliotecas e uma interface totalmente diferentes das que encontramos no Debian ou no Ubuntu. Ainda assim, o gerenciamento de memória, de processos e de dispositivos do seu celular é feito pelo mesmo kernel que você vai instalar no notebook.

Vale um esclarecimento para evitar frustração: o fato de o Android usar o kernel Linux não significa que seja simples instalar o Debian em um celular. Cada aparelho tem componentes próprios, com *drivers* e *firmware* fornecidos apenas pelo fabricante, e o processo de inicialização costuma ser bloqueado. Existem projetos comunitários de distribuições para celulares, mas eles atendem a uma lista restrita de aparelhos e fogem do objetivo deste curso.

### Roteadores, televisores e outros sistemas embarcados

Sistema embarcado é o computador que está "embutido" em um equipamento com função específica: o roteador de internet da sua casa, a *smart TV*, o decodificador de TV por assinatura, a central multimídia do carro, a impressora multifuncional, a máquina de cartão, o relógio de ponto da empresa. Em muitos desses equipamentos há um kernel Linux adaptado pelo fabricante, acompanhado de um conjunto mínimo de programas.

Por que os fabricantes escolhem o Linux? Porque não precisam escrever um sistema operacional do zero, não pagam licença por unidade vendida e podem modificar o código para caber no hardware que projetaram. Em contrapartida, a licença do kernel, a GPL versão 2, exige que as modificações distribuídas sejam disponibilizadas, como você estudou na aula sobre licenças do Módulo 1.

### Supercomputadores e computação científica

No outro extremo estão os supercomputadores, usados em previsão do tempo, pesquisa de novos materiais, simulações de engenharia e treinamento de modelos de aprendizado de máquina. Nesse universo o Linux é o sistema operacional padrão. A razão é coerente com tudo o que vimos: quem constrói uma máquina com milhares de processadores precisa ajustar o sistema operacional em detalhes que nenhum fornecedor de software fechado permitiria, e precisa fazê-lo sem multiplicar custos de licença pelo número de processadores.

A figura a seguir resume esse panorama, agrupando os equipamentos em quatro grandes famílias.

::: figura tipo=comparativo | titulo=Onde encontramos o kernel Linux em funcionamento
Uso pessoal | Computadores de mesa; Notebooks; Minicomputadores; Placas como o Raspberry Pi
Infraestrutura | Servidores de arquivos; Servidores web; Máquinas virtuais em nuvem; Supercomputadores
Dispositivos móveis | Celulares Android; Tablets; Leitores digitais; Relógios inteligentes
Embarcados | Roteadores; Televisores; Centrais automotivas; Máquinas de cartão
:::

::: saiba Um mesmo kernel, muitas configurações
O que torna possível essa variedade é o fato de o kernel Linux ser altamente configurável. Na hora de compilar o kernel, quem o prepara escolhe quais recursos e *drivers* entram e quais ficam de fora. O fabricante de um roteador deixa apenas o essencial, para caber em poucos megabytes de memória. Uma distribuição de uso geral, como o Debian, faz o contrário: inclui o maior número possível de *drivers*, porque não sabe em que máquina o sistema será instalado. O código-fonte de onde todos partem é o mesmo, publicado pelo projeto do kernel [@kernel_org].
:::

## Arquiteturas de processador

Você já sabe que o processador é a peça que executa as instruções dos programas. O que talvez ainda não esteja claro é que processadores de famílias diferentes "falam línguas" diferentes. O conjunto de instruções que um processador entende, somado à forma como ele organiza memória e registradores, é chamado de **arquitetura**. Um programa compilado para uma arquitetura não roda diretamente em outra, do mesmo modo que um livro impresso em japonês não pode ser lido por quem só conhece português [@tanenbaum2016].

Por que isso importa para você? Porque, na hora de baixar a imagem de instalação, o site da distribuição vai perguntar, de forma direta ou indireta, qual é a arquitetura da sua máquina. Escolher a imagem errada é um dos erros mais comuns de quem está começando, e o sintoma é frustrante: o pendrive simplesmente não inicia, sem nenhuma mensagem clara.

### As famílias mais comuns

A arquitetura dominante em computadores de mesa, notebooks e servidores é a de 64 bits criada pela AMD como extensão da antiga arquitetura de 32 bits da Intel. Ela recebe nomes diferentes conforme o contexto, e isso confunde bastante: **x86-64**, **x64**, **AMD64** ou **Intel 64** designam a mesma coisa. No Debian e no Ubuntu, o nome usado é `amd64`. Atenção: `amd64` vale tanto para processadores AMD quanto para processadores Intel. O nome homenageia quem criou a especificação, não indica a marca do seu processador.

A geração anterior, de 32 bits, é conhecida como **x86**, **i386** ou **i686**. Computadores com processadores exclusivamente de 32 bits são hoje muito antigos, e as principais distribuições deixaram de publicar instaladores completos para eles. Se você pretende reaproveitar uma máquina realmente antiga, verifique primeiro se o processador é de 64 bits; mais adiante nesta aula você verá como.

A segunda grande família é a **ARM**. Em sua versão de 64 bits, ela é chamada de **AArch64** ou, no Debian e no Ubuntu, `arm64`. É a arquitetura dos celulares, dos tablets, do Raspberry Pi nos modelos recentes, de alguns notebooks muito econômicos em energia e de uma parcela crescente dos servidores de nuvem. Há ainda a ARM de 32 bits, chamada `armhf` no Debian, presente em placas mais antigas.

Por fim, existem arquiteturas de nicho. A **RISC-V** é um conjunto de instruções de especificação aberta que vem ganhando espaço em placas de desenvolvimento, e o Debian passou a oferecer suporte oficial a ela em suas versões recentes [@debian_install]. Outras, como `ppc64el` e `s390x`, aparecem em servidores corporativos de grande porte e dificilmente cruzarão o seu caminho neste momento.

O quadro a seguir organiza esses nomes. Guarde-o: ele resolve a maior parte das dúvidas na hora do download.

::: quadro titulo=Arquiteturas de processador e seus nomes nas distribuições | fonte=@debian_install
| Arquitetura | Nome no Debian e no Ubuntu | Onde costuma aparecer |
|---|---|---|
| x86 de 64 bits | `amd64` | computadores de mesa, notebooks e servidores com Intel ou AMD |
| x86 de 32 bits | `i386` | computadores muito antigos; sem instalador completo nas versões atuais |
| ARM de 64 bits | `arm64` | Raspberry Pi recentes, celulares, alguns notebooks e servidores |
| ARM de 32 bits | `armhf` | placas de desenvolvimento mais antigas |
| RISC-V de 64 bits | `riscv64` | placas de desenvolvimento e pesquisa |
:::

### Como descobrir a arquitetura de uma máquina

Se o computador já tem Linux em execução (instalado ou em modo *live*), o comando `uname -m` responde em uma palavra. Veja:

```
$ uname -m
x86_64
```

A resposta `x86_64` indica um sistema de 64 bits da família Intel/AMD; portanto, a imagem correta é a `amd64`. Em uma placa ARM de 64 bits, a resposta seria `aarch64`, que corresponde à imagem `arm64`.

Se o computador tem Windows, abra o menu Iniciar, digite "Informações do sistema" e procure a linha "Tipo do sistema": a indicação "PC baseado em x64" corresponde a `amd64`, e "PC baseado em ARM64" corresponde a `arm64`.

::: atencao
Um sistema operacional de 32 bits pode estar instalado em um processador de 64 bits. Isso era comum em computadores vendidos com pouca memória. Nesse caso, o Windows informa "sistema operacional de 32 bits, processador baseado em x64". O que vale para escolher a imagem do Linux é a capacidade do **processador**, não o sistema que está instalado hoje.
:::

::: exemplo Escolhendo a imagem certa para três máquinas
A professora Maria precisa preparar três equipamentos da escola.

1. Um computador de mesa com processador Intel Core i3, comprado há seis anos. O Windows informa "PC baseado em x64". Imagem correta: `amd64`.
2. Um notebook com processador AMD Ryzen 5. Também é `amd64`. O fato de o processador ser AMD é coincidência com o nome, não a causa da escolha.
3. Um Raspberry Pi 4 doado por um projeto de robótica. O processador é ARM de 64 bits. A imagem correta é a específica para a placa, fornecida pelo fabricante ou pela distribuição, na arquitetura `arm64`. A imagem `amd64` não funcionaria nele.
:::

## Como o kernel reconhece o hardware

Quando você conecta um mouse USB a um computador com Linux, ele simplesmente funciona. Parece mágica, mas é o resultado de um mecanismo bem definido, que vale a pena compreender porque explica tanto os sucessos quanto os problemas de compatibilidade.

### O papel do kernel e dos *drivers*

Como você estudou no Módulo 1, o kernel é o núcleo do sistema operacional: a camada de software que fica entre os programas e o hardware. Nenhum programa comum acessa diretamente o disco, a placa de som ou a tela. Todos pedem esses serviços ao kernel, que controla quem pode usar o quê e em que momento [@silberschatz2015].

Acontece que cada peça de hardware tem seu próprio jeito de ser comandada. Uma placa de rede de um fabricante espera sequências de comandos diferentes das de outro fabricante. O trecho de código que conhece os detalhes de um dispositivo específico e o apresenta ao restante do kernel de forma padronizada é o **driver de dispositivo** (*device driver*). Graças a ele, um navegador de internet não precisa saber qual placa de rede está instalada: ele pede "envie estes dados pela rede", e o *driver* correspondente traduz o pedido para a linguagem daquela placa [@tanenbaum2016].

No Linux, a grande maioria dos *drivers* faz parte do próprio código do kernel e é distribuída junto com ele. Isso é uma diferença importante em relação ao que muitos usuários de Windows conhecem. No Windows, é comum instalar o sistema e depois sair à procura do "CD de *drivers*" ou do site do fabricante. No Linux, o caminho normal é não instalar nada: o *driver* já veio com o sistema. É por isso que, em uma máquina bem suportada, vídeo, som, rede e USB funcionam no primeiro boot.

### Módulos: *drivers* carregados sob demanda

Se o kernel de uma distribuição precisa suportar milhares de dispositivos diferentes, ele não ficaria gigantesco? Ficaria, se todos os *drivers* fossem carregados na memória ao mesmo tempo. A solução adotada é dividir o kernel em uma parte central, sempre presente, e centenas de **módulos**, que são arquivos carregados apenas quando necessários. Se a sua máquina não tem uma determinada placa de rede, o módulo dela permanece guardado no disco, sem ocupar memória [@ward2021].

Os módulos ficam em `/lib/modules/`, em uma pasta com o nome da versão do kernel. Você pode listar os que estão carregados neste momento com o comando `lsmod`:

```
$ lsmod | head -n 6
Module                  Size  Used by
iwlmvm                589824  0
mac80211             1392640  1 iwlmvm
iwlwifi               548864  1 iwlmvm
cfg80211             1368064  3 iwlmvm,iwlwifi,mac80211
snd_hda_intel          61440  2
```

A primeira coluna traz o nome do módulo; a segunda, o tamanho que ele ocupa na memória; a terceira informa quantos outros módulos dependem dele e quais são. No exemplo, `iwlwifi` é o *driver* de uma família de placas de rede sem fio da Intel, e `snd_hda_intel` é um *driver* de áudio muito comum. O trecho `| head -n 6` apenas limita a saída às seis primeiras linhas; esse recurso de encadear comandos será estudado em detalhes no Módulo 6.

Para saber mais sobre um módulo, use `modinfo`:

```
$ modinfo iwlwifi | head -n 5
filename:       /lib/modules/6.12.0-amd64/kernel/drivers/net/wireless/
                intel/iwlwifi/iwlwifi.ko.xz
license:        GPL
description:    Intel(R) Wireless WiFi driver for Linux
firmware:       iwlwifi-so-a0-gf-a0-89.ucode
```

Observe duas linhas em especial. A linha `license` mostra a licença do módulo, e a linha `firmware` informa que esse *driver* depende de um arquivo externo para funcionar. Esse arquivo externo é o nosso próximo assunto.

### Quem detecta e quem carrega

O processo de reconhecimento acontece em etapas. Os barramentos modernos, como PCI e USB, permitem que cada dispositivo se identifique por um par de códigos numéricos: o identificador do fabricante e o identificador do produto. Durante a inicialização, e sempre que algo é conectado, o kernel percorre os barramentos, lê esses códigos e avisa um serviço chamado **udev**, que nas distribuições atuais faz parte do systemd. O udev consulta uma tabela que relaciona códigos de dispositivos a nomes de módulos, pede o carregamento do módulo adequado e cria o arquivo que representa o dispositivo em `/dev` [@ward2021].

A figura a seguir mostra essa sequência no caso de um adaptador de rede sem fio conectado a uma porta USB.

::: figura tipo=fluxo | titulo=Do dispositivo conectado ao dispositivo funcionando | fonte=@ward2021
Conexão: o adaptador é ligado à porta USB e informa seus códigos de fabricante e de produto
Detecção: o kernel percebe o novo dispositivo no barramento e gera um evento
Identificação: o udev compara os códigos com a tabela de módulos disponíveis
Carregamento: o módulo com o driver é carregado na memória
Firmware: o driver solicita o arquivo de firmware, se o dispositivo precisar dele
Pronto: surge a interface de rede e os programas já podem usá-la
:::

Você pode acompanhar esse processo ao vivo consultando as mensagens do kernel com o comando `dmesg`, que em muitas distribuições exige privilégios de administrador:

```
$ sudo dmesg | tail -n 4
[ 8421.553] usb 1-2: new high-speed USB device number 7 using xhci_hcd
[ 8421.702] usb 1-2: New USB device found, idVendor=0bda, idProduct=8179
[ 8421.703] usb 1-2: Product: 802.11n NIC
[ 8422.310] r8188eu 1-2:1.0: firmware: direct-loading firmware
```

Cada linha começa com o tempo, em segundos, desde a inicialização. Lê-se ali que um dispositivo USB foi detectado, que seus códigos são `0bda` (fabricante) e `8179` (produto) e que o módulo responsável carregou seu *firmware*. Quando algo não funciona, é nesse registro que costuma estar a pista.

### *Firmware*: o software que mora dentro do dispositivo

Muitos componentes modernos são, eles próprios, pequenos computadores. Uma placa de rede sem fio tem um processador interno que executa um programa próprio para lidar com os sinais de rádio. Esse programa é o **firmware**. Em alguns dispositivos ele fica gravado permanentemente em um chip. Em muitos outros, para reduzir custos e facilitar atualizações, o dispositivo "nasce vazio" a cada vez que é ligado e precisa que o sistema operacional envie o *firmware* para ele [@nemeth2018].

É importante separar bem as duas coisas:

- o ***driver*** é executado pelo processador do computador, dentro do kernel, e normalmente é software livre;
- o ***firmware*** é executado pelo processador do próprio dispositivo e, com muita frequência, é distribuído pelo fabricante apenas em formato binário, sem código-fonte.

Aqui aparece uma tensão que você já conhece do Módulo 1. Um arquivo de *firmware* sem código-fonte não atende à definição de software livre mantida pela Free Software Foundation [@fsf_freesw]. Por outro lado, sem ele, a placa de rede sem fio de milhões de notebooks simplesmente não funciona. Cada distribuição resolve esse dilema de um jeito.

O Debian, por muitos anos, publicou sua imagem oficial de instalação apenas com software livre, deixando os arquivos de *firmware* não livres em uma imagem separada. O resultado prático era conhecido de todo iniciante: instalar o Debian em um notebook e descobrir que o Wi-Fi não funcionava. A partir do Debian 12, o projeto alterou seu Contrato Social para permitir que as imagens oficiais incluam esses arquivos, organizados em um componente próprio do repositório chamado `non-free-firmware`, e o instalador passou a carregá-los automaticamente quando o hardware precisa deles [@debian_contrato @debian_install]. O Ubuntu, por sua vez, sempre incluiu os arquivos de *firmware* mais comuns na instalação padrão.

::: saiba Distribuições totalmente livres
Existem distribuições que optam por não incluir nenhum componente não livre, nem mesmo *firmware*. Elas atendem a quem coloca a liberdade do software acima da conveniência, e a Free Software Foundation mantém uma lista das distribuições que seguem suas diretrizes. Quem escolhe esse caminho precisa selecionar o hardware com mais cuidado, preferindo componentes que funcionem apenas com software livre.
:::

A figura a seguir representa as camadas envolvidas quando um programa usa um dispositivo. Leia de cima para baixo: é o caminho que um pedido percorre.

::: figura tipo=camadas | titulo=Camadas entre um programa e um dispositivo de hardware
Aplicativo: navegador, reprodutor de música, editor de texto
Bibliotecas do sistema: oferecem funções prontas e fazem chamadas ao kernel
Kernel: gerencia memória, processos, arquivos e dispositivos
Driver ou módulo: traduz pedidos genéricos para os comandos do dispositivo
Firmware: programa executado dentro do próprio dispositivo
Hardware: a peça física, como a placa de rede ou a placa de vídeo
:::

### *Drivers* livres e *drivers* proprietários

A maior parte dos *drivers* do Linux é livre e está no próprio kernel. Existem, porém, fabricantes que preferem distribuir *drivers* fechados, instalados à parte. O caso mais conhecido é o das placas de vídeo NVIDIA, que veremos a seguir. Um *driver* proprietário é um módulo de kernel cujo código-fonte não está disponível para a comunidade; ele pode oferecer mais desempenho ou mais recursos, mas depende exclusivamente do fabricante para ser corrigido e atualizado, e pode deixar de funcionar quando o kernel muda.

Por causa disso, a regra prática para quem está começando é: **use o *driver* livre sempre que ele atender à sua necessidade** e recorra ao proprietário quando houver um motivo concreto, como jogos ou programas que exigem aceleração gráfica específica.

## Componentes que exigem atenção

Processador, memória, disco, teclado, mouse, portas USB, rede cabeada e áudio raramente dão trabalho. Os problemas de compatibilidade se concentram em poucas categorias. Conhecê-las permite direcionar a sua verificação para onde ela realmente rende.

### Placas de vídeo

Há três grandes fornecedores de processadores gráficos para computadores pessoais.

- **Intel**: os gráficos integrados da Intel, presentes na maioria dos notebooks de entrada e intermediários, são suportados por *drivers* livres desenvolvidos com participação da própria empresa e incluídos no kernel. Funcionam sem nenhuma intervenção.
- **AMD**: as placas e os gráficos integrados da AMD também contam com *drivers* livres no kernel. Precisam de arquivos de *firmware*, que as distribuições de uso geral já incluem.
- **NVIDIA**: é o caso que pede atenção. Existe um *driver* livre, chamado `nouveau`, desenvolvido pela comunidade, que costuma ser suficiente para exibir a área de trabalho, mas tem desempenho limitado em jogos e em aplicações exigentes. O fabricante distribui um *driver* próprio, que precisa ser instalado separadamente. O Ubuntu oferece uma ferramenta gráfica chamada "Drivers adicionais" que detecta a placa e instala o *driver* do fabricante com poucos cliques; no Debian, ele está disponível nos componentes não livres do repositório [@ubuntu_docs].

Muitos notebooks têm duas placas de vídeo ao mesmo tempo: uma integrada, econômica, e uma dedicada, mais potente. Essa configuração, chamada de gráficos híbridos, funciona no Linux, mas pode exigir ajustes para escolher qual placa cada programa utiliza. Se o seu notebook é desse tipo, anote a informação; voltaremos a ela na pós-instalação, na Aula 3.

### Redes sem fio e Bluetooth

A placa de rede sem fio é, historicamente, a campeã de dúvidas. A situação hoje é muito melhor do que já foi, e a maioria dos adaptadores funciona de imediato, desde que os arquivos de *firmware* estejam presentes. Os casos problemáticos costumam envolver chips muito recentes, ainda não suportados pelo kernel da distribuição, ou adaptadores USB muito baratos, de fabricantes que não colaboram com o desenvolvimento do kernel.

Para o iniciante, três orientações resolvem quase tudo. Primeira: faça a instalação com um cabo de rede conectado, se possível, porque assim o instalador consegue baixar o que estiver faltando. Segunda: se não houver cabo, um celular Android conectado por USB com a opção de compartilhamento de internet ativada costuma ser reconhecido automaticamente como uma placa de rede cabeada. Terceira: teste o Wi-Fi no modo *live* antes de instalar, como faremos na Aula 2.

### Impressoras e scanners

No Linux, a impressão é gerenciada por um sistema chamado CUPS. As impressoras modernas, especialmente as que se conectam pela rede, costumam seguir padrões de impressão sem *driver* e são detectadas automaticamente. Para os modelos mais antigos ou muito específicos, pode ser necessário um *driver* fornecido pelo fabricante. Alguns fabricantes publicam pacotes para Linux em seus sites; outros, não. O uso cotidiano de impressoras e scanners será visto no Módulo 4. Por ora, o que interessa é incluir a impressora na sua lista de verificação: anote marca e modelo exatos e pesquise antes de migrar um escritório inteiro.

### Leitores biométricos e outros periféricos específicos

Leitores de impressão digital em notebooks são uma categoria irregular: alguns modelos são suportados por uma biblioteca livre chamada `libfprint`, outros não têm suporte algum. Como o leitor de digitais é uma conveniência, e não uma necessidade, raramente impede a adoção do Linux; basta saber de antemão que talvez você continue digitando a senha.

Na mesma categoria de "verifique antes" estão: câmeras com reconhecimento facial por infravermelho, teclados e mouses com programas de configuração de iluminação, mesas digitalizadoras, placas de captura de vídeo, leitores de cartão inteligente e certificados digitais em *token* USB. Este último item merece destaque no contexto brasileiro, porque contadores, advogados e empresas usam certificados digitais diariamente. Muitos modelos de *token* e leitor têm suporte no Linux, mas a instalação pode envolver passos adicionais. Se o certificado digital faz parte do seu trabalho, confirme a compatibilidade do seu modelo específico com o fornecedor antes de qualquer migração.

O quadro a seguir sintetiza o grau de atenção que cada categoria costuma pedir.

::: quadro titulo=Componentes e grau de atenção antes da instalação
| Componente | Situação mais comum | O que verificar |
|---|---|---|
| Processador, memória e disco | funcionam sem intervenção | apenas se atendem aos requisitos |
| Rede cabeada e áudio | funcionam sem intervenção | teste rápido no modo *live* |
| Vídeo Intel ou AMD | *driver* livre no kernel | resolução e brilho no modo *live* |
| Vídeo NVIDIA | *driver* livre básico ou proprietário | modelo exato e forma de instalar o *driver* |
| Wi-Fi e Bluetooth | funcionam com *firmware* incluído | modelo do chip e teste no modo *live* |
| Impressoras e scanners | modelos de rede recentes funcionam bem | marca e modelo; suporte do fabricante |
| Biometria e certificados digitais | suporte irregular | modelo exato; orientação do fornecedor |
:::

::: atencao
Desconfie de respostas genéricas como "essa marca funciona" ou "essa marca não funciona". A compatibilidade depende do **chip** usado em cada modelo, e o mesmo fabricante pode vender dois produtos de aparência idêntica com chips diferentes. Sempre pesquise pelo modelo exato e, quando possível, pelos códigos de identificação do dispositivo, que você aprenderá a obter com `lspci` e `lsusb` ainda nesta aula.
:::

## Como verificar a compatibilidade antes de instalar

Agora que você sabe onde moram os riscos, vamos transformar esse conhecimento em um procedimento. A ideia é simples: reunir informações, consultar fontes confiáveis e, por fim, testar de verdade, tudo isso sem alterar um único arquivo do computador.

### Primeiro passo: identificar a máquina e seus componentes

Anote a marca e o modelo exato do computador. Em notebooks, essa informação fica em uma etiqueta na parte inferior do aparelho. Em seguida, liste os componentes principais: processador, quantidade de memória, tipo e tamanho do disco, placa de vídeo e placa de rede sem fio. No Windows, o "Gerenciador de Dispositivos" e a ferramenta "Informações do sistema" mostram esses dados. Se a máquina já roda Linux, os comandos da próxima seção fazem esse levantamento com muito mais precisão.

### Segundo passo: consultar fontes confiáveis

Com o modelo em mãos, procure informações nesta ordem de confiabilidade:

1. **Documentação oficial da distribuição.** O guia de instalação do Debian tem um capítulo inteiro sobre hardware suportado, que explica quais arquiteturas, processadores e tipos de dispositivo são atendidos [@debian_install]. A documentação do Ubuntu traz orientações equivalentes [@ubuntu_docs].
2. **Listas de hardware certificado.** Algumas empresas que mantêm distribuições testam modelos específicos de computadores em parceria com os fabricantes e publicam o resultado. A Canonical mantém uma lista pública de equipamentos certificados para o Ubuntu. Encontrar o seu modelo nela é um ótimo sinal; não encontrá-lo não significa incompatibilidade, apenas que ninguém fez o teste formal.
3. **Site do fabricante do computador ou do componente.** Verifique se há menção a Linux nas especificações ou na área de suporte.
4. **Comunidade.** Fóruns e listas de discussão oficiais das distribuições guardam relatos de quem já instalou no mesmo modelo. Use-os como complemento, lembrando que relatos antigos podem estar desatualizados: um problema de três anos atrás pode ter sido resolvido por uma versão mais nova do kernel.

### Terceiro passo: testar em modo *live*

Nenhuma pesquisa substitui o teste real. As principais distribuições oferecem imagens que iniciam o sistema completo a partir de um pendrive, usando apenas a memória do computador, sem tocar no disco. É o chamado modo *live*, assunto central da Aula 2. Nele você verifica, em poucos minutos, se a tela está na resolução correta, se o som sai, se o Wi-Fi encontra as redes, se o *touchpad* responde, se a câmera funciona e se o teclado está com o mapa de teclas certo.

A figura a seguir organiza os três passos, e os desdobramentos de cada um, em um único fluxo.

::: figura tipo=fluxo | titulo=Roteiro de verificação de compatibilidade
Identificar: anotar marca, modelo e componentes principais do computador
Conferir requisitos: comparar processador, memória e disco com a documentação oficial
Pesquisar: consultar documentação, listas de certificação, fabricante e comunidade
Testar: iniciar em modo live e experimentar vídeo, som, rede e periféricos
Registrar: anotar o que funcionou, o que falhou e o que precisa de driver adicional
Decidir: instalar, instalar com ressalvas ou escolher outra distribuição
:::

::: exemplo Pesquisa de compatibilidade bem feita
João comprou um notebook usado e quer instalar o Ubuntu. Em vez de pesquisar "notebook marca X funciona com Linux?", ele seguiu o roteiro.

1. Anotou o modelo exato que estava na etiqueta inferior.
2. No Windows, abriu o Gerenciador de Dispositivos e anotou a placa de vídeo (gráficos integrados Intel) e o adaptador de rede sem fio (um chip Realtek, com o código do modelo).
3. Consultou a lista de hardware certificado do Ubuntu: o modelo exato não estava lá, mas um modelo da mesma linha, sim.
4. Pesquisou o código do chip de rede sem fio junto com o nome da distribuição e encontrou, na documentação e em relatos da comunidade, a informação de que o *driver* faz parte do kernel nas versões recentes.
5. Decidiu testar no modo *live* antes de instalar e levou um cabo de rede por precaução.

Resultado: uma hora de preparação, nenhuma surpresa durante a instalação.
:::

## Requisitos mínimos e recomendados

Toda distribuição publica os requisitos de hardware para sua instalação. É fundamental entender o que esses números significam, porque eles são frequentemente mal interpretados.

**Requisito mínimo** é o limite abaixo do qual o projeto não garante que o sistema instale ou funcione. **Requisito recomendado** é a configuração com a qual o uso é confortável para tarefas comuns. Entre um e outro há uma zona em que o sistema funciona, mas com lentidão. E acima do recomendado está o que você realmente quer se pretende manter um navegador com muitas abas, uma suíte de escritório e uma videochamada abertos ao mesmo tempo.

Outro ponto importante: os requisitos dependem muito do **ambiente gráfico**. O mesmo Debian pode ser instalado sem interface gráfica, para funcionar como servidor, ocupando uma fração da memória que ocuparia com um ambiente de desktop completo. Os ambientes gráficos e seu consumo de recursos são tema do Módulo 4.

### O que dizem as fontes oficiais

Vejamos os números publicados pelos dois projetos que usamos como referência neste curso. Para o Debian 13, o guia de instalação apresenta uma tabela de requisitos mínimos recomendados que distingue a instalação sem desktop da instalação com desktop. Para a instalação com desktop, o guia indica 1 GB de memória como mínimo, 2 GB como recomendado e 10 GB de espaço em disco, e observa que um processador da classe Pentium 4 de 1 GHz é o mínimo recomendado para um sistema de desktop [@debian_install]. O próprio guia ressalva que esses valores são um piso: o consumo real depende do ambiente gráfico escolhido e dos programas utilizados.

Para o Ubuntu Desktop 26.04 LTS, as notas de lançamento indicam processador de dois núcleos de 2 GHz ou superior, 6 GB de memória e 25 GB de espaço livre em disco [@m3_ubuntu_notas]. A diferença em relação ao Debian não significa que um sistema seja "mais pesado" por natureza: o Ubuntu publica números pensados para a experiência completa com seu ambiente gráfico padrão, enquanto o Debian informa o piso para uma instalação com desktop genérica.

A tabela a seguir coloca esses valores lado a lado.

::: tabela titulo=Requisitos oficiais para instalação com desktop | fonte=@debian_install
| Item | Debian 13 com desktop | Ubuntu Desktop 26.04 LTS |
|---|---|---|
| Processador | classe Pentium 4 de 1 GHz ou superior | dois núcleos de 2 GHz ou superior |
| Memória mínima | 1 GB | 6 GB |
| Memória recomendada | 2 GB | não distingue mínimo de recomendado |
| Espaço em disco | 10 GB | 25 GB |
:::

Os dados do Ubuntu nessa tabela vêm das notas de lançamento da versão [@m3_ubuntu_notas]. Requisitos mudam a cada versão. Antes de instalar, consulte sempre a página oficial da versão que você vai usar, em vez de confiar em números memorizados ou em tutoriais antigos.

::: atencao
Não confunda "instala" com "é agradável de usar". Um computador com 2 GB de memória pode receber o Debian com um ambiente gráfico leve e servir bem para digitação de textos e navegação básica, mas terá dificuldade com navegadores modernos carregando páginas pesadas. O maior consumidor de memória em um computador de uso doméstico, hoje, não é o sistema operacional: é o navegador de internet.
:::

### Uma referência prática para decidir

Como traduzir os números oficiais em uma decisão? A orientação a seguir é uma sugestão didática para uso doméstico e de escritório; ela não substitui a documentação oficial, mas ajuda a pensar.

- **Memória abaixo do recomendado pela distribuição desejada**: escolha uma distribuição ou um ambiente gráfico mais leve, como os que você verá no Módulo 4, e mantenha poucos programas abertos.
- **Memória igual ou pouco acima do recomendado**: o uso cotidiano será viável; evite dezenas de abas no navegador.
- **Folga de memória e disco do tipo SSD**: qualquer distribuição de uso geral funcionará com conforto.

O tipo de disco merece um comentário à parte. A troca de um disco rígido mecânico por uma unidade de estado sólido, o SSD, costuma ser a melhoria de maior efeito percebido em computadores antigos, em qualquer sistema operacional, porque reduz drasticamente o tempo de inicialização e de abertura de programas. Em um projeto de reaproveitamento de máquinas, vale considerar esse investimento antes de concluir que o computador "não presta mais".

::: exemplo Interpretando requisitos em uma situação real
Uma associação de moradores recebeu a doação de dois computadores e quer usá-los em um telecentro.

- Máquina A: processador de dois núcleos de 64 bits, 4 GB de memória, disco rígido de 500 GB.
- Máquina B: processador de quatro núcleos de 64 bits, 8 GB de memória, SSD de 240 GB.

Análise: a máquina B atende com folga aos requisitos das duas distribuições da tabela. A máquina A atende aos requisitos do Debian com desktop, mas fica abaixo da memória indicada para o Ubuntu Desktop na versão LTS consultada. Para a máquina A, as opções razoáveis são o Debian com um ambiente gráfico leve ou um dos sabores oficiais do Ubuntu que usam ambientes mais econômicos, conferindo os requisitos de cada um na respectiva página oficial. Se houver verba, a troca do disco rígido por um SSD melhorará bastante a experiência.
:::

## Comandos de inventário

Chegamos à parte mais prática da aula. Os seis comandos a seguir são o estetoscópio de quem trabalha com Linux: servem para conhecer a máquina antes de instalar (em modo *live*), para preencher um chamado de suporte, para decidir uma compra de memória e para descobrir por que algo não funciona. Para cada um, você verá a sintaxe, um exemplo de saída e a leitura comentada. As saídas são de um notebook de exemplo; na sua máquina, os valores serão outros, mas a estrutura será a mesma.

### `uname -a`: a identidade do sistema em execução

O comando `uname` (de *Unix name*) mostra informações sobre o kernel em execução. Com a opção `-a`, exibe tudo de uma vez [@coreutils_manual].

```
$ uname -a
Linux notebook 6.12.0-amd64 #1 SMP PREEMPT_DYNAMIC Debian 6.12.38-1
(2025-07-16) x86_64 GNU/Linux
```

Leia da esquerda para a direita:

- `Linux`: nome do kernel;
- `notebook`: nome da máquina na rede;
- `6.12.0-amd64`: versão do kernel em uso, com o sufixo da arquitetura;
- `#1 SMP PREEMPT_DYNAMIC Debian 6.12.38-1 (2025-07-16)`: dados de compilação do kernel; `SMP` indica suporte a múltiplos processadores;
- `x86_64`: arquitetura da máquina;
- `GNU/Linux`: nome do sistema operacional.

As opções mais úteis isoladamente são `uname -r`, que mostra só a versão do kernel, e `uname -m`, que mostra só a arquitetura. A versão do kernel é a primeira informação que alguém vai pedir quando você relatar um problema de hardware, porque o suporte a dispositivos novos chega a cada nova versão.

Note que `uname` informa o kernel, não a distribuição. Para saber qual distribuição e versão estão em uso, consulte o arquivo `/etc/os-release`:

```
$ cat /etc/os-release | head -n 3
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
VERSION_ID="13"
```

### `lscpu`: o processador em detalhes

O comando `lscpu` reúne as informações do processador em um formato fácil de ler. A saída completa é longa; veja as linhas mais importantes.

::: figura tipo=terminal | titulo=Saída resumida do comando lscpu
$ lscpu
Arquitetura:              x86_64
Modo(s) operacional da CPU: 32-bit, 64-bit
CPU(s):                   8
Thread(s) per núcleo:     2
Núcleo(s) por soquete:    4
Soquete(s):               1
ID de fornecedor:         GenuineIntel
Nome do modelo:           Intel(R) Core(TM) i5-10210U CPU @ 1.60GHz
CPU MHz máx.:             4200,0000
Virtualização:            VT-x
Cache de L3:              6 MiB
:::

Como interpretar:

- **Arquitetura** e **Modo(s) operacional**: `x86_64` com suporte a `64-bit` confirma que a máquina aceita a imagem `amd64`. Se aparecesse apenas `32-bit`, seria um processador antigo, sem suporte nas versões atuais das principais distribuições.
- **CPU(s)**: é o número de processadores lógicos que o sistema enxerga, neste caso 8. Esse número é o produto das três linhas seguintes: 1 soquete × 4 núcleos × 2 *threads* por núcleo.
- **Núcleo(s) por soquete**: são os núcleos físicos, as unidades de processamento reais dentro do chip.
- **Thread(s) per núcleo**: valor 2 indica que cada núcleo físico se apresenta ao sistema como dois processadores lógicos, tecnologia que melhora o aproveitamento em tarefas simultâneas.
- **Nome do modelo**: é o que você usa para pesquisar as especificações no site do fabricante.
- **Virtualização**: a presença de `VT-x` (em processadores Intel) ou `AMD-V` (em processadores AMD) indica que o processador oferece recursos para executar máquinas virtuais com bom desempenho. Guarde essa informação: ela será essencial na Aula 5.

O rótulo de cada linha pode aparecer em português ou em inglês, conforme o idioma do sistema, e a tradução nem sempre é completa, como se vê na mistura de termos da figura. A ordem e o significado são os mesmos.

### `free -h`: a memória

O comando `free` mostra o uso da memória principal e da área de troca. A opção `-h` (de *human-readable*) apresenta os valores em unidades legíveis, em vez de números enormes em kibibytes.

```
$ free -h
             total     usada     livre  compart.  buff/cache  disponível
Mem.:        7,6Gi     2,1Gi     3,2Gi     312Mi       2,6Gi       5,5Gi
Swap:        2,0Gi        0B     2,0Gi
```

Esta é a saída que mais gera interpretações equivocadas, então vamos com calma.

- **total**: memória instalada que o sistema pode usar. Um computador vendido com "8 GB" costuma mostrar um valor um pouco menor, porque parte é reservada ao hardware, como os gráficos integrados, e porque o comando usa unidades binárias (`Gi` significa gibibyte).
- **usada**: memória efetivamente ocupada por programas.
- **livre**: memória que não está sendo usada para absolutamente nada.
- **buff/cache**: memória que o kernel está usando para guardar cópias de arquivos lidos recentemente do disco, a fim de acelerar o próximo acesso. Essa memória é devolvida imediatamente quando um programa precisa dela.
- **disponível**: estimativa de quanta memória pode ser entregue a novos programas sem recorrer à área de troca. **É esta a coluna que responde à pergunta "ainda tenho memória?"**.
- **Swap**: a área de troca em disco, que estudaremos na Aula 3.

O erro clássico do iniciante é olhar a coluna "livre", ver um valor baixo e concluir que o computador está sem memória. No Linux, memória livre é memória desperdiçada: o kernel aproveita o que está ocioso como cache de disco para deixar o sistema mais rápido [@ward2021]. No exemplo, apesar de apenas 3,2 GiB estarem "livres", há 5,5 GiB disponíveis.

### `lsblk`: discos e partições

O comando `lsblk` (de *list block devices*) lista os dispositivos de armazenamento e suas partições em forma de árvore. É o comando mais importante para a Aula 3, e o mais importante de todos para evitar gravar dados no disco errado.

::: figura tipo=terminal | titulo=Saída do comando lsblk em um notebook com pendrive conectado
$ lsblk
NAME        MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
sda           8:0    1  28,9G  0 disk
└─sda1        8:1    1  28,9G  0 part /media/maria/PENDRIVE
nvme0n1     259:0    0 238,5G  0 disk
├─nvme0n1p1 259:1    0   512M  0 part /boot/efi
├─nvme0n1p2 259:2    0   234G  0 part /
└─nvme0n1p3 259:3    0     4G  0 part [SWAP]
:::

Leitura coluna por coluna:

- **NAME**: o nome do dispositivo. Discos SATA e pendrives USB aparecem como `sda`, `sdb`, `sdc`, na ordem em que são detectados. Unidades do tipo NVMe aparecem como `nvme0n1`. As partições recebem um número ao final: `sda1`, ou `nvme0n1p1` no caso do NVMe. Esses nomes correspondem a arquivos em `/dev`, como `/dev/sda`.
- **RM**: o valor 1 indica dispositivo removível. No exemplo, `sda` é o pendrive.
- **SIZE**: tamanho do disco ou da partição.
- **RO**: o valor 1 indicaria um dispositivo somente leitura.
- **TYPE**: `disk` para o disco inteiro, `part` para partição.
- **MOUNTPOINTS**: onde aquela partição está montada, isto é, em que pasta da árvore de diretórios seu conteúdo aparece. O conceito de ponto de montagem será detalhado na Aula 3.

No exemplo, o notebook tem um SSD NVMe de 238,5 GiB dividido em três partições (a partição do sistema EFI, a raiz e a área de troca) e um pendrive de 28,9 GiB. Uma variação útil é `lsblk -f`, que acrescenta o tipo de sistema de arquivos e o rótulo de cada partição, e `lsblk -o NAME,SIZE,MODEL`, que mostra o modelo de cada disco.

::: atencao
Os nomes `sda`, `sdb` e seguintes **não são fixos**. Um pendrive pode ser `sdb` hoje e `sdc` amanhã, dependendo do que mais estiver conectado. Antes de qualquer operação que grave diretamente em um dispositivo, execute `lsblk` e confirme pelo tamanho e pelo modelo que você está olhando para o disco certo. Voltaremos a este alerta, com toda a ênfase, na Aula 2.
:::

### `lspci`: dispositivos internos

O comando `lspci` lista os dispositivos conectados ao barramento PCI, que é onde ficam as placas internas: vídeo, rede, áudio, controladoras de disco. Ele faz parte do pacote `pciutils`, presente na instalação padrão das distribuições de uso geral.

```
$ lspci
00:00.0 Host bridge: Intel Corporation Comet Lake-U v1 4c Host Bridge
00:02.0 VGA compatible controller: Intel Corporation CometLake-U GT2
        [UHD Graphics] (rev 02)
00:14.0 USB controller: Intel Corporation Comet Lake PCH-LP USB 3.1 xHCI
00:14.3 Network controller: Intel Corporation Comet Lake PCH-LP CNVi WiFi
00:1f.3 Audio device: Intel Corporation Comet Lake PCH-LP cAVS
02:00.0 Ethernet controller: Realtek Semiconductor Co., Ltd. RTL8111/8168
```

Cada linha tem três partes: o endereço do dispositivo no barramento (`00:02.0`), a classe (`VGA compatible controller`, isto é, placa de vídeo) e a descrição com fabricante e modelo. Em poucos segundos você descobre que este notebook tem gráficos integrados Intel, rede sem fio Intel, áudio Intel e rede cabeada Realtek.

Duas opções transformam o `lspci` em uma ferramenta de diagnóstico. A opção `-nn` acrescenta os códigos numéricos de fabricante e produto, entre colchetes, que são a forma mais precisa de pesquisar compatibilidade. A opção `-k` mostra qual módulo do kernel está cuidando de cada dispositivo:

```
$ lspci -nnk | grep -A 3 "Network controller"
00:14.3 Network controller [0280]: Intel Corporation Comet Lake PCH-LP
        CNVi WiFi [8086:02f0]
        Subsystem: Intel Corporation Wi-Fi 6 AX201 [8086:0074]
        Kernel driver in use: iwlwifi
        Kernel modules: iwlwifi
```

O par `[8086:02f0]` é a identidade do dispositivo: `8086` é o código da Intel, e `02f0`, o do produto. A linha `Kernel driver in use: iwlwifi` confirma que há um *driver* carregado e funcionando. Se essa linha não aparecer para algum dispositivo, é sinal de que o kernel o detectou, mas não tem (ou não carregou) um *driver* para ele. Esse é o primeiro teste a fazer quando uma placa "não funciona".

### `lsusb`: dispositivos USB

O `lsusb`, do pacote `usbutils`, faz o mesmo para o barramento USB. Vale lembrar que muitos componentes internos de notebooks, como a câmera, o Bluetooth e o leitor de digitais, são ligados internamente por USB e aparecem aqui, não no `lspci`.

```
$ lsusb
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 002: ID 046d:c077 Logitech, Inc. Mouse
Bus 001 Device 003: ID 0c45:6a09 Microdia Integrated_Webcam_HD
Bus 001 Device 004: ID 8087:0026 Intel Corp. AX201 Bluetooth
Bus 001 Device 007: ID 0781:5567 SanDisk Corp. Cruzer Blade
Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
```

Em cada linha você encontra o barramento, o número do dispositivo, o identificador no formato `fabricante:produto` e a descrição. As linhas com `root hub` representam as próprias controladoras USB do computador. O restante são os dispositivos: um mouse, a câmera integrada, o adaptador Bluetooth e um pendrive.

Um uso prático muito comum: conectar um aparelho, executar `lsusb` e verificar se ele aparece. Se aparece, o hardware e o cabo estão em ordem, e a questão passa a ser de *driver*. Se não aparece, o problema é físico: cabo, porta ou o próprio aparelho.

O quadro a seguir resume os seis comandos para consulta rápida.

::: quadro titulo=Comandos de inventário de hardware | fonte=@barrett2024
| Comando | O que mostra | Quando usar |
|---|---|---|
| `uname -a` | kernel, versão e arquitetura | relatar problemas; escolher imagem |
| `lscpu` | modelo, núcleos e recursos do processador | conferir 64 bits e virtualização |
| `free -h` | memória total, usada e disponível | avaliar requisitos e lentidão |
| `lsblk` | discos, partições e pontos de montagem | antes de particionar ou gravar mídia |
| `lspci -nnk` | placas internas, códigos e *drivers* | pesquisar compatibilidade de vídeo e rede |
| `lsusb` | dispositivos USB e seus códigos | verificar periféricos e adaptadores |
:::

::: saiba Outras ferramentas de inventário
Além dos seis comandos desta aula, existem ferramentas que reúnem tudo em um único relatório, como `lshw` e `inxi`, que podem precisar ser instaladas, e `dmidecode`, que lê informações gravadas pelo fabricante na placa-mãe, como o modelo do computador e os pentes de memória instalados. Os ambientes gráficos também oferecem uma tela "Sobre" nas configurações, com um resumo do hardware. Para o dia a dia, os seis comandos estudados resolvem a maior parte das necessidades e estão disponíveis em praticamente qualquer instalação [@barrett2024].
:::

## Montando a ficha técnica de um computador

Para fechar o conteúdo, vamos juntar tudo em um procedimento que você poderá repetir em qualquer máquina: a produção de uma **ficha técnica**. Trata-se de um documento curto, de uma página, que registra o que o computador tem e como o Linux o reconhece. Parece burocracia, mas quem administra mais de um computador, em uma escola, em um escritório ou em casa, agradece por ter esse registro quando precisa comprar uma peça, pedir ajuda ou planejar uma migração.

### O que registrar

Uma boa ficha técnica responde a sete perguntas:

1. Qual é a marca e o modelo do computador?
2. Qual é o processador, quantos núcleos tem e é de 64 bits?
3. Quanta memória há instalada?
4. Quais discos existem, de que tamanho e de que tipo?
5. Qual é a placa de vídeo e qual *driver* está em uso?
6. Quais são as placas de rede, cabeada e sem fio, e quais *drivers* estão em uso?
7. Há periféricos especiais, como impressora, leitor biométrico ou certificado digital?

### Um exemplo resolvido

Veja como Maria preencheu a ficha do seu notebook usando apenas os comandos desta aula. Ela executou os comandos em modo *live*, antes de instalar qualquer coisa.

::: exemplo Ficha técnica preenchida
Comandos executados e informações extraídas:

```
$ uname -m
x86_64
$ lscpu | grep "Nome do modelo"
Nome do modelo:           Intel(R) Core(TM) i5-10210U CPU @ 1.60GHz
$ free -h | grep Mem
Mem.:        7,6Gi     2,1Gi     3,2Gi     312Mi       2,6Gi       5,5Gi
$ lsblk -d -o NAME,SIZE,ROTA,MODEL
NAME     SIZE ROTA MODEL
sda     28,9G    1 Cruzer Blade
nvme0n1 238,5G   0 KINGSTON SNV2S250G
```

Ficha resultante:

- Arquitetura: 64 bits, imagem `amd64`.
- Processador: Intel Core i5-10210U, 4 núcleos, 8 processadores lógicos, com suporte a virtualização.
- Memória: 8 GB nominais (7,6 GiB utilizáveis).
- Armazenamento: um SSD NVMe de 250 GB nominais. A coluna `ROTA` com valor 0 indica disco não rotativo, isto é, SSD; o `sda` é o pendrive do modo *live*.
- Vídeo: Intel UHD Graphics, *driver* livre do kernel.
- Rede sem fio: Intel Wi-Fi 6 AX201, *driver* `iwlwifi`, funcionando.
- Rede cabeada: Realtek RTL8111/8168, funcionando.
- Conclusão: atende aos requisitos das distribuições consultadas; nenhum componente exige *driver* adicional.
:::

No comando `lsblk -d -o NAME,SIZE,ROTA,MODEL`, a opção `-d` mostra apenas os discos, sem as partições, e a opção `-o` escolhe as colunas. O comando `grep`, usado para filtrar apenas as linhas que interessam, será estudado no Módulo 5; por enquanto, basta saber que ele mostra somente as linhas que contêm o texto indicado.

### Quando um componente não é reconhecido

E se a ficha revelar um problema? Suponha que o `lspci -k` mostre a placa de rede sem fio sem a linha `Kernel driver in use`. O raciocínio de diagnóstico segue uma ordem:

1. **O dispositivo aparece em `lspci` ou `lsusb`?** Se não aparece, o problema é físico ou de configuração na tela de configuração do computador, onde o componente pode estar desativado.
2. **Há um *driver* associado?** Se o dispositivo aparece, mas sem *driver*, pesquise o código `fabricante:produto` junto com o nome da distribuição. Pode ser que o *driver* exista em um kernel mais recente ou em um pacote adicional.
3. **Há mensagens sobre *firmware*?** Execute `sudo dmesg | grep -i firmware`. Mensagens indicando falha ao carregar um arquivo de *firmware* informam exatamente o nome do arquivo que falta, e a solução costuma ser instalar o pacote de *firmware* correspondente.
4. **O dispositivo está bloqueado?** Em notebooks, uma tecla de função ou um interruptor pode desligar o rádio do Wi-Fi e do Bluetooth.

Essa sequência, do físico para o lógico, é um padrão de diagnóstico que você usará durante todo o curso: primeiro confirme que a peça existe para o sistema, depois que há *driver*, depois que há *firmware* e só então investigue configurações.

## Atividades de aprendizagem

### Atividade prática

**Tema:** levantamento de hardware e análise de compatibilidade de um computador real.

**Material necessário:** um computador ao qual você tenha acesso (o seu, o da família, o do trabalho, com autorização) e um caderno ou editor de textos para anotações. Se você já tem um sistema Linux disponível, use os comandos da aula. Se ainda não tem, faça as etapas 1 a 4 com as ferramentas do sistema atual e reserve a etapa 5 para depois da Aula 2.

**Roteiro:**

1. Localize a etiqueta do computador e anote a marca e o modelo exatos. Se for um computador montado, anote a marca e o modelo da placa-mãe, se estiver visível, ou registre "montado".
2. Levante os componentes principais. No Windows, use "Informações do sistema" (para processador, memória e tipo do sistema) e "Gerenciador de Dispositivos" (para adaptadores de vídeo e de rede). Anote o nome completo de cada item, exatamente como aparece.
3. Determine a arquitetura do processador e escreva qual imagem de instalação seria a correta (`amd64` ou `arm64`), justificando em uma frase.
4. Escolha duas distribuições entre as estudadas no Módulo 2. Localize, no site oficial de cada uma, os requisitos de hardware da versão vigente. Monte um quadro com três colunas: requisito, valor exigido e valor da sua máquina. Indique, para cada linha, se a máquina atende, atende com ressalva ou não atende.
5. Se tiver Linux disponível (instalado, em máquina virtual ou em modo *live*), execute `uname -a`, `lscpu`, `free -h`, `lsblk`, `lspci -nnk` e `lsusb`. Copie as saídas para um arquivo de texto.
6. A partir das saídas, preencha a ficha técnica com as sete perguntas apresentadas na seção anterior. Para a placa de vídeo e para as placas de rede, anote também o código `fabricante:produto` e o *driver* em uso.
7. Escolha o componente que lhe parecer mais arriscado (em geral, a placa de rede sem fio ou a placa de vídeo dedicada) e pesquise sua compatibilidade, usando o modelo exato ou o código. Registre a fonte consultada e a conclusão.
8. Redija um parecer de cinco a dez linhas respondendo: este computador é adequado para receber Linux? Com qual distribuição? Com quais ressalvas?

**Produto final:** um documento de uma a duas páginas contendo a ficha técnica, o quadro comparativo de requisitos e o parecer. Guarde-o: ele será usado nas atividades das próximas aulas.

### Exercícios de fixação

**Questão 1.** Um site de distribuição oferece as imagens `amd64` e `arm64`. Um aluno tem um notebook com processador Intel Core i5 e afirma que não pode usar a imagem `amd64` porque seu processador não é AMD. Explique por que ele está enganado.

**Questão 2.** Assinale a alternativa que descreve corretamente a diferença entre *driver* e *firmware*.
a) O *driver* é executado dentro do dispositivo, e o *firmware*, pelo processador do computador.
b) O *driver* é parte do sistema operacional e traduz pedidos para o dispositivo; o *firmware* é o programa executado pelo próprio dispositivo.
c) São dois nomes para o mesmo arquivo, usados por distribuições diferentes.
d) O *firmware* é sempre software livre, e o *driver* é sempre proprietário.
e) O *driver* só existe em dispositivos USB, e o *firmware*, apenas em placas internas.

**Questão 3.** Na saída de `free -h`, a coluna "livre" mostra 400 Mi e a coluna "disponível" mostra 4,1 Gi. O computador está prestes a ficar sem memória? Justifique.

**Questão 4.** Qual comando você usaria para descobrir qual módulo do kernel está controlando a placa de vídeo de um computador?
a) `free -h`
b) `lsblk -f`
c) `uname -r`
d) `lspci -k`
e) `lscpu`

**Questão 5.** Explique por que o Debian passou a incluir arquivos de *firmware* não livres em suas imagens oficiais de instalação e que problema prático essa decisão resolveu para o iniciante.

**Questão 6.** A saída de `lscpu` em uma máquina mostra: Soquete(s): 1; Núcleo(s) por soquete: 6; Thread(s) per núcleo: 2. Quantos processadores lógicos o sistema enxerga? Mostre o cálculo.

**Questão 7.** Um adaptador Wi-Fi USB foi conectado, mas a rede sem fio não aparece. O comando `lsusb` lista o adaptador normalmente. O que essa informação permite concluir, e qual seria o próximo passo do diagnóstico?

**Questão 8.** Assinale a alternativa correta sobre requisitos mínimos e recomendados.
a) Atender ao requisito mínimo garante uso confortável com qualquer programa.
b) Os requisitos são iguais para todas as distribuições, pois todas usam o mesmo kernel.
c) O requisito mínimo indica o limite abaixo do qual o funcionamento não é garantido; o recomendado indica uma configuração confortável para uso comum.
d) Requisitos de hardware não mudam entre versões de uma mesma distribuição.
e) O ambiente gráfico escolhido não influencia a quantidade de memória necessária.

### Pesquisa complementar orientada

1. Acesse o guia de instalação do Debian, no site oficial do projeto, e localize o capítulo sobre requisitos do sistema e hardware suportado. Produza um resumo de até quinze linhas com: as arquiteturas suportadas na versão estável, o que o guia diz sobre dispositivos que precisam de *firmware* e os requisitos de memória e disco para instalação com e sem desktop.
2. Acesse o site oficial do Ubuntu e localize a lista de hardware certificado. Pesquise o fabricante do seu computador (ou de um computador de sua escolha) e registre: quantos modelos aparecem, se o seu modelo está entre eles e para qual versão do Ubuntu foi feita a certificação. Escreva um parágrafo explicando o que significa, e o que não significa, um equipamento não constar na lista.
3. Na página do projeto do kernel Linux, verifique qual é a versão estável mais recente e qual é a versão de longo prazo mais recente. Compare com a versão exibida por `uname -r` em um sistema ao qual você tenha acesso e escreva um parágrafo explicando por que as distribuições estáveis não usam, em geral, a versão mais nova do kernel.

## Resumo da aula

Nesta aula você viu que o kernel Linux está presente em uma variedade enorme de equipamentos: computadores de mesa, notebooks, servidores, placas ARM de baixo custo, celulares Android, roteadores, televisores e supercomputadores. Essa abrangência se deve ao fato de o kernel ser portátil entre arquiteturas de processador e altamente configurável. Para o usuário de computador pessoal, a arquitetura que interessa quase sempre é a x86 de 64 bits, chamada `amd64` no Debian e no Ubuntu, independentemente de o processador ser Intel ou AMD.

Você também aprendeu como o hardware é reconhecido: cada dispositivo se identifica por códigos, o kernel carrega o módulo que contém o *driver* adequado e, quando necessário, envia ao dispositivo um arquivo de *firmware*. A maior parte dos *drivers* já vem com o kernel, o que explica por que tantas máquinas funcionam sem instalação adicional. Os pontos de atenção se concentram em placas de vídeo NVIDIA, redes sem fio, impressoras antigas e periféricos específicos, como leitores biométricos e certificados digitais.

Por fim, você conheceu um método de verificação de compatibilidade (identificar, conferir requisitos, pesquisar, testar em modo *live*) e seis comandos de inventário que permitem levantar com precisão as características de qualquer computador.

Pontos-chave:

- O kernel Linux roda de sistemas embarcados a supercomputadores; distribuições de uso geral incluem o máximo de *drivers* possível.
- `amd64` é o nome da arquitetura x86 de 64 bits, válida para processadores Intel e AMD; `arm64` é a ARM de 64 bits.
- *Driver* é o código do kernel que controla um dispositivo; módulo é o *driver* carregado sob demanda; *firmware* é o programa executado dentro do dispositivo.
- As imagens oficiais do Debian, desde a versão 12, incluem arquivos de *firmware* não livres para facilitar a instalação.
- Requisito mínimo não é sinônimo de uso confortável; consulte sempre a documentação oficial da versão que será instalada.
- `uname -a`, `lscpu`, `free -h`, `lsblk`, `lspci` e `lsusb` formam o conjunto básico de inventário.
- Na saída de `free -h`, a coluna que indica a memória realmente utilizável é "disponível", não "livre".
- Pesquise compatibilidade pelo modelo exato e pelo código `fabricante:produto`, e confirme com um teste em modo *live*.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Nomes de pessoas e instituições são inventados.*

**O laboratório da Escola Municipal Professora Dalva Nogueira**

A Escola Municipal Professora Dalva Nogueira, localizada em um município de porte médio do interior de Minas Gerais, tem um laboratório de informática com dezoito computadores de mesa. As máquinas foram recebidas em dois lotes. Dez delas, compradas há cerca de nove anos, têm processador de dois núcleos de 64 bits, 4 GB de memória e disco rígido de 500 GB. As outras oito chegaram há quatro anos, por doação de um banco que renovou seu parque: processador de quatro núcleos, 8 GB de memória e SSD de 240 GB. Todas usam gráficos integrados e rede cabeada. Não há placas de rede sem fio.

O sistema operacional instalado nas máquinas mais antigas deixou de receber atualizações de segurança, e a secretaria de educação informou que não há previsão orçamentária para novas licenças nem para a compra de computadores no próximo ano. A diretora, Sônia Arruda, pediu ao professor de matemática Renato Lacerda, que tem alguma familiaridade com informática, um parecer sobre a possibilidade de usar Linux no laboratório.

Renato começou pelo caminho mais rápido: perguntou em um grupo de mensagens de professores se "Linux funciona em computador antigo". Recebeu respostas contraditórias. Um colega disse que "roda em qualquer coisa"; outro, que tentou instalar em casa e "nada funcionou". Percebendo que opiniões não o ajudariam a assinar um parecer, Renato decidiu levantar dados.

Ele preparou um pendrive com uma distribuição em modo *live* e iniciou uma máquina de cada lote. Em cada uma, executou `lscpu`, `free -h`, `lsblk` e `lspci -k`, e fotografou as saídas com o celular. Constatou que os dois lotes tinham processadores de 64 bits, que todas as placas de vídeo, de rede e de áudio apareciam com a linha de *driver* em uso e que o som e a rede funcionavam. Notou também que, nas máquinas mais antigas, o navegador demorava bastante para abrir a partir do pendrive.

Em seguida, consultou os requisitos oficiais de duas distribuições. Verificou que as máquinas do lote mais novo atendiam com folga a ambas. As do lote antigo atendiam aos requisitos de uma delas com desktop, mas ficavam abaixo da memória indicada para a outra em sua edição principal.

Havia, porém, dois equipamentos que Renato não tinha considerado no início. O laboratório conta com uma impressora multifuncional a laser, com cerca de dez anos, ligada por USB a uma das máquinas, e com um projetor interativo cuja caneta depende de um programa do fabricante. A impressora foi reconhecida no modo *live*, mas a função de scanner não apareceu. Quanto ao projetor, a imagem foi exibida normalmente, porém não havia versão do programa da caneta para Linux no site do fabricante.

Renato também ouviu a professora de língua portuguesa, Cláudia Beltrão, que usa o laboratório para produção de textos e teme que os arquivos dos alunos, salvos em um formato específico de uma suíte de escritório proprietária, deixem de abrir. E conversou com o técnico da secretaria, que visita a escola uma vez por mês e declarou não ter experiência com Linux.

Com tudo isso em mãos, Renato precisa redigir o parecer. Ele sabe que o hardware principal é compatível, que há uma diferença relevante entre os dois lotes, que dois periféricos têm pendências e que existem preocupações que não são de hardware, mas de pessoas e de rotinas.

**Questões para reflexão**

1. Que diferença houve entre a primeira abordagem de Renato (perguntar no grupo) e a segunda (levantar dados com comandos de inventário e documentação oficial)? Por que a segunda sustenta melhor um parecer?
2. Considerando os dois lotes de máquinas, seria adequado adotar a mesma distribuição e o mesmo ambiente gráfico em todas? Que critérios você usaria para decidir, e que vantagem haveria em padronizar?
3. Como você trataria as pendências da função de scanner e da caneta do projetor interativo? Elas inviabilizam o projeto, ou é possível planejar alternativas?
4. As preocupações da professora Cláudia e do técnico da secretaria não são problemas de compatibilidade de hardware. Que lugar elas devem ocupar no parecer?
5. Que investimento de baixo custo poderia melhorar a experiência nas dez máquinas mais antigas, e como Renato poderia demonstrar esse ganho à diretora antes de pedir a compra para todas?
