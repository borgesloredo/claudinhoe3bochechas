# Instalação passo a passo e particionamento

## Objetivos de aprendizagem

- Explicar os conceitos de disco, partição e tabela de partições, diferenciando os esquemas MBR e GPT.
- Comparar os principais sistemas de arquivos e indicar o uso adequado de cada um.
- Relacionar ponto de montagem, área de troca e partição de sistema EFI com a estrutura de um sistema Linux instalado.
- Planejar um esquema de particionamento coerente com o uso pretendido do computador.
- Executar a instalação de uma distribuição da família Debian, tomando decisões conscientes em cada tela do instalador.
- Realizar as tarefas de pós-instalação e diagnosticar os erros mais comuns do primeiro boot.

## Introdução

Você chegou ao ponto central do módulo. Nas duas aulas anteriores, examinou o hardware, protegeu seus dados, baixou e verificou a imagem, gravou o pendrive e testou tudo em modo *live*. Agora vamos instalar.

Os instaladores atuais são amigáveis. É perfeitamente possível instalar o Ubuntu ou o Debian clicando em "Avançar" seis ou sete vezes, sem entender nada do que acontece. O problema desse caminho aparece depois, e geralmente em má hora: quando o disco enche e você não sabe por quê, quando precisa reinstalar o sistema sem perder os arquivos pessoais, quando quer instalar o Linux ao lado de outro sistema ou quando a máquina não inicia e alguém pergunta "como está particionado?".

Por isso, esta aula tem duas metades. Na primeira, construímos os conceitos: o que é uma partição, por que um disco tem uma tabela de partições, o que é um sistema de arquivos, o que significa "montar" e para que serve a área de troca. Na segunda, percorremos o instalador tela por tela, sabendo exatamente o que cada pergunta significa, e tratamos do que fazer logo após o primeiro boot e de como reagir quando algo sai do previsto.

Uma comparação ajuda a organizar as ideias. Pense no disco como um terreno. A tabela de partições é a planta que divide o terreno em lotes. Cada partição é um lote. O sistema de arquivos é a forma de organização interna de cada lote: prateleiras, corredores, etiquetas. E o ponto de montagem é a porta pela qual se entra no lote a partir do prédio principal. Com essa imagem em mente, o vocabulário desta aula deixará de parecer um amontoado de siglas.

## Discos e partições

### O disco como sequência de blocos

Para o sistema operacional, um dispositivo de armazenamento é uma longa sequência numerada de blocos de tamanho fixo, chamados setores. Não importa se a tecnologia por trás é um disco rígido mecânico, com pratos magnéticos girando, ou uma unidade de estado sólido, com *chips* de memória: a visão lógica é a mesma. Por isso, no Linux, todos são chamados de **dispositivos de bloco**, e são eles que o comando `lsblk`, estudado na Aula 1, lista [@ward2021].

Relembrando a nomenclatura: discos ligados por SATA ou USB aparecem como `/dev/sda`, `/dev/sdb` e assim por diante; unidades NVMe, como `/dev/nvme0n1`; cartões de memória em leitores internos costumam aparecer como `/dev/mmcblk0`.

### Por que dividir o disco

Uma **partição** é uma região contínua do disco tratada como se fosse um dispositivo independente. Cada partição recebe seu próprio nome (`/dev/sda1`, `/dev/sda2`, `/dev/nvme0n1p1`) e pode ter seu próprio sistema de arquivos.

Há boas razões para dividir um disco:

- **Requisitos da inicialização.** Computadores com UEFI exigem uma partição especial para os programas de inicialização, como veremos adiante.
- **Convivência de sistemas.** Para ter Linux e Windows no mesmo disco, cada um precisa de suas próprias partições.
- **Separação entre sistema e dados.** Manter os arquivos pessoais em uma partição diferente da do sistema permite reinstalar o sistema sem apagar os dados.
- **Contenção de danos.** Se um programa descontrolado encher de registros a partição onde escreve, as outras partições não são afetadas. Em servidores, é comum isolar por esse motivo as áreas que crescem de forma imprevisível [@nemeth2018].
- **Funções especiais.** A área de troca pode ocupar uma partição própria.

Dividir demais, por outro lado, cria um problema inverso: sobra espaço em uma partição enquanto falta em outra. Para o computador pessoal, a simplicidade costuma ser a melhor escolha, como discutiremos na seção sobre esquemas.

## Tabelas de partição: MBR e GPT

Se o disco é dividido em partições, em algum lugar precisa estar registrado onde cada uma começa e termina. Esse registro é a **tabela de partições**, gravada em uma área reservada do próprio disco. Existem dois formatos em uso, e eles se relacionam diretamente com o que você aprendeu na Aula 2 sobre BIOS e UEFI.

### MBR

O esquema **MBR** (*Master Boot Record*) nasceu com os primeiros computadores pessoais. A tabela fica no primeiro setor do disco, junto com um pequeno programa de inicialização. Por caber em tão pouco espaço, tem limitações que hoje pesam:

- comporta no máximo **quatro partições primárias**; para ter mais, uma delas precisa ser transformada em partição estendida, um recipiente dentro do qual se criam partições lógicas;
- com os setores de 512 bytes tradicionais, endereça discos de até cerca de **2 TiB**; o espaço além disso fica inacessível;
- guarda a tabela em um único lugar, sem cópia de reserva.

No Linux, o esquema MBR também é chamado de **msdos** ou **dos** pelas ferramentas de particionamento.

### GPT

O esquema **GPT** (*GUID Partition Table*) faz parte da especificação UEFI e foi criado para superar essas limitações:

- permite, por padrão, até **128 partições**, todas equivalentes, sem a distinção entre primária, estendida e lógica;
- endereça discos de tamanho muito superior ao de qualquer unidade vendida hoje;
- guarda uma **cópia de reserva** da tabela no final do disco e usa códigos de verificação para detectar corrupção;
- identifica cada partição por um código único e por um tipo, o que permite ao *firmware* localizar sozinho a partição de inicialização.

O quadro a seguir compara os dois esquemas.

::: quadro titulo=Comparação entre os esquemas de particionamento MBR e GPT | fonte=@nemeth2018
| Característica | MBR | GPT |
|---|---|---|
| Origem | primeiros PCs com BIOS | especificação UEFI |
| Número de partições | 4 primárias, ou 3 mais uma estendida | 128 por padrão |
| Tamanho máximo do disco | cerca de 2 TiB com setores de 512 bytes | muito além dos discos atuais |
| Cópia de reserva da tabela | não | sim, no final do disco |
| Uso típico hoje | discos antigos e mídias pequenas | padrão em máquinas com UEFI |
:::

### Qual usar

A regra prática é direta: **em máquina com UEFI, use GPT**. É o que os instaladores fazem automaticamente quando iniciados em modo UEFI e encontram um disco vazio. O MBR permanece em discos de computadores antigos, com BIOS legada, e em alguns pendrives e cartões de memória.

Para ver qual esquema um disco usa, execute `sudo fdisk -l` seguido do nome do disco e procure a linha "Tipo de rótulo do disco":

```
$ sudo fdisk -l /dev/nvme0n1
Disco /dev/nvme0n1: 238,47 GiB, 256060514304 bytes, 500118192 setores
Modelo de disco: KINGSTON SNV2S250G
Unidades: setor de 1 * 512 = 512 bytes
Tipo de rótulo do disco: gpt

Dispositivo       Início       Fim   Setores Tamanho Tipo
/dev/nvme0n1p1      2048   1050623   1048576    512M Sistema EFI
/dev/nvme0n1p2   1050624 491729919 490679296    234G Linux sistema de arq
/dev/nvme0n1p3 491729920 500117503   8387584      4G Linux swap
```

O valor `gpt` confirma o esquema. Se aparecesse `dos`, seria MBR. A listagem também mostra cada partição, com seu setor de início e fim, o tamanho e o tipo. A opção `-l` apenas lista; ela não altera nada.

::: atencao
Converter um disco de MBR para GPT, ou o contrário, pelos métodos usuais dos instaladores implica **criar uma nova tabela de partições**, o que torna inacessível tudo o que havia no disco. Os instaladores avisam antes de fazer isso, com frases como "criar nova tabela de partições vazia neste dispositivo". Leia com atenção antes de confirmar.
:::

## Sistemas de arquivos

Uma partição recém-criada é apenas um intervalo de blocos vazio. Para guardar arquivos nela, é preciso organizá-la com um **sistema de arquivos**: a estrutura que registra quais arquivos existem, com que nome, em que pasta, de que tamanho, com que permissões e em quais blocos está o conteúdo de cada um. O ato de criar essa estrutura é a **formatação** [@tanenbaum2016].

Sistemas operacionais diferentes criaram sistemas de arquivos diferentes, com capacidades diferentes. O Linux se destaca por conseguir ler e gravar em muitos deles. Vamos conhecer os que você encontrará.

### ext4

O **ext4** é o quarto da família de sistemas de arquivos criada para o Linux e é o padrão nas instalações do Debian e do Ubuntu. Tem décadas de uso acumulado, ferramentas de verificação e reparo maduras e desempenho equilibrado em praticamente qualquer cenário. Para a partição do sistema e para os arquivos pessoais de um computador comum, é a escolha segura.

Uma característica essencial do ext4, compartilhada com os demais sistemas de arquivos modernos, é o ***journaling***: antes de alterar suas estruturas internas, o sistema anota a operação em um diário. Se a energia cair no meio da alteração, na próxima inicialização basta consultar o diário para concluir ou desfazer a operação pendente, em vez de examinar o disco inteiro em busca de inconsistências [@silberschatz2015].

### Btrfs

O **Btrfs** é um sistema de arquivos mais recente, com recursos avançados integrados: instantâneos do estado do sistema de arquivos, que permitem voltar a um ponto anterior; verificação de integridade dos dados por somas de verificação; compressão transparente; e subvolumes, que funcionam como divisões flexíveis dentro de uma mesma partição. É o padrão em algumas distribuições, como a edição Workstation do Fedora e o openSUSE [@fedora_docs]. É uma opção interessante para quem quer explorar instantâneos, mas exige mais estudo para ser bem administrado.

### XFS

O **XFS** é um sistema de arquivos de alto desempenho, originalmente projetado para arquivos e volumes muito grandes. É o padrão no Red Hat Enterprise Linux e em suas derivadas, sendo comum em servidores. Uma particularidade a conhecer: um sistema de arquivos XFS pode ser ampliado, mas não reduzido.

### FAT32 e exFAT

O **FAT32** é um sistema de arquivos antigo e muito simples, reconhecido por praticamente tudo: Windows, macOS, Linux, televisores, câmeras, sons automotivos. Por isso continua sendo usado em pendrives e cartões de memória, e é o formato exigido para a partição de sistema EFI. Suas limitações: não guarda as permissões e os donos de arquivo do Linux, não tem *journaling* e **não aceita arquivos maiores que 4 GiB**. No Linux, aparece com o nome `vfat`.

O **exFAT** foi criado para substituir o FAT32 em mídias removíveis de grande capacidade. Elimina o limite de 4 GiB por arquivo e é compatível com Windows, macOS e Linux, cujo kernel traz suporte nativo. É a escolha adequada para um HD externo ou pendrive que circula entre sistemas diferentes.

### NTFS

O **NTFS** é o sistema de arquivos padrão do Windows. O Linux consegue ler e gravar em partições NTFS, por meio de um *driver* presente no kernel ou do programa `ntfs-3g`. Isso permite acessar, a partir do Linux, os arquivos de uma instalação do Windows no mesmo computador, com cuidados que detalharemos na Aula 4. O NTFS não é indicado para instalar o Linux, pois não implementa nativamente o modelo de permissões do sistema.

O quadro a seguir resume as características e os usos recomendados.

::: quadro titulo=Sistemas de arquivos mais comuns e seus usos
| Sistema | Origem e uso principal | Indicado para | Limitação a lembrar |
|---|---|---|---|
| ext4 | Linux; padrão em Debian e Ubuntu | sistema e dados pessoais | não é lido nativamente pelo Windows |
| Btrfs | Linux; padrão em Fedora Workstation | quem quer instantâneos | administração mais complexa |
| XFS | Linux; padrão na família Red Hat | servidores e arquivos grandes | não pode ser reduzido |
| FAT32 | universal e antigo | partição EFI e mídias pequenas | arquivos de até 4 GiB |
| exFAT | mídias removíveis | HD externo entre sistemas | sem permissões do Linux |
:::

::: saiba Por que o Windows não enxerga a partição do Linux
O Windows não traz suporte nativo ao ext4. Por isso, ao olhar um disco com Linux instalado, ele mostra as partições do Linux como espaço de tipo desconhecido e pode até oferecer para formatá-las. Não aceite. O caminho inverso funciona bem: o Linux enxerga e acessa as partições do Windows. Se você precisa de uma área comum de troca de arquivos entre os dois sistemas em um HD externo, o exFAT é a solução mais simples.
:::

::: exemplo Escolhendo o sistema de arquivos em três situações
1. **Partição raiz do notebook de estudos.** ext4, a opção padrão do instalador. Não há motivo para mudar.
2. **HD externo de 1 TB que será usado no Linux em casa e no Windows do trabalho, com vídeos de vários gigabytes.** exFAT: os dois sistemas leem e gravam, e não há o limite de 4 GiB por arquivo que o FAT32 imporia.
3. **HD externo usado apenas para o backup do Linux.** ext4: preserva permissões, donos e datas dos arquivos, o que importa para restaurar um backup com fidelidade, como você verá no Módulo 6.
:::

## Ponto de montagem, área de troca e partição EFI

### Montagem: como as partições entram na árvore

No Windows, cada partição recebe uma letra: `C:`, `D:`, `E:`. No Linux não há letras. Existe uma única árvore de diretórios, que começa em `/`, a raiz, e todas as partições são encaixadas em algum ponto dessa árvore. O ato de encaixar é chamado de **montagem**, e o diretório onde o conteúdo da partição passa a aparecer é o **ponto de montagem** [@shotts2019].

Um exemplo torna a ideia concreta. Suponha um disco com duas partições de dados: `/dev/sda2`, montada em `/`, e `/dev/sda3`, montada em `/home`. Quando você salva um arquivo em `/home/maria/relatorio.odt`, ele vai fisicamente para a partição `sda3`. Quando o sistema grava um registro em `/var/log`, ele vai para a `sda2`. Para os programas e para o usuário, essa divisão é invisível: tudo parece uma árvore só.

A figura a seguir mostra essa correspondência em uma instalação com três partições montadas.

::: figura tipo=arvore | titulo=Partições montadas em pontos da árvore de diretórios
/  # partição raiz, ext4
  boot
    efi  # partição de sistema EFI, FAT32
  etc
  home  # partição separada para dados pessoais, ext4
    maria
      Documentos
      Imagens
  media
    maria
      PENDRIVE  # pendrive montado automaticamente
  usr
  var
:::

A estrutura completa de diretórios e a finalidade de cada um serão estudadas no Módulo 5. Para instalar, você precisa conhecer apenas três pontos de montagem: `/` (obrigatório, onde fica o sistema), `/home` (onde ficam os arquivos pessoais de cada usuário) e `/boot/efi` (onde é montada a partição de sistema EFI).

O sistema sabe o que montar e onde a cada inicialização porque o instalador registra essas informações no arquivo `/etc/fstab`. Veja um exemplo:

```
$ cat /etc/fstab
# <sistema de arquivos>  <ponto>    <tipo> <opções>          <dump> <pass>
UUID=3b1f...9c2a         /          ext4   errors=remount-ro 0      1
UUID=A1B2-C3D4           /boot/efi  vfat   umask=0077        0      1
UUID=7d44...e810         /home      ext4   defaults          0      2
UUID=c90e...15ab         none       swap   sw                0      0
```

Cada linha descreve uma montagem: qual partição, em que ponto, com qual sistema de arquivos e com quais opções. Repare que as partições não são indicadas por nomes como `/dev/sda2`, e sim por um **UUID**, um identificador único gravado em cada sistema de arquivos no momento da formatação. Você já sabe o motivo: os nomes `sda`, `sdb` podem mudar conforme a ordem de detecção; o UUID não muda. Os identificadores do exemplo estão abreviados. Para ver os UUIDs das suas partições, use `lsblk -f`.

Para conferir o que está montado e quanto espaço cada partição tem, o comando é `df -h`:

```
$ df -h -x tmpfs -x devtmpfs
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/nvme0n1p2   60G   11G   46G  20% /
/dev/nvme0n1p1  511M  6,1M  505M   2% /boot/efi
/dev/nvme0n1p4  170G   38G  124G  24% /home
```

As opções `-x tmpfs -x devtmpfs` apenas escondem sistemas de arquivos temporários mantidos na memória, para deixar a saída mais limpa. O comando `df` será retomado no Módulo 5.

### Área de troca

A **área de troca**, ou *swap*, é um espaço em disco que o kernel usa como extensão da memória principal. Quando a memória física está muito ocupada, o kernel move para a área de troca as páginas de memória que não são usadas há mais tempo, liberando espaço para o que está ativo. Esse mecanismo faz parte do gerenciamento de memória virtual presente nos sistemas operacionais modernos [@machado2013].

É preciso ter clareza sobre o que a área de troca faz e o que não faz. Ela evita que programas sejam encerrados abruptamente quando a memória se esgota, e é necessária para a hibernação, na qual todo o conteúdo da memória é gravado em disco antes de o computador desligar. Mas ela **não substitui memória**: o disco é muito mais lento. Um computador que usa a área de troca intensamente o tempo todo fica lento, e a solução real é mais memória ou menos programas abertos.

A área de troca pode existir de duas formas:

- **Partição de troca**: uma partição dedicada, de tipo "Linux swap". É a forma tradicional e a que o particionamento guiado do instalador do Debian cria.
- **Arquivo de troca**: um arquivo comum dentro de uma partição já existente, como `/swap.img` ou `/swapfile`. É o que o instalador do Ubuntu Desktop cria por padrão. Tem a vantagem de poder ser aumentado, reduzido ou removido sem mexer em partições.

Quanto reservar? Não existe um número oficial único, e os instaladores calculam um valor razoável automaticamente. Como orientação didática: em máquinas com pouca memória, uma área de troca de tamanho próximo ao da memória ajuda a evitar travamentos; em máquinas com muita memória, alguns gigabytes bastam; e quem pretende usar hibernação precisa de uma área de troca pelo menos do tamanho da memória. Você pode ver a área de troca ativa com `swapon --show` ou na linha "Swap" do `free -h`.

### A partição de sistema EFI

Na Aula 2 você viu que a UEFI procura programas de inicialização em uma partição especial. É a **partição de sistema EFI**, abreviada como ESP. Ela é pequena, formatada em FAT32 e, no Linux, montada em `/boot/efi`. Dentro dela, cada sistema operacional instalado mantém uma pasta com seu programa de inicialização.

Três pontos práticos:

- em uma instalação em disco vazio, no modo UEFI, o instalador cria a ESP automaticamente;
- se o disco já tem uma ESP, por exemplo porque o Windows está instalado, o Linux deve **reutilizá-la**, e nunca formatá-la, pois isso apagaria o programa de inicialização do outro sistema;
- no particionamento manual em modo UEFI, esquecer de indicar a ESP é causa clássica de sistema que não inicia; os instaladores costumam alertar quando isso acontece.

Em computadores com BIOS legada e disco MBR, não existe ESP: o programa de inicialização é gravado no início do disco.

## Esquemas de particionamento

Com os conceitos assentados, podemos discutir como dividir o disco. Vamos considerar um computador pessoal com UEFI e um único disco destinado ao Linux.

### Tudo em uma partição

É o esquema mais simples e o padrão dos instaladores: além da ESP e da área de troca, há uma única partição, montada em `/`, contendo o sistema e os arquivos pessoais.

- **Vantagem**: todo o espaço fica disponível para qualquer finalidade; não há risco de sobrar espaço em um lugar e faltar em outro.
- **Desvantagem**: para reinstalar o sistema formatando a partição, será preciso restaurar os arquivos pessoais a partir do backup.

É a recomendação para a primeira instalação, para discos pequenos e para máquinas virtuais.

### `/home` separado

Neste esquema, cria-se uma partição para `/` e outra para `/home`.

- **Vantagem**: é possível reinstalar ou trocar de distribuição formatando apenas a partição raiz e mantendo a partição `/home` intacta, com todos os arquivos e configurações pessoais.
- **Desvantagem**: é preciso acertar os tamanhos de antemão. Uma raiz pequena demais enche com programas e atualizações; uma raiz grande demais desperdiça espaço que faria falta para os dados.

O instalador do Debian oferece esse esquema pronto, com tamanhos calculados automaticamente. No particionamento manual, uma referência didática para um disco de 240 GB ou mais é reservar algumas dezenas de gigabytes para a raiz e o restante para `/home`. A tabela a seguir mostra uma sugestão para dois tamanhos de disco; trate-a como ponto de partida, não como regra.

::: tabela titulo=Sugestão didática de particionamento com /home separado
| Partição | Ponto de montagem | Disco de 240 GB | Disco de 500 GB |
|---|---|---|---|
| Sistema EFI | `/boot/efi` | 512 MB | 512 MB |
| Raiz | `/` | 50 GB | 70 GB |
| Troca | área de troca | 4 GB | 8 GB |
| Dados pessoais | `/home` | restante | restante |
:::

::: atencao
Ter `/home` em partição separada **não é backup**. Se o disco falhar, as duas partições se perdem juntas. E, ao reinstalar, um clique errado na tela de particionamento pode formatar a partição `/home`. Antes de qualquer reinstalação, faça o backup como se o `/home` separado não existisse.
:::

### Outros esquemas

Em servidores, é comum separar também `/var`, onde ficam registros e dados de serviços, e `/tmp`, para que o crescimento descontrolado de um deles não paralise o sistema [@hertzog2022]. O instalador do Debian oferece esse esquema como terceira opção. Para um computador pessoal, raramente compensa.

### LVM

O **LVM** (*Logical Volume Manager*) é uma camada entre os discos físicos e os sistemas de arquivos. Em vez de criar partições de tamanho fixo, você agrupa um ou mais discos em um "reservatório" de espaço e cria, dentro dele, volumes lógicos que podem ser ampliados, reduzidos e até distribuídos por vários discos, muitas vezes com o sistema em funcionamento [@nemeth2018]. Ele resolve justamente o problema de errar os tamanhos no particionamento.

Os instaladores do Debian e do Ubuntu oferecem o LVM como opção. Para a primeira instalação, você não precisa dele. Fica o registro: quando administrar servidores, vai encontrá-lo com frequência.

### Criptografia de disco

A **criptografia de disco** protege os dados contra quem tenha acesso físico ao equipamento. Com ela, o conteúdo das partições é gravado cifrado, e só é legível depois que você digita uma senha na inicialização. No Linux, o mecanismo padrão é o LUKS, que os instaladores oferecem em conjunto com o LVM, em opções com nomes como "usar o disco inteiro e configurar LVM criptografado".

Para notebooks, que podem ser perdidos ou furtados, é um recurso muito recomendável, especialmente se o equipamento guarda dados de clientes, alunos ou pacientes, situação em que a Lei Geral de Proteção de Dados Pessoais exige medidas de segurança para proteger os dados pessoais tratados [@brasil2018]. Há duas contrapartidas importantes: se você esquecer a senha, **não existe recuperação**, e por isso o backup se torna ainda mais indispensável; e a senha será pedida a cada inicialização. O assunto volta no Módulo 8, na aula de segurança.

::: exemplo Planejando o particionamento do notebook da Maria
Maria tem um notebook com SSD de 250 GB, 8 GB de memória e UEFI. É sua primeira instalação, o Linux ocupará o disco inteiro e ela não pretende usar hibernação.

Decisão: usar o particionamento automático do instalador, com tudo em uma partição. Resultado esperado:

- ESP criada automaticamente, montada em `/boot/efi`;
- uma partição ext4 ocupando praticamente todo o disco, montada em `/`;
- área de troca criada pelo instalador, como partição ou como arquivo, conforme a distribuição.

Justificativa: é a primeira instalação, o disco não é grande, e a simplicidade evita erro de dimensionamento. A proteção dos arquivos pessoais fica por conta do backup em HD externo que ela já mantém. Como o notebook sai de casa todos os dias, Maria marcará também a opção de criptografia e anotará a senha em local seguro.
:::

## O percurso do instalador

Vamos agora percorrer a instalação. As telas mudam de aparência entre distribuições e entre versões, mas as perguntas são essencialmente as mesmas, porque todo instalador precisa das mesmas informações. Por isso, em vez de decorar a posição de botões, concentre-se em entender **o que está sendo perguntado** em cada etapa. A referência definitiva para os detalhes de cada versão é sempre a documentação oficial: o guia de instalação do Debian e a documentação do Ubuntu [@debian_install @ubuntu_docs].

A figura a seguir apresenta as etapas comuns a qualquer instalador.

::: figura tipo=fluxo | titulo=Etapas de uma instalação típica
Idioma e teclado: idioma do sistema e mapa de teclas
Rede: conexão cabeada ou sem fio para baixar pacotes e atualizações
Particionamento: onde o sistema será instalado e como o disco será dividido
Usuário e fuso: nome, senha, nome da máquina e fuso horário
Cópia dos arquivos: instalação do sistema básico e dos programas escolhidos
Carregador de boot: instalação do GRUB para iniciar o sistema
Reinício: retirada do pendrive e primeiro boot
:::

### Dois estilos de instalador

Você encontrará dois estilos. O primeiro é o instalador que roda **dentro da sessão *live***: você inicia o sistema pelo pendrive, vê a área de trabalho e abre o instalador por um ícone. É o caso do Ubuntu Desktop e das imagens *live* do Debian, que usam um instalador gráfico chamado Calamares. O segundo é o **instalador dedicado**, que ocupa a tela inteira desde o início, sem área de trabalho, como o instalador clássico do Debian, presente na imagem de instalação via rede. Este último faz mais perguntas e dá mais controle.

No menu inicial do pendrive do Debian, a opção "Graphical install" abre o instalador clássico com suporte a mouse; a opção "Install" abre o mesmo instalador em modo texto, operado só pelo teclado. As perguntas são idênticas.

### Idioma, localidade e teclado

A primeira pergunta é o idioma, que será usado na instalação e no sistema instalado. Escolha "Português do Brasil". Em seguida, o instalador pede a localidade, isto é, o país, que define formatos de data, moeda e número, além de sugerir o fuso horário.

A escolha do **mapa de teclado** merece atenção, pois um erro aqui faz com que a senha digitada na instalação não seja a que você pensa. No Brasil há dois padrões comuns:

- **ABNT2**: é o teclado brasileiro, que tem a tecla Ç e as teclas de acento ao lado dela. No instalador, corresponde a "Português (Brasil)" ou "Português Brasileiro".
- **Internacional dos Estados Unidos**: comum em notebooks importados, não tem a tecla Ç. A opção adequada é "Inglês (EUA, internacional com teclas mortas)", que permite produzir acentos e a cedilha por combinações de teclas.

Os instaladores oferecem um campo de teste. Use-o: digite `ç`, `ã`, `é`, `/`, `?` e `@`. Se todos saírem corretos, o mapa está certo.

### Rede

Se houver cabo conectado, a rede é configurada automaticamente. Caso contrário, o instalador lista as redes sem fio; escolha a sua e informe a senha. Estar conectado permite baixar atualizações e pacotes de idioma durante a instalação. No instalador clássico do Debian, nesta etapa também se define o **nome da máquina** (*hostname*), como `notebook`, e o nome de domínio, que em uma rede doméstica pode ficar em branco.

### Tipo de instalação e programas

O Ubuntu pergunta se você quer uma seleção padrão de aplicativos, mais enxuta, ou uma seleção estendida, com suíte de escritório e outros programas. Pergunta também se deve instalar software de terceiros para placas de vídeo e redes sem fio e suporte a formatos de mídia adicionais. Marcar essas opções é o caminho mais prático para quem tem placa NVIDIA ou precisa reproduzir formatos de áudio e vídeo comuns.

No instalador clássico do Debian, a escolha de programas vem mais adiante, em uma tela chamada "Seleção de software", em que você marca o ambiente de área de trabalho desejado, como GNOME, KDE Plasma ou Xfce, e conjuntos como "utilitários de sistema padrão". Os ambientes gráficos serão comparados no Módulo 4; se estiver em dúvida, mantenha o que vier marcado.

### Particionamento: a tela que exige calma

Chegamos à etapa em que seu estudo desta aula faz diferença. Os instaladores oferecem, em essência, três caminhos.

**Caminho 1: usar o disco inteiro.** No Ubuntu, a opção se chama "Apagar disco e instalar"; no Debian, "Guiado – usar o disco inteiro". O instalador cria uma nova tabela de partições e todas as partições necessárias. **Tudo o que existe no disco escolhido é apagado.** É o caminho certo quando o computador será dedicado ao Linux e o backup está feito. No Debian, em seguida, você escolhe entre os esquemas "todos os arquivos em uma partição", "partição `/home` separada" ou "partições `/home`, `/var` e `/tmp` separadas".

**Caminho 2: instalar ao lado de outro sistema.** Quando o instalador detecta outro sistema operacional e há condições para isso, oferece a instalação lado a lado. Trataremos dela na Aula 4.

**Caminho 3: particionamento manual.** Você cria, apaga e configura cada partição. É necessário para esquemas personalizados e para reaproveitar uma partição `/home` existente.

Há ainda as opções avançadas já comentadas: LVM e criptografia.

Antes de confirmar, todo instalador mostra um **resumo das alterações**: quais discos terão a tabela de partições alterada e quais partições serão formatadas. Esta é a sua última chance de conferir. Leia cada linha e verifique se o disco listado é o que você pretende usar, comparando tamanho e modelo. Lembre-se de que o pendrive de instalação também aparece na lista de discos.

::: figura tipo=terminal | titulo=Resumo de alterações exibido pelo instalador clássico do Debian
Se você continuar, as mudanças listadas abaixo serão gravadas nos discos.
Caso contrário, você poderá fazer mudanças adicionais manualmente.

As tabelas de partição dos dispositivos a seguir foram mudadas:
   SCSI1 (0,0,0) (sda)

As seguintes partições serão formatadas:
   partição #1 de SCSI1 (0,0,0) (sda) como ESP
   partição #2 de SCSI1 (0,0,0) (sda) como ext4
   partição #3 de SCSI1 (0,0,0) (sda) como swap

Escrever as mudanças nos discos?   <Sim>   <Não>
:::

::: atencao
Até a confirmação do resumo, **nada foi gravado no disco**. Você pode voltar, cancelar ou desligar o computador sem consequência alguma. Depois de responder "Sim", a operação não pode ser desfeita. Se o resumo mostrar algo que você não esperava, como a formatação de uma partição que deveria ser preservada, responda "Não" e revise.
:::

### Particionamento manual passo a passo

Para que você entenda o que o modo automático faz, vejamos o roteiro manual de uma instalação com `/home` separado, em disco vazio, no modo UEFI.

1. Selecione o disco e crie uma nova tabela de partições. Iniciado em modo UEFI, o instalador usará GPT.
2. No espaço livre, crie uma partição de 512 MB e defina seu uso como "Partição de sistema EFI". O ponto de montagem `/boot/efi` é atribuído automaticamente.
3. Crie uma partição de 50 GB, com uso "sistema de arquivos ext4" e ponto de montagem `/`.
4. Crie uma partição de 4 GB com uso "área de troca".
5. No espaço restante, crie uma partição com uso "sistema de arquivos ext4" e ponto de montagem `/home`.
6. Revise a lista: quatro partições, cada uma com seu uso e ponto de montagem.
7. Escolha "Finalizar o particionamento e escrever as mudanças no disco" e leia o resumo.

Em uma **reinstalação** preservando os dados, a diferença está no passo 5: em vez de criar a partição, você seleciona a partição `/home` existente, define o ponto de montagem `/home` e escolhe a opção de **manter os dados existentes**, isto é, não formatar. Confira no resumo que essa partição não aparece entre as que serão formatadas.

### Usuário, senha e fuso horário

O instalador pede seu nome completo, um **nome de usuário**, que deve ser curto, em letras minúsculas, sem espaços nem acentos, como `maria`, e uma senha. As orientações de segurança recomendam senhas longas, de preferência frases, que não reutilizem senhas de outros serviços [@certbr].

Aqui há uma diferença importante entre as duas distribuições de referência:

- No **Ubuntu**, não se define senha para o administrador (`root`). O usuário criado na instalação recebe o direito de executar tarefas administrativas com o comando `sudo`, usando a própria senha.
- No instalador clássico do **Debian**, a primeira pergunta é a senha do `root`. Se você definir uma, o usuário comum **não** terá `sudo` configurado, e as tarefas administrativas serão feitas entrando como `root`. Se você **deixar a senha do `root` em branco**, a conta `root` fica desabilitada para login e o usuário comum recebe o direito de usar `sudo`, comportamento igual ao do Ubuntu [@debian_install].

Para acompanhar este curso, cujos exemplos usam `sudo`, a recomendação no Debian é deixar a senha do `root` em branco. Usuários, grupos e privilégios são o tema da primeira aula do Módulo 6.

O **fuso horário** é escolhido pelo nome de uma cidade de referência. O Brasil tem mais de um fuso, de modo que quem mora em Manaus, Cuiabá, Rio Branco ou Fernando de Noronha deve escolher a cidade correspondente à sua região, e não a opção padrão de São Paulo.

### Instalação do GRUB

Ao final da cópia dos arquivos, o instalador instala o **GRUB**, o carregador de inicialização usado pela maioria das distribuições. É o programa que a UEFI executa e que, por sua vez, carrega o kernel Linux; quando há mais de um sistema operacional, ele apresenta um menu de escolha [@grub_manual]. Em modo UEFI, o GRUB é gravado na partição de sistema EFI e registrado na lista de entradas de inicialização do *firmware*, sem perguntas. Em modo BIOS, o instalador do Debian pergunta em qual disco instalar o GRUB: a resposta correta é o **disco interno** onde o sistema foi instalado, por exemplo `/dev/sda`, e nunca o pendrive nem uma partição.

Concluída a instalação, o instalador pede para reiniciar. Retire o pendrive quando solicitado.

::: exemplo Respostas da Maria em cada tela
- Idioma: Português do Brasil. Localidade: Brasil.
- Teclado: Português (Brasil); testou `ç`, `ã` e `?` no campo de teste.
- Rede: cabo conectado, configuração automática. Nome da máquina: `notebook`.
- Senha do `root` (Debian): deixada em branco, para usar `sudo`.
- Usuário: nome completo "Maria Souza", nome de usuário `maria`, senha em forma de frase longa.
- Fuso horário: São Paulo.
- Particionamento: guiado, disco inteiro com LVM criptografado, todos os arquivos em uma partição. No resumo, conferiu que o disco listado era o SSD de 238 GiB, e não o pendrive.
- Seleção de software: ambiente de área de trabalho padrão e utilitários de sistema padrão.
- GRUB: instalado automaticamente em modo UEFI.
:::

## Primeiro boot e pós-instalação

Ao reiniciar sem o pendrive, você verá, nesta ordem: o logotipo do fabricante, o menu do GRUB por alguns segundos (em algumas instalações com um único sistema ele fica oculto), a senha da criptografia, se você a ativou, e a tela de login. Digite sua senha e pronto: você está no seu sistema Linux instalado.

O sistema já é utilizável, mas algumas tarefas deixam a instalação realmente completa. A figura a seguir organiza a sequência recomendada.

::: figura tipo=fluxo | titulo=Sequência de tarefas após o primeiro boot
Conferir: verificar se a instalação está como planejada
Atualizar: aplicar as atualizações publicadas depois da criação da imagem
Drivers: instalar drivers adicionais, se o hardware exigir
Idioma: completar o suporte a português e conferir o teclado
Restaurar: copiar os arquivos pessoais a partir do backup
Registrar: anotar o que foi feito e atualizar a ficha técnica
:::

### Conferir a instalação

Abra o terminal e confirme que o resultado corresponde ao plano:

```
$ lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
NAME          SIZE FSTYPE MOUNTPOINTS
nvme0n1     238,5G
├─nvme0n1p1   512M vfat   /boot/efi
├─nvme0n1p2   234G ext4   /
└─nvme0n1p3     4G swap   [SWAP]
$ sudo -v && echo "sudo configurado"
[sudo] senha para maria:
sudo configurado
```

O primeiro comando mostra as partições, seus sistemas de arquivos e pontos de montagem. O segundo testa se o seu usuário pode usar `sudo`: ele pede a sua senha e, se estiver tudo certo, exibe a mensagem. Ao digitar a senha no terminal, nada aparece na tela, nem asteriscos; é o comportamento normal.

### Atualizar o sistema

A imagem que você gravou foi criada em uma data; desde então, correções de segurança e de falhas foram publicadas. Aplicá-las é a primeira providência em qualquer sistema recém-instalado. Os ambientes gráficos avisam e oferecem um aplicativo de atualização. No terminal, a sequência nas distribuições da família Debian é:

```
$ sudo apt update
$ sudo apt upgrade
```

O primeiro comando atualiza a lista de pacotes disponíveis; o segundo instala as novas versões dos pacotes já instalados, após mostrar o que será feito e pedir confirmação [@debian_apt]. O funcionamento do APT, a diferença entre os tipos de atualização e a rotina de manutenção são o assunto de todo o Módulo 7. Por ora, execute esses dois comandos e, se o kernel tiver sido atualizado, reinicie o computador.

### Drivers adicionais

Se a sua ficha técnica indicou hardware que depende de *drivers* não incluídos por padrão, este é o momento de tratá-los.

No Ubuntu, abra o aplicativo "Programas e atualizações" e vá à aba "Drivers adicionais", ou execute no terminal:

```
$ ubuntu-drivers devices
```

O comando lista os dispositivos para os quais há *drivers* adicionais e indica o recomendado. A instalação pode ser feita pela interface gráfica, escolhendo a opção marcada como recomendada e aplicando as alterações. Se o Secure Boot estiver ativo, lembre-se do procedimento de registro de chave descrito na Aula 2.

No Debian, as imagens oficiais já instalam os arquivos de *firmware* necessários e habilitam o componente `non-free-firmware`. *Drivers* proprietários, como o da NVIDIA, exigem habilitar componentes adicionais do repositório, o que você aprenderá a fazer com segurança no Módulo 7. Até lá, o *driver* livre mantém a máquina utilizável.

Como regra geral: **se tudo funciona, não instale *drivers* adicionais por instalar**. Cada módulo de terceiros é um componente a mais para dar manutenção.

### Idioma e teclado

Mesmo escolhendo português na instalação, alguns pacotes de tradução podem ficar faltando, sobretudo se a instalação foi feita sem internet. Nas configurações do sistema, na seção de região e idioma, o Ubuntu avisa quando o suporte ao idioma está incompleto e oferece a instalação do que falta. Confira também, na mesma seção, se os formatos de data, número e moeda estão no padrão do Brasil.

Se o teclado ficou com o mapa errado, corrija nas configurações do ambiente gráfico, na seção de teclado. Em um sistema Debian sem ambiente gráfico, o mapa é reconfigurado com `sudo dpkg-reconfigure keyboard-configuration`.

### Restaurar os dados e registrar

Copie de volta seus arquivos do backup para as pastas correspondentes do diretório pessoal: `Documentos`, `Imagens`, `Vídeos`. Não apague o backup depois de restaurar; ele continua sendo a sua segunda cópia.

Por fim, registre o que foi feito: distribuição e versão, data, esquema de particionamento, *drivers* adicionais instalados e pendências. Esse registro simples vale ouro meses depois.

::: saiba Onde configurar o que ficou faltando
Nas distribuições de uso geral, quase tudo o que foi respondido na instalação pode ser alterado depois, nas configurações do ambiente gráfico: idioma, formatos regionais, mapa de teclado, fuso horário, nome da máquina e usuários. A documentação de ajuda do GNOME, ambiente padrão do Ubuntu e do Debian, descreve cada uma dessas telas [@gnome_help]. O que **não** se altera com facilidade depois é o particionamento, e é por isso que ele mereceu a maior parte desta aula.
:::

## Erros comuns e como recuperar

Mesmo com boa preparação, imprevistos acontecem. O importante é reconhecer o sintoma, não entrar em pânico e seguir um raciocínio. Lembre-se da principal ferramenta de recuperação que você já tem: o **pendrive *live***, com o qual é possível iniciar a máquina, acessar o disco interno, copiar arquivos e fazer reparos.

O quadro a seguir relaciona os problemas mais frequentes com suas causas e soluções.

::: quadro titulo=Problemas comuns na instalação e no primeiro boot
| Sintoma | Causa provável | O que fazer |
|---|---|---|
| computador ignora o pendrive | ordem de boot; mídia mal gravada | usar o menu de boot; regravar a mídia |
| tela preta ao iniciar o instalador | *driver* de vídeo incompatível | usar a opção de gráficos seguros no menu |
| instalador não lista o disco interno | controladora em modo RAID no *firmware* | mudar para AHCI na configuração |
| após instalar, mensagem de falta de sistema | modo de boot diferente do usado ao instalar | iniciar no mesmo modo da instalação |
| acentos e símbolos trocados | mapa de teclado errado | corrigir nas configurações de teclado |
| `sudo` recusa o usuário no Debian | senha de `root` definida na instalação | incluir o usuário no grupo `sudo` |
:::

Vamos comentar os casos que pedem mais explicação.

### Tela preta ao iniciar o instalador ou o sistema

Em algumas placas de vídeo, o *driver* padrão falha logo no início, e a tela fica preta ou congelada. Os menus de inicialização das imagens *live* costumam oferecer uma entrada alternativa, com nome como "gráficos seguros" (*safe graphics*). Ela passa ao kernel o parâmetro `nomodeset`, que instrui o sistema a usar um modo de vídeo básico. A imagem fica com resolução inferior, mas permite concluir a instalação e, depois, instalar o *driver* adequado.

### O disco interno não aparece no instalador

Alguns notebooks saem de fábrica com a controladora de armazenamento configurada em um modo RAID proprietário, no qual o disco não é apresentado de forma padrão ao sistema. A solução é entrar na tela de configuração do *firmware* e alterar o modo da controladora SATA ou NVMe para **AHCI**. Atenção: se há um Windows instalado nesse disco, essa mudança pode impedir que ele inicie, a menos que seja preparada antes dentro do próprio Windows. Em *dual boot*, pesquise o procedimento para o seu modelo antes de alterar.

### O sistema foi instalado, mas não inicia

Se, ao reiniciar, aparecer uma mensagem do *firmware* dizendo que não há dispositivo de inicialização, verifique, nesta ordem:

1. Se o pendrive foi retirado e se o disco interno é a primeira opção de inicialização.
2. Se o modo de inicialização é o mesmo usado na instalação. Um sistema instalado em modo UEFI não inicia se o *firmware* for alterado para o modo legado, e vice-versa.
3. Se a entrada da distribuição existe na lista de inicialização do *firmware*. A partir de uma sessão *live* em modo UEFI, o comando `efibootmgr` lista as entradas:

```
$ sudo efibootmgr
BootCurrent: 0003
BootOrder: 0001,0003,0000
Boot0000* Windows Boot Manager
Boot0001* debian
Boot0003* UEFI: SanDisk Cruzer Blade
```

A linha `BootOrder` mostra a ordem de tentativa, e cada linha `Boot` é uma entrada. No exemplo, a entrada `debian` existe e é a primeira. Se ela não existir, o carregador de inicialização precisa ser reinstalado, procedimento que você verá em detalhes na Aula 4, quando tratarmos da recuperação do GRUB.

### O usuário não consegue usar `sudo` no Debian

Se você definiu uma senha para o `root` durante a instalação do Debian, seu usuário não foi incluído no grupo `sudo`. A correção é rápida. Entre como `root` com o comando `su -`, informando a senha do `root`, e adicione o usuário ao grupo:

```
$ su -
Senha:
# adduser maria sudo
# exit
```

Encerre a sessão do ambiente gráfico e entre novamente para que a mudança tenha efeito. O símbolo `#` no *prompt* indica que os comandos estão sendo executados como `root`.

### Esqueci de restaurar algo, ou formatei o que não devia

Se um arquivo ficou de fora da restauração, ele está no backup. Se uma partição foi formatada por engano e não havia backup, pare de usar o disco imediatamente, pois cada gravação reduz a chance de recuperação, e procure ajuda especializada. Existem ferramentas livres de recuperação de dados, mas o resultado nunca é garantido. Este é o cenário que toda a Aula 2 foi escrita para evitar.

### Método para qualquer problema

Diante de um erro não listado aqui, siga o método que você usará ao longo de todo o curso:

1. **Copie a mensagem de erro exatamente como aparece.** Fotografe a tela, se necessário.
2. **Identifique a etapa** em que o erro ocorreu: inicialização do pendrive, particionamento, cópia de arquivos, instalação do GRUB, primeiro boot.
3. **Consulte a documentação oficial** da distribuição, que costuma ter uma seção de solução de problemas de instalação.
4. **Pesquise a mensagem exata**, entre aspas, junto com o nome e a versão da distribuição.
5. **Altere uma coisa de cada vez** e anote o que mudou.

## Atividades de aprendizagem

### Atividade prática

**Tema:** instalação completa de uma distribuição da família Debian, com planejamento de particionamento e pós-instalação.

**Material necessário:** o pendrive preparado e verificado na Aula 2, o backup testado, a ficha técnica e o *checklist* pré-instalação preenchido. Se você não dispõe de um computador que possa ter o disco apagado, **não improvise**: leia o roteiro, planeje no papel e execute a instalação dentro de uma máquina virtual depois de estudar a Aula 5. Se o computador tem outro sistema que você deseja manter, estude antes a Aula 4.

**Roteiro:**

1. Escreva o plano de particionamento: esquema escolhido (tudo em uma partição ou `/home` separado), tamanho de cada partição, sistema de arquivos e ponto de montagem. Justifique a escolha em três linhas.
2. Inicie pelo pendrive em modo *live* e confirme, com `ls /sys/firmware/efi`, o modo de inicialização. Execute `lsblk -o NAME,SIZE,MODEL` e anote o nome, o tamanho e o modelo do disco de destino.
3. Abra o instalador. Escolha idioma, localidade e mapa de teclado. Use o campo de teste para digitar `ç ã é / ? @` e registre o resultado.
4. Conecte-se à rede.
5. Na tela de particionamento, selecione a opção correspondente ao seu plano. Antes de confirmar, copie em papel, ou fotografe, o resumo das alterações. Confira se o disco listado é o que você anotou no passo 2.
6. Informe nome de usuário, senha e nome da máquina. Se estiver usando o instalador clássico do Debian, deixe a senha do `root` em branco. Escolha o fuso horário correto para a sua cidade.
7. Aguarde a conclusão, reinicie e retire o pendrive.
8. No primeiro boot, abra o terminal e execute `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS`, `df -h`, `free -h` e `cat /etc/fstab`. Compare o resultado com o plano do passo 1 e registre as diferenças.
9. Atualize o sistema com `sudo apt update` e `sudo apt upgrade`. Anote quantos pacotes foram atualizados.
10. Verifique a necessidade de *drivers* adicionais, o suporte ao idioma e o mapa de teclado.
11. Restaure alguns arquivos do backup e abra-os.
12. Redija o registro da instalação: distribuição e versão, data, esquema de particionamento, pendências.

**Produto final:** o plano de particionamento, o registro do resumo de alterações, as saídas dos comandos do passo 8 e o registro da instalação.

### Exercícios de fixação

**Questão 1.** Explique a diferença entre partição, sistema de arquivos e ponto de montagem, usando um exemplo com as partições de um notebook.

**Questão 2.** Assinale a alternativa correta sobre os esquemas MBR e GPT.
a) O MBR aceita até 128 partições primárias.
b) O GPT guarda uma cópia de reserva da tabela de partições e é o esquema associado à UEFI.
c) O GPT só funciona em discos menores que 2 TiB.
d) O MBR é o esquema recomendado para computadores com UEFI.
e) MBR e GPT são sistemas de arquivos concorrentes do ext4.

**Questão 3.** Você precisa de um HD externo para levar vídeos de 10 GB entre um computador com Linux e outro com Windows. Qual sistema de arquivos escolheria e por que o FAT32 não serve?

**Questão 4.** Por que o arquivo `/etc/fstab` identifica as partições por UUID, e não por nomes como `/dev/sdb1`?

**Questão 5.** Assinale a alternativa que descreve corretamente a área de troca.
a) É uma cópia de segurança automática dos arquivos pessoais.
b) Substitui a memória principal sem perda de desempenho.
c) Só pode existir como partição, nunca como arquivo.
d) É um espaço em disco usado pelo kernel como extensão da memória, bem mais lento que ela.
e) É a partição onde a UEFI procura os programas de inicialização.

**Questão 6.** Cite uma vantagem e uma desvantagem de manter `/home` em partição separada. Por que isso não dispensa o backup?

**Questão 7.** No instalador clássico do Debian, qual é a consequência de deixar em branco a senha do `root`? E a de preenchê-la?

**Questão 8.** Após a instalação, o computador exibe uma mensagem do *firmware* dizendo que não há dispositivo de inicialização. Liste três verificações que você faria, na ordem.

### Pesquisa complementar orientada

1. No guia de instalação do Debian, localize o capítulo que descreve o uso do instalador e a seção sobre particionamento. Produza um quadro com os esquemas de particionamento guiado oferecidos e, para cada um, uma situação em que você o recomendaria.
2. No manual do GNU GRUB, leia a parte introdutória que explica o que é o GRUB e seu papel na inicialização. Escreva um resumo de até dez linhas explicando, com suas palavras, a relação entre *firmware*, GRUB e kernel.
3. Na documentação oficial do Ubuntu, localize as orientações de instalação do Ubuntu Desktop na versão LTS vigente. Compare as etapas descritas com a figura de etapas desta aula e registre o que mudou de nome ou de ordem.

## Resumo da aula

Nesta aula você construiu os conceitos que sustentam qualquer instalação. Um disco é dividido em partições, registradas em uma tabela de partições que pode seguir o esquema MBR, antigo e limitado, ou GPT, atual e associado à UEFI. Cada partição recebe um sistema de arquivos; o ext4 é o padrão das distribuições de referência, enquanto FAT32, exFAT e NTFS aparecem na convivência com outros sistemas e em mídias removíveis. No Linux não há letras de unidade: as partições são montadas em diretórios da árvore única, e essa configuração fica registrada em `/etc/fstab`. A área de troca estende a memória, e a partição de sistema EFI guarda os programas de inicialização.

Com esses conceitos, você comparou esquemas de particionamento, situou o LVM e a criptografia de disco e percorreu o instalador sabendo o significado de cada pergunta: idioma, teclado, rede, particionamento, usuário, fuso horário e GRUB. Viu também o que fazer no primeiro boot, com destaque para a atualização do sistema, e como raciocinar diante dos erros mais comuns.

Pontos-chave:

- Partição é uma região do disco; sistema de arquivos é a organização interna dela; ponto de montagem é o diretório em que ela aparece.
- Em máquinas com UEFI, usa-se GPT e uma partição de sistema EFI em FAT32, montada em `/boot/efi`.
- ext4 é a escolha padrão para o sistema; exFAT serve para mídias compartilhadas com outros sistemas.
- A área de troca pode ser partição ou arquivo e não substitui memória.
- Para a primeira instalação, "tudo em uma partição" é o esquema mais simples e seguro; `/home` separado facilita reinstalações, mas não é backup.
- Nada é gravado no disco antes da confirmação do resumo de alterações: leia-o sempre.
- No Debian, deixar a senha do `root` em branco configura o `sudo` para o usuário criado.
- Depois do primeiro boot: conferir, atualizar, tratar *drivers*, completar o idioma, restaurar dados e registrar.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Nomes de pessoas e instituições são inventados.*

**Os notebooks da ONG Semear Leitura**

A ONG Semear Leitura mantém, em um bairro da periferia de Salvador, uma biblioteca comunitária e oficinas de redação para adolescentes. No início do ano, a organização recebeu de uma empresa parceira seis notebooks usados, todos do mesmo modelo: processador de quatro núcleos de 64 bits, 8 GB de memória, SSD de 240 GB e *firmware* UEFI. Os equipamentos vieram com os discos apagados, sem sistema operacional.

A coordenadora, Lúcia Bastos, decidiu que os notebooks seriam usados nas oficinas e emprestados aos educadores para atividades externas, como cadastros de famílias em mutirões. A instalação ficou a cargo de dois voluntários: Rafael, que trabalha com suporte técnico, e Bianca, estudante de pedagogia que nunca havia instalado um sistema operacional.

Rafael propôs instalar uma distribuição de suporte estendido e fez a primeira máquina sozinho, em vinte minutos, usando o particionamento automático com tudo em uma partição. Bianca observou e, na segunda máquina, tentou repetir. Na tela de teclado, aceitou a opção que apareceu selecionada, sem testar. Criou o usuário, definiu a senha e concluiu. No primeiro boot, a senha foi recusada. Depois de várias tentativas, Rafael percebeu o motivo: os notebooks tinham teclado no padrão internacional, e o mapa selecionado era o ABNT2. Um dos símbolos da senha de Bianca saía diferente na tela de login. A máquina precisou ser reinstalada.

Na terceira máquina, surgiu uma discussão. Os educadores guardariam nos notebooks as fichas de cadastro das famílias atendidas, com nomes, endereços, telefones e informações sobre renda. Bianca perguntou o que aconteceria se um notebook fosse esquecido em um ônibus. Rafael respondeu que a senha de login protegeria os dados. Bianca, que havia lido sobre o assunto na preparação, lembrou que a senha de login não impede que alguém retire o SSD e o leia em outro computador, e que o instalador oferecia uma opção de criptografia de disco.

Rafael resistiu: com criptografia, cada educador teria de digitar uma senha a mais ao ligar a máquina, e, se alguém a esquecesse, os dados estariam perdidos. Lúcia foi chamada a decidir. Ela ponderou que a ONG já enviava as fichas semanalmente para um sistema central e que, portanto, havia cópia dos dados, mas reconheceu que a exposição de informações das famílias seria grave para elas e para a credibilidade da organização.

Outro ponto apareceu na quarta máquina. Um dos educadores, Jorge, pediu que seu notebook tivesse `/home` separado, porque ouviu dizer que "assim nunca se perde nada". Rafael explicou que a separação ajuda em reinstalações, mas não protege contra perda ou defeito do equipamento.

Ao final do dia, havia quatro máquinas instaladas de três maneiras diferentes: duas com tudo em uma partição e sem criptografia, uma com criptografia e uma com `/home` separado. Ninguém havia anotado qual era qual, e as atualizações só tinham sido aplicadas na primeira. Lúcia pediu que, antes de instalar as duas restantes, a dupla apresentasse uma proposta única, por escrito, para as seis.

**Questões para reflexão**

1. Que procedimento simples, descrito nesta aula, teria evitado a reinstalação da segunda máquina? Por que o erro só apareceu na tela de login?
2. Considerando o tipo de informação armazenada e o uso externo dos notebooks, você recomendaria a criptografia de disco? Como responderia às objeções de Rafael?
3. O pedido de Jorge, de ter `/home` separado para "nunca perder nada", resolve o risco que o preocupa? Que medida realmente o resolveria?
4. Quais são os problemas práticos de ter seis máquinas iguais instaladas de três maneiras diferentes e sem registro? Como seria o documento de padronização que Lúcia pediu?
5. Que tarefas de pós-instalação ficaram por fazer em parte das máquinas, e que riscos isso traz?
