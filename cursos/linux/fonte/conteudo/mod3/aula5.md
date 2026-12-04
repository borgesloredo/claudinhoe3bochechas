# Virtualização: Linux em máquinas virtuais

## Objetivos de aprendizagem

- Explicar os conceitos de virtualização, máquina virtual, hipervisor, sistema hospedeiro e sistema convidado.
- Diferenciar hipervisores do tipo 1 e do tipo 2 e reconhecer o papel da virtualização assistida por hardware.
- Situar as principais ferramentas de virtualização disponíveis para computadores pessoais.
- Criar, configurar e instalar uma máquina virtual Linux no VirtualBox, dimensionando recursos de forma adequada.
- Utilizar adicionais de convidado, pastas compartilhadas, *snapshots*, clonagem e exportação.
- Organizar um laboratório de estudos seguro e distinguir máquinas virtuais de contêineres e de serviços de nuvem.

## Introdução

Ao longo deste módulo, você aprendeu a examinar o hardware, a preparar a mídia, a instalar o Linux em um disco dedicado e a fazê-lo conviver com outro sistema. Em todas essas situações havia um elemento de risco: mexer no disco de um computador real. Nesta última aula, você vai conhecer a forma de instalar e usar o Linux em que esse risco praticamente desaparece: a máquina virtual.

Imagine poder criar um computador novo em dois minutos, sem gastar nada, instalar nele o sistema que quiser, cometer todos os erros possíveis, apagá-lo e criar outro. Imagine poder tirar uma "fotografia" desse computador antes de uma experiência arriscada e, se ela der errado, voltar ao instante da fotografia com um clique. É isso o que a virtualização oferece, e é por isso que ela se tornou o laboratório padrão de quem estuda e trabalha com sistemas operacionais.

A virtualização não é apenas um recurso de estudo. Ela é a base da computação em nuvem e da maior parte dos centros de dados atuais. Quando uma empresa "contrata um servidor" em um provedor, quase sempre está contratando uma máquina virtual. Entender o conceito agora, na escala do seu notebook, é dar o primeiro passo para compreender como a infraestrutura de tecnologia funciona hoje.

Vamos começar pelos conceitos, que são poucos e precisos. Depois, conheceremos as ferramentas disponíveis e criaremos, passo a passo, uma máquina virtual no VirtualBox, escolhido por funcionar da mesma maneira em Windows, Linux e macOS com processadores Intel ou AMD. Em seguida, veremos os recursos que tornam a máquina virtual tão prática para o estudo e encerraremos situando dois assuntos vizinhos, contêineres e nuvem. A partir desta aula, você terá o laboratório em que praticará todos os comandos dos próximos módulos.

## Conceitos de virtualização

### A ideia central

**Virtualização** é a técnica que permite criar, por software, uma representação de um recurso de computação, de modo que ele possa ser usado como se fosse o recurso real. Quando o recurso representado é um computador inteiro, com processador, memória, disco, placa de rede e placa de vídeo, o resultado é uma **máquina virtual**, abreviada como VM [@portnoy2016].

Um sistema operacional instalado em uma máquina virtual "acredita" estar em um computador físico. Ele detecta um processador, uma quantidade de memória, um disco e uma placa de rede, carrega os *drivers* correspondentes e funciona normalmente. Na realidade, o disco é um arquivo, a memória é uma fatia da memória do computador real, e a placa de rede é um programa.

A ideia é mais antiga do que parece. Sistemas de grande porte já usavam máquinas virtuais décadas antes dos computadores pessoais, para que vários usuários compartilhassem uma mesma máquina, cada um com a ilusão de ter um computador só seu [@tanenbaum2016]. O que mudou foi o custo: hoje, um notebook comum tem capacidade de sobra para isso.

### Vocabulário essencial

Quatro termos aparecem em toda conversa sobre o assunto.

- **Hospedeiro** (*host*): o computador físico e o sistema operacional instalado nele. Se você usa o VirtualBox em um notebook com Windows, o Windows é o sistema hospedeiro.
- **Convidado** (*guest*): o sistema operacional instalado dentro da máquina virtual. Se você instala o Debian na VM, o Debian é o sistema convidado.
- **Hipervisor** (*hypervisor*), também chamado de monitor de máquinas virtuais: o software que cria as máquinas virtuais, reparte entre elas os recursos físicos e as mantém isoladas umas das outras.
- **Disco virtual**: o arquivo, guardado no disco do hospedeiro, que a máquina virtual enxerga como se fosse seu disco rígido.

O isolamento merece destaque. O que acontece dentro de uma máquina virtual, em princípio, fica dentro dela. Se você apagar por engano arquivos de sistema do convidado, o hospedeiro não é afetado. Essa propriedade é a razão de a VM ser um ambiente tão seguro para aprender [@silberschatz2015].

### Para que serve

Os usos da virtualização vão muito além do estudo:

- **Consolidação de servidores**: várias máquinas virtuais em um único servidor físico, aproveitando melhor o hardware e reduzindo o consumo de energia e de espaço.
- **Testes e desenvolvimento**: experimentar programas, atualizações e configurações sem arriscar o ambiente de trabalho.
- **Compatibilidade**: executar um programa que só existe para outro sistema operacional, ou para uma versão antiga dele.
- **Isolamento**: separar serviços, de modo que a falha ou o comprometimento de um não atinja os demais.
- **Portabilidade**: como a VM é um conjunto de arquivos, pode ser copiada, movida para outro computador e guardada como backup.
- **Ensino**: cada aluno tem seu próprio "computador" para administrar, sem risco para as máquinas do laboratório.

## Tipos de hipervisor e virtualização assistida por hardware

### Hipervisor do tipo 1

O hipervisor do **tipo 1**, também chamado de nativo ou *bare metal*, é instalado diretamente sobre o hardware, no lugar de um sistema operacional convencional. Ele próprio controla o processador, a memória e os dispositivos, e sobre ele rodam as máquinas virtuais. É o modelo usado em centros de dados e em provedores de nuvem, porque oferece o melhor desempenho e o maior controle. São exemplos conhecidos o VMware ESXi, o Microsoft Hyper-V e o Xen [@portnoy2016].

### Hipervisor do tipo 2

O hipervisor do **tipo 2**, ou hospedado, é um programa comum, instalado sobre um sistema operacional já existente, como qualquer outro aplicativo. Você o abre em uma janela, cria as máquinas virtuais e, quando termina, fecha. O sistema hospedeiro continua responsável pelo hardware, e o hipervisor pede a ele os recursos de que precisa. É o modelo adequado ao computador pessoal. São exemplos o Oracle VirtualBox e o VMware Workstation.

A figura a seguir compara as duas arquiteturas, camada por camada, de cima para baixo.

::: figura tipo=comparativo | titulo=Arquiteturas de hipervisor do tipo 1 e do tipo 2 | fonte=@portnoy2016
Tipo 1 nativo | Aplicativos dos convidados; Sistemas convidados; Hipervisor sobre o hardware; Hardware físico
Tipo 2 hospedado | Aplicativos dos convidados; Sistemas convidados; Hipervisor como programa; Sistema hospedeiro; Hardware físico
:::

A classificação é didática, e a fronteira nem sempre é nítida. O **KVM**, que veremos adiante, é um componente do próprio kernel Linux que transforma o sistema em hipervisor. Por estar no kernel e ter acesso direto ao hardware, costuma ser classificado como tipo 1, embora o computador continue sendo um sistema Linux completo, com seus aplicativos.

### Virtualização assistida por hardware

Nos primeiros tempos da virtualização em processadores da arquitetura x86, o hipervisor precisava interceptar e traduzir por software certas instruções do sistema convidado, o que era complexo e lento. Para resolver isso, os fabricantes acrescentaram aos processadores extensões específicas para virtualização: **VT-x**, nos processadores Intel, e **AMD-V**, nos processadores AMD. Com elas, o processador oferece um modo de execução próprio para os convidados, e a maior parte do código da máquina virtual é executada diretamente pelo processador físico, com desempenho próximo ao de uma instalação real [@tanenbaum2016].

Praticamente todos os processadores de 64 bits fabricados na última década trazem essas extensões. Há, porém, um detalhe prático: em muitos computadores, elas vêm **desativadas na configuração do *firmware***. Sem elas, os hipervisores atuais não conseguem executar convidados de 64 bits, ou nem iniciam a máquina virtual.

Para verificar, lembre-se da linha "Virtualização" do `lscpu`, vista na Aula 1:

```
$ lscpu | grep -i virtualiza
Virtualização:            VT-x
$ grep -E -c "vmx|svm" /proc/cpuinfo
8
```

O primeiro comando mostra a extensão presente. O segundo conta em quantos processadores lógicos aparece o indicador `vmx` (Intel) ou `svm` (AMD); qualquer número maior que zero indica que o processador tem o recurso. No Windows, abra o Gerenciador de Tarefas, vá à aba "Desempenho", selecione "CPU" e procure a linha "Virtualização": o valor deve ser "Habilitado".

Se o recurso existir, mas estiver desabilitado, entre na tela de configuração do *firmware*, como aprendeu na Aula 2, e procure uma opção com nome como "Intel Virtualization Technology", "VT-x", "SVM Mode" ou "AMD-V", geralmente nas seções avançadas ou de configuração do processador. Ative-a, salve e reinicie.

::: atencao
Se, ao iniciar uma máquina virtual, o VirtualBox exibir um erro mencionando VT-x ou AMD-V indisponível, não reinstale o programa: verifique primeiro se a virtualização está habilitada no *firmware*. No Windows, há uma segunda causa possível: recursos do próprio sistema que utilizam o hipervisor da Microsoft, como o Hyper-V e o WSL 2, podem disputar as extensões de virtualização e deixar as máquinas do VirtualBox muito lentas. Nesse caso, consulte a documentação do VirtualBox para a sua versão.
:::

## Ferramentas de virtualização para o computador pessoal

Há várias ferramentas disponíveis. Você não precisa dominar todas, mas deve saber situá-las.

### Oracle VirtualBox

O **VirtualBox** é um hipervisor do tipo 2 mantido pela Oracle, com versões para Windows, Linux e macOS. Sua interface gráfica é organizada e didática, e o manual do usuário é detalhado [@virtualbox_manual]. O pacote base é distribuído como software livre. Há um componente separado, o pacote de extensões, com licença própria, que não é necessário para as atividades deste curso. Por estar disponível nos sistemas mais usados pelos alunos e funcionar de modo idêntico em todos eles, será a ferramenta dos nossos roteiros.

### KVM e QEMU

O **KVM** (*Kernel-based Virtual Machine*) é a solução de virtualização integrada ao kernel Linux: um módulo que utiliza as extensões VT-x ou AMD-V para executar máquinas virtuais com alto desempenho. Ele trabalha em conjunto com o **QEMU**, um programa capaz de emular os dispositivos de um computador completo e que, combinado ao KVM, executa o código do convidado diretamente no processador [@qemu_docs]. É a base de grande parte da infraestrutura de nuvem construída sobre Linux.

Para quem usa Linux como sistema hospedeiro, a dupla KVM e QEMU é a opção nativa e a de melhor desempenho. Em vez de linhas de comando longas, normalmente se usam interfaces que tornam o uso simples:

- **GNOME Boxes** (chamado "Caixas" em português): aplicativo muito simples, voltado ao usuário de desktop. Você escolhe uma imagem ISO, e ele cuida do resto, com poucas opções.
- **virt-manager** (Gerenciador de Máquinas Virtuais): interface completa, com controle fino de processador, memória, discos, redes e *snapshots*. É a ferramenta indicada quando o Boxes fica limitado.

Ambos se apoiam em uma camada de gerenciamento chamada libvirt. Quando você estiver usando Linux como sistema principal, vale a pena experimentá-los.

### VMware

A **VMware** é uma das empresas pioneiras da virtualização em processadores x86. Sua linha inclui produtos para computadores pessoais, como o VMware Workstation, e produtos para centros de dados, como o hipervisor ESXi, que você poderá encontrar em ambientes corporativos. As condições de licenciamento desses produtos mudaram ao longo do tempo; se precisar deles, consulte o site do fabricante.

O quadro a seguir organiza as ferramentas.

::: quadro titulo=Ferramentas de virtualização para estudo e trabalho
| Ferramenta | Tipo | Sistema hospedeiro | Observação |
|---|---|---|---|
| VirtualBox | tipo 2 | Windows, Linux, macOS | usada nos roteiros deste curso |
| KVM com QEMU | integrado ao kernel | Linux | opção nativa e de alto desempenho |
| GNOME Boxes | interface para KVM | Linux | simples, poucas opções |
| virt-manager | interface para KVM | Linux | completa, para uso avançado |
| VMware Workstation | tipo 2 | Windows, Linux | comum em ambientes corporativos |
:::

::: saiba Emulação não é o mesmo que virtualização
Na **virtualização**, o convidado usa a mesma arquitetura de processador do hospedeiro, e suas instruções são executadas diretamente pelo processador físico. Na **emulação**, um programa imita um processador de outra arquitetura, traduzindo cada instrução, o que é muito mais lento. O QEMU faz as duas coisas: sozinho, pode emular uma placa ARM em um computador `amd64`; combinado ao KVM, virtualiza com desempenho próximo ao nativo [@qemu_docs]. É por isso que, em um computador `amd64`, você deve usar a imagem `amd64` da distribuição na máquina virtual.
:::

## Criando uma máquina virtual no VirtualBox

Vamos ao roteiro completo. Os nomes dos menus podem variar ligeiramente entre versões do VirtualBox; a lógica é a mesma, e o manual oficial descreve cada tela [@virtualbox_manual].

### Preparação do hospedeiro

**Verifique os recursos.** Uma máquina virtual consome memória e disco do hospedeiro enquanto está ligada. Como orientação didática: reserve para a VM, no máximo, metade da memória e metade dos núcleos do computador, para que o sistema hospedeiro continue respondendo bem. Em um notebook com 8 GB de memória, uma VM com ambiente gráfico pode ficar apertada; nesse caso, escolha para o convidado uma distribuição ou um ambiente gráfico mais leve, ou instale um sistema sem interface gráfica, perfeitamente adequado para praticar o terminal.

**Confirme a virtualização por hardware**, como visto na seção anterior.

**Instale o VirtualBox.** No Windows e no macOS, baixe o instalador no site oficial do projeto e execute-o. No Ubuntu, o programa está disponível nos repositórios:

```
$ sudo apt update
$ sudo apt install virtualbox
```

Em outras distribuições, consulte as instruções da página de *downloads* do projeto para Linux. Em hospedeiros Linux com Secure Boot ativo, a instalação pedirá a criação de uma senha para registrar a chave dos módulos do VirtualBox, procedimento explicado na Aula 2.

**Tenha a imagem ISO verificada.** Use a imagem da Aula 2. Na máquina virtual, não é preciso pendrive: o arquivo ISO é conectado diretamente a uma unidade óptica virtual.

### Criando a máquina

Abra o VirtualBox e clique em "Novo". O assistente pede as seguintes informações.

1. **Nome e sistema operacional.** Dê um nome descritivo, como `debian13-lab`. Selecione o arquivo ISO. O VirtualBox costuma reconhecer o tipo e a versão do sistema a partir do nome ou da imagem; confira se indicam Linux e a distribuição de 64 bits correta.
2. **Instalação desassistida.** As versões recentes do VirtualBox oferecem, para algumas distribuições, uma instalação automática, que responde sozinha às perguntas do instalador. Para fins de aprendizagem, **marque a opção de pular a instalação desassistida**: queremos que você percorra o instalador, como na Aula 3.
3. **Memória e processadores.** Informe a quantidade de memória e o número de processadores virtuais. A interface mostra uma faixa verde, que indica valores seguros para o hospedeiro; permaneça nela. Consulte os requisitos da distribuição, vistos na Aula 1, para definir o mínimo.
4. **EFI.** Há uma opção para habilitar EFI na máquina virtual. Marcá-la faz a VM iniciar em modo UEFI, permitindo praticar tudo o que você aprendeu sobre partição de sistema EFI e GPT. Desmarcada, a VM se comporta como um computador com BIOS legada. As duas formas funcionam.
5. **Disco rígido virtual.** Escolha criar um novo disco virtual e informe o tamanho. O disco virtual é um arquivo, no formato VDI por padrão. Mantenha a opção de **alocação dinâmica**, na qual o arquivo começa pequeno e cresce à medida que o convidado grava dados, até o limite definido. Assim, um disco virtual de 30 GB com 8 GB usados ocupa cerca de 8 GB no hospedeiro. A alternativa, o tamanho fixo, reserva todo o espaço de imediato.
6. **Resumo.** Confira e conclua.

A máquina aparece na lista, desligada. A figura a seguir resume o processo inteiro, da criação ao primeiro *snapshot*.

::: figura tipo=fluxo | titulo=Da criação da máquina virtual ao laboratório pronto
Criar: nome, tipo de sistema, memória, processadores e disco virtual
Conectar a imagem: arquivo ISO na unidade óptica virtual
Instalar: percorrer o instalador como em um computador real
Atualizar: aplicar as atualizações do sistema convidado
Integrar: instalar os adicionais de convidado
Fotografar: criar o primeiro snapshot do sistema limpo
:::

::: exemplo Dimensionando a VM em dois notebooks
**Notebook A**: 16 GB de memória, 8 processadores lógicos, 200 GB livres em disco. Maria quer uma VM do Debian com ambiente gráfico. Configuração escolhida: 4 GB de memória, 2 processadores, disco dinâmico de 30 GB. O hospedeiro fica com 12 GB e 6 processadores, mais do que suficiente para manter o navegador e as aulas abertos.

**Notebook B**: 8 GB de memória, 4 processadores lógicos, 60 GB livres. João quer praticar os comandos de terminal. Configuração escolhida: 2 GB de memória, 2 processadores, disco dinâmico de 20 GB, com o Debian instalado sem ambiente gráfico pesado ou com um ambiente leve. Dar 4 GB à VM deixaria o hospedeiro com apenas 4 GB, e os dois sistemas ficariam lentos.

Nos dois casos, a regra seguida foi a mesma: atender ao requisito do convidado sem ultrapassar a metade dos recursos do hospedeiro.
:::

### Ajustes antes de ligar

Selecione a máquina e abra "Configurações". Vale conferir:

- **Sistema**: a ordem de inicialização e a opção de EFI; na aba de processador, o número de processadores virtuais.
- **Monitor**: a memória de vídeo. Aumentá-la até o máximo oferecido melhora a resposta do ambiente gráfico do convidado.
- **Armazenamento**: a controladora deve listar o disco VDI e a unidade óptica com o arquivo ISO. Se a unidade estiver vazia, clique nela e escolha o arquivo.
- **Rede**: o primeiro adaptador vem habilitado, conectado em modo NAT, assunto da próxima seção.

### Instalando o sistema convidado

Clique em "Iniciar". Uma janela se abre e mostra a máquina virtual inicializando pela imagem ISO, exatamente como um computador real iniciaria pelo pendrive. A partir daqui, a instalação é a da Aula 3: idioma, teclado, rede, particionamento, usuário, fuso horário e GRUB. Como o disco virtual está vazio e é exclusivo da VM, escolha **usar o disco inteiro** sem receio: o "disco" que será apagado é apenas o arquivo VDI recém-criado.

Alguns detalhes de uso da janela da VM:

- Ao clicar dentro da janela, o teclado e o mouse podem ser **capturados** pelo convidado. Para devolvê-los ao hospedeiro, pressione a **tecla do hospedeiro**, que por padrão é a tecla Ctrl do lado direito do teclado. A tecla configurada aparece no canto inferior direito da janela.
- Ao final da instalação, o VirtualBox normalmente remove a imagem ISO da unidade virtual sozinho. Se a VM reiniciar no instalador, desligue-a, remova a ISO em "Configurações", "Armazenamento", e ligue de novo.
- Para desligar, use o desligamento normal do sistema convidado. Fechar a janela oferece três opções: salvar o estado da máquina, enviar o sinal de desligamento ou desligar à força. Esta última equivale a puxar o cabo da tomada e deve ser evitada.

Depois do primeiro boot, faça dentro da VM o que faria em uma máquina real: confira a instalação e atualize o sistema.

::: figura tipo=terminal | titulo=Conferência do sistema convidado dentro da máquina virtual
$ lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
NAME    SIZE TYPE MOUNTPOINTS
sda      30G disk
├─sda1  512M part /boot/efi
├─sda2 28,5G part /
└─sda3  976M part [SWAP]
sr0    1024M rom
$ lscpu | grep -i -E "hipervisor|hypervisor"
Fabricante do hipervisor:  KVM
$ lspci | grep -i -E "vga|ethernet"
00:02.0 VGA compatible controller: VMware SVGA II Adapter
00:03.0 Ethernet controller: Intel Corporation 82540EM Gigabit Ethernet
:::

Observe a saída com atenção, pois ela ilustra o conceito de virtualização melhor do que qualquer definição. O convidado enxerga um disco `sda` de 30 GB, que é o arquivo VDI. A unidade `sr0` é a unidade óptica virtual. O `lscpu` informa que o sistema percebe estar sob um hipervisor. E o `lspci` lista uma placa de vídeo e uma placa de rede Intel que **não existem** no computador físico: são dispositivos virtuais apresentados pelo VirtualBox, para os quais o kernel Linux já tem *drivers*.

## Rede na máquina virtual: NAT e *bridge*

A máquina virtual tem uma placa de rede virtual, e o hipervisor precisa decidir como ligá-la ao mundo. O VirtualBox oferece vários modos de conexão; dois deles resolvem quase todas as necessidades de quem está começando. Os conceitos de endereço IP, roteador e DHCP serão estudados no Módulo 8; aqui, basta a ideia geral.

### Modo NAT

É o modo padrão. No modo **NAT** (*Network Address Translation*), o VirtualBox funciona como um pequeno roteador entre a máquina virtual e o hospedeiro. O convidado recebe automaticamente um endereço de uma rede privada interna, que só existe dentro do VirtualBox, e todo o tráfego que ele envia para fora sai "em nome" do hospedeiro [@virtualbox_manual]. É a mesma técnica de tradução de endereços que o roteador da sua casa usa para que vários aparelhos compartilhem uma única conexão com a internet [@kurose2021].

Consequências práticas:

- o convidado **acessa a internet** e a rede local, sem nenhuma configuração, desde que o hospedeiro tenha acesso;
- o convidado **não é alcançável** a partir de outros computadores da rede, nem diretamente a partir do hospedeiro, a menos que se configure um redirecionamento de portas;
- funciona em qualquer rede, inclusive em redes sem fio de escolas e empresas, porque para a rede externa só existe o hospedeiro.

Dentro do convidado, você verá um endereço como este:

```
$ ip -brief address
lo        UNKNOWN  127.0.0.1/8 ::1/128
enp0s3    UP       10.0.2.15/24
```

O endereço `10.0.2.15` pertence a uma faixa reservada para redes privadas [@rfc1918] e é o que o VirtualBox atribui, por padrão, ao primeiro adaptador em modo NAT. Não estranhe se todas as suas máquinas virtuais em NAT tiverem o mesmo endereço: cada uma está em sua própria rede interna, isolada das demais.

### Modo *bridge*

No modo **placa em modo *bridge*** (ponte), a placa virtual é ligada diretamente à rede física do hospedeiro, como se a máquina virtual fosse mais um computador conectado ao mesmo roteador. O convidado pede um endereço ao servidor DHCP da rede, normalmente o roteador, e recebe um endereço da mesma faixa dos outros aparelhos da casa ou do escritório.

Consequências práticas:

- o convidado é **visível na rede local**: outros computadores, e o próprio hospedeiro, podem acessá-lo pelo endereço;
- é o modo indicado para praticar serviços de rede, como acesso remoto por SSH, compartilhamento de arquivos ou um servidor web de testes acessado de outra máquina;
- pode não funcionar em redes que só aceitam dispositivos cadastrados, e expõe a VM à rede; evite-o em redes públicas.

Ao escolher esse modo, é preciso indicar a qual placa física do hospedeiro a ponte será ligada: a cabeada ou a sem fio, aquela que estiver em uso.

### Outros modos

O VirtualBox oferece ainda outros modos, como a **rede interna**, que liga máquinas virtuais entre si, sem contato com o hospedeiro nem com o exterior; a **placa de rede exclusiva de hospedeiro** (*host-only*), que cria uma rede apenas entre o hospedeiro e as máquinas virtuais; e a **rede NAT**, que combina a saída para a internet com a comunicação entre VMs. São úteis para laboratórios com várias máquinas, que você poderá montar quando estudar redes.

O quadro a seguir resume os modos e seus usos.

::: quadro titulo=Modos de rede do VirtualBox e quando usar cada um | fonte=@virtualbox_manual
| Modo | A VM acessa a internet | A VM é acessível pela rede local | Uso típico |
|---|---|---|---|
| NAT | sim | não, salvo redirecionamento de portas | uso geral e estudo |
| Placa em modo *bridge* | sim | sim | praticar serviços de rede |
| Rede interna | não | não | laboratório isolado entre VMs |
| Exclusiva de hospedeiro | não | só pelo hospedeiro | acesso do hospedeiro à VM |
:::

::: exemplo Escolhendo o modo de rede
1. **Praticar comandos e instalar pacotes pela internet.** Modo NAT. Funciona de imediato e mantém a VM protegida atrás do hospedeiro.
2. **Acessar a VM por SSH a partir do notebook de um colega, na rede de casa.** Modo *bridge*. A VM recebe um endereço do roteador e pode ser alcançada pelos outros aparelhos.
3. **Estudar um programa suspeito em uma VM descartável.** Rede interna ou adaptador desabilitado. A VM fica sem caminho para a internet e para a rede local.
4. **Usar a VM na rede sem fio da faculdade, que exige cadastro de cada aparelho.** Modo NAT, pois em modo *bridge* a VM seria um aparelho não cadastrado.
:::

## Integração com o hospedeiro: adicionais de convidado e pastas compartilhadas

Logo após instalar o sistema convidado, você notará algumas limitações: a tela da VM não acompanha o tamanho da janela, o ponteiro do mouse fica "preso", e não é possível copiar um texto no hospedeiro e colá-lo no convidado. Tudo isso se resolve com os adicionais de convidado.

### O que são os adicionais de convidado

Os **adicionais de convidado** (*Guest Additions*) são um conjunto de *drivers* e programas que se instalam **dentro do sistema convidado** para melhorar sua integração com o hospedeiro. Entre os recursos que eles habilitam estão o redimensionamento automático da tela conforme o tamanho da janela, a integração do ponteiro do mouse, a área de transferência compartilhada, as pastas compartilhadas e a sincronização do relógio [@virtualbox_manual].

### Instalando em um convidado Debian ou Ubuntu

Os adicionais incluem módulos de kernel, que precisam ser compilados para o kernel do convidado. Por isso, o primeiro passo é instalar as ferramentas de compilação e os cabeçalhos do kernel:

```
$ sudo apt update
$ sudo apt install build-essential dkms linux-headers-$(uname -r)
```

O trecho `$(uname -r)` é substituído automaticamente pela versão do kernel em uso, garantindo que os cabeçalhos instalados sejam os corretos. Esse recurso do *shell* será explicado no Módulo 6.

Em seguida, no menu da janela da máquina virtual, escolha "Dispositivos" e "Inserir imagem de CD dos Adicionais para Convidado". O VirtualBox conecta à unidade óptica virtual uma imagem com os instaladores. O ambiente gráfico costuma montá-la automaticamente e oferecer a execução. Se preferir o terminal:

```
$ cd /media/maria/VBox_GAs_7*
$ sudo sh ./VBoxLinuxAdditions.run
Verifying archive integrity...  100%   MD5 checksums are OK. All good.
Uncompressing VirtualBox Guest Additions for Linux  100%
VirtualBox Guest Additions: Starting.
VirtualBox Guest Additions: Building the VirtualBox Guest Additions kernel
modules.  This may take a while.
$ sudo reboot
```

O nome exato da pasta montada varia com a versão. Depois de reiniciar o convidado, teste: redimensione a janela e veja se a área de trabalho a acompanha. Para habilitar a área de transferência entre os sistemas, use o menu "Dispositivos", "Área de transferência compartilhada", e escolha "Bidirecional".

Sempre que o VirtualBox do hospedeiro for atualizado para uma nova versão, convém reinstalar os adicionais no convidado, para manter as versões alinhadas. Algumas distribuições oferecem os adicionais como pacotes em seus repositórios, o que simplifica a manutenção; verifique a documentação da distribuição do convidado.

### Pastas compartilhadas

Uma **pasta compartilhada** é uma pasta do hospedeiro que aparece dentro do convidado, permitindo trocar arquivos entre os dois sem rede e sem pendrive. Para configurar:

1. Com a VM selecionada, abra "Configurações" e "Pastas compartilhadas".
2. Adicione uma pasta, indicando o caminho no hospedeiro, por exemplo uma pasta chamada `troca` criada para esse fim, e um nome, como `troca`.
3. Marque "Montar automaticamente" e, se quiser, "Tornar permanente".

No convidado Linux, a pasta montada automaticamente aparece em `/media`, com o prefixo `sf_`, como `/media/sf_troca`. Na primeira tentativa de acesso, você provavelmente receberá "Permissão negada". O motivo é que a pasta pertence ao grupo `vboxsf`, e seu usuário ainda não faz parte dele. A correção é incluí-lo no grupo:

```
$ ls /media/sf_troca
ls: não foi possível abrir o diretório '/media/sf_troca': Permissão negada
$ sudo adduser maria vboxsf
Adicionando o usuário `maria' ao grupo `vboxsf' ...
Concluído.
```

A mudança de grupo só vale a partir da próxima sessão: encerre a sessão ou reinicie o convidado. Grupos e permissões serão estudados no Módulo 6; este é um bom exemplo antecipado de como eles aparecem na prática.

::: atencao
Compartilhe apenas uma pasta criada especificamente para a troca de arquivos. **Não compartilhe sua pasta pessoal inteira nem o disco inteiro do hospedeiro.** Além de enfraquecer o isolamento, isso cria um risco concreto: um comando de remoção executado por engano dentro do convidado, sobre a pasta compartilhada, apaga os arquivos reais do hospedeiro, e os *snapshots* da VM não os trazem de volta, porque a pasta compartilhada não faz parte do disco virtual.
:::

::: saiba Dispositivos USB na máquina virtual
É possível entregar um dispositivo USB do hospedeiro à máquina virtual, pelo menu "Dispositivos", "USB". Enquanto estiver conectado ao convidado, o dispositivo desaparece para o hospedeiro. Isso permite, por exemplo, praticar dentro da VM a gravação de um pendrive com `dd`, estudada na Aula 2, sem risco para os discos do computador real: na VM, o único disco interno é o arquivo VDI. Em hospedeiros Linux, o usuário precisa pertencer ao grupo `vboxusers` para usar esse recurso.
:::

## *Snapshots*, clonagem e exportação

Chegamos aos recursos que fazem da máquina virtual um laboratório sem igual.

### *Snapshots*: a máquina do tempo

Um ***snapshot***, ou instantâneo, é o registro do estado completo de uma máquina virtual em um dado momento: o conteúdo do disco, as configurações e, se a máquina estiver ligada, o conteúdo da memória. Depois de criá-lo, você pode fazer qualquer alteração e, quando quiser, **restaurar** a máquina ao estado registrado, descartando tudo o que aconteceu depois [@virtualbox_manual].

Por trás, o mecanismo é engenhoso: ao criar um *snapshot*, o VirtualBox "congela" o disco virtual atual e passa a gravar as alterações em um novo arquivo, chamado disco de diferenciação. Restaurar significa abandonar esse arquivo de diferenças. É por isso que criar um *snapshot* leva segundos, e não o tempo de copiar o disco todo.

Para criar um *snapshot*, selecione a máquina, abra a visão de "Snapshots", clique em "Criar", dê um **nome descritivo** e escreva uma descrição. Nomes como "teste 1" não ajudam em nada três semanas depois; prefira "sistema limpo atualizado" ou "antes de configurar a rede".

O ciclo de uso é o da figura a seguir.

::: figura tipo=ciclo | titulo=Ciclo de trabalho com snapshots
Fotografar: criar o snapshot
Experimentar: alterar à vontade
Avaliar: deu certo ou não
Restaurar: voltar se deu errado
Consolidar: apagar snapshots antigos
:::

Três cuidados:

- ***Snapshot* não é backup.** Ele fica no mesmo disco do hospedeiro em que está a máquina virtual e depende dos arquivos originais. Se o disco do hospedeiro falhar, perdem-se a VM e todos os seus *snapshots*.
- ***Snapshots* ocupam espaço.** Quanto mais alterações depois do *snapshot*, maior o arquivo de diferenças. Uma longa cadeia de *snapshots* antigos pode consumir dezenas de gigabytes. Mantenha poucos e apague os que não fazem mais sentido; ao apagar um *snapshot*, o VirtualBox funde as diferenças, e o estado atual da máquina não é afetado.
- **Restaurar descarta o que veio depois.** Se você criou arquivos importantes dentro da VM após o *snapshot*, copie-os para fora antes de restaurar.

::: exemplo Usando snapshots para aprender com erros
No Módulo 5, você estudará o comando `rm`, que apaga arquivos sem passar pela lixeira. Maria quer ver, sem medo, o que acontece quando ele é mal utilizado.

1. Com a VM desligada, ela cria o *snapshot* "sistema limpo atualizado".
2. Liga a VM e, de propósito, apaga como administradora um diretório essencial do sistema.
3. Observa as consequências: comandos deixam de funcionar, e a VM não inicia mais.
4. Desliga a VM, seleciona o *snapshot* e clica em "Restaurar".
5. Liga a VM: tudo está como antes, em menos de um minuto.

Em um computador real, o mesmo experimento custaria uma reinstalação. Na VM, custou um minuto e rendeu uma lição que não se esquece.
:::

### Clonagem

**Clonar** é criar uma cópia independente de uma máquina virtual. É útil para ter uma máquina "modelo", limpa e atualizada, e criar a partir dela as máquinas de cada experiência, ou para montar um laboratório com duas ou três máquinas que conversam entre si.

O VirtualBox oferece dois tipos de clone. O **clone completo** copia todo o disco virtual; ocupa mais espaço, mas não depende da máquina original. O **clone vinculado** compartilha o disco da original e guarda apenas as diferenças; é rápido e econômico, mas deixa de funcionar se a original for removida.

Durante a clonagem, escolha a política de **gerar novos endereços MAC** para as placas de rede. O endereço MAC é o identificador da placa de rede; duas máquinas com o mesmo endereço na mesma rede entram em conflito. Convém também mudar o nome da máquina dentro do sistema clonado, para não ter duas máquinas com o mesmo nome na rede, o que você aprenderá a fazer no Módulo 8.

### Exportação e importação

Para levar uma máquina virtual a outro computador, ou guardá-la como arquivo único, usa-se a **exportação de *appliance***. No menu "Arquivo", a opção "Exportar Appliance" gera um arquivo com a extensão `.ova`, que reúne a descrição da máquina e seus discos compactados, em um formato aberto chamado OVF, aceito por diferentes produtos de virtualização. No outro computador, "Arquivo", "Importar Appliance" recria a máquina.

Esse recurso é a base de uma prática comum em cursos e empresas: alguém prepara uma máquina com tudo instalado e a distribui para que todos trabalhem em ambientes idênticos. É também a forma correta de fazer **backup de uma VM**: exporte-a e guarde o arquivo `.ova` em outro dispositivo, aplicando a regra 3-2-1 da Aula 2.

Observação importante: os *snapshots* não são incluídos na exportação; o arquivo gerado contém o estado atual da máquina.

### A linha de comando do VirtualBox

Tudo o que a interface gráfica faz pode ser feito pelo comando `VBoxManage`, o que permite automatizar tarefas. Alguns exemplos, executados no hospedeiro:

```
$ VBoxManage list vms
"debian13-lab" {4c1f6f2e-5d0b-4a39-9c1e-7a2b3d4e5f60}
$ VBoxManage snapshot "debian13-lab" take "antes-da-aula-6"
0%...10%...20%...30%...40%...50%...60%...70%...80%...90%...100%
$ VBoxManage startvm "debian13-lab" --type headless
VM "debian13-lab" has been successfully started.
```

O primeiro lista as máquinas registradas; o segundo cria um *snapshot*; o terceiro inicia a máquina sem abrir janela, modo útil quando você pretende acessá-la apenas pela rede. Por ora, fique com a notícia de que esse caminho existe.

## Boas práticas de laboratório, contêineres e nuvem

### Organizando seu laboratório de estudos

A máquina virtual que você criou será sua companheira até o fim do curso. Algumas práticas simples tornam o trabalho mais produtivo.

1. **Mantenha uma máquina modelo.** Depois de instalar e atualizar, crie o *snapshot* "sistema limpo atualizado" ou faça um clone. Sempre que quiser recomeçar do zero, você terá um ponto de partida em minutos.
2. **Crie um *snapshot* antes de cada experiência arriscada.** Antes de editar um arquivo de configuração importante, de testar permissões ou de instalar um conjunto grande de pacotes.
3. **Dê nomes e descrições claras** a máquinas e *snapshots*, com a data.
4. **Não use a VM de laboratório para guardar dados importantes.** Ela existe para ser quebrada. O que for valioso, como suas anotações e seus *scripts*, copie para a pasta compartilhada ou para outro local, e inclua no seu backup.
5. **Mantenha o convidado atualizado.** Uma VM conectada à internet é um computador como outro qualquer e precisa das correções de segurança.
6. **Desligue as máquinas que não está usando.** Cada VM ligada consome memória do hospedeiro.
7. **Acompanhe o espaço em disco do hospedeiro.** Discos dinâmicos e *snapshots* crescem silenciosamente.
8. **Registre o que faz.** Um caderno de laboratório, em papel ou em arquivo, com data, o que foi tentado e o resultado, é o hábito que mais diferencia quem aprende rápido.
9. **Respeite as licenças.** Distribuições Linux podem ser instaladas em quantas VMs você quiser. Sistemas proprietários têm regras próprias de licenciamento também quando instalados em máquinas virtuais.

### Contêineres e máquinas virtuais

Você ouvirá falar muito em **contêineres**, com nomes como Docker, Podman e LXC, e é comum confundi-los com máquinas virtuais. A diferença está no que é isolado.

Uma **máquina virtual** simula um computador inteiro e executa um **sistema operacional completo, com seu próprio kernel**. Um **contêiner** é um conjunto de processos isolados que **compartilham o kernel do sistema hospedeiro**; o que ele carrega consigo são apenas as bibliotecas e os programas de que a aplicação precisa. O isolamento é feito por recursos do próprio kernel Linux [@nemeth2018].

Daí decorrem as características de cada um. O contêiner inicia em instantes, ocupa pouco espaço e permite rodar dezenas de serviços isolados em uma máquina modesta; em compensação, não serve para executar outro sistema operacional com kernel diferente, e seu isolamento é menos rígido que o de uma VM. A máquina virtual é mais pesada, mas oferece um sistema completo e independente.

::: figura tipo=comparativo | titulo=Máquina virtual e contêiner
Máquina virtual | Simula um computador inteiro; Kernel próprio do convidado; Inicia em dezenas de segundos; Ocupa gigabytes; Isolamento mais forte
Contêiner | Isola processos; Compartilha o kernel do hospedeiro; Inicia em instantes; Ocupa megabytes; Ideal para empacotar aplicações
:::

Para os objetivos deste curso, que incluem instalar, particionar e administrar um sistema completo, a máquina virtual é a ferramenta certa. Os contêineres são um dos próximos passos naturais de quem segue para a administração de sistemas, e voltarão a ser mencionados no Módulo 8.

### A nuvem como virtualização

Quando se fala em **computação em nuvem**, uma boa parte do que está por trás é a virtualização que você acabou de praticar, em escala industrial. Os provedores mantêm centros de dados com milhares de servidores físicos, cada um executando um hipervisor do tipo 1 e muitas máquinas virtuais. O cliente solicita, por um painel na *web* ou por comandos, uma máquina com determinada quantidade de processadores, memória e disco, e a recebe em instantes, pagando pelo tempo de uso. Essa modalidade é conhecida como infraestrutura como serviço [@portnoy2016].

Nessas máquinas, o sistema operacional mais comum é o Linux, geralmente sem interface gráfica e administrado por acesso remoto. Ou seja: as habilidades que você desenvolverá nos próximos módulos, no terminal da sua máquina virtual, são as mesmas usadas para administrar um servidor em um provedor de nuvem. A diferença é que, lá, o hospedeiro pertence a outra empresa e está a quilômetros de distância.

## Atividades de aprendizagem

### Atividade prática

**Tema:** construção do laboratório de estudos em máquina virtual.

**Material necessário:** um computador com processador de 64 bits com suporte a virtualização, pelo menos 8 GB de memória (com menos que isso, siga as adaptações indicadas), espaço livre em disco e a imagem ISO verificada na Aula 2.

**Roteiro:**

1. Verifique se a virtualização por hardware está habilitada, pelo Gerenciador de Tarefas, no Windows, ou por `lscpu`, no Linux. Se não estiver, habilite-a na configuração do *firmware* e registre o nome da opção encontrada.
2. Instale o VirtualBox a partir do site oficial ou do repositório da sua distribuição. Anote a versão instalada.
3. Calcule os recursos da VM: memória, processadores e disco, respeitando o requisito da distribuição e o limite de metade dos recursos do hospedeiro. Com 8 GB ou menos no hospedeiro, planeje um convidado com ambiente leve ou sem ambiente gráfico. Registre o cálculo.
4. Crie a máquina, pulando a instalação desassistida, com EFI habilitado e disco dinâmico.
5. Instale a distribuição, usando o disco virtual inteiro. Aplique o que aprendeu na Aula 3: mapa de teclado testado, senha do `root` em branco no Debian, fuso correto.
6. No primeiro boot, execute `lsblk`, `lscpu`, `lspci` e `free -h` dentro do convidado. Compare com a ficha técnica do computador real, feita na Aula 1, e escreva um parágrafo sobre as diferenças observadas.
7. Atualize o sistema convidado.
8. Instale os adicionais de convidado e confirme o redimensionamento da tela e a área de transferência compartilhada.
9. Crie no hospedeiro uma pasta `troca`, configure-a como pasta compartilhada, resolva a permissão com o grupo `vboxsf` e copie um arquivo de texto nos dois sentidos.
10. Desligue a VM e crie o *snapshot* "sistema limpo atualizado", com descrição e data.
11. Ligue a VM, crie alguns arquivos na pasta pessoal, instale um programa qualquer e, em seguida, restaure o *snapshot*. Verifique o que desapareceu.
12. Altere o modo de rede para *bridge*, ligue a VM e compare o endereço exibido por `ip -brief address` com o obtido em modo NAT. Volte ao modo NAT ao final.
13. Exporte a máquina como *appliance* e anote o tamanho do arquivo `.ova`. Guarde-o em um dispositivo externo.

**Produto final:** um relatório com o cálculo de recursos, as saídas dos comandos, a comparação entre a máquina real e a virtual, o registro do teste de *snapshot* e dos dois modos de rede, e a primeira página do seu caderno de laboratório.

### Exercícios de fixação

**Questão 1.** Defina, com suas palavras, sistema hospedeiro, sistema convidado e hipervisor, dando um exemplo de cada um a partir do laboratório que você montou.

**Questão 2.** Assinale a alternativa que caracteriza corretamente um hipervisor do tipo 2.
a) É instalado diretamente sobre o hardware, sem sistema operacional.
b) É um programa instalado sobre um sistema operacional existente, que cuida do hardware.
c) Só existe em provedores de nuvem.
d) Dispensa as extensões VT-x e AMD-V em qualquer situação.
e) Compartilha o kernel do hospedeiro com os convidados.

**Questão 3.** O VirtualBox exibe uma mensagem de erro informando que a aceleração VT-x não está disponível. Quais são as duas primeiras verificações a fazer?

**Questão 4.** Explique a diferença entre os modos de rede NAT e *bridge* e indique qual você usaria para acessar a VM por SSH a partir de outro computador da sua casa.

**Questão 5.** Assinale a alternativa correta sobre *snapshots*.
a) São cópias completas da VM guardadas em outro disco e substituem o backup.
b) São incluídos automaticamente na exportação da máquina.
c) Registram o estado da máquina em um momento e permitem voltar a ele, mas dependem dos arquivos originais.
d) Só podem ser criados com a máquina ligada.
e) Não ocupam espaço em disco, independentemente das alterações posteriores.

**Questão 6.** Depois de configurar uma pasta compartilhada, o usuário recebe "Permissão negada" ao acessar `/media/sf_troca` no convidado. Qual é a causa e como resolver?

**Questão 7.** Um disco virtual dinâmico de 40 GB foi criado, e o sistema convidado ocupa 9 GB. Aproximadamente quanto espaço o arquivo ocupa no hospedeiro? O que mudaria com um disco de tamanho fixo?

**Questão 8.** Aponte a principal diferença técnica entre uma máquina virtual e um contêiner e uma consequência prática dessa diferença.

### Pesquisa complementar orientada

1. No manual do usuário do VirtualBox, localize o capítulo sobre redes virtuais. Produza um quadro com todos os modos de rede descritos, indicando para cada um se a VM acessa a internet, se acessa o hospedeiro e se acessa outras VMs.
2. Na documentação do QEMU, leia a parte introdutória que descreve os modos de uso do programa. Escreva um resumo de até dez linhas explicando a diferença entre emulação de sistema e virtualização com KVM.
3. No mesmo manual do VirtualBox, localize a seção sobre os adicionais de convidado. Liste os recursos que eles oferecem e escolha dois que você ainda não utilizou; descreva em que situação de estudo cada um poderia ser útil.

## Resumo da aula

A virtualização permite criar, por software, computadores inteiros, as máquinas virtuais, que funcionam isoladas dentro de um computador físico. O sistema do computador físico é o hospedeiro; o sistema instalado na máquina virtual é o convidado; e o software que cria e controla as máquinas é o hipervisor, que pode ser do tipo 1, instalado diretamente sobre o hardware, ou do tipo 2, executado como programa sobre um sistema existente. As extensões VT-x e AMD-V dos processadores tornam a virtualização eficiente e precisam estar habilitadas no *firmware*.

Você conheceu as principais ferramentas, com destaque para o VirtualBox e para a dupla KVM e QEMU, e percorreu a criação de uma máquina virtual: dimensionamento de memória, processadores e disco, conexão da imagem ISO e instalação do convidado. Viu os modos de rede NAT e *bridge*, a instalação dos adicionais de convidado, o uso de pastas compartilhadas e os recursos de *snapshot*, clonagem e exportação. Por fim, organizou boas práticas de laboratório e situou os contêineres e a computação em nuvem.

Com isso, o Módulo 3 se encerra: você sabe avaliar um hardware, preparar e verificar uma mídia, instalar o Linux em disco dedicado, em *dual boot* ou em máquina virtual, e tem um laboratório pronto para os próximos módulos.

Pontos-chave:

- Máquina virtual é um computador simulado por software; seu disco é um arquivo no hospedeiro.
- Hipervisor do tipo 1 roda sobre o hardware; o do tipo 2 roda sobre um sistema operacional.
- VT-x e AMD-V precisam estar habilitadas na configuração do *firmware*.
- Reserve para a VM, no máximo, metade da memória e dos processadores do hospedeiro.
- NAT dá acesso à internet sem expor a VM; *bridge* coloca a VM na rede local.
- Os adicionais de convidado são instalados dentro do convidado e habilitam tela ajustável, área de transferência e pastas compartilhadas.
- *Snapshot* permite voltar no tempo, mas não é backup; exportar a VM e guardar o arquivo em outro lugar, sim.
- Contêineres compartilham o kernel do hospedeiro; máquinas virtuais têm kernel próprio.
- A nuvem oferece, em grande parte, máquinas virtuais sob demanda, geralmente com Linux.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Nomes de pessoas e instituições são inventados.*

**O laboratório do curso técnico do Colégio Estadual Vale do Ipê**

O Colégio Estadual Vale do Ipê, no interior do Paraná, oferece um curso técnico em informática no período noturno. O laboratório tem vinte computadores com Windows, processadores de quatro núcleos, 8 GB de memória e discos rígidos de 500 GB. As mesmas máquinas são usadas de manhã e à tarde por turmas do ensino médio, em aulas de outras disciplinas, e são administradas por um técnico da rede estadual, Edson Farias, que as mantém com uma configuração padronizada e com um programa que restaura o disco ao estado original a cada reinicialização.

A professora Tânia Rezende assumiu a disciplina de sistemas operacionais e precisa que os alunos instalem, configurem e administrem Linux. No ano anterior, o professor que a antecedeu havia instalado Linux em *dual boot* em cinco máquinas, sem combinar com Edson. Em poucas semanas, três delas pararam de iniciar o Windows depois de uma atualização, as turmas da manhã ficaram sem as máquinas, e a direção proibiu qualquer alteração nos discos do laboratório.

Tânia procurou Edson antes de planejar suas aulas. Ele foi direto: não haveria *dual boot*, e nada poderia ser instalado sem passar por ele. Tânia propôs o uso de máquinas virtuais. Edson concordou em instalar o VirtualBox na configuração padrão, mas apontou três dificuldades. Primeira: o programa de restauração apagaria, a cada reinício, qualquer máquina virtual criada pelos alunos. Segunda: com 8 GB de memória e discos rígidos mecânicos, as máquinas talvez ficassem lentas. Terceira: a rede sem fio da escola só aceitava aparelhos cadastrados.

Tânia fez um teste em uma das máquinas. Verificou no Gerenciador de Tarefas que a virtualização aparecia como desabilitada; Edson a habilitou na configuração do *firmware* e anotou que teria de repetir o procedimento nas outras dezenove. Tânia criou uma VM com 4 GB de memória e uma distribuição com o ambiente gráfico padrão. O resultado foi ruim: o hospedeiro e o convidado ficaram lentos, e a instalação levou quase toda a aula. Refez o teste com 2 GB de memória, dois processadores e um sistema com ambiente gráfico leve: a instalação terminou em tempo aceitável, e o uso ficou confortável para o terminal e para tarefas simples.

Quanto à persistência, surgiram duas ideias. Edson poderia criar, em cada computador, uma segunda partição de dados excluída do programa de restauração, onde as VMs ficariam guardadas. Ou cada aluno poderia manter sua VM em um HD externo ou pendrive de grande capacidade, levando-a consigo. A primeira opção dependia de reparticionar vinte discos; a segunda, de cada aluno ter o dispositivo, o que não era a realidade de todos, além de as portas USB das máquinas serem de um padrão mais lento.

Tânia pensou ainda em uma terceira via: preparar ela mesma uma máquina modelo, exportá-la como *appliance* e deixá-la em uma pasta protegida da restauração, de modo que cada aluno a importasse no início da aula e, ao final, exportasse apenas seus arquivos de trabalho para a pasta compartilhada. Isso reduziria o tempo perdido com instalação, mas os alunos deixariam de praticar a instalação repetidas vezes, que é um dos objetivos da disciplina.

Sobre a rede, o teste mostrou que, em modo NAT, as VMs acessavam a internet normalmente pela conexão cabeada das máquinas. Em modo *bridge*, não recebiam endereço. Para as aulas sobre serviços de rede, mais adiante no curso, Tânia precisaria que as VMs de dois alunos conversassem entre si.

Com o semestre começando em duas semanas, Tânia precisa apresentar à direção e a Edson um plano que respeite as regras do laboratório e permita cumprir o conteúdo.

**Questões para reflexão**

1. Por que a máquina virtual atende, neste caso, às exigências da direção e de Edson que o *dual boot* não atendia? Que característica da virtualização está em jogo?
2. Compare as três alternativas para a persistência das máquinas virtuais (partição de dados protegida, dispositivo do aluno, máquina modelo importada a cada aula). Qual você escolheria, ou que combinação proporia, e por quê?
3. O primeiro teste de Tânia, com 4 GB de memória para a VM, teve resultado ruim. Que orientação desta aula explica o problema, e que outras medidas poderiam melhorar o desempenho nessas máquinas?
4. Que modo de rede do VirtualBox permitiria que as VMs de dois alunos, em computadores diferentes ou no mesmo computador, se comunicassem, considerando as restrições da rede da escola? Que limitações cada opção teria?
5. O episódio do ano anterior mostra um problema que não é técnico. Qual é, e como a atitude de Tânia mudou o desfecho?
