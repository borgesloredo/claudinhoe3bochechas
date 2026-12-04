# Outros formatos e gerenciadores de pacotes

## Objetivos de aprendizagem

- Explicar por que surgiram os formatos universais de pacotes e em que diferem dos pacotes nativos.
- Instalar, listar, atualizar e remover aplicativos com Snap e com Flatpak, consultando canais e permissões.
- Usar arquivos AppImage com os cuidados de segurança necessários.
- Reconhecer os gerenciadores de pacotes de outras famílias (DNF, Zypper e Pacman) e relacionar seus comandos aos do APT.
- Situar a compilação a partir do código-fonte e os gerenciadores de linguagens (`pip` e `npm`), evitando conflitos com o sistema.
- Aplicar critérios de preferência e de segurança para escolher a origem de um programa.

## Introdução

Durante quatro aulas, você trabalhou com um único modelo: pacotes `.deb`, vindos de repositórios, instalados pelo APT. Esse modelo é a espinha dorsal do sistema e continuará sendo a sua primeira escolha. Mas, se você abrir hoje a loja de aplicativos do Ubuntu, verá que muitos programas vêm em outro formato; se pesquisar como instalar determinado editor de vídeo, encontrará instruções com `flatpak`; se baixar um programa de um projeto pequeno, talvez receba um arquivo terminado em `.AppImage`. E, se um dia se sentar diante de um computador com Fedora, descobrirá que o comando `apt` simplesmente não existe ali.

Esta última aula do módulo amplia o horizonte em duas direções. A primeira são os **formatos universais** (Snap, Flatpak e AppImage), criados para que um mesmo pacote funcione em várias distribuições e para que aplicativos possam ser atualizados em ritmo próprio, isolados do restante do sistema. A segunda são os **gerenciadores de outras famílias** de distribuições, que fazem o mesmo trabalho do APT com outros nomes de comando. Completam o panorama dois caminhos que passam por fora do sistema de pacotes: compilar um programa a partir do código-fonte e usar gerenciadores próprios de linguagens de programação.

A boa notícia é que nada disso parte do zero. Pacote, dependência, repositório, índice, assinatura, atualização, remoção: os conceitos da Aula 1 reaparecem em todas essas ferramentas, com outra roupa. O que muda são as escolhas de projeto, e entender essas escolhas é o que permitirá a você responder à pergunta que fecha o módulo: diante de um programa que eu quero instalar, de onde devo obtê-lo?

Os comandos de Snap e de Flatpak podem ser praticados no Debian e no Ubuntu. Os de outras famílias são apresentados para reconhecimento; se quiser experimentá-los, crie uma máquina virtual com o Fedora, usando o que aprendeu no Módulo 3.

## Por que existem formatos universais

O modelo de pacotes nativos tem qualidades que você já conhece: integração, economia de espaço por meio de bibliotecas compartilhadas, correções de segurança centralizadas. Mas ele cobra um preço de três grupos de pessoas.

**De quem desenvolve programas.** Para chegar aos usuários de Linux pelo caminho nativo, um desenvolvedor precisa de um pacote `.deb` para o Debian, outro para cada versão do Ubuntu, um `.rpm` para o Fedora, outro para o openSUSE, e assim por diante, cada qual compilado com as bibliotecas daquela versão daquela distribuição. Projetos pequenos não têm fôlego para isso e acabam dependendo de voluntários das distribuições para empacotá-los.

**De quem usa distribuições estáveis.** Você viu na Aula 3 que as versões dos programas ficam congeladas durante a vida de uma versão da distribuição. Isso é ótimo para o sistema de base e nem sempre é o que se quer para os aplicativos: quem edita vídeo ou desenha profissionalmente pode precisar dos recursos da versão lançada no mês passado.

**De quem se preocupa com segurança.** Um aplicativo instalado por pacote nativo roda com todas as permissões do usuário que o executa: pode ler todos os seus documentos, as suas chaves, o histórico do seu navegador. Para programas da própria distribuição, revisados e de código aberto, é um risco aceito. Para programas proprietários de terceiros, seria desejável limitar o que eles enxergam.

Os formatos universais atacam os três problemas com duas ideias combinadas. A primeira é o **empacotamento com as dependências**: o aplicativo carrega consigo as bibliotecas de que precisa (ou as obtém de um conjunto padronizado, independente da distribuição), em vez de depender das versões instaladas no sistema. Assim, o mesmo pacote funciona no Debian, no Ubuntu, no Fedora e no openSUSE. A segunda é o **isolamento**, também chamado de *sandbox* (caixa de areia): o aplicativo roda em um ambiente restrito, enxergando apenas a parte do sistema que lhe foi autorizada, por mecanismos de isolamento oferecidos pelo próprio núcleo do Linux [@ward2021].

A figura a seguir mostra, de cima para baixo, como um aplicativo em formato universal se apoia no sistema.

::: figura tipo=camadas | titulo=Camadas de um aplicativo em formato universal isolado
Aplicativo: o programa e as bibliotecas específicas que ele traz consigo
Base compartilhada: conjunto padronizado de bibliotecas, independente da distribuição
Sandbox: barreira que limita arquivos, dispositivos e rede acessíveis ao aplicativo
Serviço do formato: snapd ou Flatpak, que instala, atualiza e aplica as permissões
Sistema hospedeiro: a distribuição, com o núcleo e os pacotes nativos
:::

Essas ideias também têm custo, e convém conhecê-lo desde já: os pacotes são maiores, porque carregam bibliotecas que o sistema já teria; ocupam mais espaço em disco; podem demorar um pouco mais para abrir; e o isolamento, quando mal ajustado, produz situações estranhas, como um programa que não enxerga o *pen drive* ou não segue o tema visual do sistema. Voltaremos a esse balanço depois de conhecer cada formato.

::: saiba Universal não quer dizer único
Apesar do nome, não há um formato universal, e sim três principais, com filosofias diferentes, que convivem e competem. O Snap é desenvolvido pela Canonical e vem integrado ao Ubuntu. O Flatpak é um projeto comunitário, adotado por padrão em distribuições como o Fedora e o Linux Mint. O AppImage é o mais simples dos três e dispensa qualquer serviço instalado. Um mesmo sistema pode usar os três ao mesmo tempo, ao lado do APT, sem conflito entre eles.
:::

## Snap

O **Snap** é o formato criado pela Canonical. Seus três componentes são: os pacotes, chamados *snaps*; o **snapd**, serviço que roda em segundo plano e cuida de instalar, isolar e atualizar os snaps; e a **Snap Store**, a loja central de onde os snaps são baixados [@snap_docs]. O comando de terminal é o `snap`.

No Ubuntu, o snapd vem instalado e alguns aplicativos da instalação padrão já são snaps. O caso mais conhecido é o do navegador Firefox: nas versões recentes do Ubuntu, o comando `sudo apt install firefox` instala um pacote de transição cuja única função é instalar o snap do navegador. É um bom exemplo de como os dois mundos se entrelaçam. No Debian, o snapd não vem instalado, mas está no repositório oficial: `sudo apt install snapd`.

### Comandos essenciais

A lógica dos comandos será familiar. Consultas dispensam `sudo`; instalações e remoções o exigem.

```
$ snap find "editor de imagens"
$ snap info gimp
$ sudo snap install gimp
$ snap list
$ sudo snap refresh
$ sudo snap remove gimp
```

O `snap find` pesquisa na loja; o `snap info` mostra a ficha de um snap, incluindo quem o publica e os canais disponíveis; o `snap install` instala; o `snap list` lista os snaps instalados; o `snap refresh` atualiza todos (ou um só, se você informar o nome); e o `snap remove` desinstala. A figura a seguir mostra uma listagem típica.

::: figura tipo=terminal | titulo=Listagem de snaps instalados em um Ubuntu
maria@notebook:~$ snap list
Nome               Versão        Rev    Rastreando       Editor       Notas
core24             20250910      1151   latest/stable    canonical✓   base
firefox            145.0.2-1     7355   latest/stable    mozilla✓     -
vlc                3.0.21        3777   latest/stable    videolan✓    -
gnome-46-2404      0+git.d9d1a2  145    latest/stable    canonical✓   -
snapd              2.72          25577  latest/stable    canonical✓   snapd
:::

Vale ler as colunas, com versões ilustrativas. **Versão** é a do programa; **Rev** (revisão) é um número sequencial que a loja atribui a cada publicação. **Rastreando** indica o canal que o snap acompanha. **Editor** identifica quem publicou; a marca de verificação ao lado do nome indica uma conta de editor verificada pela loja. Em **Notas**, a palavra `base` identifica os snaps que fornecem o conjunto padronizado de bibliotecas (a "base compartilhada" da figura anterior), e `classic` identificaria snaps sem confinamento, como veremos.

### Canais

Um recurso próprio do Snap são os **canais**, que permitem ao editor publicar versões em diferentes estágios de maturidade e ao usuário escolher qual acompanhar [@snap_docs]. O nome de um canal combina uma trilha (*track*) e um nível de risco: em `latest/stable`, a trilha é `latest` e o risco é `stable`. Os níveis de risco são quatro:

- `stable`: versões prontas para uso geral. É o padrão;
- `candidate`: versões em teste final antes de se tornarem estáveis;
- `beta`: versões com recursos novos, ainda em teste;
- `edge`: a construção mais recente do desenvolvimento, sujeita a defeitos.

Para instalar a partir de um canal específico, ou para mudar o canal de um snap já instalado:

```
$ sudo snap install vlc --channel=latest/beta
$ sudo snap refresh vlc --channel=latest/stable
```

As trilhas permitem que versões principais diferentes de um mesmo programa fiquem disponíveis lado a lado; a saída de `snap info` lista todas as trilhas e canais que o editor mantém. Para o uso cotidiano, fique no canal `stable`.

### Confinamento

O isolamento do Snap chama-se **confinamento** e tem três níveis [@snap_docs]:

- **`strict`** (estrito): o snap roda isolado e só acessa recursos do sistema por meio de *interfaces* autorizadas (rede, áudio, câmera, pasta pessoal, mídias removíveis e assim por diante). É o nível da maioria dos snaps.
- **`classic`** (clássico): o snap roda sem isolamento, com o mesmo acesso de um programa tradicional. É usado por ferramentas que precisam enxergar o sistema inteiro, como editores de código e compiladores. Para instalar um snap clássico, você precisa declarar que sabe disso, com a opção `--classic`.
- **`devmode`**: modo destinado a desenvolvedores, para testar snaps em construção. Não é para uso comum.

```
$ sudo snap install code --classic
$ snap connections firefox
```

O `snap connections` lista as interfaces de um snap e mostra quais estão conectadas, isto é, quais permissões ele tem de fato. Algumas interfaces são conectadas automaticamente; outras, mais sensíveis, exigem conexão manual com `sudo snap connect`.

::: atencao
Um snap instalado com `--classic` não tem isolamento algum: nesse caso, o formato oferece a conveniência de instalação e de atualização, mas nenhuma proteção adicional. Antes de aceitar a opção `--classic`, confira o editor do snap com `snap info` e certifique-se de que é o próprio desenvolvedor do programa ou um editor verificado.
:::

### Atualizações, revisões e dados

Os snaps **atualizam-se sozinhos**. O snapd verifica a loja algumas vezes por dia e aplica as atualizações em segundo plano. Para o usuário comum, isso é uma vantagem de segurança; para quem precisa de previsibilidade, pode ser um incômodo, e por isso existem comandos de controle:

```
$ snap refresh --list
$ snap refresh --time
$ sudo snap refresh --hold=72h firefox
$ sudo snap revert firefox
```

O primeiro mostra as atualizações pendentes; o segundo, quando foi a última verificação e quando será a próxima; o terceiro adia as atualizações de um snap por um período; e o quarto volta para a revisão anterior, que o snapd mantém guardada justamente para isso. Essa capacidade de voltar atrás com um comando é um dos pontos fortes do formato.

Quanto aos arquivos: os snaps são imagens compactadas, somente de leitura, montadas em subdiretórios de `/snap`. Por isso, depois de instalar alguns snaps, a saída de comandos como `df` e `lsblk` passa a mostrar várias linhas com dispositivos de nome `loop`: são as imagens dos snaps, e não há nada de errado com elas. Os dados de cada aplicativo ficam em `~/snap/`, dentro do seu diretório pessoal. Ao remover um snap, o snapd guarda por algum tempo uma cópia dos dados dele, para o caso de arrependimento; a opção `--purge` dispensa essa cópia.

::: exemplo Instalando um aplicativo de mensagens pelo Snap
Maria quer um aplicativo de mensagens que não existe no repositório da distribuição. Ela consulta a loja antes de instalar:

```
$ snap info telegram-desktop | head -3
name:      telegram-desktop
publisher: Telegram FZ-LLC (telegram-desktop✓)
store-url: https://snapcraft.io/telegram-desktop
$ sudo snap install telegram-desktop
telegram-desktop 6.3.4 de Telegram FZ-LLC (telegram-desktop✓) instalado
$ snap connections telegram-desktop | head -5
```

A saída é ilustrativa. O ponto de atenção é a linha do editor: a marca de verificação indica conta verificada, e o nome corresponde ao desenvolvedor do programa. Com o `snap connections`, ela confere a que recursos o aplicativo tem acesso (rede, áudio, câmera) e nota que o acesso a mídias removíveis não vem conectado por padrão.
:::

## Flatpak

O **Flatpak** é o formato universal mantido por uma comunidade independente de qualquer distribuição. Ele foi desenhado especificamente para aplicativos gráficos de *desktop* e parte de três conceitos [@flatpak_docs]:

- os **remotos** (*remotes*), que são os repositórios de onde os aplicativos são baixados. Diferentemente do Snap, que tem uma loja central, o Flatpak permite configurar vários remotos. Na prática, quase todos usam o **Flathub**, o grande repositório comunitário do ecossistema;
- os ***runtimes***, que são os conjuntos padronizados de bibliotecas sobre os quais os aplicativos rodam. Vários aplicativos compartilham o mesmo *runtime*, o que atenua o problema da duplicação;
- a ***sandbox***, em que cada aplicativo roda isolado, com permissões declaradas.

Os aplicativos são identificados por um nome em formato de domínio invertido, como `org.gimp.GIMP` ou `org.inkscape.Inkscape`. O nome é comprido, mas evita ambiguidades.

### Preparando o sistema

No Fedora e no Linux Mint, o Flatpak já vem pronto. No Debian e no Ubuntu, é preciso instalá-lo pelo APT e adicionar o remoto Flathub, seguindo as instruções do site oficial do projeto:

```
$ sudo apt install flatpak
$ flatpak remote-add --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo
$ flatpak remotes
```

Para que os aplicativos do Flathub apareçam na loja gráfica do GNOME, instala-se também o pacote `gnome-software-plugin-flatpak`. Depois de adicionar o remoto, convém encerrar a sessão e entrar de novo, para que os aplicativos instalados apareçam no menu.

### Comandos essenciais

```
$ flatpak search inkscape
$ flatpak install flathub org.inkscape.Inkscape
$ flatpak run org.inkscape.Inkscape
$ flatpak list
$ flatpak update
$ flatpak uninstall org.inkscape.Inkscape
$ flatpak uninstall --unused
```

O `search` pesquisa nos remotos configurados e devolve, entre outras colunas, o identificador do aplicativo. O `install` recebe o nome do remoto e o identificador; na primeira instalação, ele baixa também o *runtime* necessário, que pode ser grande, e as instalações seguintes que usem o mesmo *runtime* são bem menores. O `run` executa o aplicativo pelo terminal (no dia a dia, você o abrirá pelo menu, como qualquer outro). O `list` mostra aplicativos e *runtimes* instalados. O `update` atualiza tudo. O `uninstall` remove um aplicativo, e a variante `--unused` remove os *runtimes* que ficaram sem nenhum aplicativo que os use, papel semelhante ao do `apt autoremove`.

Diferentemente dos snaps, os Flatpaks **não se atualizam sozinhos pelo terminal**: a atualização acontece quando você executa `flatpak update` ou quando a loja gráfica, se integrada, cuida disso. Inclua o comando na rotina semanal da Aula 3.

Uma particularidade útil: o Flatpak permite instalar aplicativos **para todo o sistema** (o padrão, em `/var/lib/flatpak`, que pede autenticação de administrador) ou **apenas para o seu usuário** (com a opção `--user`, em `~/.local/share/flatpak`, sem privilégios). Os dados de cada aplicativo ficam em `~/.var/app/`, em um subdiretório com o identificador do aplicativo.

### Sandbox e permissões

Cada aplicativo Flatpak declara as permissões de que precisa: acesso à rede, ao servidor gráfico, ao áudio, a determinados diretórios, a dispositivos. Antes de instalar, o comando mostra essas permissões; depois de instalado, você pode consultá-las e alterá-las [@flatpak_docs]:

```
$ flatpak info --show-permissions org.inkscape.Inkscape
[Context]
shared=ipc;
sockets=x11;wayland;fallback-x11;
filesystems=host;

$ flatpak override --user --nofilesystem=host org.inkscape.Inkscape
$ flatpak override --user --filesystem=~/Projetos org.inkscape.Inkscape
$ flatpak override --user --show org.inkscape.Inkscape
```

No exemplo, com saída resumida, a linha `filesystems=host;` revela que o aplicativo pede acesso a todos os arquivos do sistema que o usuário pode ler. Os dois comandos `override` seguintes retiram essa permissão e concedem acesso apenas ao diretório `~/Projetos`. O último mostra as alterações em vigor; para desfazê-las, existe `flatpak override --user --reset`.

A lição mais importante aqui é de interpretação: **estar em uma *sandbox* não significa estar isolado de tudo**. O nível de proteção depende das permissões que o aplicativo pede. Um aplicativo com acesso irrestrito ao diretório pessoal e à rede está, na prática, pouco contido. Aplicativos bem adaptados ao modelo pedem poucas permissões fixas e usam os **portais**, um mecanismo pelo qual o aplicativo solicita ao sistema, por exemplo, que abra a janela de seleção de arquivos, e recebe acesso apenas ao arquivo que você escolher.

::: exemplo Avaliando um aplicativo no Flathub antes de instalar
Maria procura um editor de vídeo mais recente que o do repositório estável. Antes de instalar, ela avalia o que encontrou:

```
$ flatpak search kdenlive
Nome      Descrição      ID do aplicativo   Versão   Ramo    Remotos
Kdenlive  Editor de v... org.kde.kdenlive   25.08.3  stable  flathub
$ flatpak remote-info flathub org.kde.kdenlive | head -12
$ flatpak install flathub org.kde.kdenlive
```

A saída é ilustrativa. No site do Flathub, a página do aplicativo informa se o editor é verificado, isto é, se a publicação é feita pelo próprio projeto, e resume as permissões solicitadas em linguagem simples. Como o identificador começa com `org.kde` e a página indica publicação verificada pelo projeto KDE, ela prossegue. Durante a instalação, o Flatpak lista o *runtime* que será baixado e as permissões, e pede confirmação, de modo semelhante à tela do APT.
:::

## AppImage

O **AppImage** leva a ideia de empacotar tudo junto ao extremo da simplicidade: **um arquivo é um programa**. Não há serviço em segundo plano, loja, repositório nem instalação. Você baixa um arquivo com a extensão `.AppImage`, dá a ele permissão de execução e o executa. Para "desinstalar", apaga o arquivo.

```
$ cd ~/Aplicativos
$ chmod +x Programa-2.1-x86_64.AppImage
$ ./Programa-2.1-x86_64.AppImage
```

Os dois comandos usam o que você aprendeu no Módulo 6: `chmod +x` acrescenta a permissão de execução, e o `./` indica que o programa está no diretório atual. Ao ser executado, o arquivo monta internamente uma imagem com o aplicativo e as bibliotecas que ele carrega. Esse mecanismo depende de um componente do sistema chamado FUSE; em algumas distribuições recentes, a biblioteca exigida não vem instalada por padrão, e o programa exibe uma mensagem pedindo a sua instalação. Siga, nesse caso, a orientação do próprio projeto do aplicativo.

O formato é prático para testar um programa sem alterar o sistema, para levar um aplicativo em um *pen drive* e para manter versões diferentes lado a lado. É comum em projetos pequenos e em programas de nicho. Em contrapartida, tudo o que os outros modelos automatizam fica por sua conta:

- **Não há atualização automática.** Cabe a você voltar ao site do projeto e baixar versões novas. Um AppImage esquecido em uma pasta fica desatualizado indefinidamente.
- **Não há verificação automática de origem.** Não existe cadeia de assinaturas equivalente à do APT conferindo o arquivo por você.
- **Não há isolamento por padrão.** O programa roda com as permissões do seu usuário, como qualquer executável.
- **Não há integração automática.** O programa não aparece no menu, a menos que você crie o atalho ou use uma ferramenta auxiliar.

### Como usar com segurança

Um AppImage é, para todos os efeitos, um executável baixado da internet. As recomendações são as mesmas que valem para esse tipo de arquivo em qualquer sistema [@certbr], somadas ao que você já sabe sobre permissões:

1. Baixe **somente do site oficial** do projeto ou da página de lançamentos do repositório oficial de código do projeto, nunca de agregadores de *downloads*.
2. Se o projeto publicar o resumo SHA-256 ou uma assinatura do arquivo, **confira** com `sha256sum`, como você fez no Módulo 6.
3. **Nunca execute um AppImage com `sudo`.** Um aplicativo de usuário não precisa de privilégios de administrador.
4. Mantenha os arquivos em um diretório seu, como `~/Aplicativos`, e anote de onde baixou cada um, para saber onde procurar atualizações.
5. Periodicamente, verifique se há versão nova e apague as antigas.

::: atencao
A facilidade do AppImage é também a sua armadilha: como não há instalação, é fácil acumular executáveis de origem esquecida. Programas que acessam a internet ou abrem arquivos recebidos de terceiros (navegadores, clientes de e-mail, leitores de documentos) não deveriam ser usados por esse caminho por longos períodos, porque dependem inteiramente de você para receber correções de segurança.
:::

## Formatos universais e pacotes nativos: o balanço

Com os três formatos apresentados, podemos compará-los entre si e com os pacotes nativos. A figura a seguir resume as características principais.

::: figura tipo=comparativo | titulo=Comparação entre pacotes nativos e formatos universais
Nativo (.deb) | Integrado ao sistema; Bibliotecas compartilhadas; Versão estável da distribuição; Sem isolamento; Atualiza com apt upgrade
Snap | Loja central da Canonical; Atualização automática; Canais e reversão; Confinamento por interfaces; Padrão no Ubuntu
Flatpak | Remotos, com destaque ao Flathub; Runtimes compartilhados; Permissões ajustáveis; Voltado a aplicativos gráficos; Padrão no Fedora e no Mint
AppImage | Um arquivo executável; Sem instalação nem serviço; Atualização manual; Sem isolamento por padrão; Portátil
:::

O quadro a seguir organiza os mesmos pontos por critério, para consulta rápida.

::: quadro titulo=Critérios de comparação entre os formatos de pacotes
| Critério | Nativo | Snap | Flatpak | AppImage |
|---|---|---|---|---|
| Origem principal | repositório da distribuição | Snap Store | Flathub | site do projeto |
| Atualização | `apt upgrade` | automática | `flatpak update` | manual |
| Isolamento | não | sim, salvo `classic` | sim, conforme permissões | não |
| Espaço em disco | menor | maior | maior | médio |
| Exige root para instalar | sim | sim | não, com `--user` | não |
:::

Algumas conclusões práticas decorrem dessa comparação.

**Para o sistema de base, sempre o nativo.** Núcleo, bibliotecas, ferramentas de linha de comando, serviços e o ambiente gráfico devem vir dos repositórios da distribuição. É o que garante a coerência do conjunto e as correções de segurança coordenadas [@hertzog2022].

**Para aplicativos gráficos de que você precisa em versão recente, os formatos universais com isolamento são uma boa opção.** Eles entregam a versão nova sem tocar nas bibliotecas do sistema, o que é mais seguro do que adicionar repositórios de terceiros ou misturar versões da distribuição, riscos que você estudou na Aula 4.

**O isolamento é um ganho real, mas precisa ser conferido.** Verifique as permissões (`snap connections`, `flatpak info --show-permissions`) em vez de supor.

**A confiança muda de lugar.** No pacote nativo, você confia na distribuição, que compilou e revisou o programa. Nos formatos universais, você confia em quem publicou o pacote na loja, que pode ser o próprio desenvolvedor ou um voluntário. Por isso, as marcas de editor verificado importam.

**Evite duplicar.** Ter o mesmo programa instalado por duas vias (por exemplo, o LibreOffice pelo APT e pelo Flatpak) gera confusão: dois ícones no menu, duas configurações, versões diferentes. Se precisar descobrir qual está sendo executado pelo terminal, o comando `type -a programa`, que você conheceu no Módulo 5, lista todos os executáveis encontrados no `PATH`.

::: saiba A rotina de atualização com vários formatos
Se você usa mais de um formato, a rotina semanal da Aula 3 ganha uma ou duas linhas. Os snaps se atualizam sozinhos, mas você pode forçar a verificação; os Flatpaks precisam do comando próprio, a menos que a loja gráfica cuide deles:

```
$ sudo apt update && sudo apt upgrade
$ sudo snap refresh
$ flatpak update
```

Os arquivos AppImage ficam fora de qualquer comando: verifique-os manualmente na revisão mensal.
:::

## Gerenciadores de pacotes de outras famílias

O APT é o gerenciador da família Debian. As outras grandes famílias de distribuições, que você conheceu no Módulo 2, têm os seus, com formatos de pacote próprios. Não é preciso dominá-los agora; o objetivo é que você os reconheça, saiba traduzir uma tarefa de um para outro e não se sinta perdido diante de um tutorial escrito para outra distribuição.

A observação mais importante vem primeiro: **os conceitos são os mesmos**. Todas essas ferramentas trabalham com pacotes que contêm arquivos, metadados e scripts; todas resolvem dependências; todas baixam de repositórios com índices e assinaturas; todas mantêm um banco de dados local do que está instalado [@nemeth2018]. E a divisão em dois níveis que você aprendeu na Aula 1, com uma ferramenta de baixo nível e outra de alto nível, repete-se quase sempre.

### RPM e DNF: Fedora, RHEL e derivadas

A família Red Hat (Fedora, Red Hat Enterprise Linux, CentOS Stream e as distribuições compatíveis) usa pacotes no formato **RPM**, com arquivos de extensão `.rpm`. O comando `rpm` é a ferramenta de baixo nível, com papel equivalente ao do `dpkg`: instala arquivos locais e consulta o banco de dados. A ferramenta de alto nível é o **DNF**, que cumpre o papel do APT: conhece os repositórios, resolve dependências e baixa os pacotes [@fedora_docs]. Em sistemas mais antigos dessa família, a mesma função era exercida pelo `yum`, e você ainda encontrará tutoriais com esse nome; nas versões atuais, `yum` é apenas um apelido para o `dnf`.

```
$ sudo dnf upgrade
$ dnf search htop
$ dnf info htop
$ sudo dnf install htop
$ sudo dnf remove htop
$ rpm -qa | wc -l
$ rpm -ql htop
$ rpm -qf /usr/bin/htop
```

Duas diferenças de comportamento saltam aos olhos de quem vem do APT. A primeira: no DNF **não há uma etapa separada equivalente ao `apt update`**. Ele verifica por conta própria se os seus índices (chamados de metadados) estão vencidos e os renova antes de agir. Por isso um único `sudo dnf upgrade` faz o trabalho de `apt update` seguido de `apt upgrade`. A segunda: o `dnf remove` já remove, junto com o pacote, as dependências que ficaram sem uso, comportamento que no APT exige o `autoremove`.

Os repositórios são configurados em arquivos com extensão `.repo` no diretório `/etc/yum.repos.d/`, e a consulta ao histórico de operações é feita com `dnf history`, que permite inclusive desfazer uma transação.

### Zypper: openSUSE

O openSUSE e o SUSE Linux Enterprise também usam pacotes RPM, mas com outro gerenciador de alto nível, o **Zypper**. Os comandos têm nomes por extenso e abreviações de duas letras:

```
$ sudo zypper refresh
$ sudo zypper update
$ zypper search htop
$ zypper info htop
$ sudo zypper install htop
$ sudo zypper remove htop
```

O `zypper refresh` equivale ao `apt update`, e o `zypper update`, ao `apt upgrade`. Há ainda o `zypper dup` (de *distribution upgrade*), usado para a atualização entre versões e no dia a dia da edição de lançamento contínuo, com papel comparável ao do `apt full-upgrade`. O openSUSE oferece também uma ferramenta gráfica e de texto de administração, o YaST, que inclui um módulo de gerenciamento de programas.

### Pacman: Arch Linux

O Arch Linux e suas derivadas usam o **Pacman**, que reúne em uma só ferramenta os dois níveis. O Pacman é conhecido pela sintaxe concisa, baseada em letras: uma letra maiúscula indica a operação (`-S` para sincronizar com os repositórios, `-R` para remover, `-Q` para consultar o banco de dados local), e letras minúsculas a modificam.

```
$ sudo pacman -Syu
$ pacman -Ss htop
$ pacman -Si htop
$ sudo pacman -S htop
$ sudo pacman -Rs htop
$ pacman -Q | wc -l
$ pacman -Ql htop
$ pacman -Qo /usr/bin/htop
```

O comando `pacman -Syu` renova os índices (`y`) e atualiza todo o sistema (`u`) de uma vez. Como o Arch é uma distribuição de lançamento contínuo, a orientação da própria distribuição é sempre atualizar o sistema inteiro, e não renovar os índices e instalar um pacote isolado, o que poderia deixar o sistema com versões incompatíveis entre si. É o mesmo princípio que você aprendeu: não misturar estados diferentes do repositório.

### Quadros de equivalência

O quadro a seguir relaciona as tarefas do dia a dia nas quatro ferramentas de alto nível.

::: quadro titulo=Equivalência de comandos entre gerenciadores de alto nível
| Tarefa | APT | DNF | Zypper | Pacman |
|---|---|---|---|---|
| Renovar índices | `apt update` | automático | `zypper refresh` | incluso em `-Syu` |
| Atualizar o sistema | `apt upgrade` | `dnf upgrade` | `zypper update` | `pacman -Syu` |
| Instalar | `apt install X` | `dnf install X` | `zypper install X` | `pacman -S X` |
| Remover | `apt remove X` | `dnf remove X` | `zypper remove X` | `pacman -R X` |
| Pesquisar | `apt search X` | `dnf search X` | `zypper search X` | `pacman -Ss X` |
| Ver a ficha | `apt show X` | `dnf info X` | `zypper info X` | `pacman -Si X` |
:::

E o quadro seguinte faz o mesmo para as consultas ao banco de dados local, que você aprendeu com o `dpkg` na Aula 2.

::: quadro titulo=Equivalência de consultas ao banco de dados local
| Pergunta | Debian e Ubuntu | Fedora e openSUSE | Arch |
|---|---|---|---|
| O que está instalado? | `dpkg -l` | `rpm -qa` | `pacman -Q` |
| Que arquivos o pacote instalou? | `dpkg -L X` | `rpm -ql X` | `pacman -Ql X` |
| De que pacote é este arquivo? | `dpkg -S ARQ` | `rpm -qf ARQ` | `pacman -Qo ARQ` |
| Qual é a ficha do pacote instalado? | `dpkg -s X` | `rpm -qi X` | `pacman -Qi X` |
:::

Uma ressalva sobre os quadros: os **nomes dos pacotes** nem sempre coincidem entre as famílias. O pacote de desenvolvimento de uma biblioteca, por exemplo, costuma ter o sufixo `-dev` no Debian e `-devel` no Fedora. Ao adaptar um tutorial, traduza o comando e confirme o nome do pacote com a pesquisa da sua distribuição.

::: atencao
Não tente instalar pacotes `.rpm` em um sistema Debian ou Ubuntu, nem `.deb` em um Fedora. Existem ferramentas de conversão entre formatos, mas o resultado raramente funciona bem, porque o problema não é o formato do arquivo, e sim as bibliotecas e as convenções de cada distribuição. Se o fabricante só oferece o formato de outra família, procure o programa em Snap, em Flatpak ou em AppImage, que existem justamente para atravessar essa fronteira.
:::

## Fora do sistema de pacotes: código-fonte, pip e npm

Há dois caminhos de instalação que passam completamente por fora dos gerenciadores de pacotes do sistema. Você vai encontrá-los em tutoriais, e precisa saber o que são, sobretudo para não deixar que eles bagunçem o que o APT administra.

### Compilar a partir do código-fonte

Todo software livre pode ser obtido na forma de código-fonte e transformado em programa executável na sua própria máquina, processo chamado de compilação. Durante muito tempo, esse foi o modo normal de instalar programas em sistemas Unix, e o roteiro clássico ficou conhecido por três comandos [@shotts2019]:

```
$ tar -xf programa-1.0.tar.xz
$ cd programa-1.0
$ ./configure
$ make
$ sudo make install
```

O script `configure` examina o sistema e verifica se as ferramentas e bibliotecas necessárias estão presentes; o `make` compila o código, seguindo as instruções de um arquivo chamado `Makefile`; e o `make install` copia o resultado para os diretórios do sistema, normalmente sob `/usr/local`, a área que o padrão de hierarquia de diretórios reserva para programas instalados localmente pelo administrador, fora do controle do gerenciador de pacotes [@fhs2015]. Projetos atuais usam também outros sistemas de construção, mas a ideia é a mesma. Para compilar no Debian e no Ubuntu, é preciso instalar o compilador e as ferramentas básicas, reunidos no metapacote `build-essential`, além dos pacotes `-dev` das bibliotecas que o programa usa.

Por que você, como iniciante, deve evitar esse caminho? Compare com tudo o que aprendeu neste módulo:

- **Ninguém registra o que foi instalado.** O `dpkg -L` e o `dpkg -S` não sabem nada sobre arquivos copiados pelo `make install`. Remover o programa depende de o projeto oferecer um `make uninstall` e de você ter guardado o diretório de compilação.
- **Ninguém atualiza.** Quando sair uma correção de segurança, caberá a você saber disso, baixar o novo código e repetir todo o processo.
- **As dependências são por sua conta.** O `configure` avisa o que falta, uma biblioteca de cada vez, e você procura o pacote `-dev` correspondente. É o "inferno das dependências" da Aula 1, vivido manualmente.
- **Há risco de conflito.** Um programa compilado e instalado nos diretórios do sistema pode sobrepor-se a arquivos de pacotes ou ser encontrado antes deles no `PATH`, provocando comportamentos difíceis de diagnosticar.

Compilar continua sendo uma habilidade valiosa, indispensável para quem desenvolve software ou precisa de um programa que não existe empacotado em lugar nenhum. Quando esse dia chegar, duas precauções reduzem os riscos: instalar em um prefixo separado, dentro do seu diretório pessoal (por exemplo, com `./configure --prefix=$HOME/.local`), o que dispensa o `sudo` e mantém o sistema intacto; e anotar o que foi instalado e onde.

### pip e npm: gerenciadores de linguagens

Várias linguagens de programação têm o seu próprio gerenciador de pacotes, voltado às bibliotecas da linguagem. Os dois mais conhecidos são o **`pip`**, do Python, e o **`npm`**, do ecossistema JavaScript. Eles são ferramentas legítimas e necessárias para quem programa. O problema surge quando são usados com `sudo` para instalar bibliotecas nos diretórios do sistema.

A razão é simples de entender com o que você já sabe. Muitos programas da própria distribuição são escritos em Python e dependem de bibliotecas Python instaladas pelo APT, em versões testadas em conjunto. Se você executa `sudo pip install` de uma biblioteca, o `pip` grava nos diretórios do sistema uma versão diferente daquela que o APT instalou, sem que o banco de dados do `dpkg` saiba de nada. Dois gerenciadores passam a escrever no mesmo lugar sem se conhecer. O resultado clássico é uma ferramenta do sistema que para de funcionar depois de uma instalação aparentemente inofensiva.

Para impedir esse tipo de acidente, as versões atuais do Debian e do Ubuntu marcam o Python do sistema como "gerenciado externamente". Ao tentar instalar uma biblioteca com o `pip` fora de um ambiente isolado, você recebe uma mensagem de erro com a expressão `externally-managed-environment` e a explicação das alternativas. A mensagem não é um defeito: é uma proteção. E, como toda proteção, tem uma opção para ser desligada, que você não deve usar em uma máquina da qual depende.

As alternativas corretas, em ordem de preferência:

1. **Procurar a biblioteca no APT.** As bibliotecas Python empacotadas pela distribuição têm o prefixo `python3-`. Por exemplo: `sudo apt install python3-requests`.
2. **Usar um ambiente virtual** para os seus projetos. É um diretório isolado, dentro da sua pasta pessoal, com uma instalação própria de bibliotecas, que não interfere no sistema e não exige `sudo`.
3. **Usar o `pipx`** (disponível no repositório, `sudo apt install pipx`) para instalar aplicativos de linha de comando escritos em Python. Ele cria automaticamente um ambiente isolado para cada aplicativo.

::: exemplo Instalando uma biblioteca Python sem tocar no sistema
Maria está começando a estudar programação e precisa da biblioteca `pandas` para um exercício de análise de dados. Em vez de forçar a instalação no sistema, ela cria um ambiente virtual para o projeto:

```
$ sudo apt install python3-venv
$ mkdir -p ~/projetos/analise && cd ~/projetos/analise
$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv) $ pip install pandas
(.venv) $ python3 -c "import pandas; print(pandas.__version__)"
(.venv) $ deactivate
```

O comando `python3 -m venv .venv` cria o ambiente no diretório oculto `.venv`. O `source .venv/bin/activate` o ativa: o *prompt* passa a mostrar o nome do ambiente, e o `pip` e o `python3` usados passam a ser os de dentro dele. Tudo o que for instalado fica restrito a esse diretório. Para descartar o ambiente, basta apagar o diretório `.venv`. Nenhum arquivo do sistema foi alterado, e nenhum `sudo` foi usado com o `pip`.
:::

Com o `npm`, a lógica é a mesma. As bibliotecas de um projeto são instaladas dentro do diretório do projeto, sem `sudo`, e é esse o uso normal da ferramenta. O que se deve evitar é o `sudo npm install -g`, que instala pacotes globalmente em diretórios do sistema. Quando um tutorial pedir isso, verifique se a ferramenta desejada existe no repositório da distribuição ou configure o `npm` para instalar pacotes globais em um diretório do seu usuário, conforme a documentação oficial da ferramenta.

A regra geral, que vale para qualquer gerenciador de linguagem: **o que está em `/usr` pertence ao gerenciador de pacotes do sistema; os gerenciadores de linguagens trabalham no seu diretório pessoal, sem `sudo`**.

A figura a seguir situa, na árvore de diretórios, onde cada mecanismo estudado neste módulo guarda os programas que instala.

::: figura tipo=arvore | titulo=Onde cada mecanismo instala programas
/
  usr  # pacotes nativos, pelo APT e dpkg
    local  # programas compilados pelo administrador
  snap  # imagens dos snaps
  var
    lib
      flatpak  # Flatpaks instalados para todo o sistema
  opt  # programas de terceiros autocontidos
  home
    maria
      snap  # dados dos snaps do usuário
      .var  # dados dos Flatpaks do usuário
      .local  # Flatpaks do usuário, pip e pipx
      Aplicativos  # arquivos AppImage
:::

## Como escolher a origem de um programa

Chegamos à pergunta que organiza todo o módulo. Você precisa de um programa. Há vários caminhos possíveis. Qual escolher?

Não existe uma resposta única, mas existe uma ordem de preferência razoável, que privilegia a segurança, a facilidade de atualização e a integridade do sistema. A figura a seguir a apresenta.

::: figura tipo=fluxo | titulo=Ordem de preferência para obter um programa
Repositório oficial: pacote nativo da distribuição, instalado com apt
Backports ou canal oficial: versão mais nova mantida pela própria distribuição
Snap ou Flatpak verificado: publicado pelo desenvolvedor, com isolamento
Repositório do fabricante: adicionado com chave própria e signed-by
Arquivo .deb do site oficial: instalado com apt install e acompanhado à mão
AppImage do site oficial: executável avulso, conferido e atualizado à mão
Código-fonte: compilado em prefixo próprio, como último recurso
:::

A ordem pode variar conforme o caso. Para um aplicativo gráfico proprietário, por exemplo, um Flatpak ou um Snap bem confinado pode ser preferível ao repositório do fabricante, porque limita o que o programa enxerga. Para uma ferramenta de linha de comando que precisa acessar o sistema todo, o repositório do fabricante pode ser mais adequado do que um pacote isolado. O que não varia são as perguntas que você deve fazer diante de qualquer opção:

1. **Quem publica?** A distribuição, o próprio desenvolvedor, um editor verificado, um voluntário desconhecido?
2. **Como a autenticidade é verificada?** Há assinatura conferida automaticamente, ou depende de eu comparar um resumo?
3. **Como chegam as atualizações?** Junto com o sistema, automaticamente, por um comando, ou só se eu lembrar de procurar?
4. **O que o programa pode acessar?** Tudo o que o meu usuário acessa, ou apenas o que as permissões autorizam?
5. **Como eu removo?** Um comando desfaz tudo, ou ficam arquivos espalhados sem registro?
6. **Isso altera o sistema de base?** Substitui bibliotecas da distribuição, adiciona repositórios, grava em `/usr` por fora do APT?

Um caminho que responde mal a várias dessas perguntas pode até ser usado, mas com consciência do risco e, de preferência, com registro por escrito.

E há os caminhos que devem ser recusados sempre: sites de *downloads* que redistribuem programas de terceiros; instruções que mandam desligar verificações de assinatura; comandos que baixam um script e o executam como root sem que você possa lê-lo; pacotes feitos para outra distribuição ou outra versão; e qualquer coisa que peça `sudo` sem que você entenda por quê. As recomendações de segurança para usuários de internet convergem nesse ponto: programas devem vir de fontes confiáveis, e o privilégio de administrador deve ser usado apenas quando necessário [@certbr].

::: tabela titulo=Onde procurar e como conferir cada origem
| Origem | Como procurar | Como conferir a procedência |
|---|---|---|
| Repositório oficial | `apt search`, `apt show` | campo `APT-Sources` e `apt policy` |
| Snap Store | `snap find`, `snap info` | editor verificado em `snap info` |
| Flathub | `flatpak search` | publicação verificada e permissões |
| Repositório do fabricante | site oficial do programa | impressão digital da chave |
| Arquivo avulso | site oficial do programa | resumo SHA-256 publicado |
:::

Com este roteiro, você encerra o módulo com algo mais útil do que uma lista de comandos: um critério. Os comandos mudam, novas ferramentas surgem, formatos entram e saem de moda. O hábito de perguntar de onde vem um programa, quem responde por ele e como ele será atualizado e removido continuará valendo. No Módulo 8, esse cuidado será retomado como parte da segurança e da manutenção do sistema.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** instalar e gerenciar aplicativos em formatos universais, inspecionar permissões e produzir um guia pessoal de equivalência de comandos. Tempo estimado: 1 hora e 30 minutos. Use a máquina virtual e registre tudo em `~/curso/mod7/aula5.txt`. Os passos consomem alguns gigabytes de disco; confira antes o espaço livre com `df -h /`.

1. Verifique quais mecanismos já existem na sua máquina: `snap --version`, `flatpak --version`. Anote quais estão instalados. Se algum comando não for encontrado, é sinal de que o mecanismo não está presente.
2. Se o Flatpak não estiver instalado, instale-o com `sudo apt install flatpak` e adicione o remoto Flathub com o comando apresentado na aula. Confirme com `flatpak remotes`.
3. Pesquise um aplicativo simples: `flatpak search calculator`. Escolha um resultado cujo identificador comece com `org.gnome` ou `org.kde` e anote o identificador completo.
4. Antes de instalar, consulte as informações do aplicativo com `flatpak remote-info flathub IDENTIFICADOR`. Anote o *runtime* exigido e o tamanho do *download*.
5. Instale para o seu usuário, sem privilégios de administrador: `flatpak install --user flathub IDENTIFICADOR`. Leia a lista do que será baixado (aplicativo e *runtime*) e as permissões antes de confirmar.
6. Execute o aplicativo com `flatpak run IDENTIFICADOR` e feche-o. Em seguida, liste o que foi instalado com `flatpak list --user` e identifique, na listagem, o aplicativo e os *runtimes*.
7. Inspecione as permissões com `flatpak info --show-permissions IDENTIFICADOR`. Anote se o aplicativo tem acesso à rede e a algum diretório. Verifique onde ficaram os dados com `ls ~/.var/app/`.
8. Meça o espaço ocupado: `du -sh ~/.local/share/flatpak`. Compare com o tamanho que o pacote nativo equivalente ocuparia (consulte `apt show gnome-calculator` e veja o campo `Installed-Size`). O que explica a diferença?
9. Se o snapd estiver disponível (no Debian, instale com `sudo apt install snapd`; no Ubuntu, já está presente), execute `snap list` e identifique os snaps de base. Depois, pesquise e instale um snap pequeno: `snap info hello-world` e `sudo snap install hello-world`. Execute `hello-world`. No Debian, se o comando não for encontrado logo após a instalação do snapd, encerre a sessão e entre novamente.
10. Consulte os canais disponíveis na saída de `snap info hello-world` e as interfaces com `snap connections hello-world`. Execute `snap refresh --time` e anote quando será a próxima verificação automática.
11. Observe o efeito dos snaps na listagem de dispositivos: `lsblk | grep loop` e `df -h | grep snap`. Explique, no registro, por que essas linhas aparecem.
12. Faça a limpeza: `sudo snap remove hello-world`, `flatpak uninstall --user IDENTIFICADOR` e `flatpak uninstall --user --unused`. Confirme com `snap list` e `flatpak list --user`.
13. Teste a proteção do Python do sistema, sem `sudo`: execute `pip install requests` (se o comando `pip` não existir, use `python3 -m pip install requests`; se o módulo também não existir, apenas registre isso). Copie a primeira linha da mensagem de erro. Em seguida, crie um ambiente virtual em `~/curso/mod7/teste-venv`, ative-o, instale a biblioteca dentro dele, desative-o e apague o diretório, seguindo o exemplo da aula.
14. Monte, no arquivo de registro, o seu guia de equivalência: uma lista com dez tarefas que você aprendeu neste módulo (atualizar índices, atualizar o sistema, pesquisar, ver a ficha, instalar, remover, listar instalados, listar arquivos de um pacote, descobrir o dono de um arquivo e limpar dependências) e, para cada uma, o comando no APT ou no `dpkg` e o equivalente no DNF ou no `rpm`.
15. Para encerrar, escolha três programas que você gostaria de ter (um de escritório, um de multimídia e um de sua área de interesse). Para cada um, pesquise em que origens ele está disponível (`apt search`, `snap find`, `flatpak search`) e registre qual você escolheria, justificando com as seis perguntas da última seção.

### Exercícios de fixação

**Questão 1.** Cite dois problemas do modelo de pacotes nativos que motivaram a criação dos formatos universais e explique como as ideias de empacotamento com dependências e de isolamento respondem a eles.

**Questão 2.** No Snap, o que é um canal e qual é o nível de risco indicado para o uso cotidiano?
a) É um repositório de terceiros; o nível indicado é `edge`.
b) É uma trilha de publicação com nível de maturidade; o nível indicado é `stable`.
c) É o nome do editor do snap; o nível indicado é `beta`.
d) É uma interface de acesso à rede; o nível indicado é `classic`.
e) É uma cópia de segurança dos dados; o nível indicado é `candidate`.

**Questão 3.** O que significa instalar um snap com a opção `--classic`, e que verificação você deve fazer antes de aceitar essa condição?

**Questão 4.** Explique o papel dos *runtimes* no Flatpak e o que faz o comando `flatpak uninstall --unused`.

**Questão 5.** Um colega baixou um arquivo `.AppImage` de um site de *downloads* e vai executá-lo com `sudo` "para garantir que funcione". Aponte os dois erros e descreva o procedimento correto.

**Questão 6.** Qual comando do DNF realiza, em uma única etapa, o trabalho equivalente a `sudo apt update && sudo apt upgrade`?
a) `sudo dnf refresh`
b) `sudo dnf install --all`
c) `sudo dnf upgrade`
d) `sudo rpm -qa`
e) `sudo dnf history`

**Questão 7.** Por que não se deve executar `sudo pip install` no Debian e no Ubuntu? Cite duas alternativas adequadas.

**Questão 8.** Coloque em ordem de preferência, justificando brevemente, as seguintes origens para um editor de imagens: (I) AppImage do site oficial; (II) repositório oficial da distribuição; (III) Flatpak verificado no Flathub; (IV) código-fonte compilado.

### Pesquisa complementar orientada

1. Na documentação oficial do Snap (snapcraft.io/docs), leia as páginas sobre canais e sobre confinamento. Produza um glossário com os termos trilha, risco, revisão, interface, confinamento estrito e confinamento clássico, com definições redigidas por você.
2. Na documentação oficial do Flatpak (docs.flatpak.org), leia a parte que trata das permissões da *sandbox* e dos portais. Escolha um aplicativo que você usaria, consulte a página dele no Flathub e escreva um parágrafo avaliando se as permissões solicitadas são coerentes com a função do programa.
3. Na documentação do Fedora (docs.fedoraproject.org), localize o guia de uso do DNF. Amplie o seu quadro de equivalência com mais cinco tarefas, entre elas a consulta ao histórico de transações e a listagem dos repositórios habilitados.

## Resumo da aula

Você conheceu os caminhos de instalação que existem ao lado do APT. Os formatos universais nasceram para resolver três limitações do modelo nativo: o trabalho de empacotar para cada distribuição, o congelamento de versões nas distribuições estáveis e a falta de isolamento dos aplicativos. Eles respondem com duas ideias: carregar as dependências junto com o programa e executá-lo em uma *sandbox*.

O Snap, da Canonical, tem loja central, canais de publicação, atualização automática, reversão de versões e confinamento por interfaces. O Flatpak, comunitário, trabalha com remotos (com destaque para o Flathub), *runtimes* compartilhados e permissões que o usuário pode consultar e ajustar. O AppImage reduz tudo a um arquivo executável, sem instalação, sem atualização automática e sem isolamento. Cada um tem o seu lugar, e nenhum substitui os pacotes nativos para o sistema de base.

Nas outras famílias de distribuições, os conceitos se repetem com outros comandos: `rpm` e DNF na família Red Hat, Zypper no openSUSE, Pacman no Arch. Fora do sistema de pacotes, a compilação a partir do código-fonte e os gerenciadores de linguagens, como `pip` e `npm`, exigem o cuidado de não gravar nos diretórios que o APT administra. Por fim, você organizou uma ordem de preferência e um conjunto de perguntas para decidir de onde obter cada programa.

Pontos-chave:

- Formatos universais empacotam dependências e, no caso de Snap e Flatpak, isolam o aplicativo; custam mais espaço em disco.
- Snap: `snap find`, `install`, `list`, `refresh`, `remove`; canais (`stable` no dia a dia); confinamento `strict` ou `classic`.
- Flatpak: remoto Flathub, `flatpak install`, `run`, `update`, `uninstall --unused`; confira as permissões com `flatpak info --show-permissions`.
- AppImage: um arquivo executável; baixe do site oficial, confira o resumo, nunca use `sudo` e atualize à mão.
- Sistema de base sempre por pacotes nativos; aplicativos em versão recente podem vir de formato universal verificado.
- DNF, Zypper e Pacman fazem o trabalho do APT em outras famílias; `rpm` corresponde ao `dpkg`.
- Não use `sudo pip install` nem `sudo npm install -g`; prefira o pacote da distribuição, ambientes virtuais ou o `pipx`.
- Antes de instalar, pergunte: quem publica, como é verificado, como atualiza, o que acessa, como se remove e se altera o sistema de base.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de organizações são inventados.*

**Contexto.** O Coletivo Trama Digital é uma organização da sociedade civil de Curitiba, no Paraná, que oferece oficinas gratuitas de edição de vídeo e de introdução à programação para jovens de escolas públicas. O laboratório tem dez computadores com Debian estável, instalados por voluntários. A coordenadora pedagógica é Heloísa Kowalski; o educador Maurício Antunes ministra as oficinas de programação, e a educadora Dandara Ribas, as de vídeo.

**Problema.** No início do semestre, surgiram duas demandas ao mesmo tempo. Dandara precisava de uma versão recente do editor de vídeo, porque o material didático que ela havia preparado usava recursos ausentes da versão do repositório estável. Maurício precisava de algumas bibliotecas Python para as aulas de análise de dados. Cada um resolveu por conta própria, na véspera da primeira aula.

Dandara encontrou um tutorial que mandava trocar o codinome da versão estável pelo da versão de testes nos arquivos de fontes, "só para instalar o editor". Fez isso em duas máquinas: o editor foi instalado, mas com ele vieram centenas de pacotes atualizados, e uma das máquinas deixou de iniciar o ambiente gráfico. Maurício, diante da mensagem de ambiente gerenciado externamente, encontrou em um fórum a opção que desliga a proteção e a usou com `sudo pip install` em todas as máquinas. As bibliotecas foram instaladas; dois dias depois, uma ferramenta de configuração do sistema, escrita em Python, passou a fechar com erro ao ser aberta.

**Análise.** Heloísa pediu ajuda a Samuel Okamoto, voluntário que trabalha como administrador de sistemas. Ele reuniu os dois educadores e, antes de consertar, explicou o que havia acontecido em cada caso, usando a mesma pergunta: quem administra aquele pedaço do sistema?

No caso do editor de vídeo, a troca do codinome fez o APT enxergar a versão de testes inteira como candidata. O editor exigia bibliotecas mais novas, que exigiam outras, e o sistema ficou com pacotes de duas versões da distribuição misturados. Samuel restaurou as duas máquinas a partir da imagem padrão do laboratório, que os voluntários felizmente mantinham, e mostrou o caminho que resolvia a demanda sem tocar no sistema de base: o editor estava disponível no Flathub, com publicação verificada pelo próprio projeto, em versão atual. Instalaram o Flatpak nas dez máquinas, adicionaram o remoto e instalaram o editor. Com `flatpak info --show-permissions`, Dandara conferiu que o aplicativo tinha acesso aos diretórios de vídeos dos alunos, como era necessário.

No caso das bibliotecas, Samuel mostrou, com `dpkg -S`, que os arquivos sobrepostos pelo `pip` pertenciam a pacotes do sistema: dois gerenciadores haviam gravado no mesmo lugar. A correção foi desinstalar pelo `pip` o que havia sido forçado e reinstalar, com `sudo apt reinstall`, os pacotes Python afetados. Para as aulas, três das bibliotecas existiam no repositório com o prefixo `python3-` e foram instaladas pelo APT. Para as demais, Maurício passou a iniciar cada turma criando um ambiente virtual no diretório pessoal do aluno, o que acabou virando conteúdo da oficina: os jovens aprenderam, desde a primeira aula, a isolar as dependências de um projeto.

**Desfecho.** O coletivo escreveu uma página de orientações para os educadores, com a ordem de preferência para obter programas e uma regra em destaque: nenhuma alteração nos arquivos de fontes do APT e nenhum `sudo` com gerenciadores de linguagens sem conversa prévia com os voluntários de suporte. A atualização semanal do laboratório passou a incluir o comando `flatpak update`.

**Questões para reflexão**

1. O que os dois incidentes têm em comum, apesar de envolverem ferramentas diferentes? Que princípio estudado neste módulo foi violado em ambos?
2. Por que instalar o editor de vídeo pelo Flatpak resolveu a necessidade de Dandara sem os efeitos colaterais da troca de codinome?
3. A mensagem de ambiente gerenciado externamente foi tratada por Maurício como um obstáculo. Como ela deveria ter sido interpretada?
4. A existência de uma imagem padrão do laboratório foi decisiva para a recuperação. Que práticas de *backup* e de documentação, vistas neste curso, você recomendaria a uma organização como essa?
5. Redija, em até cinco itens, a página de orientações que o coletivo poderia entregar a um educador recém-chegado.
