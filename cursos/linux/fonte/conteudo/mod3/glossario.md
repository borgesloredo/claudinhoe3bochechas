**Adicionais de convidado**: conjunto de *drivers* e programas instalados dentro do sistema convidado de uma máquina virtual para melhorar a integração com o hospedeiro, habilitando tela ajustável, área de transferência e pastas compartilhadas.

**AMD64**: nome dado no Debian e no Ubuntu à arquitetura x86 de 64 bits, usada em processadores Intel e AMD de computadores pessoais e servidores.

**Área de troca (*swap*)**: espaço em disco, na forma de partição ou de arquivo, usado pelo kernel como extensão da memória principal; é bem mais lento que a memória.

**ARM64**: arquitetura ARM de 64 bits, também chamada AArch64, presente em celulares, em placas como o Raspberry Pi e em parte dos servidores e notebooks.

**Arquitetura de processador**: conjunto de instruções e de características que define a "linguagem" entendida por uma família de processadores; determina qual imagem de instalação deve ser usada.

**Assinatura digital**: resultado de uma operação com chave privada que permite, com a chave pública correspondente, comprovar a autoria e a integridade de um arquivo.

**Backup**: cópia de segurança dos dados, guardada em local diferente do original e testada, para permitir a recuperação em caso de perda.

**BIOS**: geração antiga do *firmware* de placas-mãe, que inicia o sistema lendo o primeiro setor do disco e trabalha com o esquema de partições MBR.

**BitLocker**: recurso de criptografia de disco do Windows; quando ativo, exige cuidados e a chave de recuperação antes de qualquer alteração de particionamento ou de inicialização.

***Boot***: processo de inicialização do computador, do momento em que é ligado até o carregamento do sistema operacional.

***Bridge* (modo ponte)**: modo de rede em que a placa virtual é ligada diretamente à rede física do hospedeiro, tornando a máquina virtual visível na rede local.

***Chroot***: técnica que muda o diretório raiz aparente de um processo; usada, a partir de uma sessão *live*, para executar comandos de reparo dentro de um sistema instalado.

**Contêiner**: conjunto de processos isolados que compartilham o kernel do sistema hospedeiro, carregando apenas os programas e as bibliotecas de que a aplicação precisa.

**Disco virtual**: arquivo guardado no hospedeiro que a máquina virtual enxerga como seu disco rígido; pode ter alocação dinâmica ou tamanho fixo.

***Driver* de dispositivo**: parte do sistema operacional que conhece os detalhes de um dispositivo de hardware e o apresenta ao kernel de forma padronizada.

***Dual boot***: configuração em que dois sistemas operacionais estão instalados no mesmo computador e se escolhe, a cada inicialização, qual será carregado.

**ext4**: sistema de arquivos com *journaling* que é o padrão nas instalações do Debian e do Ubuntu.

**exFAT**: sistema de arquivos para mídias removíveis, compatível com Windows, macOS e Linux, sem o limite de 4 GiB por arquivo do FAT32.

**FAT32**: sistema de arquivos antigo e amplamente compatível, usado na partição de sistema EFI e em mídias pequenas; não aceita arquivos maiores que 4 GiB.

***Firmware***: programa executado pelo próprio dispositivo de hardware; o termo também designa o programa gravado na placa-mãe que inicia o computador.

**GPT**: esquema de tabela de partições associado à UEFI, que admite muitas partições, discos grandes e mantém cópia de reserva da tabela.

**GRUB**: carregador de inicialização usado pela maioria das distribuições Linux; carrega o kernel e apresenta o menu de escolha de sistemas.

***Hash* (soma de verificação)**: sequência de tamanho fixo calculada a partir de um arquivo, usada para verificar se ele não foi alterado; o SHA-256 é o algoritmo mais comum.

**Hipervisor**: software que cria e controla máquinas virtuais, repartindo entre elas os recursos do computador físico; pode ser do tipo 1, sobre o hardware, ou do tipo 2, sobre um sistema operacional.

**Hospedeiro e convidado**: hospedeiro é o computador físico e seu sistema operacional; convidado é o sistema operacional instalado dentro de uma máquina virtual.

**Imagem ISO**: arquivo único que contém a cópia exata de um disco de instalação; deve ser gravado em um pendrive ou conectado a uma máquina virtual.

**Impressão digital de chave**: resumo que identifica uma chave pública; deve ser comparado com o valor publicado em fonte oficial antes de se confiar em uma assinatura.

**Inicialização rápida**: recurso do Windows que grava parte do estado do sistema em disco ao desligar; deve ser desativado em máquinas com *dual boot*.

***Journaling***: técnica em que o sistema de arquivos registra em um diário as alterações que fará, permitindo recuperação rápida e consistente após uma queda de energia.

**KVM**: componente do kernel Linux que o transforma em hipervisor, usando as extensões de virtualização do processador, normalmente em conjunto com o QEMU.

**LVM**: gerenciador de volumes lógicos, camada que permite criar volumes de tamanho ajustável sobre um ou mais discos.

**Máquina virtual**: computador simulado por software, com processador, memória, disco e rede virtuais, no qual se instala um sistema operacional completo.

**MBR**: esquema antigo de tabela de partições, limitado a quatro partições primárias e a discos de cerca de 2 TiB com setores de 512 bytes.

**Mídia inicializável**: pendrive ou disco preparado com uma imagem de modo que o computador consiga iniciar por ele.

**Modo *live***: modo em que o sistema operacional é executado a partir da mídia removível, usando a memória, sem alterar o disco do computador.

**Módulo do kernel**: parte do kernel, em geral um *driver*, carregada na memória apenas quando necessária.

**NAT**: tradução de endereços de rede; no VirtualBox, modo padrão em que a máquina virtual acessa a rede em nome do hospedeiro, sem ficar visível externamente.

**NTFS**: sistema de arquivos padrão do Windows, que o Linux consegue ler e gravar.

**Partição**: região contínua de um disco tratada como um dispositivo independente, com seu próprio sistema de arquivos.

**Partição de sistema EFI**: pequena partição em FAT32 na qual ficam os programas de inicialização dos sistemas instalados em modo UEFI; no Linux, é montada em `/boot/efi`.

**Ponto de montagem**: diretório da árvore do sistema no qual o conteúdo de uma partição passa a aparecer.

**Regra 3-2-1**: orientação de backup que recomenda três cópias dos dados, em dois tipos de mídia, com uma cópia em outro local.

**Secure Boot**: recurso da UEFI que só permite, na inicialização, a execução de programas assinados com chaves reconhecidas pelo *firmware*.

***Snapshot***: registro do estado de uma máquina virtual em determinado momento, ao qual é possível retornar; não substitui o backup.

**UEFI**: geração atual do *firmware* de placas-mãe, que inicia o sistema a partir de arquivos na partição de sistema EFI e trabalha com o esquema GPT.
