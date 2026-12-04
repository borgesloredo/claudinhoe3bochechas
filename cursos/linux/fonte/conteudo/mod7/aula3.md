# Atualizando o sistema com o APT

## Objetivos de aprendizagem

- Justificar a importância de manter o sistema atualizado, distinguindo os tipos de atualização.
- Atualizar todos os pacotes instalados com a sequência `apt update` e `apt upgrade`.
- Explicar a diferença entre `apt upgrade` e `apt full-upgrade` e decidir quando usar cada um.
- Segurar e liberar pacotes com `apt-mark hold` e `apt-mark unhold`.
- Verificar e ajustar as atualizações automáticas de segurança com o `unattended-upgrades`.
- Reconhecer quando é preciso reiniciar, liberar espaço com os comandos de limpeza e planejar a atualização entre versões da distribuição.

## Introdução

Na aula passada você aprendeu a colocar e a tirar programas do sistema. Hoje o assunto é o que acontece entre esses dois momentos: enquanto um programa está instalado, ele precisa ser mantido. Falhas são descobertas, correções são publicadas, e um sistema que não as recebe vai ficando, dia após dia, mais exposto e menos confiável.

Muita gente carrega do Windows uma relação de desconfiança com as atualizações: elas aparecem na hora errada, demoram, reiniciam a máquina sem pedir licença. No Linux, a experiência costuma ser diferente, por três motivos que você já tem condições de entender. Primeiro, como tudo vem dos repositórios, um único comando atualiza o sistema inteiro, do núcleo aos aplicativos. Segundo, é você quem decide quando atualizar e quando reiniciar. Terceiro, nas distribuições estáveis, as atualizações são conservadoras: corrigem defeitos sem mudar o comportamento dos programas.

Essa liberdade tem um preço: a responsabilidade passa a ser sua. Um sistema que deixa você escolher o momento de atualizar também deixa você nunca atualizar. O objetivo desta aula é transformar a atualização em rotina, algo tão automático quanto trancar a porta ao sair de casa, e dar a você critério para as decisões que aparecem pelo caminho: aceitar ou não a remoção de um pacote, manter ou substituir um arquivo de configuração, reiniciar agora ou depois, mudar ou não para a versão seguinte da distribuição.

Como sempre, acompanhe com o terminal aberto. Se a sua máquina virtual foi instalada há algumas semanas, melhor ainda: haverá atualizações pendentes de verdade para você praticar.

## Por que atualizar e o que muda em cada tipo de atualização

Todo programa tem defeitos. Alguns apenas incomodam: um botão que não responde, um arquivo que não abre. Outros são **vulnerabilidades**, isto é, falhas que permitem a alguém mal-intencionado fazer o que não deveria, como ler dados alheios, executar comandos na sua máquina ou obter privilégios de administrador. Quando uma vulnerabilidade se torna pública, começa uma corrida: os desenvolvedores publicam a correção, e os atacantes passam a procurar máquinas que ainda não a instalaram. A cartilha do CERT.br coloca a atualização de sistemas e programas entre os cuidados básicos de segurança justamente por isso: a maior parte dos ataques explora falhas para as quais já existe correção [@certbr].

No Linux, as correções chegam pelo mesmo canal dos programas: os repositórios. As equipes de segurança das distribuições acompanham as falhas divulgadas, preparam pacotes corrigidos e os publicam, acompanhados de avisos públicos. O Debian chama esses avisos de DSA (*Debian Security Advisory*), e o Ubuntu, de USN (*Ubuntu Security Notice*). Como administrador, você não precisa caçar correções programa por programa; basta manter o sistema em dia.

Há, além da segurança, o ganho de estabilidade. Correções de falhas que causavam travamentos, perda de dados ou incompatibilidade com equipamentos novos também chegam pelas atualizações.

### Três coisas diferentes que se chamam "atualização"

A palavra "atualizar" é usada para situações bem distintas, e separá-las evita tanto o medo exagerado quanto a imprudência. A figura a seguir organiza os três tipos, do mais frequente e seguro ao mais raro e trabalhoso.

::: figura tipo=camadas | titulo=Tipos de atualização em uma distribuição estável
Atualizações de segurança: correções urgentes de vulnerabilidades, publicadas a qualquer momento, sem mudar funções
Atualizações da versão estável: correções de defeitos importantes, publicadas de tempos em tempos
Atualização entre versões da distribuição: troca do sistema inteiro pela versão seguinte, feita com planejamento
:::

As **atualizações de segurança** vêm de uma suíte própria (com o sufixo `-security`, que você identificou nos arquivos de fontes na Aula 1). São pequenas, frequentes e devem ser instaladas o quanto antes.

As **atualizações da versão estável** vêm da suíte com sufixo `-updates` e, no Debian, também das revisões periódicas da versão estável, chamadas de *point releases*, que reúnem as correções acumuladas [@debian_releases]. Corrigem defeitos relevantes que não são de segurança.

Nos dois casos, vale um princípio das distribuições estáveis que surpreende quem chega: **a versão do programa não muda**. Se o Debian estável foi lançado com a versão 2.4 de determinado servidor, ele continuará na 2.4 durante toda a vida daquela versão da distribuição. Quando sai uma correção de segurança na versão 2.6 do programa original, a equipe da distribuição adapta a correção para a 2.4 e publica um pacote com o mesmo número de versão do programa e um novo número de revisão [@hertzog2022]. É por isso que atualizar um sistema estável é tão seguro: os arquivos de configuração continuam válidos, os documentos continuam abrindo, os hábitos continuam servindo.

O terceiro tipo, a **atualização entre versões da distribuição**, é outro assunto. Passar do Debian 12 para o 13, ou de uma versão LTS do Ubuntu para a seguinte, troca praticamente todos os pacotes por versões novas, com mudanças de comportamento. É uma operação que se faz a cada dois ou mais anos, com planejamento e cópia de segurança. Trataremos dela ao final da aula.

::: saiba Distribuições de lançamento contínuo
Nem toda distribuição segue esse modelo. Nas chamadas distribuições *rolling release* (de lançamento contínuo), como o Arch Linux e o openSUSE Tumbleweed, não existem versões estanques: os programas recebem versões novas o tempo todo, e cada atualização pode trazer mudanças de comportamento. O ramo de testes do Debian (*testing*) funciona de modo parecido. São boas escolhas para quem quer novidades e aceita mais manutenção. Você comparou esses modelos no Módulo 2, ao estudar como escolher uma distribuição.
:::

## A dupla inseparável: apt update e apt upgrade

A atualização de rotina tem dois passos, sempre nesta ordem:

```
$ sudo apt update
$ sudo apt upgrade
```

O primeiro, como você viu na Aula 2, renova os índices: o APT fica sabendo quais versões existem nos repositórios. O segundo compara as versões instaladas com as disponíveis e instala as mais novas. Executar `apt upgrade` sem o `update` antes é como conferir se chegou correspondência olhando para a caixa de correio de ontem: o APT concluirá que não há nada a fazer, porque a sua lista está velha.

### Vendo o que há para atualizar

Depois do `update`, a última linha da saída informa quantos pacotes podem ser atualizados. Para ver quais são, antes de instalar qualquer coisa, use o comando que ela mesma sugere. A figura a seguir mostra uma saída típica.

::: figura tipo=terminal | titulo=Listando os pacotes com atualização disponível
maria@notebook:~$ sudo apt update
Atingido:1 http://deb.debian.org/debian trixie InRelease
Obter:2 http://security.debian.org/debian-security trixie-security InRelease
Baixados 145 kB em 1s (131 kB/s)
5 pacotes podem ser atualizados. Execute 'apt list --upgradable' para vê-los.
maria@notebook:~$ apt list --upgradable
curl/stable-security 8.14.1-2+deb13u2 amd64 [atualizável de: 8.14.1-2]
firefox-esr/stable-security 140.6.0esr-1 amd64 [atualizável de: 140.5.0esr-1]
libcurl4t64/stable-security 8.14.1-2+deb13u2 amd64 [atualizável de: 8.14.1-2]
openssl/stable-security 3.5.4-1~deb13u1 amd64 [atualizável de: 3.5.1-1]
tzdata/stable-updates 2025b-4+deb13u1 all [atualizável de: 2025b-4]
:::

Cada linha mostra o nome do pacote, a suíte de onde vem a versão nova, a versão nova, a arquitetura e, entre colchetes, a versão instalada. As versões da figura são ilustrativas. Repare na origem: quatro pacotes vêm da suíte de segurança e um da suíte de atualizações. Em uma distribuição estável, é exatamente isso que se espera ver.

### Executando o upgrade

```
$ sudo apt upgrade
Lendo listas de pacotes... Pronto
Construindo árvore de dependências... Pronto
Lendo informação de estado... Pronto
Calculando atualização... Pronto
Os pacotes a seguir serão atualizados:
  curl firefox-esr libcurl4t64 openssl tzdata
5 pacotes atualizados, 0 pacotes novos instalados, 0 a serem removidos
 e 0 não atualizados.
É preciso baixar 76,4 MB de arquivos.
Depois desta operação, 512 kB adicionais de espaço em disco serão usados.
Você quer continuar? [S/n]
```

A tela de confirmação é a mesma que você aprendeu a ler na Aula 2, e a leitura segue o mesmo roteiro. Em uma atualização de rotina, o normal é ver pacotes atualizados, nenhum removido e, eventualmente, algum pacote novo.

A característica que define o `apt upgrade` é esta: **ele nunca remove pacotes instalados**. Ele atualiza o que puder e, se necessário, instala pacotes novos exigidos pelas versões novas, mas, se a atualização de algum pacote exigir a remoção de outro, esse pacote simplesmente não é atualizado [@debian_apt]. É o comando seguro por construção, apropriado para o uso cotidiano.

::: saiba A diferença entre apt upgrade e apt-get upgrade
Há uma diferença sutil entre as duas interfaces. O `apt-get upgrade` tradicional não remove **nem instala** pacotes novos: só atualiza o que já existe. O `apt upgrade` aceita instalar pacotes novos quando uma atualização passa a depender deles, comportamento que no `apt-get` exige a opção `--with-new-pkgs`. Essa é uma das conveniências que tornam o `apt` mais adequado ao uso interativo.
:::

### Pacotes mantidos na versão atual

Às vezes a tela de confirmação traz um aviso de que alguns pacotes foram mantidos em suas versões atuais, e a contagem final mostra um número diferente de zero em "não atualizados". Há três causas comuns, e nenhuma delas é, por si só, um erro:

- **A atualização exigiria remover algo.** Como o `upgrade` não remove, ele deixa o pacote como está. O `full-upgrade`, que veremos a seguir, resolve esses casos.
- **O pacote está segurado.** Alguém o marcou com `apt-mark hold`, recurso que estudaremos nesta aula.
- **A atualização está sendo liberada em fases.** O Ubuntu distribui certas atualizações gradualmente: uma parcela das máquinas a recebe primeiro e, se nenhum problema for relatado, o restante a recebe nos dias seguintes. Enquanto a sua máquina não é contemplada, o APT informa que a atualização foi adiada. Não é preciso fazer nada; basta aguardar.

### A pergunta sobre arquivos de configuração

Durante uma atualização, você pode ser interrompido por uma pergunta como esta:

```
Arquivo de configuração '/etc/ssh/sshd_config'
 ==> Modificado (por você ou por um script) desde a instalação.
 ==> O distribuidor do pacote lançou uma versão atualizada.
   O que você gostaria de fazer a respeito? Suas opções são:
    Y ou I  : instalar a versão do mantenedor do pacote
    N ou O  : manter a versão atualmente instalada
      D     : mostrar as diferenças entre as versões
      Z     : iniciar um shell para examinar a situação
 A ação padrão é manter sua versão atual.
*** sshd_config (Y/I/N/O/D/Z) [padrão=N] ?
```

Ela aparece quando duas condições se combinam: você (ou um programa) alterou um arquivo de configuração em `/etc`, e a nova versão do pacote traz uma versão diferente desse mesmo arquivo. O `dpkg` não decide por você, porque qualquer escolha automática poderia destruir o seu trabalho ou deixar de aplicar uma mudança necessária [@hertzog2022].

O procedimento recomendado é pressionar primeiro a tecla `D`, para ver as diferenças no formato do comando `diff`, que você conheceu no Módulo 6. Em seguida:

- se as diferenças forem apenas as alterações que você fez de propósito, responda `N` para manter o seu arquivo. A versão nova do mantenedor fica salva ao lado, com o sufixo `.dpkg-dist`, para consulta posterior;
- se você não se lembra de ter alterado o arquivo, ou se a nova versão traz mudanças importantes, responda `Y` para instalar a versão do pacote. A sua versão antiga fica salva com o sufixo `.dpkg-old`.

Em qualquer dos casos, nada é perdido: a versão preterida fica guardada, e você pode comparar as duas depois, com calma.

::: atencao
Não interrompa uma atualização em andamento. Fechar a janela do terminal, pressionar Ctrl+C durante a fase de configuração ou desligar a máquina no meio do processo pode deixar pacotes desempacotados e não configurados, e o sistema de pacotes em estado inconsistente. Em notebooks, conecte o carregador antes de começar uma atualização grande. Se a interrupção acontecer mesmo assim, por queda de energia, há recuperação: os comandos estão na Aula 4.
:::

### E o atualizador gráfico?

Os ambientes gráficos avisam sobre atualizações por meio de um ícone ou de uma notificação e oferecem um programa para instalá-las com um clique. Esse programa faz, por baixo, o mesmo que os dois comandos desta seção. Você pode usar um ou outro. O que não pode é usar os dois ao mesmo tempo, por causa da trava do sistema de pacotes, como você viu na Aula 1. O terminal tem a vantagem de mostrar cada mensagem; se algo der errado, você terá o texto exato do erro para investigar.

::: exemplo A atualização de rotina em uma linha
Depois de entender cada passo, é comum reunir os dois comandos com o operador `&&`:

```
$ sudo apt update && sudo apt upgrade
```

O segundo comando só é executado se o primeiro terminar sem erro. Leia a tela de confirmação normalmente e responda. Evite acrescentar `-y` no uso do dia a dia: a leitura da tela leva dez segundos e é a sua principal proteção.
:::

## apt full-upgrade: quando atualizar exige remover

O `apt full-upgrade` faz tudo o que o `upgrade` faz e vai além: se for necessário para completar a atualização, ele **remove pacotes instalados** [@debian_apt]. Nos tutoriais antigos, você o encontrará com o nome `apt-get dist-upgrade`, que é o mesmo comando na interface tradicional.

Por que uma atualização exigiria remover um pacote? Os casos típicos são mudanças de estrutura: um pacote foi dividido em dois, dois foram fundidos em um, um pacote foi substituído por outro de nome diferente, ou uma biblioteca mudou de nome ao mudar de versão e a antiga conflita com a nova. Nessas situações, o `upgrade` deixa os pacotes envolvidos para trás, e o `full-upgrade` conclui a transição.

A figura a seguir compara os dois comandos.

::: figura tipo=comparativo | titulo=Diferenças entre apt upgrade e apt full-upgrade | fonte=@debian_apt
apt upgrade | Atualiza pacotes instalados; Pode instalar pacotes novos; Nunca remove pacotes; Deixa para trás o que exigiria remoção; Indicado para a rotina
apt full-upgrade | Atualiza pacotes instalados; Pode instalar pacotes novos; Pode remover pacotes; Completa transições de pacotes; Indicado para trocas de versão
:::

Quando usar cada um? Uma orientação prática, coerente com a documentação das distribuições:

- **Na rotina de uma distribuição estável**, use `apt upgrade`. Se, depois dele, sobrarem pacotes mantidos na versão atual, verifique o motivo (`apt list --upgradable`) e, se for o caso, execute `apt full-upgrade` lendo com atenção redobrada a lista de remoções.
- **Na atualização entre versões da distribuição**, o `full-upgrade` é obrigatório, porque esse tipo de atualização está cheio de transições de pacotes.
- **Em distribuições de lançamento contínuo e no ramo de testes do Debian**, o `full-upgrade` é o comando do dia a dia, pela mesma razão.

::: exemplo Um pacote mantido e a solução com full-upgrade
Depois de um `apt upgrade`, Maria vê que um pacote não foi atualizado:

```
$ sudo apt upgrade
Os pacotes a seguir foram mantidos em suas versões atuais:
  libreoffice-gnome
0 pacotes atualizados, 0 pacotes novos instalados, 0 a serem removidos
 e 1 não atualizados.
```

Para entender o motivo sem alterar nada, ela simula o `full-upgrade`:

```
$ apt full-upgrade -s
Os pacotes a seguir serão REMOVIDOS:
  libreoffice-gtk2
Os pacotes a seguir serão atualizados:
  libreoffice-gnome
1 pacotes atualizados, 0 pacotes novos instalados, 1 a serem removidos
 e 0 não atualizados.
```

A simulação mostra que a atualização exige a remoção de um único pacote de integração visual antigo, substituído por outro mais novo que já está instalado. O cenário é fictício, mas representa bem o tipo de situação. A lista de remoções é curta e compreensível; Maria executa `sudo apt full-upgrade` e confirma. Se a lista tivesse dezenas de itens, ou incluísse aplicativos que ela usa, a decisão correta seria não confirmar e investigar.
:::

::: atencao
O `full-upgrade` não é perigoso em si, mas tira de cena a garantia de que nada será removido. Nunca o combine com `-y` em uma máquina de uso real. E desconfie quando, em uma distribuição estável e sem repositórios de terceiros, ele propuser muitas remoções: isso costuma indicar um arquivo de fontes apontando para a versão errada da distribuição, ou um repositório externo incompatível. Corrija a causa antes de prosseguir.
:::

## Segurando pacotes com apt-mark hold

Há situações em que você quer que um pacote **não** seja atualizado, pelo menos por um tempo. Por exemplo: a versão nova de um programa apresentou um defeito que atrapalha o seu trabalho e você voltou à versão anterior; um equipamento só funciona com determinada versão de um driver; ou um sistema da empresa foi homologado com uma versão específica de um componente. Para esses casos existe a marca de retenção, aplicada com `apt-mark hold`:

```
$ sudo apt-mark hold firefox-esr
firefox-esr definido para manter.
$ apt-mark showhold
firefox-esr
```

A partir daí, tanto o `upgrade` quanto o `full-upgrade` pulam esse pacote, e a tela de confirmação o lista entre os mantidos na versão atual. Na listagem do `dpkg -l`, ele aparece com o código `hi`, que você viu na Aula 2. Para liberar:

```
$ sudo apt-mark unhold firefox-esr
Cancelada a marca de retenção em firefox-esr.
```

O quadro a seguir reúne os subcomandos do `apt-mark` vistos até aqui.

::: quadro titulo=Subcomandos do apt-mark | fonte=@debian_reference
| Comando | Efeito |
|---|---|
| `apt-mark hold PACOTE` | impede a atualização do pacote |
| `apt-mark unhold PACOTE` | volta a permitir a atualização |
| `apt-mark showhold` | lista os pacotes segurados |
| `apt-mark manual PACOTE` | marca como instalado manualmente |
| `apt-mark auto PACOTE` | marca como instalado automaticamente |
| `apt-mark showmanual` | lista os pacotes manuais |
:::

Segurar um pacote é uma medida de exceção e tem custo. Um pacote segurado **deixa de receber correções de segurança**. Além disso, outros pacotes que dependam de uma versão mais nova dele também ficarão parados, e a lista de pendências tende a crescer. Por isso, três cuidados:

- segure pelo menor tempo possível e anote o motivo e a data;
- revise periodicamente a saída de `apt-mark showhold`. Retenções esquecidas são uma causa clássica de sistemas desatualizados sem que ninguém perceba;
- nunca segure pacotes centrais do sistema (como a biblioteca C ou o próprio APT) sem saber muito bem o que está fazendo.

::: exemplo Voltando à versão anterior e segurando
A impressora fiscal de uma papelaria parou de funcionar depois que o pacote do sistema de impressão foi atualizado. O técnico consulta o histórico (`/var/log/apt/history.log`), identifica a versão anterior e verifica se ela ainda está disponível:

```
$ apt list -a cups
cups/stable-updates 2.4.10-3+deb13u2 amd64 [instalado]
cups/stable 2.4.10-3 amd64
$ sudo apt install cups=2.4.10-3
$ sudo apt-mark hold cups
```

As versões são ilustrativas, e o APT pode pedir que pacotes relacionados também voltem à versão anterior. Com isso, a papelaria volta a imprimir. O técnico anota a retenção e o motivo, relata o defeito à distribuição e, quando a correção for publicada, executa `sudo apt-mark unhold cups` e atualiza normalmente. A retenção foi um curativo temporário, e não uma solução definitiva.
:::

## Atualizações automáticas com o unattended-upgrades

Por melhor que seja a sua disciplina, haverá semanas corridas, viagens, máquinas que ficam ligadas em um canto sem que ninguém se sente diante delas. Para que as correções de segurança não dependam da memória de ninguém, as distribuições da família Debian oferecem o **`unattended-upgrades`**, um programa que instala atualizações em segundo plano, sem intervenção humana.

O funcionamento é simples. Tarefas agendadas do sistema (temporizadores do systemd, assunto que será situado no Módulo 8) disparam diariamente duas ações: a renovação dos índices, equivalente ao `apt update`, e a instalação das atualizações permitidas pela configuração. Por padrão, o programa é conservador e instala apenas o que vem das origens consideradas seguras, em especial a suíte de segurança da distribuição [@m7_ubuntu_autoupd].

### Verificando se está ativo

No Ubuntu, as atualizações automáticas de segurança costumam vir habilitadas desde a instalação. No Debian, isso depende de como o sistema foi instalado. Em qualquer caso, não suponha: verifique.

```
$ apt list --installed unattended-upgrades
$ cat /etc/apt/apt.conf.d/20auto-upgrades
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
```

O primeiro comando confirma se o pacote está instalado. O segundo mostra o arquivo que liga o mecanismo: o valor `"1"` na primeira linha manda renovar os índices diariamente, e na segunda manda executar as atualizações automáticas diariamente. O valor `"0"` desliga a ação correspondente.

Se o pacote não estiver instalado ou o arquivo não existir, a ativação é feita assim:

```
$ sudo apt install unattended-upgrades
$ sudo dpkg-reconfigure -plow unattended-upgrades
```

O segundo comando abre uma tela de pergunta ("Baixar e instalar automaticamente atualizações estáveis?"); respondendo "Sim", o arquivo `20auto-upgrades` é criado com os valores mostrados acima.

### O que ele atualiza e como ajustar

A configuração detalhada fica em `/etc/apt/apt.conf.d/50unattended-upgrades`. É um arquivo longo e bem comentado; vale a pena lê-lo com `less`. Os pontos principais são:

- **As origens permitidas.** Um bloco no início do arquivo lista de quais suítes o programa pode instalar atualizações. O padrão contempla as atualizações de segurança. Outras origens aparecem comentadas e podem ser habilitadas por quem quiser atualizações automáticas mais abrangentes.
- **A lista de exclusão.** Permite indicar pacotes que nunca devem ser atualizados automaticamente.
- **A reinicialização automática.** A opção `Unattended-Upgrade::Automatic-Reboot` vem desligada por padrão. Se ligada, o sistema reinicia sozinho quando uma atualização exigir, em horário configurável. É útil em servidores e em máquinas de uso coletivo sem operador, e inconveniente em uma estação de trabalho com documentos abertos.
- **A remoção de dependências sem uso.** Opções específicas permitem que o programa faça também a limpeza equivalente ao `autoremove`, inclusive dos núcleos antigos.

Para editar esse arquivo, use `sudo` com um editor de terminal e faça antes uma cópia de segurança, como você aprendeu no Módulo 6. As linhas iniciadas por `//` são comentários, convenção dos arquivos de configuração do APT.

::: exemplo Testando e acompanhando as atualizações automáticas
Para ver o que o programa faria agora, sem instalar nada, existe um modo de simulação com mensagens detalhadas:

```
$ sudo unattended-upgrade --dry-run --debug
```

A saída lista as origens permitidas, os pacotes candidatos e os que foram descartados, com o motivo. O que ele fez nas execuções reais fica registrado em um diretório próprio de logs:

```
$ ls /var/log/unattended-upgrades/
unattended-upgrades-dpkg.log  unattended-upgrades.log
$ tail -5 /var/log/unattended-upgrades/unattended-upgrades.log
```

As operações também aparecem no `/var/log/apt/history.log`, que você conheceu na Aula 2. Lá, as atualizações automáticas se distinguem das manuais pela linha de comando registrada, que traz o nome do programa em vez de `apt upgrade`.
:::

### Automático não significa abandonado

As atualizações automáticas são uma rede de proteção, e não um substituto da manutenção. Por três razões:

1. Por padrão, elas cobrem as correções de segurança. As demais atualizações continuam esperando pelo seu `apt upgrade`.
2. Elas não respondem a perguntas. Atualizações que exigiriam uma decisão, como a troca de um arquivo de configuração alterado, são tratadas de modo conservador, mantendo a versão local.
3. Elas dependem de a máquina estar ligada e conectada. Um notebook que passa o dia desligado pode ficar semanas sem que a tarefa agendada consiga rodar por inteiro.

Há ainda um efeito colateral que você já pode prever: quando o `unattended-upgrades` está trabalhando em segundo plano, ele mantém a trava do sistema de pacotes. Se você tentar usar o `apt` nesse momento, poucos minutos após ligar a máquina, por exemplo, receberá a mensagem de que não foi possível obter a trava. A solução é aguardar alguns minutos.

::: saiba Atualizações automáticas e as outras recomendações de segurança
Manter as atualizações automáticas de segurança ligadas é a recomendação geral para computadores pessoais e para máquinas de pequenos escritórios, em linha com as orientações de segurança para usuários finais [@certbr]. Em servidores com serviços críticos, alguns administradores preferem aplicar as atualizações em horário planejado, depois de testá-las em uma máquina de homologação; nesses ambientes, o cuidado manual substitui o automático, mas não o dispensa. O Módulo 8 retoma esse tema ao tratar de segurança e manutenção.
:::

## Quando é preciso reiniciar

Uma das diferenças mais comentadas entre o Linux e outros sistemas é a raridade das reinicializações. A maior parte das atualizações entra em vigor sem reiniciar o computador. Mas "raramente" não é "nunca", e é importante entender o porquê para não ficar com uma falsa sensação de proteção.

Quando um pacote é atualizado, os arquivos no disco são substituídos. Os programas que já estavam em execução, porém, continuam usando a versão antiga que carregaram na memória. O arquivo novo só passa a valer para quem for iniciado depois. Daí decorrem três situações.

**Aplicativos comuns.** Basta fechar e abrir o programa. Se você atualizou o navegador com ele aberto, feche-o e abra-o de novo.

**Bibliotecas compartilhadas e serviços.** Uma biblioteca atualizada continua carregada, na versão antiga, em todos os processos que a estavam usando. Se a atualização corrigiu uma vulnerabilidade, esses processos seguem vulneráveis até serem reiniciados. Para os serviços do sistema, os scripts de manutenção dos pacotes costumam cuidar disso; para bibliotecas usadas por muitos programas ao mesmo tempo, o caminho mais simples e seguro é reiniciar o computador.

**O núcleo do sistema.** O *kernel* é carregado na inicialização e permanece na memória até o desligamento. Uma atualização do núcleo instala o novo ao lado do antigo, mas ele só entra em uso no próximo *boot* [@ward2021]. Não existe forma comum de trocá-lo com o sistema rodando.

### Como saber se o sistema pede reinicialização

No Ubuntu, e também no Debian quando os pacotes correspondentes estão instalados, os pacotes que exigem reinicialização criam um arquivo-sinal chamado `/var/run/reboot-required`. O próprio `unattended-upgrades` se orienta por esse arquivo quando a reinicialização automática está habilitada [@m7_ubuntu_autoupd]. Você pode consultá-lo diretamente:

```
$ ls /var/run/reboot-required
/var/run/reboot-required
$ cat /var/run/reboot-required
*** System restart required ***
$ cat /var/run/reboot-required.pkgs
linux-image-6.12.57+deb13-amd64
libc6
```

Se o primeiro comando responder que o arquivo não existe, nenhum pacote sinalizou a necessidade de reiniciar. Se existir, o arquivo `reboot-required.pkgs` lista os pacotes responsáveis pelo pedido. No Ubuntu, a mesma informação aparece na mensagem de boas-vindas exibida ao entrar no terminal de um servidor e em uma notificação do ambiente gráfico. O diretório `/var/run` é um atalho para `/run`, que guarda dados temporários do sistema em execução; por isso o arquivo-sinal desaparece sozinho após a reinicialização.

Outra verificação útil é comparar o núcleo em uso com os núcleos instalados:

```
$ uname -r
6.12.48+deb13-amd64
$ dpkg -l 'linux-image-[0-9]*' | grep '^ii'
ii  linux-image-6.12.48+deb13-amd64  ...
ii  linux-image-6.12.57+deb13-amd64  ...
```

O comando `uname -r` mostra a versão do núcleo em execução. Se houver uma versão mais nova instalada, como no exemplo (com números ilustrativos), ela só será usada depois de reiniciar.

::: saiba O needrestart
Existe um utilitário chamado `needrestart`, disponível nos repositórios e instalado por padrão em algumas edições de servidor, que examina os processos em execução depois de cada atualização e informa quais serviços estão usando bibliotecas antigas, oferecendo-se para reiniciá-los. Ele também avisa quando o núcleo em uso é mais antigo do que o instalado. Em um computador pessoal, a regra simples continua valendo: atualizou o núcleo ou bibliotecas centrais, reinicie quando for conveniente, de preferência no mesmo dia.
:::

A reinicialização em si pode ser feita pelo menu do ambiente gráfico ou pelo terminal, com `sudo reboot`. O ponto importante é o hábito: uma correção de segurança do núcleo que foi instalada, mas não entrou em uso por falta de reinicialização, protege tanto quanto uma correção que nunca foi instalada.

## Limpeza e rotina de manutenção

Atualizar acumula resíduos: arquivos `.deb` baixados, dependências que deixaram de ser necessárias, versões antigas do núcleo. Nada disso prejudica o funcionamento, mas ocupa espaço, e em partições pequenas o espaço acaba. Três comandos fazem a faxina.

### apt clean, apt autoclean e apt autoremove

O **`apt clean`** esvazia o cache de pacotes, apagando todos os arquivos `.deb` guardados em `/var/cache/apt/archives/`. É totalmente seguro: os pacotes continuam instalados, e os arquivos, se forem necessários de novo, podem ser baixados outra vez. Veja o efeito:

```
$ du -sh /var/cache/apt/archives
1,3G    /var/cache/apt/archives
$ sudo apt clean
$ du -sh /var/cache/apt/archives
16K     /var/cache/apt/archives
```

O **`apt autoclean`** é uma versão seletiva: apaga do cache apenas os arquivos de pacotes que não podem mais ser baixados dos repositórios, isto é, versões que já foram substituídas e se tornaram inúteis. É uma opção para quem tem conexão lenta e prefere manter no cache os arquivos que ainda poderiam ser reaproveitados.

O **`apt autoremove`**, que você conheceu na Aula 2, remove os pacotes automáticos sem uso. No contexto das atualizações, ele tem um papel adicional importante: remove os **núcleos antigos**. Cada atualização do *kernel* instala um pacote novo sem apagar o anterior, para que você possa escolher o núcleo antigo no menu de inicialização caso o novo apresente problema. O sistema mantém os mais recentes e marca os demais como removíveis; o `autoremove` os elimina.

::: tabela titulo=Comandos de limpeza do apt
| Comando | O que apaga | Risco |
|---|---|---|
| `apt clean` | todos os `.deb` do cache | nenhum |
| `apt autoclean` | os `.deb` obsoletos do cache | nenhum |
| `apt autoremove` | pacotes automáticos sem uso e núcleos antigos | baixo, lendo a lista |
| `apt autoremove --purge` | o mesmo, com as configurações | baixo, lendo a lista |
:::

::: atencao
Nunca apague arquivos de núcleo diretamente do diretório `/boot` com `rm` para liberar espaço. Esses arquivos pertencem a pacotes; apagá-los à mão deixa o banco de dados do `dpkg` em desacordo com o disco e pode impedir a inicialização. O caminho correto é sempre `sudo apt autoremove`. Na Aula 4 você verá o que fazer quando a partição `/boot` já está cheia a ponto de impedir a própria atualização.
:::

### Uma rotina que funciona

Manutenção boa é manutenção simples o bastante para ser cumprida. A rotina a seguir serve a um computador pessoal ou às máquinas de um pequeno escritório, e toma poucos minutos por semana. A figura mostra o ciclo, e o quadro detalha a periodicidade.

::: figura tipo=ciclo | titulo=Ciclo semanal de atualização
Atualizar índices: sudo apt update
Conferir pendências: apt list --upgradable
Atualizar: sudo apt upgrade
Reiniciar: se o sistema pedir
Limpar: autoremove e autoclean
Registrar: anotar o que mudou
:::

::: quadro titulo=Checklist de manutenção de pacotes
| Periodicidade | Tarefa | Comando ou ação |
|---|---|---|
| Semanal | atualizar o sistema | `sudo apt update && sudo apt upgrade` |
| Semanal | reiniciar, se necessário | verificar `/var/run/reboot-required` |
| Mensal | remover o que não é mais usado | `sudo apt autoremove` |
| Mensal | limpar o cache | `sudo apt autoclean` ou `sudo apt clean` |
| Mensal | conferir espaço em disco | `df -h` |
| Mensal | revisar retenções e pendências | `apt-mark showhold` |
| Mensal | conferir as atualizações automáticas | logs em `/var/log/unattended-upgrades/` |
| Semestral | verificar o suporte da versão | consultar o site da distribuição |
:::

Alguns comentários sobre o quadro. A verificação mensal de espaço, com o `df -h` que você conheceu no Módulo 6, evita a situação mais comum de falha em atualizações: partição cheia. A revisão das retenções evita que um `hold` temporário se torne permanente por esquecimento. E a verificação semestral do suporte responde a uma pergunta que muitos esquecem de fazer: esta versão da distribuição ainda recebe correções? Toda versão tem data para deixar de ser mantida, e um sistema fora do período de suporte não recebe mais atualizações de segurança, por mais que você execute `apt upgrade` [@debian_releases @ubuntu_ciclo]. Quando essa data se aproxima, é hora de planejar a mudança para a versão seguinte.

## Atualização entre versões da distribuição

Passar de uma versão da distribuição para a seguinte, no jargão, é fazer um *release upgrade*. É a operação de manutenção de maior porte que um usuário doméstico costuma realizar, e a única desta aula que justifica uma tarde reservada. A boa notícia é que as distribuições da família Debian são reconhecidas pela capacidade de atualizar de uma versão a outra sem reinstalar, preservando programas, configurações e dados [@hertzog2022].

### Atualizar no lugar ou reinstalar?

Antes do como, o se. Há dois caminhos para chegar à versão nova: atualizar o sistema existente, ou fazer uma instalação limpa da versão nova e restaurar os dados a partir do *backup*. A atualização no lugar preserva tudo e exige menos reconfiguração. A instalação limpa dá mais trabalho depois, mas elimina resíduos acumulados e é a escolha natural quando o sistema tem muitos repositórios de terceiros, quando se pulou alguma versão ou quando se aproveita para trocar de disco. Em qualquer dos caminhos, a cópia de segurança dos dados é obrigatória.

### Planejamento: o que fazer antes

O roteiro de preparação é o mesmo nas duas distribuições de referência, e a maior parte dele é leitura e precaução. A figura a seguir resume as etapas.

::: figura tipo=fluxo | titulo=Etapas de uma atualização entre versões da distribuição | fonte=@m7_debian_relnotes
Ler as notas de lançamento: conhecer mudanças e problemas já mapeados
Fazer backup: copiar dados pessoais e arquivos de configuração e testar a cópia
Atualizar a versão atual: deixar o sistema em dia e sem pacotes quebrados
Desativar terceiros: remover retenções e repositórios externos
Verificar espaço e energia: conferir partições e ligar o carregador
Executar a atualização: seguir o procedimento oficial da distribuição
Reiniciar e revisar: testar, limpar pacotes obsoletos e reativar terceiros
:::

Detalhando os pontos que mais causam problemas quando ignorados:

- **Notas de lançamento.** Cada versão do Debian e do Ubuntu é acompanhada de um documento oficial que descreve as mudanças importantes, os problemas conhecidos e o procedimento de atualização recomendado. As notas do Debian têm um capítulo inteiro dedicado à atualização a partir da versão anterior [@m7_debian_relnotes]. Ler esse documento é a etapa que mais economiza tempo.
- **Cópia de segurança.** Use o que aprendeu no Módulo 6: copie o diretório pessoal para um disco externo com `rsync` ou `tar`, inclua os arquivos de `/etc` que você alterou e teste a restauração de pelo menos um arquivo. Em máquinas virtuais, tire um instantâneo.
- **Sistema atual em dia.** Execute `sudo apt update && sudo apt full-upgrade` na versão atual e reinicie se for pedido. Confirme que não há pacotes segurados (`apt-mark showhold`) nem em estado anormal.
- **Repositórios de terceiros.** Repositórios externos são feitos para uma versão específica da distribuição e são a principal causa de conflitos durante a troca. Desative-os antes e reative-os depois, já apontando para a versão nova.
- **Uma versão de cada vez.** Não se pula versão. Para ir do Debian 11 ao 13, passa-se pelo 12. O mesmo vale para as versões do Ubuntu, com a ressalva de que as versões LTS oferecem caminho direto de uma LTS para a LTS seguinte.

### O procedimento no Ubuntu

O Ubuntu automatiza o processo com a ferramenta `do-release-upgrade`, que verifica se há versão nova disponível, ajusta os arquivos de fontes, desativa repositórios de terceiros, baixa os pacotes e conduz a atualização fazendo perguntas pelo caminho:

```
$ sudo apt update && sudo apt full-upgrade
$ sudo do-release-upgrade
```

No ambiente gráfico, o atualizador de programas oferece a mesma função com um aviso de que há uma nova versão do Ubuntu disponível. Quais versões são oferecidas depende de uma configuração no arquivo `/etc/update-manager/release-upgrades`: com `Prompt=lts`, o sistema só oferece versões LTS; com `Prompt=normal`, oferece também as intermediárias. Por prudência, a oferta de atualização de uma LTS para a LTS seguinte costuma ser liberada apenas depois da primeira revisão da versão nova, alguns meses após o lançamento; consulte a documentação oficial para a situação da versão vigente [@ubuntu_ciclo].

### O procedimento no Debian

No Debian, o processo é manual e está descrito passo a passo nas notas de lançamento. Em linhas gerais: troca-se, nos arquivos de fontes, o codinome da versão atual pelo da nova; renovam-se os índices; faz-se uma atualização mínima, sem instalar pacotes novos; e, por fim, a atualização completa [@m7_debian_relnotes]:

```
$ sudo apt update
$ sudo apt upgrade --without-new-pkgs
$ sudo apt full-upgrade
```

A atualização em duas etapas reduz o risco de conflitos: primeiro atualiza-se o que pode ser atualizado sem remoções nem acréscimos, depois faz-se o restante. Durante o processo, aparecerão perguntas sobre arquivos de configuração e sobre a reinicialização de serviços, que você já sabe interpretar. Ao final, reinicia-se a máquina, executa-se `sudo apt autoremove` para eliminar os pacotes que ficaram obsoletos e conferem-se os programas mais usados.

Este texto apresenta a visão geral para que você saiba o que esperar. No dia em que for fazer a sua primeira atualização entre versões, siga o documento oficial da versão de destino, e não um tutorial genérico: os detalhes mudam de uma versão para outra, e é lá que estão os avisos específicos.

::: atencao
Não faça a atualização entre versões no dia do lançamento em uma máquina da qual você depende para trabalhar ou estudar. Aguardar algumas semanas permite que os problemas iniciais sejam descobertos e corrigidos. Também não a inicie por acesso remoto sem um plano para o caso de a conexão cair, nem com a bateria do notebook como única fonte de energia. E nunca troque o codinome nos arquivos de fontes "só para instalar um programa mais novo": misturar pacotes de duas versões da distribuição é a receita mais conhecida para quebrar um sistema.
:::

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** executar uma atualização completa e consciente do sistema, verificar o mecanismo de atualizações automáticas e estabelecer a sua rotina de manutenção. Tempo estimado: 1 hora e 30 minutos. Registre comandos, saídas relevantes e respostas em `~/curso/mod7/aula3.txt`.

1. Verifique o espaço livre antes de começar: `df -h / /boot /var`. Se `/boot` e `/var` não forem partições separadas, o comando mostrará a mesma linha da raiz; anote os valores de uso.
2. Meça o cache de pacotes: `du -sh /var/cache/apt/archives`. Anote.
3. Renove os índices com `sudo apt update` e anote quantos pacotes podem ser atualizados.
4. Liste as pendências com `apt list --upgradable`. Para cada pacote (ou para os dez primeiros, se forem muitos), anote a suíte de origem. Quantos vêm da suíte de segurança?
5. Escolha um pacote da lista e compare as versões com `apt policy NOME`. Identifique a versão instalada e a candidata.
6. Simule a atualização com `apt upgrade -s | tail -20`. Anote as quatro contagens da linha de resumo.
7. Simule também `apt full-upgrade -s | tail -20`. As contagens são iguais às do passo anterior? Se houver diferença, anote quais pacotes seriam removidos ou instalados a mais.
8. Execute a atualização real: `sudo apt upgrade`. Leia a tela de confirmação e responda. Se aparecer uma pergunta sobre arquivo de configuração, pressione `D` para ver as diferenças, anote o nome do arquivo e mantenha a versão local (opção `N`), a menos que saiba que a nova é necessária.
9. Verifique se o sistema pede reinicialização: `ls /var/run/reboot-required` e, se existir, `cat /var/run/reboot-required.pkgs`. Compare também `uname -r` com a lista de `dpkg -l 'linux-image*' | grep '^ii'`.
10. Pratique a retenção com um pacote inofensivo: `sudo apt-mark hold nano`, `apt-mark showhold`, `dpkg -l nano` (observe o código `hi`) e, em seguida, `sudo apt-mark unhold nano`. Confirme com `apt-mark showhold` que a lista voltou a ficar vazia.
11. Verifique as atualizações automáticas: `apt list --installed unattended-upgrades` e `cat /etc/apt/apt.conf.d/20auto-upgrades`. Anote se o mecanismo está instalado e ligado. Se estiver, execute `sudo unattended-upgrade --dry-run --debug | head -30` e identifique, na saída, as origens permitidas.
12. Leia, com `less`, o arquivo `/etc/apt/apt.conf.d/50unattended-upgrades` (se existir) e localize a opção de reinicialização automática. Anote o valor atual, sem alterar.
13. Faça a limpeza: `sudo apt autoremove` (lendo a lista antes de confirmar) e `sudo apt clean`. Meça de novo o cache com `du -sh /var/cache/apt/archives` e o espaço com `df -h /`. Quanto foi liberado?
14. Consulte o histórico: `grep -A6 'Start-Date' /var/log/apt/history.log | tail -30` e localize os blocos correspondentes ao `upgrade` e ao `autoremove` que você acabou de fazer.
15. Se o passo 9 indicou necessidade, reinicie a máquina e confirme com `uname -r` que o núcleo novo está em uso.
16. Para concluir, redija no arquivo de registro a sua rotina pessoal de manutenção: em que dia da semana fará a atualização, o que verificará uma vez por mês e onde anotará o que foi feito.

### Exercícios de fixação

**Questão 1.** Explique por que as atualizações de uma distribuição estável raramente mudam o comportamento dos programas instalados.

**Questão 2.** Qual é a diferença essencial entre `apt upgrade` e `apt full-upgrade`?
a) O `upgrade` atualiza só o núcleo, e o `full-upgrade`, todos os pacotes.
b) O `upgrade` nunca remove pacotes; o `full-upgrade` pode remover, se necessário.
c) O `upgrade` exige internet; o `full-upgrade` funciona sem conexão.
d) O `full-upgrade` renova os índices; o `upgrade`, não.
e) Não há diferença: são dois nomes para o mesmo comando.

**Questão 3.** Durante uma atualização, o `dpkg` pergunta o que fazer com um arquivo de configuração modificado. Qual é o procedimento recomendado antes de responder, e o que acontece com a versão que não for escolhida?

**Questão 4.** Cite duas situações em que se justifica usar `apt-mark hold` e dois riscos de manter um pacote segurado por muito tempo.

**Questão 5.** Por que a atualização do núcleo só entra em vigor depois de reiniciar o computador? Como verificar qual núcleo está em uso?

**Questão 6.** Qual comando apaga todos os arquivos `.deb` guardados no cache, sem remover nenhum programa instalado?
a) `sudo apt autoremove`
b) `sudo apt purge`
c) `sudo apt clean`
d) `sudo apt-mark unhold`
e) `sudo apt remove --purge`

**Questão 7.** Um vizinho diz: "Ativei as atualizações automáticas, então nunca mais preciso me preocupar com isso". Apresente três argumentos que mostram que essa conclusão é exagerada.

**Questão 8.** Liste, em ordem, cinco providências que devem ser tomadas antes de iniciar uma atualização entre versões da distribuição.

### Pesquisa complementar orientada

1. Acesse as notas de lançamento da versão estável vigente do Debian (em debian.org, seção de versões) e localize o capítulo sobre atualização a partir da versão anterior. Produza uma lista numerada, com suas palavras, dos passos recomendados, destacando os avisos que o documento faz antes de começar.
2. Na documentação do Ubuntu Server (ubuntu.com/server/docs), leia a página sobre atualizações automáticas. Anote quais origens são atualizadas por padrão, como se habilita a reinicialização automática e onde ficam os registros. Compare com o que você encontrou na sua máquina durante a atividade prática.
3. Consulte as páginas oficiais de ciclo de vida da sua distribuição (debian.org para o Debian; ubuntu.com para o Ubuntu) e descubra até quando a versão que você usa receberá atualizações de segurança. Registre a data e programe, na sua agenda, um lembrete para planejar a troca de versão com antecedência.

## Resumo da aula

Manter o sistema atualizado é a medida de segurança de melhor relação entre esforço e benefício. Nas distribuições estáveis, as atualizações de rotina corrigem falhas sem trocar a versão dos programas, o que as torna seguras de aplicar. A sequência padrão é `sudo apt update`, para renovar os índices, seguida de `sudo apt upgrade`, que atualiza os pacotes instalados sem jamais remover nenhum. Quando a atualização exige remoções, o `apt full-upgrade` completa o trabalho, e a leitura da lista de removidos torna-se indispensável.

Você aprendeu a lidar com as decisões que surgem no caminho: a pergunta sobre arquivos de configuração modificados, os pacotes mantidos na versão atual, a retenção deliberada com `apt-mark hold` e a necessidade de reiniciar depois de atualizar o núcleo ou bibliotecas centrais. Conheceu o `unattended-upgrades`, que aplica correções de segurança em segundo plano, e os comandos de limpeza que devolvem espaço ao disco.

Por fim, viu que a troca de versão da distribuição é uma operação à parte, que pede leitura das notas de lançamento, cópia de segurança, sistema em dia, repositórios de terceiros desativados e o procedimento oficial de cada distribuição.

Pontos-chave:

- `apt update` renova a lista; `apt upgrade` atualiza os programas. Os dois andam juntos.
- `apt upgrade` nunca remove pacotes; `apt full-upgrade` pode remover para completar transições.
- Diante da pergunta sobre arquivo de configuração, veja as diferenças com `D` antes de decidir; a versão preterida fica salva.
- `apt-mark hold` segura um pacote; use por pouco tempo e revise com `apt-mark showhold`.
- O `unattended-upgrades` instala correções de segurança automaticamente, mas não dispensa a rotina manual.
- Núcleo e bibliotecas centrais atualizados exigem reinicialização; verifique `/var/run/reboot-required`.
- `apt clean`, `apt autoclean` e `apt autoremove` liberam espaço; nunca apague arquivos de `/boot` à mão.
- Atualização entre versões: notas de lançamento, *backup*, uma versão de cada vez e procedimento oficial.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de organizações são inventados.*

**Contexto.** O Telecentro Comunitário Ver-o-Rio funciona em uma sala cedida pela associação de moradores de um bairro de Belém, no Pará. São oito computadores com Ubuntu, usados por estudantes para pesquisas escolares, por adultos para emitir documentos e segundas vias de contas e por idosos em oficinas de inclusão digital. A coordenação é de Raimunda Coelho, voluntária, e o suporte técnico fica com Tiago Monteiro, monitor bolsista que cumpre vinte horas semanais.

**Problema.** Dois anos antes, uma atualização havia coincidido com a falha de uma impressora, e o monitor da época concluiu que "atualização quebra as máquinas". Para evitar novos transtornos, ele desligou as atualizações automáticas em todos os computadores e deixou um aviso colado nos monitores: "Não atualizar". Ninguém mais tocou no assunto. Quando Tiago assumiu, encontrou os sintomas: o navegador de várias máquinas já não abria o portal de serviços do governo, exibindo um aviso de navegador desatualizado; um dos computadores mostrava alerta de disco cheio; e dois usuários relataram que suas contas de e-mail haviam sido acessadas por terceiros depois de usarem o telecentro.

**Análise.** Tiago começou medindo o tamanho do problema, sem alterar nada. Em cada máquina, executou `sudo apt update` e `apt list --upgradable | wc -l`: havia entre trezentos e quatrocentos pacotes pendentes, a grande maioria vinda da suíte de segurança. O comando `apt-mark showhold` revelou que o pacote do sistema de impressão estava segurado desde o episódio da impressora, e que ninguém havia registrado isso em lugar algum. O arquivo `20auto-upgrades` trazia os dois valores em zero. Na máquina com o disco cheio, `du -sh` apontou o cache de pacotes e uma coleção de núcleos antigos como os maiores consumidores.

Com o diagnóstico em mãos, ele evitou a tentação de resolver tudo de uma vez. Conversou com Raimunda e escolheu uma máquina para servir de piloto. Nela, fez cópia dos poucos arquivos locais, liberou espaço com `apt clean`, aplicou `sudo apt upgrade`, leu a lista de pacotes mantidos, simulou o `full-upgrade` e só então o executou. Reiniciou, testou o navegador no portal de serviços, testou a impressora. A impressora funcionou: o defeito de dois anos antes já havia sido corrigido em versões posteriores do pacote, que a retenção impedia de chegar. Tiago liberou o pacote com `apt-mark unhold` e repetiu o teste.

Durante três dias, a máquina piloto foi usada normalmente pelo público. Sem novos problemas, ele repetiu o procedimento nas outras sete, duas por dia, fora do horário das oficinas. Depois, religou as atualizações automáticas de segurança, mantendo desligada a reinicialização automática, e combinou com Raimunda que as máquinas seriam reiniciadas toda segunda-feira, antes da abertura. Sobre os relatos de contas invadidas, não havia como afirmar que a causa fora a falta de atualização; ainda assim, o telecentro orientou os usuários a trocar as senhas e passou a recomendar o uso da navegação privativa em computadores compartilhados.

Faltava uma constatação incômoda: a versão do Ubuntu instalada estava a poucos meses do fim do período de manutenção padrão. Tiago registrou a data e propôs à associação um cronograma para a troca de versão, com *backup* e uma máquina piloto, repetindo o método que acabara de funcionar.

**Desfecho.** O aviso "Não atualizar" foi substituído por uma folha com a rotina semanal e mensal de manutenção, assinada por quem a executa. A retenção de pacotes passou a ser registrada em um caderno, com data, motivo e previsão de liberação.

**Questões para reflexão**

1. O antigo monitor tirou uma conclusão geral ("atualização quebra as máquinas") a partir de um único episódio. Que alternativas ele tinha para resolver o problema da impressora sem deixar todo o telecentro sem atualizações?
2. Por que a retenção esquecida do pacote de impressão acabou impedindo justamente a correção do defeito que a motivou?
3. Que vantagens Tiago obteve ao trabalhar primeiro em uma máquina piloto, em vez de atualizar as oito de uma vez?
4. Ele religou as atualizações automáticas, mas manteve desligada a reinicialização automática. Que características do telecentro justificam essa escolha, e que compromisso ela exigiu em troca?
5. Que riscos corre uma organização que continua usando uma versão da distribuição depois do fim do período de suporte, e como o planejamento antecipado reduz esses riscos?
