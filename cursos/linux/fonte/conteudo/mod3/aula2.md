# Preparação: mídia de instalação e modo live

## Objetivos de aprendizagem

- Planejar e executar uma cópia de segurança dos dados pessoais antes de qualquer procedimento de instalação, aplicando a regra 3-2-1.
- Obter a imagem ISO de uma distribuição em fonte oficial, escolhendo o tipo de imagem adequado à situação.
- Verificar a integridade e a autenticidade de uma imagem por meio de somas de verificação e de assinaturas digitais.
- Criar um pendrive inicializável com ferramentas gráficas e com o comando `dd`, reconhecendo os riscos envolvidos.
- Distinguir BIOS e UEFI, ajustar a ordem de inicialização e compreender o papel do Secure Boot.
- Iniciar o sistema em modo *live* e testar o hardware de forma sistemática antes de instalar.

## Introdução

Na aula anterior você aprendeu a examinar um computador e a prever se ele se dará bem com o Linux. Você terminou com uma ficha técnica e um parecer. Agora vamos dar o passo seguinte: preparar tudo o que é necessário para a instalação, sem ainda instalar. Pode parecer excesso de cautela dedicar uma aula inteira à preparação, mas a experiência de quem dá suporte mostra que a maior parte das histórias tristes de "perdi todos os meus arquivos instalando Linux" não aconteceu por culpa do instalador. Aconteceu porque alguém pulou a preparação.

Pense em uma reforma de cozinha. Antes de o pedreiro quebrar o primeiro azulejo, você tira a louça dos armários, guarda o que é frágil em outro cômodo, confere se o material chegou e se é o que foi comprado, e combina por onde o entulho vai sair. Instalar um sistema operacional é uma reforma no disco do computador. A louça são os seus arquivos; o material é a imagem de instalação; a conferência do material é a verificação de integridade.

Esta aula segue exatamente essa lógica. Começamos pelo que é insubstituível, os seus dados, e pela regra de backup mais conhecida do mundo. Depois, baixamos a imagem do sistema no lugar certo e aprendemos a comprovar que o arquivo recebido é idêntico ao publicado pelo projeto. Em seguida, gravamos a imagem em um pendrive, entendemos como o computador decide por onde iniciar e, finalmente, ligamos a máquina em modo *live*, que permite experimentar o Linux inteiro sem alterar nada no disco.

Ao final, você terá um pendrive testado, um backup conferido e uma lista de verificação preenchida. Com isso em mãos, a instalação da Aula 3 será um procedimento tranquilo, e não um salto no escuro.

## Backup antes de tudo

**Backup**, ou cópia de segurança, é uma cópia dos seus dados guardada em local diferente do original, feita para que você possa recuperá-los se o original se perder. A definição é simples, mas esconde duas exigências: a cópia precisa estar em **outro lugar** e precisa **funcionar** quando for necessária.

### Por que o backup vem antes da instalação

Durante a instalação de um sistema operacional, você vai lidar com partições. Uma escolha errada em uma única tela, como selecionar "apagar o disco inteiro" quando a intenção era usar apenas o espaço livre, elimina tudo em segundos, sem lixeira e sem "desfazer". Mesmo fazendo tudo certo, há riscos que não dependem de você: uma queda de energia no meio do redimensionamento de uma partição pode corromper os dados que estavam nela.

A regra que todo profissional segue é: **nunca inicie uma operação de particionamento sem ter um backup atualizado e testado do que não pode ser perdido**. Observe que isso vale mesmo que você pretenda manter o sistema atual ao lado do Linux, no esquema de *dual boot* que estudaremos na Aula 4.

### O que copiar

Programas podem ser reinstalados; o sistema operacional pode ser reinstalado. O que não pode ser recriado são os **seus dados**. Faça um inventário percorrendo esta lista:

- documentos, planilhas e apresentações, inclusive os que estão na área de trabalho e na pasta de downloads;
- fotos e vídeos pessoais;
- arquivos de trabalho de programas específicos, como projetos, bancos de dados locais e arquivos de programas contábeis;
- favoritos e senhas salvas no navegador, que podem ser sincronizados com uma conta ou exportados;
- e-mails armazenados localmente, se você usa um programa de e-mail em vez do navegador;
- certificados digitais em arquivo e suas senhas;
- chaves de licença de programas pagos que você precisará reinstalar;
- a chave de recuperação da criptografia de disco, se o sistema atual usa esse recurso, tema que retomaremos na Aula 4.

Um bom teste é perguntar: "se este computador fosse roubado hoje, do que eu sentiria falta amanhã?". Tudo o que entrar na resposta precisa estar no backup.

### A regra 3-2-1

A regra 3-2-1 é uma orientação prática consagrada entre administradores de sistemas e recomendada em materiais de segurança voltados ao público geral [@certbr]. Ela diz:

- tenha pelo menos **3** cópias dos seus dados (o original e mais duas);
- em pelo menos **2** tipos diferentes de mídia ou de dispositivo;
- com pelo menos **1** cópia guardada em outro local físico.

Cada número combate um tipo de risco. Três cópias protegem contra a falha simultânea de duas. Dois tipos de mídia protegem contra um defeito que afete uma tecnologia ou um lote específico de equipamentos. Uma cópia fora do local protege contra o que atinge o local inteiro: incêndio, enchente, furto, descarga elétrica.

A figura a seguir mostra uma forma simples de aplicar a regra em casa ou em um pequeno escritório.

::: figura tipo=comparativo | titulo=A regra 3-2-1 aplicada a um computador pessoal
Cópia 1 original | Fica no disco do computador; É a cópia de trabalho; Sujeita a erros do dia a dia
Cópia 2 local | HD externo ou pendrive grande; Guardada desconectada; Atualizada com frequência definida
Cópia 3 externa | Serviço de armazenamento em nuvem; Ou HD guardado em outro endereço; Protege contra furto e desastre
:::

Para a preparação da instalação, o mínimo aceitável é: os dados originais no computador, uma cópia em um HD externo ou pendrive e, para o que for realmente crítico, uma segunda cópia em um serviço de armazenamento em nuvem ou em outro dispositivo guardado em outro lugar.

::: atencao
Um backup que nunca foi testado é apenas uma esperança. Depois de copiar, desconecte o dispositivo, conecte-o em **outro** computador, se possível, e abra alguns arquivos de tipos diferentes: um documento, uma foto, uma planilha. Confira também se a quantidade de arquivos e o tamanho total das pastas copiadas correspondem aos originais. Só então considere o backup concluído.
:::

::: exemplo Backup de preparação em um escritório de contabilidade
Helena, contadora, vai instalar Linux no notebook que usa em casa. Antes de qualquer coisa, ela:

1. Listou o que não pode perder: a pasta de clientes, os arquivos do programa de imposto de renda dos últimos cinco anos, as fotos da família, o arquivo do certificado digital e o arquivo exportado com as senhas do navegador.
2. Copiou tudo para um HD externo, em uma pasta com a data no nome.
3. Enviou a pasta de clientes e o certificado, que são os itens mais críticos, também para o serviço de armazenamento em nuvem que ela já contratava.
4. Conectou o HD externo ao computador do escritório e abriu três arquivos de cada pasta para confirmar que estavam legíveis.
5. Comparou o número de arquivos e o tamanho total de cada pasta com os originais.
6. Desconectou o HD externo e o guardou em uma gaveta, longe do notebook.

Helena tem agora três cópias dos dados críticos, em dois tipos de mídia, uma delas fora de casa.
:::

As ferramentas de linha de comando para empacotar, compactar e sincronizar arquivos, como `tar` e `rsync`, e as estratégias de backup periódico serão estudadas no Módulo 6. Nesta etapa, copiar as pastas com o gerenciador de arquivos do sistema atual é suficiente, desde que você confira o resultado.

## Baixando a imagem ISO

Com os dados protegidos, vamos buscar o sistema. As distribuições são entregues na forma de uma **imagem ISO**: um arquivo único, com a extensão `.iso`, que contém a cópia exata de um disco de instalação, com toda a sua estrutura. O nome vem da norma ISO 9660, que define o formato dos discos ópticos de dados. Hoje quase ninguém grava essa imagem em um DVD; ela é escrita em um pendrive ou usada diretamente por uma máquina virtual, como faremos na Aula 5.

### Só do site oficial

A regra é curta: **baixe a imagem apenas do site oficial da distribuição ou de um espelho indicado por ele**. Sites de *download* genéricos, encurtadores de endereço e arquivos repassados por terceiros são um risco desnecessário. Uma imagem adulterada pode conter programas maliciosos instalados com privilégio total desde o primeiro minuto, e nenhuma ferramenta de segurança posterior resolverá isso com garantia.

Para as distribuições de referência deste curso, os endereços oficiais são os dos próprios projetos: o site do Debian e o site do Ubuntu, cujos endereços constam da documentação citada ao longo desta apostila [@debian_install @ubuntu_docs]. Digite o endereço diretamente no navegador, em vez de clicar no primeiro resultado patrocinado de um buscador, e confira se a conexão é segura, com o cadeado do navegador e o endereço escrito corretamente.

::: saiba O que são espelhos
Os arquivos de uma distribuição são grandes e baixados por muita gente ao mesmo tempo. Para distribuir essa carga, universidades, provedores e empresas hospedam cópias idênticas dos arquivos em seus próprios servidores, os chamados espelhos (*mirrors*). Há espelhos do Debian e do Ubuntu mantidos por instituições brasileiras, o que costuma tornar o *download* mais rápido. Como um espelho é administrado por terceiros, a garantia de que o arquivo é legítimo não vem do espelho: vem da verificação que você aprenderá na próxima seção.
:::

### Tipos de imagem

Ao chegar à página de *download*, você encontrará mais de um arquivo. Os tipos mais comuns são os seguintes.

- **Imagem de instalação via rede** (*netinst*): pequena, contém apenas o instalador e o sistema básico. O restante é baixado da internet durante a instalação. É a imagem que o Debian destaca em sua página principal. Exige conexão estável no momento de instalar.
- **Imagem *live***: inicia um sistema completo, com ambiente gráfico, diretamente do pendrive, e traz um instalador dentro dele. O Debian publica imagens *live* para vários ambientes gráficos. A imagem padrão do Ubuntu Desktop funciona dessa forma: ao iniciar, pergunta se você quer experimentar ou instalar.
- **Imagem completa** (DVD): contém uma grande seleção de pacotes, permitindo instalar sem internet. É útil em locais com conexão precária.
- **Imagem de servidor**: instalador sem ambiente gráfico, voltado a servidores.

O quadro a seguir ajuda na escolha.

::: quadro titulo=Tipos de imagem de instalação e quando escolher cada um | fonte=@debian_install
| Tipo | Característica | Indicada para |
|---|---|---|
| Instalação via rede | pequena; baixa pacotes ao instalar | quem tem internet estável na instalação |
| *Live* | sistema completo sem instalar | testar hardware e conhecer o sistema antes |
| Completa | muitos pacotes na própria mídia | locais sem internet ou com conexão lenta |
| Servidor | sem ambiente gráfico | servidores e máquinas sem monitor |
:::

Para quem está começando, a recomendação é a imagem ***live***, porque ela cumpre dois papéis de uma vez: permite testar a compatibilidade, como combinamos na aula anterior, e instalar em seguida. Confira também a arquitetura, que você já sabe identificar: para computadores comuns, `amd64`.

### Formas de baixar

Você pode baixar a imagem diretamente pelo navegador ou por meio de um arquivo *torrent* oferecido no site oficial. O protocolo BitTorrent divide o arquivo em pedaços, obtém esses pedaços de várias pessoas ao mesmo tempo e confere cada um automaticamente. Para arquivos grandes em conexões instáveis, costuma ser mais confiável do que o *download* direto, e ainda alivia os servidores do projeto. É um uso perfeitamente legítimo e incentivado pelas distribuições.

Qualquer que seja o método, anote o nome exato do arquivo baixado e a pasta onde ele ficou. Um nome típico é `debian-live-13.2.0-amd64-gnome.iso` ou `ubuntu-26.04-desktop-amd64.iso`. O número da revisão no nome muda a cada atualização da imagem; use sempre o que estiver publicado no momento do seu *download*.

## Verificando integridade e autenticidade

Você baixou um arquivo de alguns gigabytes. Duas perguntas precisam ser respondidas antes de usá-lo:

1. **Integridade**: o arquivo chegou completo e sem nenhum bit alterado, ou o *download* corrompeu alguma parte?
2. **Autenticidade**: o arquivo é realmente o que o projeto publicou, ou alguém colocou outro no lugar?

São perguntas diferentes, e cada uma tem sua ferramenta. Muita gente faz apenas a primeira verificação e acredita ter feito as duas. Vamos entender bem a diferença.

### Somas de verificação: a impressão digital do arquivo

Uma **função de resumo criptográfico**, ou função *hash*, é um cálculo que recebe um arquivo de qualquer tamanho e devolve uma sequência de tamanho fixo, chamada **soma de verificação** (*checksum*) ou *hash*. Esse cálculo tem três propriedades que o tornam útil: o mesmo arquivo sempre produz o mesmo resultado; qualquer alteração no arquivo, mesmo de um único bit, produz um resultado completamente diferente; e é impraticável fabricar de propósito dois arquivos diferentes com o mesmo resultado.

O algoritmo mais usado para esse fim é o **SHA-256**, que produz um resumo de 256 bits, escrito como 64 caracteres hexadecimais. Há também o SHA-512, com resumo maior. No Linux, os comandos correspondentes são `sha256sum` e `sha512sum`, que fazem parte das ferramentas básicas do sistema [@coreutils_manual].

Veja o comando em ação:

```
$ sha256sum ubuntu-26.04-desktop-amd64.iso
3f1c9a7e52d08b64c1e0a9f7d3b2586e4a71c09d5be8f6a2071c4e9d8b3a65f1
  ubuntu-26.04-desktop-amd64.iso
```

A saída traz o resumo calculado e o nome do arquivo, em uma única linha, que aqui foi quebrada em duas para caber na página. O valor acima é ilustrativo. O procedimento de verificação consiste em comparar o resumo que **você** calculou com o resumo que o **projeto** publicou. Se forem idênticos, caractere por caractere, o arquivo está íntegro.

As distribuições publicam os resumos de todas as imagens em um arquivo de texto, colocado na mesma pasta do servidor em que estão as imagens. No Ubuntu, esse arquivo se chama `SHA256SUMS`; no Debian, há os arquivos `SHA256SUMS` e `SHA512SUMS`. Em vez de comparar 64 caracteres a olho, deixe o próprio comando fazer a conferência, com a opção `-c` (de *check*):

```
$ sha256sum -c SHA256SUMS --ignore-missing
ubuntu-26.04-desktop-amd64.iso: SUCESSO
```

A opção `--ignore-missing` diz ao comando para ignorar as linhas que se referem a imagens que você não baixou. A resposta `SUCESSO` (ou `OK`, se o sistema estiver em inglês) indica que o resumo confere. Se o arquivo estiver corrompido, a resposta será `FALHOU`, e o caminho é apagar e baixar novamente [@m3_ubuntu_verificar].

::: exemplo Verificando o resumo no Windows
Se você está preparando a mídia a partir do Windows, não precisa instalar nada para calcular o SHA-256. Abra o PowerShell na pasta onde está a imagem e execute o comando `Get-FileHash`, informando o nome do arquivo:

```
PS> Get-FileHash .\ubuntu-26.04-desktop-amd64.iso -Algorithm SHA256
```

O comando exibe o resumo em letras maiúsculas. Abra o arquivo `SHA256SUMS` baixado do site oficial em um editor de textos, localize a linha da imagem que você baixou e compare os valores. A diferença entre maiúsculas e minúsculas não importa; todos os caracteres precisam coincidir.
:::

### Por que o resumo sozinho não prova a autenticidade

Imagine que um invasor consiga alterar os arquivos de um espelho e substituir a imagem por uma versão adulterada. Se ele tem esse poder, pode também substituir o arquivo `SHA256SUMS` por outro, com o resumo da imagem falsa. Você calcularia o resumo, compararia com o arquivo e veria `SUCESSO`. A soma de verificação protege contra **acidentes**; contra **adulteração intencional**, ela só vale se você tiver certeza de que o arquivo de resumos é legítimo.

É aqui que entra a assinatura digital.

### Assinatura digital com GPG: o conceito

A assinatura digital se baseia em **criptografia de chave pública**. Cada pessoa ou organização gera um par de chaves matematicamente relacionadas: a **chave privada**, guardada em segredo, e a **chave pública**, distribuída livremente. O que é assinado com a chave privada só pode ser conferido com a chave pública correspondente. Se a conferência dá certo, você tem duas garantias: o conteúdo não foi alterado depois de assinado e quem assinou possui a chave privada.

A ferramenta usada no mundo do software livre para isso é o **GnuPG**, também chamado de GPG, uma implementação livre do padrão OpenPGP. O mesmo mecanismo protege os pacotes que o APT instala, como você verá no Módulo 7 [@debian_secureapt].

As distribuições assinam o arquivo de resumos, e não a imagem diretamente. Assim, forma-se uma cadeia de confiança com dois elos:

1. a assinatura comprova que o **arquivo de resumos** foi produzido pelo projeto;
2. o resumo comprova que a **imagem** é exatamente a que o projeto descreveu naquele arquivo.

A figura a seguir representa essa cadeia.

::: figura tipo=fluxo | titulo=Cadeia de verificação de uma imagem de instalação
Baixar três arquivos: a imagem ISO, o arquivo de resumos e o arquivo de assinatura
Obter a chave pública: importar a chave de assinatura do projeto para o chaveiro do GPG
Conferir a chave: comparar a impressão digital da chave com a publicada no site oficial
Verificar a assinatura: confirmar que o arquivo de resumos foi assinado pelo projeto
Verificar o resumo: confirmar que a imagem corresponde ao resumo assinado
Usar a imagem: somente se as duas verificações tiverem sucesso
:::

### Passo a passo no Ubuntu

O tutorial oficial do Ubuntu sobre verificação de *download* orienta a baixar, da mesma pasta da imagem, os arquivos `SHA256SUMS` e `SHA256SUMS.gpg`, este último contendo a assinatura [@m3_ubuntu_verificar]. Com os três arquivos na mesma pasta, o procedimento em um sistema Linux é o seguinte.

Primeiro, tente verificar a assinatura:

```
$ gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS
gpg: Assinatura feita ter 21 abr 2026 10:14:08 -03
gpg:                usando RSA chave 1234ABCD5678EF90
gpg: Impossível verificar assinatura: Nenhuma chave pública
```

A mensagem final diz que o GPG ainda não tem a chave pública necessária e informa o identificador da chave usada na assinatura. O passo seguinte é obter essa chave em um servidor de chaves, usando o identificador que apareceu na **sua** tela:

```
$ gpg --keyid-format long --keyserver hkps://keyserver.ubuntu.com \
      --recv-keys 0x1234ABCD5678EF90
gpg: chave 1234ABCD5678EF90: chave pública "(nome da chave oficial de
     assinatura das imagens do Ubuntu)" importada
```

Agora vem o passo que muitos esquecem: conferir a **impressão digital** (*fingerprint*) da chave importada, que é um resumo da própria chave. Qualquer pessoa pode criar uma chave com o nome "Ubuntu"; o que identifica a chave verdadeira é a impressão digital.

```
$ gpg --keyid-format long --list-keys --with-fingerprint 0x1234ABCD5678EF90
```

Compare a impressão digital exibida com a que consta no tutorial oficial do Ubuntu. Se coincidirem, repita a verificação:

```
$ gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS
gpg: Assinatura feita ter 21 abr 2026 10:14:08 -03
gpg:                usando RSA chave 1234ABCD5678EF90
gpg: Assinatura válida de "(nome da chave oficial de
     assinatura das imagens do Ubuntu)" [desconhecido]
gpg: AVISO: Esta chave não está certificada com uma assinatura confiável!
```

A linha que importa é **"Assinatura válida"** (*Good signature*). O aviso seguinte assusta, mas é esperado: ele informa apenas que você não declarou pessoalmente ao GPG que confia naquela chave. Como você conferiu a impressão digital em fonte oficial, pode prosseguir. As datas, o identificador `1234ABCD5678EF90` e o nome entre parênteses são marcadores ilustrativos, e não os dados reais da chave; o que vale é o que o tutorial oficial e a sua tela mostrarem.

Por fim, com o arquivo de resumos autenticado, verifique a imagem com `sha256sum -c SHA256SUMS --ignore-missing`, como já vimos.

### Passo a passo no Debian

No Debian, a lógica é idêntica, e mudam apenas os nomes. Junto às imagens ficam os arquivos `SHA512SUMS` e `SHA512SUMS.sign` (e os equivalentes com SHA-256). A página de verificação do site do Debian publica as impressões digitais das chaves usadas para assinar as imagens, e o guia de instalação dedica uma seção à verificação dos arquivos de instalação [@debian_install].

```
$ gpg --verify SHA512SUMS.sign SHA512SUMS
$ sha512sum -c SHA512SUMS --ignore-missing
debian-live-13.2.0-amd64-gnome.iso: SUCESSO
```

Se a primeira linha reclamar da falta da chave pública, importe-a do servidor de chaves do próprio projeto, cujo endereço consta na página de verificação, e confira a impressão digital com a lista publicada ali. Em um sistema Debian já instalado, as chaves do projeto estão disponíveis no pacote `debian-keyring`.

::: atencao
Se a verificação da assinatura resultar em **"Assinatura INCORRETA"** (*BAD signature*), ou se o resumo da imagem resultar em `FALHOU`, **não use o arquivo**. Apague-o, baixe novamente, de preferência de outro espelho, e repita a verificação. Uma falha de resumo quase sempre é um *download* corrompido; uma assinatura incorreta em arquivos recém-baixados do site oficial merece ser relatada à comunidade da distribuição.
:::

::: saiba E se eu só puder fazer a verificação do resumo?
Fazer apenas a conferência do SHA-256 já elimina o problema mais frequente, que é o arquivo corrompido, e oferece proteção razoável se o arquivo de resumos foi obtido diretamente do site oficial, por conexão segura, e a imagem veio de um espelho ou de *torrent*. A verificação da assinatura acrescenta a garantia de autenticidade mesmo que o servidor de onde você baixou tenha sido comprometido. Em ambiente profissional, faça sempre as duas.
:::

## Criando o pendrive inicializável

Uma imagem ISO não pode ser simplesmente copiada para dentro do pendrive como se copia uma foto. Se você arrastar o arquivo `.iso` para o pendrive, terá um pendrive comum com um arquivo grande dentro, e o computador não conseguirá iniciar por ele. A imagem precisa ser **gravada** no dispositivo, de modo que a estrutura interna da imagem, com sua tabela de partições e seus arquivos de inicialização, se torne a estrutura do próprio pendrive. O resultado é uma **mídia inicializável**.

Antes de começar, três providências:

- use um pendrive com capacidade superior ao tamanho da imagem, lembrando que as imagens *live* atuais ocupam vários gigabytes;
- **copie para outro lugar tudo o que estiver no pendrive**, porque a gravação apaga todo o conteúdo anterior;
- desconecte outros pendrives e HDs externos que não participam da operação, para reduzir a chance de escolher o dispositivo errado.

### Ferramentas gráficas

Há várias ferramentas com interface gráfica que fazem a gravação com segurança, pois mostram o nome e o tamanho do dispositivo de destino e pedem confirmação. O quadro a seguir reúne as mais citadas na documentação e nas comunidades das distribuições.

::: quadro titulo=Ferramentas gráficas para gravar imagens em pendrive
| Ferramenta | Sistema em que roda | Observação |
|---|---|---|
| Criador de disco de inicialização | Ubuntu | já vem instalado no Ubuntu Desktop |
| Discos do GNOME | distribuições com GNOME | opção "Restaurar imagem de disco" |
| balenaEtcher | Windows, macOS e Linux | interface de três passos |
| Rufus | Windows | muitas opções; use o modo de imagem padrão |
| Ventoy | Windows e Linux | permite vários arquivos ISO no mesmo pendrive |
:::

O funcionamento de todas segue o mesmo roteiro: selecionar o arquivo ISO, selecionar o pendrive de destino, confirmar e aguardar. Ao final, algumas ferramentas fazem uma verificação da gravação; não a interrompa.

Sobre as ferramentas de terceiros, vale a mesma regra das imagens: baixe-as apenas do site oficial de cada projeto. No caso do Ventoy, o princípio é diferente das demais: ele prepara o pendrive uma única vez e, depois, basta copiar arquivos ISO para dentro dele, como arquivos comuns; ao iniciar, um menu permite escolher qual imagem usar. É prático para quem testa várias distribuições, como sugerimos no Módulo 2.

::: exemplo Gravando com o aplicativo Discos do GNOME
Em um computador que já tem uma distribuição com o ambiente GNOME, Maria gravou a imagem assim:

1. Conectou o pendrive e abriu o aplicativo "Discos".
2. Na lista à esquerda, selecionou o pendrive, conferindo o nome do fabricante e o tamanho de 32 GB.
3. Abriu o menu de três pontos no canto superior e escolheu "Restaurar imagem de disco".
4. Selecionou o arquivo ISO na pasta de downloads.
5. Leu a mensagem de confirmação, que repetia o nome e o tamanho do dispositivo de destino, e clicou em "Restaurar".
6. Digitou sua senha quando solicitada e aguardou a barra de progresso chegar ao fim.
7. Usou o botão de ejetar antes de retirar o pendrive.
:::

### O comando `dd`

O comando `dd` copia dados, bloco por bloco, de uma origem para um destino. Ele faz parte das ferramentas básicas de qualquer sistema Linux e é o método tradicional para gravar imagens [@coreutils_manual]. É também o comando que mais exige atenção em todo este módulo, e por um motivo simples: o `dd` faz exatamente o que você manda, sem perguntar se tem certeza. Se o destino indicado for o disco interno do computador em vez do pendrive, ele sobrescreverá o início do disco interno, destruindo a tabela de partições e os dados, em silêncio.

Entre os administradores, há quem brinque que `dd` significa "destruidor de discos". A brincadeira existe porque o erro é comum. Siga o procedimento a seguir sem pular etapas.

**Etapa 1: identifique o pendrive com certeza.** Antes de conectar o pendrive, execute `lsblk`. Conecte o pendrive e execute `lsblk` de novo. O dispositivo que apareceu na segunda vez é o pendrive.

```
$ lsblk -o NAME,SIZE,RM,MODEL,MOUNTPOINTS
NAME          SIZE RM MODEL              MOUNTPOINTS
sda          28,9G  1 Cruzer Blade
└─sda1       28,9G  1                    /media/maria/PENDRIVE
nvme0n1     238,5G  0 KINGSTON SNV2S250G
├─nvme0n1p1   512M  0                    /boot/efi
├─nvme0n1p2   234G  0                    /
└─nvme0n1p3     4G  0                    [SWAP]
```

Confirme por três evidências: o tamanho (28,9G corresponde a um pendrive de 32 GB), a coluna `RM` com valor 1 (removível) e o modelo. Neste exemplo, o pendrive é `/dev/sda`. **Na sua máquina, o nome pode ser outro**, como `/dev/sdb` ou `/dev/sdc`.

**Etapa 2: desmonte as partições do pendrive.** O ambiente gráfico costuma montar o pendrive automaticamente. Para gravar, ele precisa estar desmontado, mas ainda conectado:

```
$ sudo umount /dev/sda1
```

**Etapa 3: grave a imagem.** O destino é o **dispositivo inteiro** (`/dev/sda`), e não uma partição (`/dev/sda1`).

```
$ sudo dd if=debian-live-13.2.0-amd64-gnome.iso of=/dev/sda bs=4M \
       status=progress conv=fsync
3481272320 bytes (3,5 GB, 3,2 GiB) copiados, 212 s, 16,4 MB/s
830+1 registros de entrada
830+1 registros de saída
```

Cada parte do comando tem uma função:

- `sudo`: executa com privilégios de administrador, necessários para escrever diretamente em um dispositivo;
- `if=` (*input file*): o arquivo de origem, isto é, a imagem ISO;
- `of=` (*output file*): o destino, isto é, o dispositivo do pendrive;
- `bs=4M`: o tamanho do bloco de cópia, que torna a gravação mais rápida do que com o valor padrão;
- `status=progress`: mostra o andamento, já que por padrão o `dd` trabalha calado;
- `conv=fsync`: garante que todos os dados sejam efetivamente escritos no dispositivo antes de o comando terminar.

**Etapa 4: aguarde e remova com segurança.** Só retire o pendrive depois que o *prompt* voltar. Por garantia, execute `sync`, que força a gravação de qualquer dado pendente, e aguarde seu retorno.

O guia de instalação do Debian descreve este mesmo procedimento de gravação direta da imagem no dispositivo e reforça o cuidado de usar o nome do dispositivo correto [@debian_install].

::: atencao
Leia o comando `dd` em voz alta antes de pressionar Enter, conferindo três pontos: o `if=` aponta para o arquivo ISO; o `of=` aponta para o pendrive identificado no `lsblk` feito agora, e não ontem; o `of=` não termina com número de partição. Se houver qualquer dúvida sobre qual é o dispositivo, **pare** e use uma ferramenta gráfica. Não existe "desfazer" para o `dd`.
:::

### Erros comuns na criação da mídia

- **Copiar o arquivo ISO para dentro do pendrive.** O pendrive não inicia. Solução: gravar a imagem com uma das ferramentas apresentadas.
- **Gravar em uma partição em vez do dispositivo.** Usar `of=/dev/sda1` produz uma mídia que não inicia. Solução: repetir com `of=/dev/sda`.
- **Retirar o pendrive antes da hora.** A gravação fica incompleta, e o instalador falha de modo imprevisível. Solução: regravar e aguardar o término.
- **Pendrive defeituoso ou falsificado.** Pendrives de procedência duvidosa podem informar uma capacidade maior do que a real. Se a mídia falha repetidamente, apesar de a imagem ter sido verificada, troque o pendrive.
- **Achar que o pendrive "estragou" depois.** Após a gravação, o Windows pode mostrar o pendrive com tamanho muito menor ou pedir para formatá-lo. Isso é normal: ele agora tem a estrutura da imagem. Quando não precisar mais da mídia, basta formatá-lo novamente para recuperar a capacidade total.

## BIOS, UEFI e a ordem de inicialização

Com o pendrive pronto, falta fazer o computador iniciar por ele, e não pelo disco interno. Para isso, precisamos entender o programa que entra em cena nos primeiros segundos depois de você apertar o botão de ligar.

### O *firmware* da placa-mãe

Toda placa-mãe traz gravado um *firmware* próprio, responsável por testar os componentes essenciais, localizar um dispositivo com um sistema operacional e entregar o controle a ele. Esse processo de partida é chamado de **boot**, ou inicialização. Existem duas gerações desse *firmware* [@nemeth2018].

A **BIOS** (*Basic Input/Output System*) é a geração antiga, criada para os primeiros computadores pessoais. Ela procura, no primeiro setor do disco, um pequeno programa de inicialização e o executa. Trabalha com o esquema de particionamento MBR, que tem limitações importantes de tamanho de disco e de número de partições, como você verá na Aula 3.

A **UEFI** (*Unified Extensible Firmware Interface*) é a geração atual, presente em praticamente todos os computadores fabricados há mais de uma década. Em vez de ler um setor fixo do disco, a UEFI entende sistemas de arquivos e procura programas de inicialização guardados como arquivos comuns em uma partição especial, a **partição de sistema EFI**. Trabalha naturalmente com o esquema de particionamento GPT, mantém uma lista de entradas de inicialização em memória não volátil e oferece recursos de segurança como o Secure Boot.

No uso cotidiano, muita gente continua chamando de "BIOS" a tela de configuração de qualquer computador, mesmo quando se trata de UEFI. Não há problema nisso na conversa informal, mas, ao instalar um sistema, a distinção é essencial.

::: figura tipo=comparativo | titulo=BIOS e UEFI lado a lado
BIOS legada | Geração antiga; Lê o primeiro setor do disco; Particionamento MBR; Sem Secure Boot; Interface apenas por teclado
UEFI | Geração atual; Lê arquivos na partição EFI; Particionamento GPT; Oferece Secure Boot; Mantém lista de entradas de boot
:::

Muitos computadores com UEFI têm um modo de compatibilidade, chamado **CSM** (*Compatibility Support Module*) ou "Legacy", que imita o comportamento da BIOS antiga. A orientação para máquinas atuais é: **use o modo UEFI puro** e mantenha o modo de compatibilidade desativado. Misturar os modos é uma das causas mais frequentes de problemas em *dual boot*, tema da Aula 4, porque dois sistemas instalados em modos diferentes não se enxergam na inicialização.

### Como descobrir o modo em uso

No Windows, abra "Informações do sistema" e procure a linha "Modo da BIOS": o valor será "UEFI" ou "Herdado". No Linux, inclusive em modo *live*, verifique se existe o diretório `/sys/firmware/efi`:

```
$ ls /sys/firmware/efi
config_table  efivars  fw_platform_size  runtime  systab
```

Se o diretório existir e tiver conteúdo, o sistema foi iniciado em modo UEFI. Se o comando responder que o arquivo ou diretório não foi encontrado, o sistema foi iniciado em modo BIOS legado.

### Entrando na configuração e no menu de inicialização

Há duas telas que você precisa saber acessar, e ambas dependem de pressionar uma tecla logo após ligar o computador, antes de o sistema operacional começar a carregar.

- A **tela de configuração** do *firmware* (*setup*), onde se alteram opções permanentes, como a ordem de inicialização e o Secure Boot.
- O **menu de inicialização** (*boot menu*), que permite escolher, apenas para aquela vez, por qual dispositivo iniciar. É a forma mais prática e mais segura de iniciar pelo pendrive, pois não altera nenhuma configuração.

A tecla varia conforme o fabricante. As mais comuns são F2, F10, F12, Del e Esc, e muitas máquinas mostram a indicação rapidamente na tela ao ligar. Consulte o manual ou a página de suporte do seu modelo. Se o Windows estiver instalado e inicia tão rápido que não dá tempo de pressionar a tecla, existe um atalho: mantenha a tecla Shift pressionada enquanto clica em "Reiniciar" no menu Iniciar. Na tela azul que aparece, escolha "Usar um dispositivo" para iniciar pelo pendrive, ou "Solução de Problemas", "Opções avançadas" e "Configurações de Firmware UEFI" para abrir a tela de configuração.

No menu de inicialização, o pendrive costuma aparecer com o nome do fabricante. Em máquinas com modo de compatibilidade ativo, ele pode aparecer duas vezes, uma com o prefixo "UEFI" e outra sem. Escolha a entrada com "UEFI".

### Secure Boot

O **Secure Boot** é um recurso da UEFI que só permite a execução, durante a inicialização, de programas assinados digitalmente com chaves reconhecidas pelo *firmware*. O objetivo é impedir que um programa malicioso se instale antes do sistema operacional, onde seria muito difícil detectá-lo. Você já entende o mecanismo: é a mesma ideia de assinatura digital que usamos para verificar a imagem, aplicada agora ao processo de partida.

Durante muito tempo circulou a orientação "para instalar Linux, desative o Secure Boot". Para as distribuições de referência deste curso, isso não é mais necessário. O Debian e o Ubuntu utilizam um pequeno programa de inicialização assinado, chamado *shim*, que é aceito pelas chaves presentes de fábrica na grande maioria dos computadores e, por sua vez, valida o restante da cadeia de inicialização [@debian_install]. Você pode, portanto, instalar com o Secure Boot ativado.

Há duas situações em que o Secure Boot aparece no caminho:

- **Módulos de kernel de terceiros.** *Drivers* que não fazem parte do kernel da distribuição, como o *driver* proprietário da NVIDIA e os módulos do VirtualBox, precisam ser assinados para serem carregados com o Secure Boot ativo. As distribuições oferecem um mecanismo para isso: durante a instalação do *driver*, você define uma senha temporária e, no próximo reinício, uma tela azul chamada "MOK management" pede essa senha para registrar a chave. Parece estranho na primeira vez, mas é um procedimento normal.
- **Distribuições sem suporte.** Algumas distribuições menores não oferecem inicialização assinada. Nesses casos, e só nesses, será preciso desativar o recurso na tela de configuração.

::: saiba Verificando o estado do Secure Boot
Em um sistema Linux iniciado em modo UEFI, o comando `mokutil --sb-state` informa se o Secure Boot está ativado ou desativado. No Windows, a informação aparece em "Informações do sistema", na linha "Estado da Inicialização Segura".
:::

## Iniciando em modo *live* e testando o hardware

Chegou o momento de ver o Linux funcionando na sua máquina. Conecte o pendrive, ligue o computador, abra o menu de inicialização e escolha o pendrive. Após alguns segundos surge um menu da própria distribuição, com opções como "Experimentar ou instalar" ou "Live system". Escolha a opção de experimentar.

### O que é o modo *live*

No modo *live*, o sistema operacional inteiro é carregado a partir do pendrive e funciona usando a memória do computador. O disco interno não é modificado, a menos que você, deliberadamente, abra o instalador ou monte uma partição e grave nela. Quando você desliga, tudo o que foi feito durante a sessão desaparece: arquivos criados, programas instalados, configurações alteradas. Ao reiniciar sem o pendrive, o computador volta exatamente ao que era.

Isso faz do modo *live* uma ferramenta com vários usos:

- **testar a compatibilidade** de hardware antes de instalar;
- **conhecer a distribuição** e seu ambiente gráfico sem compromisso;
- **recuperar um sistema** que não inicia, acessando o disco interno para copiar arquivos ou reparar a inicialização, como faremos nas Aulas 3 e 4;
- **usar um computador de terceiros** sem deixar rastros no disco dele.

Tenha em mente duas limitações. O sistema em modo *live* é mais lento do que o instalado, porque lê os programas de um pendrive e os descompacta na hora; não julgue o desempenho final por ele. E, como tudo fica na memória, máquinas com pouca memória podem ficar sem recursos se você abrir muitos programas.

### Roteiro de teste de hardware

Não basta ver a área de trabalho aparecer. Teste de maneira organizada, anotando o resultado de cada item. A figura a seguir resume o ciclo de trabalho, e o roteiro detalhado vem logo depois.

::: figura tipo=ciclo | titulo=Ciclo de teste em modo live
Iniciar: boot pelo pendrive
Observar: tela, som e rede
Inventariar: comandos da Aula 1
Anotar: o que falhou
Pesquisar: solução ou alternativa
Decidir: instalar ou ajustar
:::

1. **Vídeo.** A tela está na resolução nativa do monitor, sem imagem esticada ou borrada? Nas configurações do sistema, a resolução correta aparece na lista? O controle de brilho do notebook responde?
2. **Áudio.** Abra as configurações de som e use o teste de alto-falantes. Conecte um fone de ouvido e veja se a saída muda. Teste o microfone no medidor de entrada.
3. **Rede cabeada.** Conecte o cabo e verifique se a conexão é estabelecida automaticamente.
4. **Rede sem fio.** Clique no ícone de rede: as redes da vizinhança aparecem? Conecte-se à sua e abra uma página no navegador.
5. **Bluetooth.** Se você usa fone ou mouse sem fio, tente o pareamento.
6. **Teclado.** Abra um editor de textos e digite acentos, cedilha, barra e interrogação. Se o teclado é do padrão brasileiro ABNT2 e as teclas saem trocadas, ajuste o mapa de teclado nas configurações; na instalação você escolherá o mapa definitivo.
7. ***Touchpad*.** Teste o movimento, o clique, o toque e a rolagem com dois dedos.
8. **Câmera.** Abra o aplicativo de câmera ou um serviço de videochamada no navegador.
9. **Portas e leitores.** Conecte um pendrive em cada porta USB e, se houver, um cartão de memória no leitor.
10. **Suspensão.** Feche a tampa do notebook, aguarde alguns segundos e reabra. O sistema volta normalmente?
11. **Periféricos de trabalho.** Conecte a impressora e veja se ela é detectada nas configurações.

Em seguida, abra o terminal e execute os comandos de inventário da Aula 1. Guarde as saídas em um arquivo e copie esse arquivo para outro pendrive ou envie-o a você mesmo por e-mail, pois, como já sabemos, nada do que é salvo na sessão *live* sobrevive ao desligamento.

::: figura tipo=terminal | titulo=Conferências rápidas no terminal durante a sessão live
$ ls /sys/firmware/efi > /dev/null && echo "Modo UEFI"
Modo UEFI
$ uname -r
6.12.0-amd64
$ free -h | grep Mem
Mem.:   7,6Gi   1,9Gi   2,8Gi   402Mi   2,9Gi   5,1Gi
$ lspci -k | grep -A 2 -i network
00:14.3 Network controller: Intel Corporation Comet Lake PCH-LP CNVi WiFi
        Subsystem: Intel Corporation Wi-Fi 6 AX201
        Kernel driver in use: iwlwifi
$ lsblk -d -o NAME,SIZE,RM,MODEL
NAME      SIZE RM MODEL
sda      28,9G  1 Cruzer Blade
nvme0n1 238,5G  0 KINGSTON SNV2S250G
:::

::: exemplo Interpretando o resultado de um teste
Carlos testou um notebook em modo *live* e anotou: vídeo, som, teclado, câmera e rede cabeada funcionando; rede sem fio não lista nenhuma rede; suspensão não testada.

Análise passo a passo:

1. Ele executou `lspci -k` e viu que o controlador de rede sem fio aparecia, mas sem a linha `Kernel driver in use`.
2. Executou `sudo dmesg | grep -i firmware` e não encontrou mensagens de falha de *firmware*, o que indica que o problema não é a falta de um arquivo, e sim a ausência do *driver* naquele kernel.
3. Pesquisou o código do dispositivo obtido com `lspci -nn` e descobriu que o suporte ao chip foi incluído em uma versão de kernel mais recente do que a da imagem testada.
4. Baixou a imagem *live* de outra distribuição, com kernel mais novo, verificou-a, gravou-a e repetiu o teste: a rede sem fio funcionou.

Conclusão: o teste em modo *live* custou a Carlos uma hora e evitou que ele instalasse um sistema no qual ficaria sem internet sem fio.
:::

### Persistência

Você viu que a sessão *live* esquece tudo ao desligar. Existe um recurso chamado **persistência** que muda esse comportamento: reserva-se uma parte do pendrive para guardar as alterações, de modo que arquivos, configurações e programas instalados permaneçam entre uma sessão e outra. Algumas ferramentas de criação de mídia oferecem essa opção no momento da gravação.

A persistência é útil para quem precisa carregar um sistema pessoal no bolso e usá-lo em computadores diferentes. Tem, porém, limitações: o desempenho continua sendo o de um pendrive, o desgaste da mídia é maior, e atualizações grandes do sistema podem não funcionar bem. Não é um substituto para a instalação, nem o método indicado para o estudo regular deste curso. Para um laboratório de estudos permanente, as opções adequadas são a instalação no disco, que faremos na Aula 3, ou a máquina virtual, na Aula 5.

## Checklist pré-instalação

Para encerrar a preparação, reúna tudo em uma lista de verificação. Listas assim são usadas em aviação, em hospitais e em centros de dados pelo mesmo motivo: nas tarefas em que um esquecimento custa caro, não se confia na memória. O quadro a seguir traz o *checklist* que recomendamos; copie-o e marque cada item.

::: quadro titulo=Checklist de preparação para a instalação
| Etapa | Item a conferir | Situação |
|---|---|---|
| Dados | backup feito em dispositivo externo | sim ou não |
| Dados | backup testado em outro computador | sim ou não |
| Dados | itens críticos com segunda cópia fora do local | sim ou não |
| Imagem | baixada do site oficial, arquitetura correta | sim ou não |
| Imagem | resumo SHA conferido; assinatura verificada | sim ou não |
| Mídia | pendrive gravado e inicia normalmente | sim ou não |
| Máquina | modo UEFI ou BIOS identificado e anotado | sim ou não |
| Máquina | hardware testado em modo *live* | sim ou não |
| Máquina | notebook ligado à tomada; rede disponível | sim ou não |
| Plano | decidido: disco inteiro ou ao lado de outro sistema | sim ou não |
:::

Alguns itens merecem comentário.

**Notebook ligado à tomada.** Uma instalação interrompida por falta de bateria pode deixar o disco em estado inconsistente. Use sempre a fonte de alimentação.

**Rede disponível.** Tenha à mão a senha da rede sem fio ou, melhor, um cabo de rede. Com internet, o instalador pode baixar atualizações e pacotes de idioma.

**Plano definido.** Decida antes de iniciar o instalador se o Linux ocupará o disco inteiro ou conviverá com outro sistema. Essa decisão determina qual opção você escolherá na tela de particionamento, que é a única realmente perigosa do instalador. Se a decisão for conviver com o Windows, estude a Aula 4 antes de instalar.

**Informações anotadas em papel.** Durante a instalação, o computador não estará disponível para consultas. Anote em papel, ou tenha no celular, a senha da rede sem fio, o nome de usuário e o nome da máquina que pretende usar e o esquema de particionamento planejado.

## Atividades de aprendizagem

### Atividade prática

**Tema:** preparar uma mídia de instalação verificada e realizar um teste completo em modo *live*.

**Material necessário:** um computador com acesso à internet, um pendrive de pelo menos 8 GB que possa ser apagado, um dispositivo externo para backup e a ficha técnica produzida na Aula 1.

**Roteiro:**

1. Faça o inventário dos dados do computador em que pretende instalar o Linux, usando a lista da seção sobre backup. Registre por escrito o que será copiado e onde.
2. Execute o backup para o dispositivo externo. Ao terminar, teste a abertura de pelo menos cinco arquivos de tipos diferentes, se possível em outro computador, e compare a quantidade de arquivos e o tamanho total com os originais. Anote o resultado.
3. Acesse o site oficial da distribuição escolhida e localize a página de *download*. Identifique os tipos de imagem oferecidos e escolha uma imagem *live* para a arquitetura da sua máquina. Anote o nome completo do arquivo.
4. Baixe a imagem, o arquivo de resumos e o arquivo de assinatura.
5. Calcule o resumo SHA-256 (ou SHA-512, conforme a distribuição) da imagem e compare-o com o publicado. Se estiver em um sistema Linux, use a opção `-c`; se estiver no Windows, use o `Get-FileHash`. Registre o resultado.
6. Se tiver um sistema Linux disponível, verifique a assinatura do arquivo de resumos com o `gpg`, incluindo a conferência da impressão digital da chave em fonte oficial. Copie a mensagem final exibida. Se não tiver, descreva em um parágrafo o que essa etapa acrescentaria à sua verificação.
7. Copie para outro local o conteúdo atual do pendrive. Grave a imagem com uma ferramenta gráfica. Se você optar pelo `dd`, escreva antes, em papel, o comando completo e as três evidências que usou para identificar o dispositivo.
8. Descubra a tecla do menu de inicialização do seu computador e inicie pelo pendrive em modo *live*. Verifique se o sistema iniciou em modo UEFI ou BIOS.
9. Execute o roteiro de teste de hardware de onze itens, registrando "funcionou", "falhou" ou "não se aplica" para cada um.
10. No terminal, execute `lsblk`, `lspci -k` e `free -h`, e compare com o que você registrou na ficha técnica da Aula 1. Atualize a ficha.
11. Preencha o *checklist* pré-instalação.

**Produto final:** um relatório de duas páginas contendo o registro do backup e do teste, o resultado das verificações da imagem, a tabela do teste de hardware e o *checklist* preenchido.

### Exercícios de fixação

**Questão 1.** Explique, com suas palavras, o significado de cada número da regra 3-2-1 e o tipo de risco que cada um ajuda a reduzir.

**Questão 2.** Um colega arrastou o arquivo `.iso` para dentro do pendrive usando o gerenciador de arquivos e reclama que o computador "não reconhece o pendrive na inicialização". Qual foi o erro e como corrigi-lo?

**Questão 3.** Assinale a alternativa que descreve corretamente a diferença entre verificar o resumo SHA-256 e verificar a assinatura GPG.
a) As duas verificações são equivalentes; basta fazer uma delas.
b) O resumo comprova quem publicou o arquivo; a assinatura comprova que o *download* não foi corrompido.
c) O resumo comprova que o arquivo corresponde ao valor publicado; a assinatura comprova que o arquivo de resumos foi produzido pelo projeto.
d) A assinatura GPG serve apenas para criptografar a imagem durante o *download*.
e) O resumo só pode ser calculado no Linux, e a assinatura, apenas no Windows.

**Questão 4.** Ao verificar uma assinatura, o GPG exibiu "Assinatura válida" seguida de um aviso de que a chave não está certificada com uma assinatura confiável. O que significa esse aviso e que conferência dá segurança para prosseguir?

**Questão 5.** No comando `sudo dd if=imagem.iso of=/dev/sdb bs=4M status=progress conv=fsync`, o que representam `if=` e `of=`? Qual seria a consequência de informar em `of=` o disco interno do computador?

**Questão 6.** Assinale a alternativa correta sobre o Secure Boot nas distribuições Debian e Ubuntu.
a) Precisa ser sempre desativado antes da instalação.
b) É um recurso exclusivo do Windows, sem relação com a UEFI.
c) Impede o uso do modo *live*.
d) É compatível com essas distribuições, que utilizam um programa de inicialização assinado.
e) Só funciona em computadores com BIOS legada.

**Questão 7.** Cite quatro itens do roteiro de teste de hardware em modo *live* e explique por que não é suficiente apenas ver a área de trabalho aparecer.

**Questão 8.** Por que os arquivos criados em uma sessão *live* comum desaparecem ao desligar o computador, e que recurso altera esse comportamento?

### Pesquisa complementar orientada

1. No site oficial do Debian, localize a página que trata da verificação da autenticidade das imagens. Registre quais arquivos de resumo e de assinatura são publicados junto às imagens e como o projeto orienta a conferir as chaves. Produza um roteiro de verificação em até dez passos, com suas palavras.
2. No tutorial oficial do Ubuntu sobre verificação de *download*, identifique os comandos sugeridos e compare-os com os apresentados nesta aula. Escreva um parágrafo apontando semelhanças e eventuais diferenças de opções.
3. Na Cartilha de Segurança para Internet do CERT.br, localize o material sobre cópias de segurança. Elabore uma lista com cinco recomendações que você ainda não praticava e descreva como pretende aplicá-las.

## Resumo da aula

Esta aula tratou de tudo o que antecede a instalação. O primeiro cuidado é com os dados: antes de qualquer operação que envolva partições, faça um backup do que não pode ser perdido, teste-o e, para os itens críticos, mantenha uma segunda cópia em outro local, conforme a regra 3-2-1.

Em seguida, você aprendeu a obter a imagem ISO apenas em fonte oficial, a escolher o tipo de imagem e a verificá-la em duas etapas complementares: a soma de verificação, que detecta arquivos corrompidos, e a assinatura digital, que comprova que o arquivo de resumos foi realmente produzido pelo projeto. Com a imagem verificada, vimos como gravá-la em um pendrive, por ferramentas gráficas ou pelo comando `dd`, que exige identificação rigorosa do dispositivo de destino.

Por fim, você conheceu as duas gerações de *firmware* de placa-mãe, BIOS e UEFI, aprendeu a iniciar pelo pendrive, entendeu o papel do Secure Boot e executou um roteiro de teste de hardware em modo *live*, encerrando com um *checklist* de preparação.

Pontos-chave:

- Backup vem antes de tudo; backup não testado não conta.
- Regra 3-2-1: três cópias, dois tipos de mídia, uma fora do local.
- Baixe imagens somente do site oficial ou de espelhos indicados por ele.
- O resumo SHA verifica a integridade; a assinatura GPG verifica a autenticidade do arquivo de resumos.
- Confira sempre a impressão digital da chave em fonte oficial antes de confiar em uma assinatura.
- A imagem deve ser gravada no pendrive, e não copiada para dentro dele.
- No `dd`, o destino `of=` é o dispositivo inteiro do pendrive, identificado com `lsblk` imediatamente antes.
- Em máquinas atuais, use o modo UEFI; Debian e Ubuntu funcionam com o Secure Boot ativado.
- O modo *live* não altera o disco e é o melhor teste de compatibilidade.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Nomes de pessoas e empresas são inventados.*

**A pressa da Papelaria Ponto Final**

A Papelaria Ponto Final é um pequeno comércio de bairro em Fortaleza, administrado pelo casal Ivone e Marcelo Tavares. A loja tem dois computadores: um no caixa, com o sistema de vendas, e outro no balcão de serviços, usado para digitação de currículos, impressões e digitalizações para os clientes. Este segundo computador, com seis anos de uso, andava lento e exibindo avisos de que o sistema operacional não receberia mais atualizações.

O sobrinho do casal, Diego, estudante de um curso técnico em informática, ofereceu-se para instalar Linux na máquina do balcão em uma tarde de sábado, quando o movimento é menor. Marcelo concordou, com uma condição: na segunda-feira de manhã a máquina teria de estar funcionando, porque era início de mês e a procura por impressão de boletos e currículos aumentava.

Diego chegou com um pendrive que um colega havia lhe passado, já gravado com "uma versão do Ubuntu", sem saber dizer qual. Ivone perguntou se era preciso salvar alguma coisa antes. Diego olhou rapidamente a pasta de documentos, viu poucos arquivos e respondeu que copiaria tudo para um pendrive pequeno que estava na gaveta. Copiou a pasta "Documentos" e deu o backup por encerrado em cinco minutos.

Ao iniciar pelo pendrive, o instalador apareceu. Diego não usou a opção de experimentar o sistema; foi direto à instalação e, na tela de particionamento, escolheu apagar o disco e instalar. Quarenta minutos depois, o novo sistema estava no ar.

Os problemas começaram em seguida. A impressora multifuncional imprimia, mas o scanner não era reconhecido. Ivone procurou os modelos de currículo que usava todos os dias e não os encontrou: eles ficavam em uma pasta na área de trabalho, não em "Documentos". Também haviam sumido a planilha de controle de encomendas de material escolar, que Marcelo guardava na pasta de downloads, e as fotos de produtos usadas nas redes sociais da loja, que estavam em uma pasta criada diretamente no disco. As senhas dos sites de fornecedores, salvas no navegador antigo, também se perderam.

Diego tentou atualizar o sistema, mas recebeu mensagens de que a versão instalada não tinha mais suporte. Só então percebeu que a imagem do pendrive era de uma versão intermediária do Ubuntu, lançada havia mais de dois anos, e, portanto, fora do período de manutenção. Ele também não tinha como saber se aquela imagem era idêntica à publicada pelo projeto, já que não a havia baixado nem verificado.

No domingo, Diego refez o trabalho. Baixou no site oficial a imagem da versão de suporte estendido vigente, conferiu o resumo, gravou um pendrive novo e reinstalou. Pesquisou o modelo da multifuncional e encontrou, no site do fabricante, um pacote para a função de scanner. Na segunda-feira a máquina funcionava. Os modelos de currículo foram refeitos por Ivone ao longo da semana; as fotos foram parcialmente recuperadas das redes sociais, em qualidade inferior; a planilha de encomendas teve de ser reconstruída a partir de anotações em papel e de mensagens de clientes.

Marcelo, que a princípio era simpático à ideia do software livre, passou a dizer aos vizinhos comerciantes que "esse Linux apaga tudo".

**Questões para reflexão**

1. Liste os itens da preparação estudada nesta aula que foram ignorados no sábado. Para cada um, indique qual consequência do caso teria sido evitada.
2. A conclusão de Marcelo, de que "esse Linux apaga tudo", é justa? A quem ou a que cabe, de fato, a responsabilidade pela perda dos arquivos?
3. Como o inventário de dados deveria ter sido conduzido para descobrir os arquivos guardados fora da pasta "Documentos"? Quem deveria ter participado dele?
4. Que riscos Diego assumiu ao usar um pendrive gravado por terceiros, sem saber a versão e sem verificar a imagem?
5. Se Diego tivesse usado o modo *live* por meia hora antes de instalar, que problemas teria descoberto a tempo de planejar uma solução?
