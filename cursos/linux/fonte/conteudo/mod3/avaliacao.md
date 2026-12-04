Esta avaliação é composta por 20 questões objetivas, com cinco alternativas cada e apenas uma correta, distribuídas igualmente entre as cinco aulas do módulo. Cada questão vale 0,5 ponto, totalizando 10 pontos. Para aprovação, é necessário obter pelo menos 70% de aproveitamento, o que corresponde a 14 acertos. O tempo sugerido é de 60 minutos. Responda sem consultar a apostila e, ao terminar, confira o gabarito comentado; para cada questão em que errou, releia a seção indicada.

**Questão 1.** Uma aluna vai baixar a imagem de instalação para um notebook com processador Intel Core i5 de 64 bits. No site da distribuição, ela encontra as opções `amd64` e `arm64`. Qual é a escolha correta e por quê?
a) `arm64`, porque `amd64` serve apenas para processadores da marca AMD.
b) Nenhuma das duas, pois processadores Intel exigem uma imagem chamada `intel64`.
c) `amd64`, porque esse é o nome da arquitetura x86 de 64 bits, usada por processadores Intel e AMD.
d) `arm64`, porque é a arquitetura de todos os notebooks atuais.
e) Qualquer uma das duas, pois o instalador converte a imagem automaticamente.

**Questão 2.** Sobre *drivers*, módulos e *firmware*, assinale a alternativa correta.
a) O *driver* é executado pelo kernel e controla o dispositivo; o *firmware* é o programa executado pelo próprio dispositivo e, em muitos casos, é enviado a ele pelo sistema.
b) O *firmware* é sempre software livre e faz parte do código-fonte do kernel.
c) Módulos são *drivers* que permanecem carregados na memória mesmo quando o dispositivo não existe na máquina.
d) No Linux, todo *driver* precisa ser baixado do site do fabricante depois da instalação.
e) *Driver* e *firmware* são sinônimos; a diferença é apenas de nomenclatura entre distribuições.

**Questão 3.** A saída do comando `free -h` em um computador apresenta 7,6Gi na coluna "total", 350Mi na coluna "livre", 3,9Gi em "buff/cache" e 4,8Gi em "disponível". Qual é a interpretação correta?
a) O computador está praticamente sem memória, pois restam apenas 350 MiB.
b) A memória em "buff/cache" está perdida até a próxima reinicialização.
c) É necessário criar imediatamente uma área de troca maior.
d) O valor "total" indica que há um defeito, pois deveria ser exatamente 8 GB.
e) Há cerca de 4,8 GiB que podem ser usados por novos programas, pois o cache é liberado quando necessário.

**Questão 4.** Um técnico quer saber qual *driver* do kernel está controlando a placa de rede sem fio interna de um notebook e obter os códigos de fabricante e de produto para pesquisar a compatibilidade. O comando mais adequado é:
a) `lsblk -f`
b) `lspci -nnk`
c) `uname -a`
d) `free -h`
e) `lscpu`

**Questão 5.** A regra 3-2-1 de backup recomenda:
a) três backups por dia, em dois horários diferentes, com um pendrive.
b) três discos no mesmo computador, dois deles espelhados e um de reserva.
c) três senhas diferentes, dois usuários e um administrador.
d) três cópias dos dados, em dois tipos de mídia, com uma cópia guardada em outro local.
e) três verificações da imagem, duas gravações do pendrive e uma instalação.

**Questão 6.** Depois de baixar uma imagem ISO, um aluno calculou o resumo SHA-256 e verificou que coincide com o valor do arquivo `SHA256SUMS`, baixado do mesmo espelho. O que ainda falta para ter garantia de autenticidade?
a) Nada; a coincidência do resumo prova quem publicou o arquivo.
b) Verificar a assinatura digital do arquivo de resumos com a chave pública do projeto, conferindo a impressão digital dessa chave em fonte oficial.
c) Calcular o resumo pela segunda vez, em outro computador.
d) Renomear o arquivo para um nome mais curto e repetir o cálculo.
e) Gravar a imagem no pendrive e verificar se o computador inicia por ele.

**Questão 7.** Ao usar o comando `dd` para gravar uma imagem em um pendrive identificado como `/dev/sdb`, qual é a forma correta e qual é o principal cuidado?
a) Usar `of=/dev/sdb`, o dispositivo inteiro, depois de confirmar com `lsblk` que esse é realmente o pendrive, pois o comando sobrescreve o destino sem pedir confirmação.
b) Usar `of=/dev/sdb1`, a primeira partição, pois gravar no dispositivo inteiro danifica o pendrive.
c) Usar `if=/dev/sdb`, pois `if` indica o destino da gravação.
d) Copiar o arquivo ISO para dentro do pendrive montado, pois o `dd` só funciona com DVDs.
e) Usar `of=/dev/sda` em qualquer computador, pois o pendrive é sempre o primeiro dispositivo.

**Questão 8.** Sobre o modo *live*, assinale a alternativa correta.
a) Instala o sistema no disco de forma automática, apagando o conteúdo anterior.
b) Só funciona em computadores com BIOS legada.
c) Exige que o Secure Boot esteja desativado em qualquer distribuição.
d) Guarda permanentemente no pendrive todos os arquivos criados, em qualquer configuração.
e) Executa o sistema a partir da mídia removível, usando a memória, sem alterar o disco, e é útil para testar o hardware antes de instalar.

**Questão 9.** Em um computador com UEFI, o esquema de particionamento recomendado e a partição exigida para a inicialização são, respectivamente:
a) MBR e partição estendida.
b) MBR e partição de troca.
c) GPT e partição de sistema EFI, formatada em FAT32.
d) GPT e partição NTFS de recuperação.
e) ext4 e partição `/home`.

**Questão 10.** Uma usuária precisa formatar um HD externo para transportar arquivos de vídeo de 12 GB entre um computador com Linux e outro com Windows. O sistema de arquivos mais adequado é:
a) FAT32, pois é o mais compatível e não tem limite de tamanho de arquivo.
b) ext4, pois o Windows o lê nativamente.
c) *swap*, pois é o mais rápido.
d) exFAT, pois é lido e gravado pelos dois sistemas e não tem o limite de 4 GiB por arquivo do FAT32.
e) XFS, pois é o padrão do Windows para mídias removíveis.

**Questão 11.** Sobre manter o diretório `/home` em uma partição separada, é correto afirmar que:
a) facilita reinstalar o sistema preservando os arquivos pessoais, mas não substitui o backup, pois as partições estão no mesmo disco.
b) dispensa totalmente o backup, pois os dados ficam protegidos contra qualquer falha.
c) é obrigatório em toda instalação com UEFI.
d) impede o uso da área de troca.
e) só é possível com o sistema de arquivos NTFS.

**Questão 12.** No instalador clássico do Debian, ao deixar em branco a senha do `root`, o resultado é:
a) a instalação é interrompida com erro.
b) o sistema fica sem nenhuma forma de executar tarefas administrativas.
c) a senha do `root` passa a ser igual ao nome da máquina.
d) o usuário comum é removido ao final da instalação.
e) a conta `root` fica desabilitada para login e o usuário criado recebe o direito de usar `sudo`.

**Questão 13.** Antes de instalar o Linux em *dual boot* em uma máquina com Windows, recomenda-se desativar a inicialização rápida porque:
a) ela impede o Windows de receber atualizações.
b) com ela, o Windows não desliga por completo e deixa suas partições em estado de hibernação, o que torna inseguro o acesso a elas a partir do Linux.
c) ela apaga a partição de sistema EFI a cada reinicialização.
d) ela converte o disco de GPT para MBR.
e) ela impede o uso do teclado no menu do GRUB.

**Questão 14.** Na instalação do Linux ao lado de um Windows já instalado em modo UEFI, a partição de sistema EFI existente deve ser:
a) formatada em ext4.
b) excluída e recriada com o dobro do tamanho.
c) ignorada, pois o Linux não a utiliza.
d) reutilizada sem formatação, pois também contém o gerenciador de inicialização do Windows.
e) convertida em área de troca.

**Questão 15.** Depois de uma atualização do Windows, um computador com *dual boot* passou a iniciar diretamente no Windows, sem exibir o menu do GRUB. No menu de inicialização do *firmware*, a entrada da distribuição Linux continua aparecendo e funciona. A solução mais simples é:
a) reinstalar o Linux apagando o disco inteiro.
b) formatar a partição de sistema EFI.
c) corrigir a ordem de inicialização, colocando a entrada do Linux em primeiro lugar, pelo *firmware* ou com `efibootmgr`.
d) desinstalar o Windows.
e) converter o disco para MBR.

**Questão 16.** Em um computador com *dual boot*, a hora aparece errada no Windows depois de se usar o Linux. A causa é:
a) a diferença de interpretação do relógio de hardware: por padrão, o Linux o trata como UTC, e o Windows, como hora local.
b) um defeito na bateria da placa-mãe, que deve ser trocada.
c) o uso de GPT, que não armazena o fuso horário.
d) a ausência de área de troca no Linux.
e) o Secure Boot, que bloqueia a sincronização de horário.

**Questão 17.** Qual alternativa descreve corretamente um hipervisor do tipo 2?
a) É instalado diretamente sobre o hardware, substituindo o sistema operacional.
b) É um recurso exclusivo de processadores ARM.
c) É um tipo de contêiner que compartilha o kernel com os convidados.
d) Funciona apenas em provedores de nuvem.
e) É executado como um programa sobre um sistema operacional hospedeiro, como o VirtualBox instalado no Windows ou no Linux.

**Questão 18.** Um aluno precisa que a máquina virtual seja acessada por SSH a partir de outro computador da rede de sua casa. O modo de rede do VirtualBox mais adequado é:
a) NAT, pois torna a máquina virtual visível para toda a rede local sem configuração.
b) Placa em modo *bridge*, pois liga a máquina virtual diretamente à rede física, recebendo um endereço da própria rede local.
c) Rede interna, pois dá acesso à internet e à rede local.
d) Adaptador desabilitado, pois é o mais seguro.
e) Qualquer modo, pois todos se comportam da mesma maneira.

**Questão 19.** Sobre *snapshots* de máquinas virtuais, assinale a alternativa correta.
a) Substituem o backup, pois são guardados automaticamente em outro disco.
b) São sempre incluídos na exportação da máquina como *appliance*.
c) Não ocupam espaço adicional, mesmo após muitas alterações.
d) Permitem retornar a máquina a um estado anterior, mas dependem dos arquivos originais e ficam no mesmo disco do hospedeiro.
e) Só funcionam em hipervisores do tipo 1.

**Questão 20.** A principal diferença entre uma máquina virtual e um contêiner é que:
a) a máquina virtual não precisa de hipervisor, e o contêiner precisa.
b) o contêiner simula um computador completo, com *firmware* e disco virtuais.
c) a máquina virtual executa um sistema operacional completo, com kernel próprio, enquanto o contêiner isola processos que compartilham o kernel do hospedeiro.
d) o contêiner só pode ser usado com Windows.
e) não há diferença técnica; são dois nomes para a mesma tecnologia.
