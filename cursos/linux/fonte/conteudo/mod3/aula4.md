# Dual boot: Linux ao lado de outros sistemas

## Objetivos de aprendizagem

- Explicar o que é *dual boot* e avaliar em que situações ele é a melhor alternativa.
- Preparar uma instalação existente do Windows para conviver com o Linux, tratando espaço em disco, inicialização rápida e criptografia.
- Descrever o papel do *firmware* UEFI e do GRUB na escolha do sistema a ser iniciado.
- Executar a instalação do Linux ao lado do Windows, preservando os dados e a inicialização do outro sistema.
- Resolver questões de convivência, como o acesso a partições NTFS e a diferença de relógio entre os sistemas.
- Recuperar a inicialização após alterações indesejadas e remover com segurança um dos sistemas.

## Introdução

Na aula passada, você instalou o Linux em um disco dedicado a ele. Foi o cenário mais simples: um computador, um sistema. Acontece que muita gente não pode, ou não quer, abrir mão do sistema que já usa. Talvez você dependa de um programa de contabilidade que só existe para Windows. Talvez o computador seja compartilhado com a família, e nem todos estejam prontos para mudar. Talvez você simplesmente queira aprender Linux sem queimar a ponte por onde veio.

Para esses casos existe o *dual boot*: dois sistemas operacionais instalados no mesmo computador, cada um em suas partições, com um menu na inicialização para escolher qual deles vai funcionar naquela sessão. É uma solução antiga, bem conhecida e que funciona. Ela também é, entre todos os procedimentos deste módulo, o que mais exige preparação, porque você vai mexer no particionamento de um disco que já contém dados e um sistema em uso.

A boa notícia é que você já tem todos os conceitos necessários. Sabe o que é partição, tabela GPT, partição de sistema EFI, GRUB, Secure Boot e modo *live*. Nesta aula, vamos combiná-los. Veremos primeiro como preparar o Windows, etapa que evita a maioria dos problemas. Depois, entenderemos quem decide qual sistema inicia, instalaremos o Linux no espaço liberado e trataremos das pequenas questões de convivência, como o relógio que insiste em mostrar a hora errada. Por fim, aprenderemos a consertar a inicialização quando ela é alterada e a desfazer o *dual boot* com segurança.

Antes de começar, um convite à reflexão: o *dual boot* nem sempre é a melhor resposta. Ao final da aula, vamos compará-lo com a máquina virtual, com o modo *live* e com o subsistema do Windows para Linux, para que a sua escolha seja consciente. Leia a aula inteira antes de executar qualquer passo no seu computador.

## O que é *dual boot* e quando vale a pena

### Definição

***Dual boot*** é a configuração em que dois sistemas operacionais estão instalados no mesmo computador e o usuário escolhe, a cada inicialização, qual deles será carregado. Quando há mais de dois, fala-se em *multiboot*. O ponto essencial é que **apenas um sistema funciona por vez**: para passar de um ao outro, é preciso reiniciar a máquina.

Cada sistema ocupa suas próprias partições e, enquanto funciona, tem o computador inteiro para si: todo o processador, toda a memória, acesso direto à placa de vídeo e aos demais dispositivos. Essa é a grande diferença em relação à máquina virtual, que estudaremos na Aula 5, na qual dois sistemas funcionam ao mesmo tempo dividindo os recursos.

### Vantagens e desvantagens

As vantagens do *dual boot* decorrem desse uso integral do hardware:

- **desempenho pleno** em cada sistema, sem a camada intermediária da virtualização;
- **acesso direto ao hardware**, importante para jogos, edição de vídeo e programas que dependem da placa de vídeo;
- **teste real de compatibilidade**: se algo funciona no Linux em *dual boot*, funciona naquela máquina;
- **transição gradual**: você mantém o sistema antigo disponível enquanto se adapta ao novo.

As desvantagens também são claras:

- **é preciso reiniciar** para trocar de sistema, o que desestimula o uso do sistema menos familiar;
- **o disco é dividido**, e o espaço dado a um sistema falta ao outro;
- **há risco na instalação**, pois o particionamento de um disco em uso é alterado;
- **a inicialização passa a ter mais peças**, e uma atualização de um dos sistemas pode alterá-la;
- **a manutenção dobra**: são dois sistemas para manter atualizados.

### Quando faz sentido

O *dual boot* é uma boa escolha quando você precisa do desempenho total da máquina nos dois sistemas, quando o computador tem pouca memória para sustentar uma máquina virtual com conforto, ou quando quer usar o Linux no dia a dia, mantendo o Windows para tarefas pontuais que só ele resolve.

Não é a melhor escolha quando você precisa usar programas dos dois sistemas **ao mesmo tempo**, quando o disco é pequeno, ou quando o computador pertence a uma empresa que controla sua configuração. Neste último caso, há uma regra que não admite exceção: **não altere o particionamento de um equipamento que não é seu sem autorização formal de quem responde por ele**.

::: exemplo Três pessoas, três decisões
- **Paulo**, técnico em edificações, usa um programa de desenho técnico que só existe para Windows e exige placa de vídeo dedicada. Quer aprender Linux para trabalhar com servidores. O *dual boot* lhe serve bem: desempenho total no Windows para o trabalho e no Linux para o estudo.
- **Renata**, estudante, tem um notebook com 16 GB de memória e SSD de 256 GB quase cheio. Quer praticar os comandos do curso enquanto assiste às aulas e faz anotações no Windows. Para ela, a máquina virtual é melhor: os dois sistemas ficam abertos ao mesmo tempo, e o disco não precisa ser reparticionado.
- **Sérgio** recebeu do escritório onde trabalha um notebook corporativo, com criptografia e políticas de segurança. Ele não deve instalar outro sistema nesse equipamento. Se precisar de Linux no trabalho, deve solicitar à área responsável.
:::

## Preparando o Windows

A maior parte dos problemas de *dual boot* nasce antes de o pendrive ser conectado. A preparação do Windows tem cinco etapas, e nenhuma delas deve ser pulada. A figura a seguir mostra a sequência.

::: figura tipo=fluxo | titulo=Preparação do Windows para o dual boot
Backup: cópia testada dos dados e mídia de recuperação do Windows
Levantamento: modo de boot, esquema de partições e espaço livre
Criptografia: verificar BitLocker e guardar a chave de recuperação
Inicialização rápida: desativar para que o Windows desligue por completo
Espaço: reduzir o volume do Windows e deixar espaço não alocado
:::

### Backup e mídia de recuperação

Vale tudo o que foi dito na Aula 2, com ainda mais ênfase, porque agora há um sistema inteiro em uso no disco. Além do backup dos arquivos pessoais, crie uma **unidade de recuperação do Windows** em um segundo pendrive, usando a ferramenta "Criar uma unidade de recuperação" do próprio sistema. Se a inicialização do Windows for danificada, é com ela que você a repara. Guarde também a informação sobre a licença do Windows; em computadores vendidos com o sistema, a licença costuma estar vinculada ao equipamento.

### Levantamento da situação atual

Você precisa responder a três perguntas, usando as ferramentas do Windows.

1. **O Windows foi instalado em modo UEFI?** Em "Informações do sistema", a linha "Modo da BIOS" deve indicar "UEFI". O Linux terá de ser instalado no mesmo modo.
2. **O disco usa GPT?** Na ferramenta "Gerenciamento de Disco", clique com o botão direito sobre o disco, escolha "Propriedades" e veja, na aba "Volumes", o "Estilo de partição". Em máquinas com UEFI, será "Tabela de Partição GUID (GPT)".
3. **Quanto espaço livre há na unidade `C:`?** Para acomodar o Linux, considere o mínimo exigido pela distribuição, visto na Aula 1, e acrescente folga para programas e arquivos. Um valor confortável, como sugestão didática, começa em torno de 50 GB.

Na ferramenta "Gerenciamento de Disco" você verá também as partições existentes. Um disco típico com Windows em modo UEFI tem: a partição de sistema EFI, pequena; uma partição reservada, que nem sempre aparece; a partição principal `C:`, em NTFS; e uma ou mais partições de recuperação. **Nenhuma delas deve ser apagada.**

### Criptografia: BitLocker e criptografia do dispositivo

O **BitLocker** é o recurso de criptografia de disco do Windows. Muitos usuários não sabem que ele pode estar ativo em seus computadores: segundo a documentação da Microsoft, o recurso chamado "Criptografia do dispositivo" ativa automaticamente a criptografia BitLocker na unidade do sistema quando o usuário entra pela primeira vez com uma conta Microsoft, corporativa ou de estudante, em equipamentos que atendem aos requisitos, inclusive nas edições domésticas do Windows; nesse caso, a chave de recuperação fica associada à conta [@m3_microsoft_criptografia].

Isso importa para o *dual boot* por dois motivos. Primeiro, uma partição criptografada pelo BitLocker não pode ser redimensionada com segurança pelo instalador do Linux. Segundo, o BitLocker monitora a cadeia de inicialização: quando ela muda, como acontece ao instalar o GRUB, o Windows pode pedir a **chave de recuperação**, um código numérico longo, antes de iniciar. Quem não tem essa chave perde o acesso aos dados.

O procedimento seguro é:

1. Verificar o estado da criptografia nas configurações do Windows, na seção de privacidade e segurança, ou no Painel de Controle, em "Criptografia de Unidade de Disco BitLocker".
2. Se estiver ativa, **localizar e guardar a chave de recuperação** fora do computador: impressa, anotada ou em outro dispositivo. A chave associada a uma conta Microsoft pode ser consultada na página da conta.
3. Antes de alterar o particionamento e instalar o Linux, **suspender a proteção** ou desativar a criptografia, conforme a orientação da Microsoft para a sua versão, e reativá-la depois, se desejar.

::: atencao
Não inicie um *dual boot* em máquina com BitLocker ou criptografia do dispositivo ativos sem ter a chave de recuperação em mãos, fora do computador. Se, depois da instalação do Linux, o Windows exibir uma tela azul pedindo essa chave, isso não é um defeito: é a proteção funcionando. Com a chave, o acesso é restabelecido; sem ela, os dados estão inacessíveis.
:::

### Inicialização rápida e hibernação

O Windows tem um recurso chamado **inicialização rápida**. Com ele ativado, a opção "Desligar" não desliga completamente o sistema: o Windows encerra a sessão do usuário, mas grava em disco o estado do núcleo do sistema, em uma espécie de hibernação parcial, para iniciar mais depressa na próxima vez.

Para o *dual boot*, isso é um problema. As partições do Windows ficam em um estado "em uso": se o Linux gravar nelas, o Windows, ao acordar, encontrará o disco diferente do que guardou na memória, e o resultado pode ser corrupção de arquivos. Por precaução, o Linux recusa-se a montar para gravação uma partição NTFS nesse estado.

Para desativar a inicialização rápida:

1. Abra o Painel de Controle e vá em "Opções de Energia".
2. Clique em "Escolher a função dos botões de energia".
3. Clique em "Alterar configurações não disponíveis no momento".
4. Desmarque "Ligar inicialização rápida" e salve.

Além disso, **nunca hiberne o Windows para em seguida iniciar o Linux**. Antes de trocar de sistema, use sempre "Reiniciar" ou um desligamento completo.

### Liberando espaço: reduzir o volume

Agora vamos abrir espaço para o Linux. O guia de instalação do Debian dedica uma seção ao particionamento prévio de máquinas que terão mais de um sistema e orienta a preparar o espaço antes de iniciar o instalador [@debian_install]. A recomendação é fazer a redução da partição do Windows **com a ferramenta do próprio Windows**, porque ela conhece o NTFS melhor do que ninguém e sabe quais arquivos do sistema não podem ser movidos.

1. Faça uma limpeza prévia: esvazie a lixeira, remova programas que não usa e execute a "Limpeza de Disco".
2. Abra o "Gerenciamento de Disco".
3. Clique com o botão direito sobre a partição `C:` e escolha "Diminuir Volume".
4. O Windows calcula o máximo que pode liberar e pede o valor a diminuir, em megabytes. Para liberar 60 GB, informe 61440, que é o resultado de 60 multiplicado por 1024.
5. Confirme. Ao final, aparecerá uma área marcada como **"Não alocado"**.
6. **Não crie partição nessa área.** Deixe-a como está: o instalador do Linux a usará.

Se o Windows oferecer menos espaço do que o esperado, mesmo havendo muito espaço livre, é porque existem arquivos do sistema que não podem ser movidos localizados no meio da partição. Desativar temporariamente a hibernação e o arquivo de paginação, reiniciar e tentar de novo costuma resolver; pesquise o procedimento para a sua versão do Windows.

Feito isso, reinicie o Windows uma vez, para confirmar que ele continua funcionando normalmente com a partição reduzida, e então desligue.

::: saiba E se o computador tiver dois discos?
Em computadores de mesa, e em alguns notebooks, há a possibilidade de instalar um segundo disco. Colocar cada sistema em um disco próprio é a forma mais tranquila de *dual boot*: não é preciso reduzir a partição do Windows, e um sistema não disputa espaço com o outro. Os cuidados com o modo de inicialização, a criptografia e a inicialização rápida continuam valendo, e, na tela de particionamento, a atenção deve ser redobrada para selecionar o disco correto.
:::

## Quem decide qual sistema inicia

Para instalar com segurança, e principalmente para consertar quando algo muda, você precisa entender a cadeia de inicialização de uma máquina com dois sistemas.

### A cadeia de inicialização em modo UEFI

Recorde o que vimos nas Aulas 2 e 3. O *firmware* UEFI mantém, em memória não volátil, uma lista de **entradas de inicialização**, cada uma apontando para um arquivo dentro da partição de sistema EFI, e uma **ordem** de tentativa. A partição de sistema EFI é única por disco e **compartilhada** pelos sistemas instalados: cada sistema guarda seu programa de inicialização em uma pasta própria dentro dela.

Em uma máquina com Windows e Debian, o conteúdo da partição de sistema EFI se parece com o da figura a seguir.

::: figura tipo=arvore | titulo=Partição de sistema EFI compartilhada por dois sistemas
/boot/efi  # partição de sistema EFI, FAT32
  EFI
    Boot
      bootx64.efi  # programa de reserva, usado se nada mais for encontrado
    Microsoft
      Boot
        bootmgfw.efi  # gerenciador de inicialização do Windows
    debian
      shimx64.efi  # primeiro estágio assinado, aceito pelo Secure Boot
      grubx64.efi  # GRUB
      grub.cfg  # aponta para a configuração completa do GRUB
:::

Há, portanto, dois gerenciadores de inicialização convivendo: o **Windows Boot Manager**, que só sabe iniciar o Windows, e o **GRUB**, que sabe iniciar o Linux e também sabe passar o controle ao gerenciador do Windows. É por essa capacidade que o GRUB costuma ficar em primeiro lugar na ordem: ele apresenta o menu com as duas opções [@grub_manual].

A sequência completa, quando o GRUB é a primeira entrada, é a seguinte.

::: figura tipo=fluxo | titulo=Cadeia de inicialização em uma máquina com dual boot
Firmware UEFI: testa o hardware e consulta a ordem das entradas de inicialização
Shim: programa assinado que valida o GRUB quando o Secure Boot está ativo
GRUB: exibe o menu com os sistemas disponíveis e aguarda a escolha
Escolha Linux: o GRUB carrega o kernel e o sistema inicia
Escolha Windows: o GRUB entrega o controle ao Windows Boot Manager
:::

### Ordem de instalação

A recomendação clássica é: **instale o Windows primeiro e o Linux depois**. O motivo decorre do que acabamos de ver. O instalador do Windows não se preocupa com outros sistemas: grava seu gerenciador e se coloca em primeiro lugar. O instalador do Linux, ao contrário, procura outros sistemas no disco, inclui-os no menu do GRUB e preserva o que encontrou.

Na situação mais comum, o Windows já está instalado, e a ordem recomendada acontece naturalmente. Se um dia você precisar reinstalar o Windows em uma máquina com *dual boot*, saiba que o GRUB deixará de ser a primeira entrada e terá de ser restaurado, como veremos adiante.

### Como o GRUB encontra o Windows

O GRUB monta seu menu a partir de um arquivo de configuração, `/boot/grub/grub.cfg`, que é **gerado automaticamente** e não deve ser editado à mão. O comando que o gera, nas distribuições da família Debian, é `update-grub`. Durante a geração, um programa auxiliar chamado `os-prober` examina as outras partições do disco em busca de sistemas operacionais e acrescenta uma entrada para cada um.

Nas versões recentes do GRUB, essa busca automática pode vir **desativada por padrão**, por precaução de segurança. Os instaladores costumam ativá-la quando detectam outro sistema no momento da instalação. Se, depois de instalar, o Windows não aparecer no menu, verifique o arquivo `/etc/default/grub`. A linha a seguir precisa existir e não estar comentada:

```
GRUB_DISABLE_OS_PROBER=false
```

Depois de ajustar o arquivo, regenere o menu:

```
$ sudo update-grub
Generating grub configuration file ...
Found linux image: /boot/vmlinuz-6.12.0-amd64
Found initrd image: /boot/initrd.img-6.12.0-amd64
Found Windows Boot Manager on /dev/nvme0n1p1@/EFI/Microsoft/Boot/bootmgfw.efi
Adding boot menu entry for UEFI Firmware Settings ...
done
```

A linha `Found Windows Boot Manager` confirma que o Windows foi localizado na partição de sistema EFI e incluído no menu. A edição de arquivos de configuração como administrador será estudada com cuidado no Módulo 6; se ainda não se sente à vontade com isso, peça ajuda ou aguarde chegar lá.

O quadro a seguir resume o papel de cada componente da inicialização.

::: quadro titulo=Componentes da inicialização em dual boot | fonte=@grub_manual
| Componente | Onde fica | Função |
|---|---|---|
| Entradas de boot da UEFI | memória não volátil da placa-mãe | lista e ordem dos gerenciadores |
| Partição de sistema EFI | início do disco, em FAT32 | guarda os gerenciadores de cada sistema |
| Windows Boot Manager | pasta `EFI/Microsoft` | inicia o Windows |
| GRUB | pasta `EFI/debian` ou `EFI/ubuntu` | exibe o menu e inicia o Linux |
| `/etc/default/grub` | sistema Linux | preferências do menu do GRUB |
| `update-grub` | sistema Linux | regenera o menu a partir das preferências |
:::

## Instalando o Linux ao lado do Windows

Com o Windows preparado e o espaço não alocado à espera, a instalação em si é parecida com a da Aula 3. A diferença está toda na tela de particionamento.

### Antes de abrir o instalador

Inicie pelo pendrive, pelo menu de inicialização do *firmware*, escolhendo a entrada com o prefixo "UEFI". Na sessão *live*, faça duas conferências no terminal:

```
$ ls /sys/firmware/efi > /dev/null && echo "Modo UEFI"
Modo UEFI
$ lsblk -o NAME,SIZE,FSTYPE,LABEL
NAME          SIZE FSTYPE LABEL
sda          28,9G
└─sda1       28,9G vfat   DEBIAN-LIVE
nvme0n1     476,9G
├─nvme0n1p1   260M vfat   SYSTEM
├─nvme0n1p2    16M
├─nvme0n1p3 415,6G ntfs   Windows
└─nvme0n1p4     1G ntfs   Recovery
```

A primeira confirma o modo UEFI, o mesmo do Windows. A segunda mostra o disco interno como o Windows o deixou: a partição de sistema EFI (`p1`), a partição reservada (`p2`), a partição principal em NTFS (`p3`) e a de recuperação (`p4`). Somando os tamanhos, faltam cerca de 60 GiB para chegar aos 476,9 GiB do disco: é o espaço não alocado que você liberou, que o `lsblk` não mostra por não ser uma partição.

Se a coluna `FSTYPE` da partição principal mostrar `BitLocker` em vez de `ntfs`, pare: a criptografia está ativa. Volte ao Windows e trate esse ponto antes de prosseguir.

### Caminho automático

Quando detectam o Windows e encontram espaço não alocado, os instaladores oferecem uma opção de instalação lado a lado. No Ubuntu, ela aparece com um nome como "Instalar o Ubuntu ao lado do Windows Boot Manager" [@ubuntu_docs]; no instalador clássico do Debian, a opção equivalente do particionamento guiado é "Guiado – usar o maior espaço livre contínuo" [@debian_install].

Nesse caminho, o instalador cria as partições do Linux apenas dentro do espaço livre, reutiliza a partição de sistema EFI existente sem formatá-la e instala o GRUB. É o caminho recomendado para a primeira experiência.

Mesmo no caminho automático, **leia o resumo das alterações**. Ele deve mostrar apenas partições novas sendo criadas e formatadas. As partições do Windows e a partição de sistema EFI não podem aparecer na lista das que serão formatadas.

::: atencao
Na tela de particionamento, a opção "Apagar disco e instalar" (ou "usar o disco inteiro") **elimina o Windows e todos os dados**. Em uma máquina com *dual boot* planejado, essa opção nunca deve ser escolhida. Se o instalador não oferecer a opção de instalar ao lado, não escolha a de apagar "para ver o que acontece": cancele e investigue. As causas mais comuns são o BitLocker ativo, a inicialização rápida deixando o Windows em hibernação, a falta de espaço não alocado ou o pendrive iniciado em modo diferente do modo do Windows.
:::

### Caminho manual

O particionamento manual dá controle total e é necessário quando você quer, por exemplo, `/home` separado. O roteiro em modo UEFI é:

1. Localize o espaço livre no disco interno.
2. Dentro dele, crie a partição raiz: tamanho desejado, sistema de arquivos ext4, ponto de montagem `/`.
3. Se quiser, crie a área de troca e a partição `/home`.
4. Localize a partição de sistema EFI existente, a pequena partição FAT32 do início do disco. Defina seu uso como "Partição de sistema EFI" e **não marque a opção de formatar**.
5. Confira o resumo: só as partições novas devem ser formatadas.

O erro grave possível aqui é formatar a partição de sistema EFI: isso apaga o gerenciador de inicialização do Windows, que deixará de iniciar até ser reparado com a unidade de recuperação.

### Depois da instalação

Ao reiniciar, deve aparecer o menu do GRUB com, pelo menos, duas entradas: a distribuição Linux e o "Windows Boot Manager". Teste as duas:

1. Inicie o Linux, verifique se tudo funciona e execute as tarefas de pós-instalação da Aula 3.
2. Reinicie, escolha o Windows e confirme que ele inicia normalmente. Se ele pedir a chave de recuperação do BitLocker, informe-a.

O resultado, visto do Linux, fica assim:

::: figura tipo=terminal | titulo=Disco com dual boot visto pelo comando lsblk
$ lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
NAME          SIZE FSTYPE MOUNTPOINTS
nvme0n1     476,9G
├─nvme0n1p1   260M vfat   /boot/efi
├─nvme0n1p2    16M
├─nvme0n1p3 415,6G ntfs
├─nvme0n1p4     1G ntfs
├─nvme0n1p5  55,9G ext4   /
└─nvme0n1p6   3,7G swap   [SWAP]
:::

As partições `p5` e `p6` são as do Linux, criadas no espaço que estava livre. A partição de sistema EFI, `p1`, agora está montada em `/boot/efi` e é compartilhada. As partições `p3` e `p4`, do Windows, permanecem intactas e não estão montadas.

::: exemplo Instalação lado a lado no notebook do Paulo
Paulo tem um notebook com SSD de 512 GB, Windows em modo UEFI e criptografia do dispositivo ativa.

1. Fez backup dos projetos em HD externo e criou a unidade de recuperação do Windows.
2. Localizou a chave de recuperação na página de sua conta Microsoft e a imprimiu.
3. Desativou a criptografia do dispositivo nas configurações e aguardou a conclusão.
4. Desativou a inicialização rápida.
5. No Gerenciamento de Disco, diminuiu o volume `C:` em 61440 MB e deixou o espaço como não alocado. Reiniciou o Windows para conferir.
6. Iniciou pelo pendrive em modo UEFI, confirmou com `lsblk` e abriu o instalador.
7. Escolheu a opção de instalar ao lado do Windows e conferiu no resumo que só partições novas seriam formatadas.
8. No primeiro reinício, testou as duas entradas do GRUB.
9. De volta ao Windows, reativou a criptografia e guardou a nova chave de recuperação.
:::

## Convivência entre os sistemas

Com os dois sistemas no ar, surgem pequenas questões do dia a dia. Nenhuma é grave, e todas têm solução conhecida.

### Acessando as partições do Windows a partir do Linux

O Linux lê e grava em NTFS. Nos ambientes gráficos, a partição do Windows aparece na barra lateral do gerenciador de arquivos; ao clicar nela, é montada em um diretório dentro de `/media`, e você navega pelas pastas normalmente. Os seus documentos do Windows estão em `Users`, dentro da pasta com o seu nome de usuário.

Alguns cuidados tornam esse acesso seguro:

- **Só acesse a partição do Windows se ele foi desligado por completo.** Se o Windows estiver hibernado, ou se a inicialização rápida estiver ativa, o Linux recusará a montagem para gravação e exibirá uma mensagem informando que a partição está em estado inseguro. Não force. Inicie o Windows, desligue-o corretamente e tente de novo.
- **Não altere pastas de sistema do Windows**, como `Windows` e `Program Files`. Use o acesso para ler e copiar seus arquivos pessoais.
- **Lembre-se de que o NTFS não guarda as permissões do Linux.** Arquivos copiados para lá perdem as informações de dono e de permissão, que você estudará no Módulo 6.
- **Partições criptografadas pelo BitLocker** não são acessíveis diretamente dessa forma.

Se você pretende trabalhar com os mesmos arquivos nos dois sistemas com frequência, uma alternativa organizada é criar uma partição de dados à parte, em NTFS ou exFAT, e usá-la como área comum, deixando as partições de sistema de cada um em paz.

O caminho inverso, como vimos na Aula 3, não existe por padrão: o Windows não lê ext4 nativamente.

### O relógio que muda sozinho

Este é o problema de convivência mais famoso. Você usa o Linux, reinicia no Windows, e o relógio aparece algumas horas adiantado ou atrasado. Corrige, volta ao Linux, e o relógio está errado lá.

A explicação é simples. A placa-mãe tem um relógio de hardware, alimentado por bateria, que continua contando com o computador desligado. Os dois sistemas leem esse relógio ao iniciar e o ajustam ao desligar, mas o interpretam de formas diferentes:

- o **Linux**, por padrão, considera que o relógio de hardware está em **UTC**, o tempo universal coordenado, e calcula a hora local somando ou subtraindo o fuso horário;
- o **Windows**, por padrão, considera que o relógio de hardware está na **hora local**.

Para quem está no horário de Brasília, a diferença entre as duas interpretações é de três horas. Cada sistema, ao sincronizar a hora pela internet, regrava o relógio de hardware no seu próprio padrão, e o outro o lê errado em seguida.

A solução é fazer os dois concordarem. O ajuste mais simples é feito no Linux, com o comando `timedatectl`, do systemd, instruindo-o a tratar o relógio de hardware como hora local [@systemd_docs]:

```
$ timedatectl set-local-rtc 1 --adjust-system-clock
$ timedatectl
               Local time: seg 2026-11-09 14:32:10 -03
           Universal time: seg 2026-11-09 17:32:10 UTC
                 RTC time: seg 2026-11-09 14:32:10
                Time zone: America/Sao_Paulo (-03, -0300)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: yes
```

Na saída, a linha `RTC in local TZ: yes` confirma a mudança, e a linha `RTC time` passa a coincidir com a hora local. O próprio comando exibe um aviso de que manter o relógio de hardware em hora local pode causar inconvenientes em mudanças de fuso e de horário; para uma máquina em *dual boot* com Windows, é um compromisso aceitável. Para desfazer, use `timedatectl set-local-rtc 0`. A alternativa é configurar o Windows para usar UTC, por meio de um ajuste no registro do sistema, opção que exige mais cuidado.

### Escolhendo o sistema padrão e o tempo do menu

Por padrão, o GRUB destaca a primeira entrada, que é o Linux, e a inicia após alguns segundos se você não pressionar nenhuma tecla. Essas preferências ficam no arquivo `/etc/default/grub`. As linhas mais úteis são:

```
GRUB_DEFAULT=0
GRUB_TIMEOUT=5
```

`GRUB_DEFAULT` indica a entrada padrão, contada a partir de zero, e `GRUB_TIMEOUT`, o tempo de espera em segundos. Para que o GRUB lembre o último sistema escolhido, usam-se `GRUB_DEFAULT=saved` e `GRUB_SAVEDEFAULT=true`. Depois de qualquer alteração nesse arquivo, é obrigatório executar `sudo update-grub` para que ela tenha efeito [@grub_manual].

::: saiba A entrada "UEFI Firmware Settings"
O menu do GRUB costuma trazer uma entrada chamada "UEFI Firmware Settings". Ao escolhê-la, o computador reinicia diretamente na tela de configuração do *firmware*, sem que você precise acertar a tecla no momento exato. É um atalho útil em máquinas que iniciam muito rápido.
:::

## Quando a inicialização muda: recuperando o GRUB

Um dia, depois de uma grande atualização do Windows ou de uma atualização do *firmware* do fabricante, você liga o computador e ele entra direto no Windows, sem mostrar o menu. O Linux "sumiu". Na imensa maioria das vezes, **nada foi apagado**: as partições do Linux continuam lá. O que mudou foi a ordem de inicialização, que voltou a apontar para o Windows Boot Manager. Menos frequentemente, a entrada do GRUB foi removida da lista do *firmware*.

Vamos tratar o problema em níveis, do mais simples ao mais trabalhoso. A figura a seguir resume o ciclo de diagnóstico.

::: figura tipo=ciclo | titulo=Ciclo de recuperação da inicialização
Observar: qual sistema inicia
Testar: menu de boot do firmware
Reordenar: entrada do Linux primeiro
Reinstalar: GRUB a partir do live
Conferir: os dois sistemas iniciam
:::

### Nível 1: o menu de inicialização do *firmware*

Ligue o computador e abra o menu de inicialização do *firmware*, com a tecla que você descobriu na Aula 2. Se houver uma entrada com o nome da distribuição, como "debian" ou "ubuntu", escolha-a. Se o GRUB aparecer e o Linux iniciar, o problema é só de ordem.

### Nível 2: corrigir a ordem

Com o Linux iniciado, use o `efibootmgr`, apresentado na Aula 3, para colocar a entrada da distribuição em primeiro lugar:

```
$ sudo efibootmgr
BootCurrent: 0001
BootOrder: 0000,0001
Boot0000* Windows Boot Manager
Boot0001* debian
$ sudo efibootmgr -o 0001,0000
BootOrder: 0001,0000
```

A opção `-o` define a nova ordem, listando os números das entradas separados por vírgula. Use os números que aparecerem na **sua** tela. A mesma alteração pode ser feita pela tela de configuração do *firmware*, na seção de ordem de inicialização.

### Nível 3: reinstalar o GRUB a partir de uma sessão *live*

Se a entrada da distribuição não existe mais no menu do *firmware*, é preciso reinstalar o GRUB. O procedimento usa uma técnica chamada ***chroot***: iniciando por um pendrive *live*, você monta as partições do sistema instalado e "entra" nele, de modo que os comandos passem a ser executados como se o sistema instalado estivesse em funcionamento [@hertzog2022].

Primeiro, inicie pelo pendrive em modo UEFI e identifique as partições com `lsblk -f`. No nosso exemplo, a raiz do Linux é `/dev/nvme0n1p5` e a partição de sistema EFI é `/dev/nvme0n1p1`. Em seguida:

```
$ sudo mount /dev/nvme0n1p5 /mnt
$ sudo mount /dev/nvme0n1p1 /mnt/boot/efi
$ sudo mount --rbind /dev /mnt/dev
$ sudo mount --rbind /proc /mnt/proc
$ sudo mount --rbind /sys /mnt/sys
$ sudo chroot /mnt
# grub-install
Instalando para a plataforma x86_64-efi.
Instalação terminada. Nenhum erro relatado.
# update-grub
# exit
$ sudo reboot
```

Vamos entender cada bloco. As duas primeiras linhas montam a raiz do sistema instalado em `/mnt` e a partição de sistema EFI no lugar em que ela costuma ficar dentro dele. As três linhas com `--rbind` tornam visíveis, dentro do sistema instalado, os diretórios especiais do sistema em execução, de que os comandos do GRUB precisam. O comando `chroot /mnt` muda a raiz: a partir dele, o *prompt* passa a `#`, e tudo o que você executa atua sobre o sistema instalado. O `grub-install` regrava o GRUB na partição de sistema EFI e recria a entrada no *firmware*; o `update-grub` regenera o menu. Por fim, `exit` sai do *chroot*, e o computador é reiniciado.

Se você usa `/home` ou outras partições separadas, elas não precisam ser montadas para este reparo. Se a instalação usa criptografia ou LVM, há passos adicionais para abrir os volumes antes da montagem; consulte a documentação da distribuição.

::: atencao
No procedimento de *chroot*, um erro de digitação no nome da partição pode fazer você montar a partição errada. Confira com `lsblk -f` antes de cada `mount` e, depois do `chroot`, verifique com `cat /etc/os-release` se você está mesmo dentro do sistema que pretende reparar. Se os comandos resultarem em mensagens de erro que você não compreende, não improvise: copie a mensagem e procure ajuda.
:::

::: exemplo Diagnóstico em três perguntas
Depois de uma atualização do Windows, o notebook de Paulo passou a iniciar direto no Windows.

1. **As partições do Linux ainda existem?** Paulo abriu o Gerenciamento de Disco do Windows e viu as duas partições sem letra, com os tamanhos de sempre. Nada foi apagado.
2. **A entrada do GRUB ainda existe?** Reiniciou, abriu o menu de inicialização do *firmware* e viu "debian" na lista. Escolheu-a, e o GRUB apareceu normalmente.
3. **Qual é a ordem?** No Linux, executou `sudo efibootmgr` e viu `BootOrder: 0000,0001`, com o Windows em primeiro. Corrigiu com `sudo efibootmgr -o 0001,0000`.

Tempo total: cinco minutos, sem pendrive e sem reinstalar nada. O nível 3 não foi necessário.
:::

## Removendo um dos sistemas com segurança

O *dual boot* não precisa ser para sempre. Talvez você decida ficar só com o Linux, ou conclua que não era o momento. Nos dois casos, a remoção deve seguir uma ordem, para não deixar a máquina sem inicialização. E, como sempre: **backup antes**.

### Removendo o Linux e ficando só com o Windows

1. Copie para fora do Linux os arquivos que deseja manter.
2. Faça o Windows voltar a ser a primeira entrada de inicialização, na tela de configuração do *firmware*, colocando "Windows Boot Manager" no topo da ordem. Reinicie e confirme que o Windows inicia direto.
3. No Gerenciamento de Disco do Windows, exclua as partições do Linux. Elas aparecem sem letra e sem sistema de arquivos reconhecido; identifique-as pelos tamanhos. **Não exclua** a partição de sistema EFI nem as partições de recuperação.
4. Clique com o botão direito na partição `C:` e use "Estender Volume" para incorporar o espaço liberado, se ele for contíguo a ela.
5. Opcionalmente, remova a entrada antiga do GRUB da lista do *firmware*, pela tela de configuração.

O erro clássico é fazer o passo 3 antes do passo 2. Nesse caso, o *firmware* continua chamando o GRUB, que não encontra mais seus arquivos e para em uma tela preta com o *prompt* `grub rescue>`. A solução é abrir o menu de inicialização do *firmware* e escolher o Windows Boot Manager, ou usar a unidade de recuperação do Windows.

### Removendo o Windows e ficando só com o Linux

1. Copie para o Linux, ou para o backup, os arquivos do Windows que deseja manter.
2. A partir do Linux, ou de uma sessão *live*, use uma ferramenta gráfica de particionamento, como o GParted, para excluir as partições do Windows: a principal, a reservada e as de recuperação. **Mantenha a partição de sistema EFI**, pois o GRUB mora nela.
3. No espaço liberado, crie uma nova partição para dados, ou amplie uma partição existente, se o espaço for contíguo a ela e estiver à sua direita.
4. Execute `sudo update-grub` para que a entrada do Windows desapareça do menu.

Redimensionar e mover partições que contêm dados é sempre uma operação de risco e, dependendo do tamanho, demorada. Se o objetivo é dar o disco inteiro ao Linux, muitas vezes é mais simples e mais limpo fazer o backup dos dados e reinstalar usando o disco inteiro, como na Aula 3.

## *Dual boot*, máquina virtual, *live* ou WSL?

Agora que você conhece o *dual boot* por dentro, vale colocá-lo ao lado das outras formas de ter acesso a um ambiente Linux em um computador que já tem outro sistema.

A **máquina virtual**, tema da próxima aula, executa o Linux em uma janela, dentro do sistema que você já usa. Os dois sistemas funcionam ao mesmo tempo, o disco não é reparticionado e, se algo der errado, basta apagar a máquina virtual. Em troca, os recursos do computador são divididos, e o acesso direto ao hardware é limitado [@portnoy2016].

O **modo *live***, que você já usou, não instala nada. É excelente para testar, demonstrar e recuperar sistemas, mas não guarda seu trabalho entre as sessões e é mais lento.

O **WSL** (*Windows Subsystem for Linux*) é um recurso do próprio Windows. Segundo a documentação da Microsoft, ele permite executar um ambiente Linux na máquina Windows sem a necessidade de uma máquina virtual separada nem de *dual boot* [@m3_microsoft_wsl]. Na sua versão 2, o WSL utiliza um kernel Linux real, executado em uma máquina virtual leve gerenciada pelo próprio Windows, de forma transparente para o usuário. Distribuições como Ubuntu e Debian podem ser instaladas dentro dele, e o resultado é um terminal Linux integrado ao Windows.

O WSL é uma ótima opção para praticar comandos de terminal, como os dos Módulos 5 a 7, e é muito usado por desenvolvedores. Para os objetivos deste curso, ele tem limites que você deve conhecer: não reproduz a experiência de instalar e administrar um sistema completo; o processo de inicialização, o GRUB, o particionamento e os ambientes gráficos do Módulo 4 ficam fora do seu alcance; e o gerenciamento de serviços e de hardware funciona de modo diferente do de uma instalação real.

O quadro a seguir compara as quatro alternativas.

::: quadro titulo=Formas de usar Linux em um computador que já tem outro sistema
| Critério | *Dual boot* | Máquina virtual | Modo *live* | WSL |
|---|---|---|---|---|
| Altera o particionamento | sim | não | não | não |
| Dois sistemas ao mesmo tempo | não | sim | não | sim |
| Desempenho | total | bom, com divisão de recursos | reduzido | bom no terminal |
| Experiência de sistema completo | sim | sim | parcial | não |
| Risco para os dados existentes | maior | mínimo | mínimo | mínimo |
:::

Não existe uma resposta única. Para estudar este curso com segurança, a combinação mais equilibrada para a maioria dos alunos é: **máquina virtual para o laboratório de estudos**, onde errar não custa nada, e ***dual boot*** ou instalação dedicada quando houver confiança e necessidade de usar o Linux como sistema principal.

## Atividades de aprendizagem

### Atividade prática

**Tema:** planejamento completo de um *dual boot* e simulação do procedimento.

**Orientação de segurança:** esta atividade tem duas partes. A parte A é de planejamento e pode ser feita por todos, sem risco. A parte B altera o particionamento de um computador real e só deve ser executada se o equipamento for seu, se houver backup testado e se você tiver lido a aula inteira. Se alguma dessas condições não for atendida, faça apenas a parte A e, depois da Aula 5, pratique a recuperação do GRUB em uma máquina virtual.

**Parte A – Planejamento (para todos):**

1. Em um computador com Windows, abra "Informações do sistema" e registre o modo da BIOS e o estado da inicialização segura.
2. Abra o "Gerenciamento de Disco" e desenhe, em papel, o mapa do disco: cada partição, com tamanho, sistema de arquivos e função. Registre o estilo de partição.
3. Verifique se há criptografia ativa. Se houver, localize a chave de recuperação e registre onde ela está guardada, sem copiar a chave no relatório.
4. Verifique se a inicialização rápida está ativa.
5. Calcule quanto espaço poderia ser liberado para o Linux, considerando o espaço livre atual e uma folga para o Windows. Compare com o requisito mínimo da distribuição escolhida.
6. Desenhe o mapa do disco **depois** do *dual boot* planejado: partições novas, tamanhos, sistemas de arquivos e pontos de montagem.
7. Escreva o roteiro de execução em passos numerados, incluindo o que fazer se o Windows pedir a chave de recuperação e se o menu do GRUB não aparecer.
8. Decida, com base no quadro comparativo da aula, se o *dual boot* é mesmo a melhor alternativa para o seu caso, e justifique em cinco linhas.

**Parte B – Execução (opcional, sob as condições indicadas):**

9. Execute a preparação do Windows: backup, unidade de recuperação, criptografia, inicialização rápida e redução do volume.
10. Instale o Linux ao lado do Windows, registrando o resumo de alterações antes de confirmar.
11. Teste as duas entradas do GRUB.
12. No Linux, execute `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` e `sudo efibootmgr` e guarde as saídas.
13. Verifique a hora nos dois sistemas e, se houver divergência, aplique o ajuste estudado.
14. Acesse, a partir do Linux, um arquivo pessoal da partição do Windows, somente para leitura.

**Produto final:** os dois mapas de disco, o roteiro de execução, a justificativa da escolha e, se a parte B foi feita, as saídas dos comandos e o relato do que ocorreu.

### Exercícios de fixação

**Questão 1.** Explique a diferença fundamental entre *dual boot* e máquina virtual quanto ao uso simultâneo dos sistemas e ao uso do hardware.

**Questão 2.** Por que a inicialização rápida do Windows deve ser desativada em uma máquina com *dual boot*?

**Questão 3.** Assinale a alternativa correta sobre a partição de sistema EFI em um *dual boot* com Windows já instalado.
a) Deve ser formatada pelo instalador do Linux para evitar conflitos.
b) Deve ser excluída, pois o Linux não a utiliza.
c) Deve ser reutilizada sem formatação, pois guarda os gerenciadores de inicialização dos dois sistemas.
d) Precisa ser convertida para ext4.
e) Só existe em computadores com BIOS legada.

**Questão 4.** Um usuário instalou o Linux e, ao voltar ao Windows, encontrou uma tela pedindo a chave de recuperação do BitLocker. O que aconteceu e o que deveria ter sido feito antes?

**Questão 5.** Depois de usar o Linux, o relógio do Windows aparece três horas adiantado. Explique a causa e apresente uma solução.

**Questão 6.** Assinale a alternativa que indica a ordem correta para remover o Linux de um *dual boot* e ficar apenas com o Windows.
a) Excluir as partições do Linux e, depois, a partição de sistema EFI.
b) Formatar o disco inteiro pelo Gerenciamento de Disco.
c) Excluir as partições do Linux e só depois ajustar a ordem de inicialização.
d) Colocar o Windows Boot Manager como primeira entrada de inicialização e, depois, excluir as partições do Linux.
e) Executar `update-grub` no Linux e desligar o computador.

**Questão 7.** Após uma atualização do Windows, o computador passou a iniciar direto nele. Descreva os três níveis de solução estudados, do mais simples ao mais trabalhoso.

**Questão 8.** Cite duas atividades deste curso para as quais o WSL é suficiente e duas para as quais ele não é adequado.

### Pesquisa complementar orientada

1. Na documentação oficial da Microsoft sobre o WSL, localize a página que explica o que é o recurso e a que compara suas versões. Produza um quadro com três diferenças entre as versões 1 e 2 e escreva um parágrafo sobre o que essas diferenças significam para quem estuda Linux.
2. Na página de suporte da Microsoft sobre criptografia do dispositivo no Windows, identifique em que condições o recurso é ativado e onde a chave de recuperação pode ser encontrada. Redija um aviso de cinco linhas, em linguagem simples, que você daria a um amigo antes de ele tentar um *dual boot*.
3. No manual do GNU GRUB, localize a descrição das variáveis `GRUB_DEFAULT`, `GRUB_TIMEOUT` e `GRUB_DISABLE_OS_PROBER`. Explique, com suas palavras, o efeito de cada uma e por que é necessário regenerar a configuração depois de alterá-las.

## Resumo da aula

O *dual boot* permite manter dois sistemas operacionais no mesmo computador, escolhendo um deles a cada inicialização. Oferece desempenho total em ambos, ao custo de dividir o disco, exigir reinício para trocar de sistema e acrescentar complexidade à inicialização.

O sucesso depende da preparação do Windows: backup e unidade de recuperação, verificação do modo UEFI e do esquema GPT, tratamento da criptografia com a chave de recuperação em mãos, desativação da inicialização rápida e redução do volume pela ferramenta do próprio Windows, deixando espaço não alocado. Na instalação, o Linux ocupa apenas esse espaço e reutiliza a partição de sistema EFI sem formatá-la. O GRUB assume o primeiro lugar na ordem de inicialização e oferece o menu de escolha.

Você viu ainda como lidar com a convivência (acesso a NTFS, relógio, sistema padrão), como recuperar a inicialização em três níveis, como remover um dos sistemas na ordem correta e como o *dual boot* se compara à máquina virtual, ao modo *live* e ao WSL.

Pontos-chave:

- Em *dual boot*, apenas um sistema funciona por vez, com acesso total ao hardware.
- Prepare o Windows antes: backup, chave de recuperação do BitLocker, inicialização rápida desativada, volume reduzido.
- Instale o Linux no mesmo modo de inicialização do Windows e nunca formate a partição de sistema EFI existente.
- A ordem recomendada é Windows primeiro, Linux depois; o GRUB sabe iniciar os dois.
- Se o Windows não aparece no menu, verifique `GRUB_DISABLE_OS_PROBER` e execute `sudo update-grub`.
- A diferença de relógio vem da interpretação do relógio de hardware: UTC no Linux, hora local no Windows.
- Quando o computador volta a iniciar direto no Windows, quase sempre basta corrigir a ordem de inicialização.
- Para remover o Linux, primeiro devolva a inicialização ao Windows; só depois exclua as partições.
- Para estudar sem risco, a máquina virtual costuma ser a melhor porta de entrada.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Nomes de pessoas e empresas são inventados.*

**O notebook do escritório Vasconcelos & Prado Contabilidade**

O escritório Vasconcelos & Prado Contabilidade, em Campinas, tem cinco funcionários. O sócio Otávio Prado cuida, além dos clientes, da pequena infraestrutura de informática: um servidor de arquivos, que um prestador de serviços instalou com Linux, e os computadores da equipe, todos com Windows. Otávio usa um notebook pessoal, comprado por ele, com SSD de 512 GB, 16 GB de memória e Windows na edição doméstica, no qual entra com sua conta Microsoft.

Interessado em entender melhor o servidor do escritório, Otávio decidiu estudar Linux e optou pelo *dual boot* no notebook. Reservou a noite de uma quinta-feira. Assistiu a um vídeo de dez minutos, baixou a imagem da distribuição, gravou o pendrive e fez uma cópia da pasta de documentos em um HD externo.

No Gerenciamento de Disco, reduziu o volume principal em 80 GB sem dificuldade. Reiniciou pelo pendrive e abriu o instalador. Na tela de particionamento, estranhou não encontrar a opção de instalar ao lado do Windows: havia apenas "apagar o disco" e "particionamento manual". Escolheu o manual, criou uma partição ext4 no espaço livre e, sem saber o que fazer com a pequena partição FAT32 do início do disco, deixou-a como estava, sem atribuir função. O instalador exibiu um aviso sobre a ausência de partição de sistema EFI; Otávio, cansado, clicou em continuar.

Ao reiniciar, o notebook entrou direto no Windows, mas não chegou à área de trabalho: surgiu uma tela azul pedindo a chave de recuperação do BitLocker. Otávio nunca havia ativado o BitLocker e não tinha ideia de que chave era aquela. Tentou voltar ao Linux pelo menu de inicialização do *firmware*, mas não havia entrada alguma para a distribuição.

Na sexta-feira de manhã, com o prazo de entrega de obrigações fiscais de três clientes vencendo naquele dia e os certificados digitais desses clientes instalados apenas naquele notebook, Otávio ligou para Márcia Antunes, a prestadora de serviços que cuidava do servidor.

Márcia fez três perguntas por telefone. A primeira: com que conta ele entrava no Windows. Ao ouvir que era uma conta Microsoft, orientou-o a acessar, pelo celular, a página da conta e procurar as chaves de recuperação. A chave estava lá. Com ela, o Windows iniciou normalmente, e Otávio cumpriu os prazos do dia.

A segunda pergunta foi sobre o modo em que o pendrive havia sido iniciado. Otávio não sabia. Márcia explicou que, se o pendrive tivesse sido iniciado em modo legado, em uma máquina com Windows em modo UEFI, isso explicaria tanto a ausência da opção de instalar ao lado quanto o aviso sobre a partição de sistema EFI. A terceira pergunta foi sobre o backup: além dos documentos, os certificados digitais dos clientes e as senhas estavam copiados em algum lugar? Não estavam.

No sábado, com calma, Márcia sentou-se com Otávio. Confirmaram que as partições do Windows estavam íntegras e que a partição criada para o Linux continha um sistema instalado, porém sem carregador de inicialização registrado. Márcia apresentou duas opções: reparar a instalação, iniciando o pendrive em modo UEFI e instalando o GRUB por meio de *chroot*, ou apagar a partição do Linux, devolver o espaço ao Windows e criar uma máquina virtual para os estudos, já que o notebook tinha memória de sobra. Lembrou ainda que aquele notebook, embora pessoal, havia se tornado peça crítica do escritório, por guardar certificados de clientes.

**Questões para reflexão**

1. Identifique, na preparação feita por Otávio, pelo menos quatro etapas que foram omitidas. Qual delas, isoladamente, teria causado o maior prejuízo se a chave de recuperação não estivesse associada à conta?
2. Por que a tela de recuperação do BitLocker apareceu, se Otávio nunca havia ativado esse recurso por conta própria?
3. Que conferência simples, feita na sessão *live* antes de abrir o instalador, teria revelado a causa da ausência da opção de instalar ao lado do Windows?
4. Entre as duas opções apresentadas por Márcia, qual você recomendaria a Otávio, considerando o objetivo dele e o papel que o notebook desempenha no escritório? Justifique.
5. O caso expôs um risco que não tem relação com o Linux: certificados de clientes existentes em um único equipamento, sem cópia. Que medidas de organização você proporia ao escritório?
