# Gabarito da avaliação do módulo

::: quadro titulo=Gabarito da avaliação do Módulo 3
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | c | Aula 1 |
| 2 | a | Aula 1 |
| 3 | e | Aula 1 |
| 4 | b | Aula 1 |
| 5 | d | Aula 2 |
| 6 | b | Aula 2 |
| 7 | a | Aula 2 |
| 8 | e | Aula 2 |
| 9 | c | Aula 3 |
| 10 | d | Aula 3 |
| 11 | a | Aula 3 |
| 12 | e | Aula 3 |
| 13 | b | Aula 4 |
| 14 | d | Aula 4 |
| 15 | c | Aula 4 |
| 16 | a | Aula 4 |
| 17 | e | Aula 5 |
| 18 | b | Aula 5 |
| 19 | d | Aula 5 |
| 20 | c | Aula 5 |
:::

**Questão 1 – alternativa c.** O nome `amd64` designa a arquitetura x86 de 64 bits, cuja especificação foi criada pela AMD e é adotada também pelos processadores Intel. O nome não indica a marca do processador. A imagem `arm64` destina-se a processadores ARM, como os do Raspberry Pi, e não inicia em um notebook com Intel Core i5.

**Questão 2 – alternativa a.** O *driver* é código do sistema operacional, executado pelo processador do computador dentro do kernel; o *firmware* é o programa que roda no processador do próprio dispositivo e, em muitos componentes, precisa ser enviado pelo sistema a cada inicialização. O *firmware* frequentemente não é livre, os módulos são carregados apenas quando necessários e a maioria dos *drivers* já acompanha o kernel.

**Questão 3 – alternativa e.** A coluna "disponível" estima quanta memória pode ser entregue a novos programas. A memória contabilizada em "buff/cache" é usada pelo kernel para acelerar o acesso a arquivos e é liberada assim que um programa precisa dela. Olhar apenas para a coluna "livre" leva à conclusão equivocada de falta de memória.

**Questão 4 – alternativa b.** O `lspci` lista os dispositivos do barramento PCI, onde ficam as placas internas. A opção `-nn` acrescenta os códigos de fabricante e de produto, e a opção `-k` mostra o *driver* do kernel em uso. Os demais comandos tratam de discos, do kernel, da memória e do processador.

**Questão 5 – alternativa d.** A regra orienta a manter pelo menos três cópias dos dados, em pelo menos dois tipos de mídia, com pelo menos uma cópia em outro local físico, de modo a reduzir os riscos de falha simultânea, de defeito de uma tecnologia e de desastre local.

**Questão 6 – alternativa b.** O resumo comprova apenas que a imagem corresponde ao valor contido no arquivo de resumos. Se esse arquivo veio do mesmo servidor, quem adulterasse a imagem poderia adulterá-lo também. A assinatura digital do arquivo de resumos, verificada com a chave pública do projeto, cuja impressão digital foi conferida em fonte oficial, é o que garante a autenticidade.

**Questão 7 – alternativa a.** A imagem deve ser gravada no dispositivo inteiro, e não em uma partição. O parâmetro `if` indica a origem, e `of`, o destino. Como o `dd` sobrescreve o destino sem confirmação, é indispensável identificar o pendrive com `lsblk` imediatamente antes; os nomes de dispositivo não são fixos.

**Questão 8 – alternativa e.** No modo *live*, o sistema roda a partir da mídia removível e da memória, sem alterar o disco, a menos que o usuário decida instalar ou gravar nele. Por isso é ideal para testar o hardware. Sem o recurso de persistência, nada do que é criado na sessão permanece após o desligamento.

**Questão 9 – alternativa c.** A UEFI trabalha com o esquema GPT e procura os programas de inicialização em uma partição de sistema EFI, formatada em FAT32, que no Linux é montada em `/boot/efi`.

**Questão 10 – alternativa d.** O exFAT é lido e gravado por Linux e Windows e não tem o limite de 4 GiB por arquivo, que inviabilizaria o FAT32 para vídeos de 12 GB. O ext4 não é lido nativamente pelo Windows, e o XFS é um sistema de arquivos do Linux.

**Questão 11 – alternativa a.** Com `/home` separado, é possível formatar apenas a partição raiz em uma reinstalação, mantendo os dados pessoais. Como as duas partições ficam no mesmo disco, uma falha do disco, um furto ou um erro no particionamento atinge ambas; por isso, a separação não é backup.

**Questão 12 – alternativa e.** Quando a senha do `root` é deixada em branco, o instalador do Debian desabilita o login direto dessa conta e inclui o primeiro usuário no grupo que pode usar `sudo`, comportamento semelhante ao do Ubuntu. Se a senha for preenchida, o usuário comum não recebe esse direito automaticamente.

**Questão 13 – alternativa b.** Com a inicialização rápida, o Windows grava parte de seu estado em disco em vez de desligar por completo. As partições NTFS ficam em estado de hibernação, e gravar nelas a partir do Linux poderia corromper dados; por segurança, o Linux recusa a montagem para gravação.

**Questão 14 – alternativa d.** A partição de sistema EFI é compartilhada: guarda, em pastas separadas, os gerenciadores de inicialização de todos os sistemas. Formatá-la ou excluí-la apagaria o gerenciador do Windows, que deixaria de iniciar.

**Questão 15 – alternativa c.** Se a entrada da distribuição continua existindo e funciona quando escolhida no menu do *firmware*, nada foi apagado: apenas a ordem de inicialização foi alterada. Basta recolocar a entrada do Linux em primeiro lugar, na tela de configuração ou com `efibootmgr -o`.

**Questão 16 – alternativa a.** O relógio de hardware é interpretado como UTC pelo Linux e como hora local pelo Windows. Cada sistema o regrava no seu padrão, e o outro o lê errado. A solução é fazer os dois adotarem a mesma convenção, por exemplo com `timedatectl set-local-rtc 1` no Linux.

**Questão 17 – alternativa e.** O hipervisor do tipo 2 é um aplicativo instalado sobre um sistema operacional hospedeiro, que continua responsável pelo hardware. O que roda diretamente sobre o hardware é o hipervisor do tipo 1.

**Questão 18 – alternativa b.** No modo *bridge*, a placa virtual é ligada à rede física, e a máquina virtual recebe um endereço da própria rede local, podendo ser alcançada por outros computadores. No modo NAT, ela fica atrás do hospedeiro e não é acessível de fora sem redirecionamento de portas.

**Questão 19 – alternativa d.** O *snapshot* registra um estado ao qual se pode retornar, mas é formado por arquivos de diferenças que dependem do disco virtual original e ficam no mesmo disco do hospedeiro. Não é backup, ocupa espaço crescente e não é incluído na exportação.

**Questão 20 – alternativa c.** A máquina virtual simula um computador inteiro e executa um sistema operacional completo, com kernel próprio. O contêiner isola processos que usam o kernel do sistema hospedeiro, o que o torna mais leve, porém incapaz de executar um sistema com kernel diferente.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** O nome `amd64` identifica a arquitetura x86 de 64 bits, e não a marca do processador. A especificação foi criada pela AMD e adotada pela Intel; por isso, processadores Intel Core de 64 bits usam a imagem `amd64`. A imagem `arm64` é para processadores ARM.

**Questão 2.** Alternativa b. O *driver* integra o sistema operacional e traduz pedidos genéricos para os comandos do dispositivo; o *firmware* é executado pelo processador do próprio dispositivo.

**Questão 3.** Não. A coluna "livre" indica apenas a memória sem nenhum uso. A coluna "disponível", com 4,1 GiB, mostra quanto pode ser entregue a novos programas, pois inclui a memória de cache, que o kernel libera quando necessário.

**Questão 4.** Alternativa d. O `lspci -k` mostra, para cada dispositivo PCI, o *driver* do kernel em uso e os módulos disponíveis.

**Questão 5.** Muitos dispositivos, sobretudo placas de rede sem fio, só funcionam depois de receber um arquivo de *firmware* distribuído sem código-fonte. Como as imagens oficiais não traziam esses arquivos, era comum instalar o Debian e ficar sem rede. A partir do Debian 12, o projeto ajustou seu Contrato Social e passou a incluir esses arquivos nas imagens oficiais, no componente `non-free-firmware`, e o instalador os carrega quando o hardware precisa.

**Questão 6.** São 12 processadores lógicos: 1 soquete multiplicado por 6 núcleos por soquete, multiplicado por 2 *threads* por núcleo.

**Questão 7.** Se o adaptador aparece no `lsusb`, o hardware, a porta e o cabo estão funcionando, e o kernel detectou o dispositivo. O problema está no *driver* ou no *firmware*. O próximo passo é examinar as mensagens do kernel, com `sudo dmesg`, em busca de avisos sobre *firmware* ausente, e pesquisar o código `fabricante:produto` junto com o nome da distribuição.

**Questão 8.** Alternativa c. O requisito mínimo é o piso abaixo do qual o funcionamento não é garantido; o recomendado indica uso confortável em tarefas comuns. Os valores variam entre distribuições, versões e ambientes gráficos.

## Aula 2

**Questão 1.** O 3 indica três cópias dos dados, o original e mais duas, o que protege contra a falha de duas ao mesmo tempo. O 2 indica dois tipos de mídia ou de dispositivo, o que protege contra um defeito que afete uma mesma tecnologia. O 1 indica uma cópia em outro local, o que protege contra eventos que atingem o local inteiro, como furto, incêndio ou enchente.

**Questão 2.** O erro foi copiar o arquivo ISO como um arquivo comum. A imagem precisa ser gravada no pendrive, de modo que sua estrutura interna, com tabela de partições e arquivos de inicialização, passe a ser a do dispositivo. A correção é usar uma ferramenta de gravação de imagens, gráfica ou o comando `dd`.

**Questão 3.** Alternativa c. O resumo confirma que a imagem corresponde ao valor publicado; a assinatura confirma que o arquivo de resumos foi produzido pelo projeto.

**Questão 4.** O aviso informa que o usuário não declarou ao GPG que confia naquela chave; não indica problema na assinatura. O que dá segurança é comparar a impressão digital da chave importada com a publicada em fonte oficial da distribuição.

**Questão 5.** O parâmetro `if=` indica o arquivo de origem, a imagem; `of=` indica o destino, o dispositivo do pendrive. Se o destino fosse o disco interno, o início desse disco seria sobrescrito, destruindo a tabela de partições e tornando inacessíveis o sistema e os dados, sem pedido de confirmação e sem possibilidade de desfazer.

**Questão 6.** Alternativa d. Debian e Ubuntu utilizam um programa de inicialização assinado, aceito pelas chaves presentes no *firmware*, e podem ser instalados com o Secure Boot ativo.

**Questão 7.** Exemplos de itens: resolução de vídeo e brilho, áudio, rede sem fio, teclado com acentos, *touchpad*, câmera, suspensão, impressora. Ver a área de trabalho comprova apenas que o vídeo básico funciona; componentes como rede sem fio, som e suspensão podem falhar de forma independente, e é melhor descobrir isso antes da instalação.

**Questão 8.** Porque o sistema em modo *live* funciona na memória, e as alterações não são gravadas na mídia. O recurso de persistência reserva uma área do pendrive para guardar as alterações entre as sessões.

## Aula 3

**Questão 1.** Partição é uma região do disco tratada como dispositivo independente, por exemplo `/dev/nvme0n1p2`. Sistema de arquivos é a estrutura que organiza os arquivos dentro da partição, por exemplo ext4. Ponto de montagem é o diretório em que o conteúdo da partição aparece na árvore, por exemplo `/`. Em um notebook, a partição `nvme0n1p1`, em FAT32, é montada em `/boot/efi`, e a `nvme0n1p2`, em ext4, em `/`.

**Questão 2.** Alternativa b. O GPT mantém cópia de reserva da tabela no final do disco e é o esquema associado à UEFI.

**Questão 3.** O exFAT, pois é lido e gravado pelos dois sistemas e aceita arquivos grandes. O FAT32 não serve porque não admite arquivos maiores que 4 GiB.

**Questão 4.** Porque os nomes de dispositivo dependem da ordem de detecção e podem mudar quando discos são acrescentados ou removidos. O UUID é gravado no próprio sistema de arquivos e permanece o mesmo, garantindo que a partição certa seja montada no lugar certo.

**Questão 5.** Alternativa d. A área de troca é um espaço em disco que o kernel usa como extensão da memória, com desempenho muito inferior ao dela.

**Questão 6.** Vantagem: permite reinstalar o sistema formatando só a partição raiz, preservando os arquivos pessoais. Desvantagem: exige acertar os tamanhos previamente, podendo sobrar espaço em uma partição e faltar na outra. Não dispensa o backup porque as partições estão no mesmo disco e estão sujeitas à mesma falha, ao mesmo furto e a erros na tela de particionamento.

**Questão 7.** Em branco: a conta `root` fica sem login direto, e o usuário criado na instalação pode usar `sudo`. Preenchida: o `root` tem senha própria, e o usuário comum não recebe o direito de usar `sudo`, sendo necessário incluí-lo no grupo `sudo` depois.

**Questão 8.** Primeiro, verificar se o pendrive foi retirado e se o disco interno está na ordem de inicialização. Segundo, verificar se o modo de inicialização do *firmware*, UEFI ou legado, é o mesmo usado na instalação. Terceiro, a partir de uma sessão *live*, verificar com `efibootmgr` se a entrada da distribuição existe; se não existir, reinstalar o carregador de inicialização.

## Aula 4

**Questão 1.** No *dual boot*, apenas um sistema funciona por vez, com acesso integral ao hardware, e é preciso reiniciar para trocar. Na máquina virtual, os dois sistemas funcionam ao mesmo tempo, mas dividem processador e memória, e o convidado acessa o hardware por meio do hipervisor.

**Questão 2.** Porque, com ela, o Windows não desliga completamente e deixa suas partições em estado de hibernação. Gravar nessas partições a partir do Linux poderia corromper dados, e o Linux recusa a montagem para gravação.

**Questão 3.** Alternativa c. A partição de sistema EFI deve ser reutilizada sem formatação.

**Questão 4.** A criptografia do Windows estava ativa e detectou a mudança na cadeia de inicialização causada pela instalação do GRUB. Antes de instalar, o usuário deveria ter verificado o estado da criptografia, guardado a chave de recuperação fora do computador e suspendido ou desativado a proteção.

**Questão 5.** O Linux grava o relógio de hardware em UTC, e o Windows o interpreta como hora local; no horário de Brasília, a diferença é de três horas. Uma solução é configurar o Linux para tratar o relógio de hardware como hora local, com `timedatectl set-local-rtc 1 --adjust-system-clock`.

**Questão 6.** Alternativa d. Primeiro devolve-se a inicialização ao Windows; só depois as partições do Linux são excluídas.

**Questão 7.** Nível 1: abrir o menu de inicialização do *firmware* e escolher a entrada da distribuição. Nível 2: com o Linux iniciado, corrigir a ordem com `efibootmgr -o` ou pela tela de configuração. Nível 3: se a entrada não existir, iniciar por um pendrive *live*, montar as partições, entrar no sistema com `chroot` e executar `grub-install` e `update-grub`.

**Questão 8.** Suficiente: praticar comandos de navegação e manipulação de arquivos e praticar o gerenciamento de pacotes com o APT. Não adequado: estudar particionamento, instalação e inicialização com GRUB, e conhecer os ambientes gráficos de desktop.

## Aula 5

**Questão 1.** Hospedeiro é o computador físico com seu sistema, por exemplo o notebook com Windows. Convidado é o sistema instalado na máquina virtual, por exemplo o Debian. Hipervisor é o software que cria e controla as máquinas virtuais, por exemplo o VirtualBox.

**Questão 2.** Alternativa b. O hipervisor do tipo 2 é um programa executado sobre um sistema operacional existente.

**Questão 3.** Primeiro, verificar se a virtualização por hardware está habilitada na configuração do *firmware*. Segundo, em hospedeiro Windows, verificar se recursos que usam o hipervisor da Microsoft, como o Hyper-V e o WSL 2, estão ativos.

**Questão 4.** No modo NAT, a máquina virtual acessa a rede em nome do hospedeiro e não é visível de fora. No modo *bridge*, ela é ligada diretamente à rede física e recebe um endereço da rede local. Para o acesso por SSH a partir de outro computador da casa, usa-se o modo *bridge*.

**Questão 5.** Alternativa c. O *snapshot* registra um estado e permite retornar a ele, mas depende dos arquivos originais.

**Questão 6.** A pasta compartilhada pertence ao grupo `vboxsf`, e o usuário não faz parte dele. Resolve-se com `sudo adduser maria vboxsf`, substituindo o nome de usuário, e iniciando uma nova sessão.

**Questão 7.** Cerca de 9 GB, pois o disco dinâmico cresce conforme o uso, até o limite de 40 GB. Com tamanho fixo, o arquivo ocuparia 40 GB desde a criação.

**Questão 8.** A máquina virtual tem kernel próprio, e o contêiner compartilha o kernel do hospedeiro. Consequência: o contêiner é mais leve e inicia em instantes, mas não pode executar um sistema operacional com kernel diferente do hospedeiro.
