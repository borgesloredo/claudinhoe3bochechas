# Configuração básica de rede

## Objetivos de aprendizagem

- Explicar, em linguagem simples, o papel do endereço IP, da máscara de rede, do *gateway*, do DNS e do DHCP em uma conexão.
- Consultar a configuração de rede da máquina com `ip addr`, `ip route`, `resolvectl` e `hostnamectl`, interpretando as saídas.
- Configurar conexões cabeadas e sem fio com o NetworkManager, pela interface gráfica, pelo `nmtui` e pelo `nmcli`, inclusive com endereço fixo.
- Testar conectividade e resolução de nomes com `ping`, `tracepath`, `dig` e `ss`.
- Acessar outra máquina com segurança usando `ssh`, `scp` e autenticação por chaves.
- Aplicar um roteiro em camadas para diagnosticar a situação "estou sem internet".

## Introdução

Na aula anterior você aprendeu a olhar para dentro da máquina: processos, serviços e registros. Agora vamos olhar para fora. Um computador isolado ainda é útil, mas quase tudo o que fizemos neste curso dependeu de rede: baixar a imagem de instalação, atualizar o sistema com o APT, pesquisar a documentação. Quando a rede funciona, ninguém pensa nela. Quando falha, a frase que se ouve é sempre a mesma: "a internet caiu".

Só que "a internet caiu" pode significar dezenas de coisas diferentes. O cabo pode estar solto. O Wi-Fi pode ter conectado na rede do vizinho. O roteador pode não ter entregado um endereço. O endereço pode estar certo, mas o serviço que traduz nomes em números pode estar fora do ar, de modo que os sites "não abrem", embora a conexão esteja perfeita. Quem entende as peças do quebra-cabeça consegue descobrir em minutos qual delas está faltando, em vez de reiniciar tudo e torcer.

Esta aula não pretende formar um especialista em redes; isso exige um curso próprio. O objetivo é dar a você o vocabulário mínimo e as ferramentas do Linux para configurar a conexão de uma estação de trabalho, definir um endereço fixo quando necessário, acessar outra máquina a distância e diagnosticar os problemas mais comuns com método. Os exemplos usam uma rede doméstica ou de pequeno escritório, parecida com a que você tem em casa: um roteador fornecido pelo provedor, alguns computadores, celulares e uma impressora.

Uma observação antes de começar: os comandos de rede aqui apresentados apenas consultam ou alteram a sua própria máquina. Use-os em equipamentos pelos quais você é responsável ou nos quais tem autorização. Sondar redes e computadores de terceiros sem permissão é antiético e pode configurar crime.

## Conceitos mínimos de rede

### Endereço IP: o endereço da máquina na rede

Para que dois computadores troquem dados, cada um precisa de um endereço. Na internet e nas redes locais, esse endereço é definido pelo protocolo IP (*Internet Protocol*). A versão mais difundida, o **IPv4**, usa endereços de 32 bits, escritos como quatro números de 0 a 255 separados por pontos, por exemplo `192.168.1.50` [@kurose2021]. O endereço pertence a uma **interface de rede**, não ao computador como um todo: um notebook com cabo e Wi-Fi ligados ao mesmo tempo tem dois endereços, um em cada interface.

Uma analogia útil é o endereço postal. O nome da rua identifica a vizinhança; o número identifica a casa. No endereço IP também há duas partes: a que identifica a **rede** e a que identifica a **máquina** (o *host*) dentro dela. O que diz onde termina uma parte e começa a outra é a máscara.

### Máscara de rede e notação CIDR

A **máscara de rede** indica quantos bits do endereço, da esquerda para a direita, pertencem à parte de rede. A forma moderna de escrevê-la é a notação CIDR: uma barra seguida do número de bits, como em `192.168.1.50/24`. O `/24` informa que os primeiros 24 bits (os três primeiros números) identificam a rede, e os 8 bits restantes (o último número) identificam a máquina. A forma antiga, que você ainda verá em telas de configuração, é `255.255.255.0`, que significa exatamente a mesma coisa.

Em uma rede `/24`, todos os endereços de `192.168.1.1` a `192.168.1.254` estão na mesma rede local e conversam diretamente entre si. O primeiro endereço do bloco (`192.168.1.0`) identifica a própria rede e o último (`192.168.1.255`) é o endereço de difusão (*broadcast*), usado para falar com todos ao mesmo tempo; por isso sobram 254 endereços utilizáveis. Você não precisa, por ora, fazer contas com outras máscaras: basta reconhecer o `/24`, de longe o mais comum em casas e pequenos escritórios, e saber que um erro de máscara faz a máquina "achar" que vizinhos estão longe ou que máquinas distantes são vizinhas.

### Gateway: a porta de saída

Para falar com uma máquina que **não** está na mesma rede, por exemplo um servidor na internet, o computador entrega os dados a um intermediário: o **gateway padrão** (*default gateway*), normalmente o roteador. Ele é a "porta da rua" da rede local. Se o endereço do *gateway* estiver errado ou o roteador estiver desligado, as máquinas da rede local continuam se enxergando, mas ninguém sai para a internet. Esse detalhe será valioso no diagnóstico.

### DNS: a lista telefônica da internet

Pessoas lembram nomes; computadores usam números. O **DNS** (*Domain Name System*) é o serviço que traduz um nome como `www.debian.org` para o endereço IP correspondente [@kurose2021]. Cada máquina é configurada com o endereço de um ou mais servidores DNS (os "resolvedores"), a quem ela pergunta sempre que precisa de uma tradução. Em casa, costuma ser o próprio roteador, que repassa a pergunta ao provedor.

O sintoma clássico de DNS com problema é este: os programas dizem que "o site não foi encontrado", mas um teste direto com um número IP funciona. A conexão existe; o que falta é a lista telefônica.

### DHCP: configuração automática

Seria penoso digitar endereço, máscara, *gateway* e DNS em cada aparelho. O **DHCP** (*Dynamic Host Configuration Protocol*) resolve isso: ao se conectar, a máquina pede uma configuração na rede, e um servidor DHCP (em geral, o roteador) empresta um endereço por um período, junto com os demais parâmetros. É o que se chama de configuração **automática** ou **dinâmica**. A alternativa é a configuração **manual** ou **estática**, em que o administrador digita os valores. Veremos adiante quando cada uma é indicada.

### Endereços privados e NAT

Os endereços IPv4 são escassos. Para contornar isso, foram reservadas faixas de **endereços privados**, que qualquer pessoa pode usar dentro de sua rede local e que não são encaminhadas na internet pública. Essas faixas estão definidas em um documento técnico da série RFC, o RFC 1918 [@rfc1918], e aparecem no quadro a seguir.

::: quadro titulo=Faixas de endereços IPv4 privados | fonte=@rfc1918
| Bloco | Faixa de endereços | Onde costuma aparecer |
|---|---|---|
| `10.0.0.0/8` | 10.0.0.0 a 10.255.255.255 | redes de empresas e de provedores |
| `172.16.0.0/12` | 172.16.0.0 a 172.31.255.255 | redes corporativas e ambientes virtualizados |
| `192.168.0.0/16` | 192.168.0.0 a 192.168.255.255 | roteadores domésticos e de pequenos escritórios |
:::

Como os aparelhos de casa navegam na internet se seus endereços não valem lá fora? O roteador faz a **tradução de endereços** (NAT, *Network Address Translation*): ele tem um endereço privado do lado de dentro e um endereço fornecido pelo provedor do lado de fora, e troca um pelo outro nos pacotes que atravessam. Você viu o termo NAT no Módulo 3, ao configurar a rede de uma máquina virtual; a ideia é a mesma. Duas consequências práticas: o endereço que sua máquina mostra (`192.168.1.50`) não é o endereço com que os sites a enxergam; e, por padrão, ninguém de fora consegue iniciar uma conexão com um computador atrás do roteador, o que funciona como uma primeira barreira de proteção.

Há ainda um endereço especial que existe em toda máquina: `127.0.0.1`, o endereço de *loopback*, com o nome `localhost`. Ele significa "eu mesmo" e pertence à interface virtual `lo`. Serviços que só devem ser acessados da própria máquina escutam nesse endereço.

### Portas: os ramais do endereço

Um mesmo computador pode oferecer vários serviços: páginas web, acesso remoto, impressão. Para distingui-los, usa-se o número de **porta**, de 0 a 65535, que funciona como o ramal de um telefone: o endereço IP leva até o prédio, a porta leva até a sala certa. As portas são usadas pelos dois protocolos de transporte principais: o **TCP**, que estabelece uma conexão e garante a entrega em ordem, e o **UDP**, mais simples e sem garantias, usado em consultas rápidas e transmissões em tempo real [@kurose2021]. O quadro a seguir lista algumas portas tradicionais, registradas no arquivo `/etc/services` do seu sistema.

::: quadro titulo=Algumas portas de serviço conhecidas | fonte=@kurose2021
| Porta | Protocolo | Serviço |
|---|---|---|
| 22 | TCP | SSH, acesso remoto seguro |
| 53 | UDP e TCP | DNS, resolução de nomes |
| 67 e 68 | UDP | DHCP, configuração automática |
| 80 | TCP | HTTP, páginas web sem criptografia |
| 443 | TCP | HTTPS, páginas web com criptografia |
| 631 | TCP | IPP, impressão em rede (CUPS) |
:::

### Uma palavra sobre IPv6

O **IPv6** é a versão mais nova do protocolo, criada para resolver a escassez de endereços: usa 128 bits, escritos em grupos hexadecimais separados por dois-pontos, como `2001:db8:a0b:12f0::1`. As redes atuais costumam funcionar com as duas versões ao mesmo tempo. Você verá endereços IPv6 nas saídas dos comandos, inclusive um que começa com `fe80::`, chamado de endereço de enlace local, que toda interface gera automaticamente e só vale dentro da rede local. Nesta aula trabalharemos com IPv4, que é mais fácil de ler, mas os comandos aceitam os dois; basta saber reconhecer o IPv6 e não se assustar com ele.

A figura a seguir organiza os conceitos em camadas, da mais concreta à mais abstrata. Guarde essa pilha: o roteiro de diagnóstico do final da aula sobe por ela degrau a degrau.

::: figura tipo=camadas | titulo=Camadas de uma conexão do ponto de vista de quem diagnostica
Aplicação: navegador, APT, cliente de e-mail usam nomes e portas
Nomes: o DNS traduz o nome do servidor em endereço IP
Rota para fora: o gateway padrão encaminha o que não é da rede local
Endereço: IP e máscara, obtidos por DHCP ou definidos manualmente
Enlace: cabo conectado ou Wi-Fi associado ao ponto de acesso
Dispositivo: placa de rede reconhecida pelo kernel e ativada
:::

## Quem configura a rede no Linux

Em um sistema Linux, quem efetivamente envia e recebe pacotes é o kernel. Mas alguém precisa dizer ao kernel qual endereço usar em cada interface, pedir a configuração ao servidor DHCP, guardar a senha do Wi-Fi e reconectar quando o sinal volta. Esse papel cabe a um serviço de gerenciamento de rede, e há mais de um disponível [@ward2021 @debian_reference].

Nas estações de trabalho com ambiente gráfico das principais distribuições (Debian, Ubuntu, Fedora, Linux Mint e outras), o gerenciador é o **NetworkManager**. É ele que está por trás do ícone de rede do painel e das telas de configuração que você viu no Módulo 4. É também o foco desta aula.

Em servidores, o cenário varia. No Ubuntu Server, a configuração é declarada em arquivos YAML em `/etc/netplan/`, por uma ferramenta chamada Netplan, que repassa as definições ao serviço `systemd-networkd` ou ao NetworkManager [@ubuntu_docs]. Em instalações mínimas do Debian sem ambiente gráfico, é comum o método clássico do arquivo `/etc/network/interfaces`, do pacote `ifupdown` [@hertzog2022]. Fique tranquilo: os conceitos (endereço, máscara, *gateway*, DNS) são os mesmos em todos; muda apenas o lugar onde são escritos. Para saber qual gerenciador está ativo em uma máquina, a aula anterior já lhe deu a ferramenta:

```
$ systemctl is-active NetworkManager systemd-networkd
active
inactive
```

::: atencao
Nunca configure a mesma interface em dois gerenciadores ao mesmo tempo, por exemplo no NetworkManager e também em `/etc/network/interfaces`. Os dois vão disputar o controle, e o resultado são conexões que caem, endereços que mudam sozinhos e muita dor de cabeça. Descubra qual gerenciador a máquina usa e faça todas as alterações por ele.
:::

## Consultando a configuração atual

Antes de alterar qualquer coisa, aprenda a ler o estado da máquina. Os comandos a seguir são apenas de consulta e não exigem `sudo`.

### Interfaces e endereços: ip addr

O comando `ip`, do pacote `iproute2`, é a ferramenta atual para inspecionar e configurar a rede no nível do kernel. Ele substituiu os antigos `ifconfig` e `route`, que você ainda verá em tutoriais mais velhos e que nem vêm instalados em muitas distribuições [@ward2021]. O subcomando `addr` (ou apenas `a`) mostra interfaces e endereços:

```
$ ip addr
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
    inet6 ::1/128 scope host
2: enp3s0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 state DOWN
    link/ether 3c:52:82:aa:10:f4 brd ff:ff:ff:ff:ff:ff
3: wlp2s0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 state UP
    link/ether a4:c3:f0:5b:77:21 brd ff:ff:ff:ff:ff:ff
    inet 192.168.1.50/24 brd 192.168.1.255 scope global dynamic wlp2s0
       valid_lft 85012sec preferred_lft 85012sec
    inet6 fe80::a6c3:f0ff:fe5b:7721/64 scope link
```

Vamos ler com calma. Cada bloco numerado é uma interface:

- `lo` é o *loopback*, com o endereço `127.0.0.1`. Sempre existe.
- `enp3s0` é uma placa cabeada (o nome começa com `en`, de *ethernet*). Está marcada com `NO-CARRIER` e `state DOWN`: não há cabo conectado ou o equipamento da outra ponta está desligado. Repare que ela não tem linha `inet`, isto é, não tem endereço.
- `wlp2s0` é a placa sem fio (o nome começa com `wl`, de *wireless LAN*). Está `UP` com `LOWER_UP`, o que significa ativada e com enlace estabelecido. A linha `inet` mostra o endereço `192.168.1.50/24`, e a palavra `dynamic` revela que ele veio por DHCP.

A linha `link/ether` traz o **endereço MAC**, o identificador físico da placa, usado dentro da rede local. Os nomes das interfaces seguem um esquema previsível baseado na posição do hardware (`enp3s0` é a placa *ethernet* no barramento 3, *slot* 0); em máquinas virtuais e sistemas antigos, você pode encontrar nomes como `eth0` e `wlan0`. Para uma visão compacta, use `ip -br addr` (de *brief*):

```
$ ip -br addr
lo        UNKNOWN  127.0.0.1/8 ::1/128
enp3s0    DOWN
wlp2s0    UP       192.168.1.50/24 fe80::a6c3:f0ff:fe5b:7721/64
```

### Rotas: ip route

A tabela de rotas diz para onde o kernel envia cada pacote. Em uma estação simples, ela tem duas linhas que importam:

```
$ ip route
default via 192.168.1.1 dev wlp2s0 proto dhcp src 192.168.1.50 metric 600
192.168.1.0/24 dev wlp2s0 proto kernel scope link src 192.168.1.50
```

A segunda linha diz: "para falar com a rede `192.168.1.0/24`, envie diretamente pela interface `wlp2s0`". A primeira, iniciada por `default`, é a rota padrão: "para qualquer outro destino, entregue a `192.168.1.1`", que é o *gateway*. Se a linha `default` não existir, a máquina não tem como sair da rede local.

### Servidores DNS: resolvectl e /etc/resolv.conf

O arquivo tradicional que lista os servidores DNS é o `/etc/resolv.conf`. Em sistemas que usam o serviço `systemd-resolved`, como o Ubuntu, esse arquivo aponta para um resolvedor local (`127.0.0.53`), e os servidores reais são vistos com `resolvectl`:

```
$ resolvectl status wlp2s0
Link 3 (wlp2s0)
    Current Scopes: DNS
         Protocols: +DefaultRoute
Current DNS Server: 192.168.1.1
       DNS Servers: 192.168.1.1
```

Em qualquer caso, não edite o `/etc/resolv.conf` à mão em uma estação com NetworkManager: o arquivo é gerado automaticamente, e sua alteração será sobrescrita na próxima conexão. Os servidores DNS são definidos nas propriedades da conexão, como faremos adiante.

### Nome da máquina: hostname, hostnamectl e /etc/hosts

Toda máquina tem um nome (*hostname*), aquele que aparece no *prompt* depois do `@`. O comando `hostname` o exibe, e o `hostnamectl` mostra mais detalhes e permite alterá-lo de forma permanente:

```
$ hostnamectl
 Static hostname: notebook
       Icon name: computer-laptop
Operating System: Debian GNU/Linux 13 (trixie)
          Kernel: Linux 6.12.48+deb13-amd64
    Architecture: x86-64
$ sudo hostnamectl set-hostname recepcao-01
```

Use nomes curtos, em minúsculas, sem espaços nem acentos, com letras, números e hífen. Em uma rede com várias máquinas, um padrão de nomes (`recepcao-01`, `lab-07`, `secretaria`) facilita muito a vida. Depois de alterar o nome, ajuste também a linha correspondente em `/etc/hosts`.

O arquivo `/etc/hosts` é uma pequena tabela local de nomes, consultada **antes** do DNS. Cada linha associa um endereço a um ou mais nomes:

```
$ cat /etc/hosts
127.0.0.1       localhost
127.0.1.1       notebook
192.168.1.10    servidor servidor.escritorio.lan
192.168.1.20    impressora
```

As duas últimas linhas foram acrescentadas pela administradora para que seja possível escrever `ping servidor` em vez de decorar o número. É uma solução prática para redes pequenas, com um limite claro: o arquivo vale apenas para a máquina em que está. Com muitas máquinas, mantê-lo igual em todas torna-se inviável, e passa a valer a pena um servidor DNS local. Lembre-se também de que uma linha errada em `/etc/hosts` "engana" a máquina de forma silenciosa; ao investigar um nome que resolve para o lugar errado, olhe ali primeiro.

::: saiba A ordem de consulta de nomes
Quem decide que `/etc/hosts` é consultado antes do DNS é o arquivo `/etc/nsswitch.conf`, na linha que começa com `hosts:`. A palavra `files` representa o `/etc/hosts`, e `dns` representa os servidores DNS. O comando `getent hosts nome` faz a consulta respeitando essa ordem, exatamente como os programas comuns fazem; por isso ele é um bom teste para saber "como a minha máquina enxerga este nome".
:::

## Configurando com o NetworkManager

O NetworkManager trabalha com dois conceitos que convém separar. Um **dispositivo** (*device*) é a interface de rede: `enp3s0`, `wlp2s0`. Uma **conexão** (*connection*) é um perfil de configuração gravado: o nome da rede Wi-Fi e sua senha, ou a definição "nesta rede cabeada, use o endereço fixo tal". Um dispositivo pode ter vários perfis guardados (o Wi-Fi de casa, o do trabalho, o do celular), mas apenas um ativo por vez. Os perfis ficam em `/etc/NetworkManager/system-connections/`, legíveis apenas pelo root, porque contêm senhas.

Há três maneiras de conversar com o NetworkManager, e todas alteram os mesmos perfis. A figura a seguir as compara.

::: figura tipo=comparativo | titulo=Três interfaces para o NetworkManager
Interface gráfica | ícone do painel e Configurações; ideal no dia a dia; exige sessão gráfica; varia conforme o ambiente
nmtui | menus em modo texto; funciona por SSH; fácil para iniciantes; cobre o essencial
nmcli | linha de comando; funciona por SSH; serve para scripts; acesso a todas as opções
:::

### Pela interface gráfica

No GNOME, abra Configurações, depois Rede (para cabo) ou Wi-Fi. Ao clicar na engrenagem ao lado de uma conexão, surgem as abas Detalhes, Identidade, IPv4, IPv6 e Segurança [@gnome_help]. Na aba IPv4, o método "Automático (DHCP)" é o padrão; o método "Manual" libera os campos de endereço, máscara de rede e *gateway*, além dos servidores DNS. No KDE Plasma, o caminho equivalente é Configurações do Sistema, Conexões. Em qualquer ambiente, a alteração só passa a valer quando a conexão é reativada: desligue e religue a chave da conexão.

### Pelo nmtui

O `nmtui` (*NetworkManager text user interface*) oferece menus navegáveis com as setas, Tab e Enter, diretamente no terminal. Ao executá-lo, aparecem três opções: editar uma conexão, ativar uma conexão e definir o nome da máquina. É a opção mais confortável quando não há interface gráfica e você ainda não decorou a sintaxe do `nmcli`.

### Pelo nmcli

O `nmcli` é a interface de linha de comando. Comece pelas consultas:

```
$ nmcli device status
DEVICE   TYPE      STATE          CONNECTION
wlp2s0   wifi      conectado      CasaSilva
enp3s0   ethernet  indisponível   --
lo       loopback  conectado      lo
$ nmcli connection show
NAME            UUID                                  TYPE      DEVICE
CasaSilva       6f1c2a9e-3b1d-4c55-9d0e-7a2b8c4f1e10  wifi      wlp2s0
Conexão cabeada 0b9d7c12-8e44-3f0a-b1a6-2d5e9f3c7a88  ethernet  --
```

O primeiro comando lista os dispositivos e a que perfil cada um está ligado; o segundo lista os perfis gravados. Para ver tudo o que o NetworkManager sabe sobre um dispositivo (endereço, *gateway*, DNS), use `nmcli device show wlp2s0`.

### Conectando ao Wi-Fi pelo terminal

Para listar as redes sem fio ao alcance e conectar-se a uma delas:

```
$ nmcli device wifi list
IN-USE  SSID          MODE   CHAN  RATE        SIGNAL  BARS  SECURITY
*       CasaSilva     Infra  6     270 Mbit/s  78      ▂▄▆_  WPA2
        Vizinho_2G    Infra  11    130 Mbit/s  41      ▂▄__  WPA2
        Padaria-Free  Infra  1     65 Mbit/s   22      ▂___  --
$ nmcli --ask device wifi connect "CasaSilva"
Senha: ••••••••••••
Dispositivo "wlp2s0" ativado com sucesso.
```

A opção `--ask` faz o `nmcli` perguntar a senha em vez de recebê-la na linha de comando, onde ela ficaria gravada no histórico do shell. Uma vez conectado, o perfil é salvo e a reconexão passa a ser automática. Repare na rede `Padaria-Free`, sem nada na coluna `SECURITY`: é uma rede aberta, em que o tráfego entre o seu aparelho e o ponto de acesso não é cifrado. Voltaremos a esse cuidado na próxima aula.

Quando o Wi-Fi simplesmente não aparece, verifique se o rádio não está desligado (`nmcli radio wifi`, que deve responder `enabled`), se não há uma tecla ou chave física de modo avião acionada, e se o kernel reconheceu a placa (`ip -br link` deve listar uma interface `wl...`). Se a interface nem existe, o problema é de *driver* ou de *firmware*, tema tratado no Módulo 3.

### Endereço automático ou endereço fixo

O DHCP é a escolha certa para a grande maioria das máquinas: notebooks, celulares, computadores de usuários. Ele evita erros de digitação e conflitos, e adapta a máquina a qualquer rede em que ela entre. O endereço fixo é indicado para equipamentos que **outros precisam encontrar sempre no mesmo lugar**: um servidor de arquivos, uma impressora de rede, uma máquina acessada por SSH, um sistema de câmeras.

Existem duas formas de obter um endereço que não muda:

- **Configuração estática na máquina.** Você digita endereço, máscara, *gateway* e DNS no perfil de conexão. Funciona independentemente do roteador, mas exige cuidado para não escolher um endereço que o DHCP possa entregar a outro aparelho.
- **Reserva no servidor DHCP.** Na tela de administração do roteador, associa-se o endereço MAC da placa a um endereço IP. A máquina continua em modo automático e recebe sempre o mesmo endereço. Tem a vantagem de centralizar o controle; depende de o roteador oferecer o recurso.

::: atencao
Dois aparelhos com o mesmo endereço IP na mesma rede causam um **conflito**: ambos passam a ter conexão intermitente, e o defeito parece aleatório. Antes de fixar um endereço, consulte na administração do roteador qual é a faixa distribuída pelo DHCP (por exemplo, de `192.168.1.100` a `192.168.1.200`) e escolha um endereço fora dela. Mantenha uma planilha simples com os endereços fixos da rede e a quem pertencem.
:::

### Endereço fixo: exemplo resolvido com o nmcli

::: exemplo Fixando o endereço do computador da recepção
Em um escritório de contabilidade, o computador da recepção compartilha a impressora e precisa ter sempre o endereço `192.168.1.20`. O roteador é `192.168.1.1` e distribui por DHCP a faixa de 100 a 200. A responsável anota primeiro a situação atual e depois altera o perfil da conexão cabeada:

```
$ nmcli -g NAME,DEVICE connection show --active
Conexão cabeada 1:enp3s0
$ ip -br addr show enp3s0
enp3s0    UP    192.168.1.137/24
$ sudo nmcli connection modify "Conexão cabeada 1" \
    ipv4.method manual \
    ipv4.addresses 192.168.1.20/24 \
    ipv4.gateway 192.168.1.1 \
    ipv4.dns 192.168.1.1
$ sudo nmcli connection up "Conexão cabeada 1"
Conexão ativada com sucesso
$ ip -br addr show enp3s0
enp3s0    UP    192.168.1.20/24
$ ip route | head -n 1
default via 192.168.1.1 dev enp3s0 proto static metric 100
$ ping -c 2 192.168.1.1
```

O `connection modify` grava as quatro informações no perfil; a barra invertida no fim de cada linha apenas continua o comando na linha seguinte. O `connection up` reaplica o perfil. As três verificações finais conferem o endereço, a rota padrão (agora marcada como `static`) e a comunicação com o roteador. Para voltar ao modo automático, bastaria:

```
$ sudo nmcli connection modify "Conexão cabeada 1" ipv4.method auto \
    ipv4.addresses "" ipv4.gateway "" ipv4.dns ""
$ sudo nmcli connection up "Conexão cabeada 1"
```
:::

Os quatro erros mais comuns na configuração manual são: esquecer a máscara (o `/24`), errar o *gateway* (a máquina fala com os vizinhos, mas não sai para a internet), esquecer o DNS (o `ping` para números funciona, mas nomes não resolvem) e alterar o perfil sem reativá-lo (a mudança "não pega"). Se você estiver fazendo a alteração a distância, por SSH, redobre a atenção: um endereço errado derruba a sua própria conexão, e será preciso ir até a máquina para corrigir.

## Testando conectividade e nomes

### ping: há alguém do outro lado?

O `ping` envia pequenas mensagens de teste (do protocolo ICMP) a um destino e mede o tempo que a resposta leva para voltar. No Linux, ele continua indefinidamente até você apertar Ctrl+C; a opção `-c` define a quantidade de envios.

```
$ ping -c 4 192.168.1.1
PING 192.168.1.1 (192.168.1.1) 56(84) bytes of data.
64 bytes from 192.168.1.1: icmp_seq=1 ttl=64 time=1.92 ms
64 bytes from 192.168.1.1: icmp_seq=2 ttl=64 time=2.31 ms
64 bytes from 192.168.1.1: icmp_seq=3 ttl=64 time=1.87 ms
64 bytes from 192.168.1.1: icmp_seq=4 ttl=64 time=2.05 ms

--- 192.168.1.1 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3005ms
rtt min/avg/max/mdev = 1.870/2.037/2.310/0.171 ms
```

Três informações interessam: se houve resposta, o tempo de ida e volta (`time`, em milissegundos) e a perda de pacotes no resumo final. Em uma rede local cabeada, espera-se tempo de poucos milissegundos e perda zero. Tempos que oscilam muito ou perda acima de zero em um teste dentro de casa apontam para sinal de Wi-Fi fraco, cabo defeituoso ou equipamento sobrecarregado.

As mensagens de erro do `ping` também ensinam. "Destination Host Unreachable" (destino inacessível) significa que a sua máquina, ou o roteador, não encontrou o destino na rede local. "Network is unreachable" (rede inacessível) significa que não há rota: provavelmente falta endereço ou *gateway*. "Temporary failure in name resolution" (falha temporária na resolução de nomes) não é problema de conexão, e sim de DNS. E silêncio total seguido de 100% de perda pode significar que o destino está desligado ou, simplesmente, que está configurado para não responder a `ping`, o que é comum em servidores na internet. Por isso, nunca conclua "o site está fora do ar" com base apenas em um `ping` sem resposta.

### tracepath e traceroute: por onde os pacotes passam

Entre a sua máquina e um servidor distante há vários roteadores. O `tracepath` (instalado por padrão no Debian e no Ubuntu, no pacote `iputils-tracepath`) e o `traceroute` (pacote de mesmo nome) mostram a sequência de saltos:

```
$ tracepath -n debian.org
 1?: [LOCALHOST]                      pmtu 1500
 1:  192.168.1.1                       2.104ms
 2:  100.64.12.1                       8.730ms
 3:  203.0.113.45                     11.925ms
 4:  no reply
 5:  198.51.100.9                     24.310ms
 ...
```

A opção `-n` mostra números em vez de nomes, o que torna a saída mais rápida. O primeiro salto é o seu roteador; os seguintes pertencem ao provedor e às redes intermediárias. Linhas com "no reply" são normais: muitos roteadores não respondem a esse tipo de sondagem. A utilidade prática para o iniciante é localizar **onde** o caminho se interrompe: se nem o salto 1 responde, o problema está na sua rede; se o caminho morre logo depois do roteador, o problema está, provavelmente, no provedor, e é hora de ligar para o suporte com essa informação em mãos. Os endereços do exemplo pertencem a faixas reservadas para documentação e são meramente ilustrativos.

### Consultas DNS: dig, nslookup, resolvectl e getent

Para testar especificamente a resolução de nomes, a ferramenta mais completa é o `dig`, do pacote `dnsutils` (em algumas versões, `bind9-dnsutils`):

```
$ dig +short debian.org
151.101.2.132
151.101.66.132
$ dig +short debian.org @192.168.1.1
151.101.2.132
151.101.66.132
```

A opção `+short` reduz a saída ao essencial: os endereços associados ao nome (os números do exemplo são ilustrativos e mudam com o tempo). O `@192.168.1.1` dirige a pergunta a um servidor específico, o que permite comparar: se o servidor do roteador não responde, mas outro responde, o defeito está no DNS do roteador ou do provedor. Sem o `+short`, o `dig` mostra a consulta completa, com o tempo de resposta e o servidor que respondeu, informações úteis quando você avançar nos estudos.

O `nslookup nome` faz uma consulta parecida, com saída mais simples, e existe também em outros sistemas operacionais. Em máquinas com `systemd-resolved`, `resolvectl query nome` consulta pelo resolvedor do sistema. E o `getent hosts nome`, já apresentado, é o que mais se aproxima do comportamento dos programas, pois inclui o `/etc/hosts`.

::: exemplo Conexão boa, nomes ruins
A `maria` não consegue abrir nenhum site, e o `apt update` falha com mensagens de "falha temporária ao resolver". Ela testa:

```
$ ping -c 2 192.168.1.1
2 packets transmitted, 2 received, 0% packet loss, time 1001ms
$ ping -c 2 151.101.2.132
2 packets transmitted, 2 received, 0% packet loss, time 1002ms
$ ping -c 2 debian.org
ping: debian.org: Falha temporária na resolução de nome
$ resolvectl status wlp2s0 | grep "DNS Servers"
       DNS Servers: 192.168.1.250
```

O roteador responde e um endereço externo também: há internet. Só os nomes falham. O servidor DNS configurado é `192.168.1.250`, um endereço que não existe mais na rede (era de um equipamento antigo e ficou digitado no perfil). Ela corrige o perfil com `nmcli connection modify "CasaSilva" ipv4.dns "" ipv4.ignore-auto-dns no`, reativa a conexão, e a máquina volta a usar o DNS informado pelo DHCP. Diagnóstico em quatro comandos, sem reiniciar nada.
:::

### ss: quais portas estão abertas na minha máquina

O comando `ss` (*socket statistics*) lista as conexões e as portas em que há programas escutando. Ele substitui o antigo `netstat`. A combinação mais útil é:

```
$ sudo ss -tulnp
Netid State  Local Address:Port  Peer Address:Port Process
udp   UNCONN 0.0.0.0:5353        0.0.0.0:*     users:(("avahi-daemon"
udp   UNCONN 127.0.0.53%lo:53    0.0.0.0:*     users:(("systemd-resol
tcp   LISTEN 0.0.0.0:22          0.0.0.0:*     users:(("sshd",pid=812
tcp   LISTEN 127.0.0.1:631       0.0.0.0:*     users:(("cupsd",pid=91
tcp   LISTEN [::]:22             [::]:*        users:(("sshd",pid=812
```

As opções significam: `-t` TCP, `-u` UDP, `-l` apenas portas em escuta, `-n` números em vez de nomes e `-p` o processo dono (que exige `sudo` para ver processos de outros usuários). A coluna que mais interessa é `Local Address:Port`. Compare duas linhas: o `sshd` escuta em `0.0.0.0:22`, isto é, em **todas** as interfaces, e portanto aceita conexões vindas da rede; o `cupsd` escuta em `127.0.0.1:631`, apenas no *loopback*, e portanto só atende a própria máquina. Essa diferença é fundamental para a segurança e será retomada na próxima aula, quando configurarmos o *firewall*. Por ora, guarde a pergunta que o `ss` responde: "o que a minha máquina está oferecendo à rede?".

O quadro a seguir resume as ferramentas de consulta e teste vistas até aqui, associando cada uma à pergunta que ela responde.

::: quadro titulo=Ferramentas de rede e as perguntas que respondem | fonte=@manpages
| Pergunta | Comando |
|---|---|
| Quais interfaces e endereços eu tenho? | `ip -br addr` |
| Qual é o meu *gateway*? | `ip route` |
| Quais servidores DNS estou usando? | `resolvectl status` ou `cat /etc/resolv.conf` |
| O destino responde? | `ping -c 4 destino` |
| Onde o caminho se interrompe? | `tracepath -n destino` |
| O nome é traduzido corretamente? | `dig +short nome` ou `getent hosts nome` |
| Que portas minha máquina oferece? | `sudo ss -tulnp` |
| Qual perfil está ativo? | `nmcli device status` |
:::

## Acesso remoto com SSH

### O que é e por que importa

O **SSH** (*Secure Shell*) é o protocolo padrão para administrar máquinas Linux a distância. Com ele, você abre um terminal em outro computador como se estivesse sentado diante dele, e toda a comunicação, incluindo a senha, trafega cifrada. A implementação usada pelas distribuições é o OpenSSH, mantido pelo projeto OpenBSD [@openssh]. Praticamente todo trabalho profissional com servidores, nuvem e equipamentos embarcados passa por SSH; por isso, dominá-lo é um divisor de águas [@nemeth2018 @barrett2024].

Há dois lados. O **cliente** (comando `ssh`, pacote `openssh-client`) já vem instalado em quase toda distribuição. O **servidor** (programa `sshd`, pacote `openssh-server`) precisa ser instalado na máquina que será acessada:

```
$ sudo apt install openssh-server
$ systemctl status ssh
```

No Debian e no Ubuntu, a unidade se chama `ssh`; na família Red Hat, `sshd`. Em versões recentes do Ubuntu, o serviço pode ser ativado sob demanda por uma unidade `ssh.socket`, de modo que o `status` do serviço apareça inativo até a primeira conexão; isso é normal.

::: atencao
Instale o servidor SSH apenas nas máquinas que realmente precisam ser acessadas a distância. Um serviço que não existe não pode ser atacado. Em um notebook pessoal que nunca será administrado remotamente, o `openssh-server` é desnecessário.
:::

### A primeira conexão

A sintaxe é `ssh usuario@maquina`, em que a máquina pode ser um endereço IP ou um nome. Na primeira conexão a um servidor, ocorre um diálogo importante:

```
$ ssh maria@192.168.1.10
The authenticity of host '192.168.1.10 (192.168.1.10)' can't be
established.
ED25519 key fingerprint is SHA256:Zk3v9p0Qm1yXb7N2aTqHc5WfL8eR4sUdJ6oGi
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.1.10' (ED25519) to the list of known
hosts.
maria@192.168.1.10's password:
maria@servidor:~$
```

O cliente está dizendo: "nunca vi este servidor; a impressão digital (*fingerprint*) da chave dele é esta; confia?". Em uma rede em que você controla as duas pontas, responda `yes`; em ambientes mais críticos, confira a impressão digital com quem administra o servidor. A chave do servidor é então gravada em `~/.ssh/known_hosts`, e nas próximas conexões o cliente a compara em silêncio. Depois vem a senha do usuário **na máquina remota**, e o *prompt* muda: agora você está em `servidor`. Tudo o que digitar será executado lá. Para encerrar, use `exit` ou Ctrl+D.

Se algum dia aparecer um aviso em letras maiúsculas dizendo que a identificação do servidor mudou (*REMOTE HOST IDENTIFICATION HAS CHANGED*), pare. A explicação inocente é que o servidor foi reinstalado ou que o endereço foi reaproveitado por outra máquina; a explicação perigosa é que alguém está se passando pelo servidor. Confirme com o responsável antes de remover a linha antiga (`ssh-keygen -R endereço`) e aceitar a nova chave.

Também é possível executar um único comando remoto, sem abrir sessão interativa:

```
$ ssh maria@192.168.1.10 "df -h /home; uptime"
```

### Copiando arquivos: scp, sftp e rsync

O `scp` (*secure copy*) copia arquivos entre máquinas usando SSH. A sintaxe imita a do `cp`, com o acréscimo de `usuario@maquina:` antes do caminho remoto:

```
$ scp relatorio.pdf maria@192.168.1.10:/home/maria/Documentos/
relatorio.pdf                        100%  412KB   9.8MB/s   00:00
$ scp maria@192.168.1.10:backup/notas.ods .
$ scp -r Projetos/ maria@192.168.1.10:~/
```

O primeiro comando envia um arquivo; o segundo traz um arquivo do servidor para o diretório atual (o ponto final); o terceiro envia um diretório inteiro, com `-r`. Não esqueça os dois-pontos: sem eles, o `scp` entende o destino como um nome de arquivo local e faz uma cópia na própria máquina, com um nome estranho. Para sessões interativas de transferência, existe o `sftp`, e muitos gerenciadores de arquivos gráficos aceitam endereços no formato `sftp://maria@192.168.1.10/` na barra de localização. Para sincronizar diretórios grandes, o `rsync` que você estudou no Módulo 6 funciona sobre SSH com a mesma notação: `rsync -av Documentos/ maria@192.168.1.10:backup/Documentos/`.

### Autenticação por chaves

Senhas podem ser adivinhadas, observadas ou reutilizadas. O SSH oferece um método mais forte e, ao mesmo tempo, mais cômodo: o **par de chaves**. Você gera duas chaves matematicamente relacionadas. A **chave privada** fica somente no seu computador e nunca deve sair dele. A **chave pública** pode ser copiada para qualquer servidor. Na conexão, o servidor propõe um desafio que só quem possui a chave privada consegue resolver; nenhuma senha trafega pela rede [@openssh @ward2021]. A figura a seguir mostra as etapas.

::: figura tipo=fluxo | titulo=Autenticação SSH com par de chaves | fonte=@openssh
Gerar: ssh-keygen cria a chave privada e a chave pública no cliente
Instalar: ssh-copy-id grava a chave pública em authorized_keys no servidor
Conectar: o cliente pede acesso e informa qual chave pública deseja usar
Desafiar: o servidor exige uma prova que depende da chave privada
Provar: o cliente responde usando a chave privada, que nunca é enviada
Entrar: o servidor confere a prova com a chave pública e libera a sessão
:::

Para gerar o par, use o `ssh-keygen`. O tipo recomendado atualmente pela documentação do OpenSSH é o Ed25519:

```
$ ssh-keygen -t ed25519 -C "maria@notebook"
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/maria/.ssh/id_ed25519):
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/maria/.ssh/id_ed25519
Your public key has been saved in /home/maria/.ssh/id_ed25519.pub
```

Aceite o local padrão com Enter. A **frase secreta** (*passphrase*) cifra a chave privada no disco: se alguém copiar o arquivo, não conseguirá usá-lo sem ela. Defina uma. Em sessões gráficas, um agente de chaves memoriza a frase depois da primeira digitação, de modo que você não precisa repeti-la a cada conexão. O resultado são dois arquivos: `id_ed25519` (privada, com permissão `600`) e `id_ed25519.pub` (pública).

Em seguida, instale a chave pública no servidor com o `ssh-copy-id`, que pede a senha uma última vez:

```
$ ssh-copy-id maria@192.168.1.10
Number of key(s) added: 1
$ ssh maria@192.168.1.10
maria@servidor:~$
```

A partir de então, a conexão acontece sem senha da conta (apenas com a frase secreta da chave, se o agente ainda não a tiver memorizado). O que o `ssh-copy-id` faz é acrescentar o conteúdo do arquivo `.pub` ao arquivo `~/.ssh/authorized_keys` da conta remota, criando-o com as permissões corretas.

::: exemplo Quando a chave não é aceita
A `maria` copiou a chave manualmente, com um editor, e o servidor continua pedindo senha. A causa mais comum são permissões frouxas: por segurança, o `sshd` ignora chaves quando o diretório pessoal, o `~/.ssh` ou o `authorized_keys` podem ser alterados por outros usuários. No servidor, ela confere e corrige, aplicando o que aprendeu no Módulo 6:

```
$ ls -ld ~ ~/.ssh ~/.ssh/authorized_keys
drwxr-xr-x 18 maria maria 4096 nov 30 14:02 /home/maria
drwxrwxr-x  2 maria maria 4096 nov 30 14:05 /home/maria/.ssh
-rw-rw-r--  1 maria maria   96 nov 30 14:05 /home/maria/.ssh/authorized
$ chmod 700 ~/.ssh
$ chmod 600 ~/.ssh/authorized_keys
```

O grupo tinha permissão de escrita em ambos. Depois do ajuste, a chave passa a ser aceita. Para investigar outros casos, `ssh -v maria@192.168.1.10` mostra, do lado do cliente, cada etapa da negociação, e `sudo journalctl -u ssh -n 20`, do lado do servidor, mostra o motivo da recusa.
:::

### Cuidados com o servidor SSH

Um servidor SSH exposto à internet recebe tentativas automáticas de adivinhar senhas o tempo todo. Mesmo em rede interna, alguns cuidados são baratos e eficazes. As configurações ficam em `/etc/ssh/sshd_config` (e em arquivos do diretório `/etc/ssh/sshd_config.d/`); depois de alterá-las, valide com `sudo sshd -t`, que apenas testa a sintaxe, e reinicie o serviço.

- **Não permita login direto do root.** A diretiva `PermitRootLogin no` obriga a entrar com um usuário comum e usar `sudo`, o que deixa rastro de quem fez o quê.
- **Prefira chaves a senhas.** Depois de confirmar que o acesso por chave funciona, `PasswordAuthentication no` desativa o login por senha e elimina os ataques de adivinhação. Teste em uma segunda sessão antes de fechar a primeira, para não se trancar do lado de fora.
- **Use senhas fortes e exclusivas** enquanto a autenticação por senha estiver ativa, conforme as recomendações do CERT.br que você viu no Módulo 6 [@certbr].
- **Mantenha o sistema atualizado**, como aprendeu no Módulo 7.
- **Não exponha o SSH à internet sem necessidade.** Se for indispensável, combine chaves, *firewall* e, de preferência, uma rede privada virtual; são temas para estudo posterior.
- **Proteja a chave privada.** Nunca a envie por e-mail ou mensageiro, nunca a guarde em pasta compartilhada. Se o notebook for perdido, remova a linha correspondente do `authorized_keys` em todos os servidores.

::: saiba Atalhos com ~/.ssh/config
Para não digitar usuário e endereço toda vez, crie o arquivo `~/.ssh/config` com blocos como este:

```
Host servidor
    HostName 192.168.1.10
    User maria
    IdentityFile ~/.ssh/id_ed25519
```

Depois disso, `ssh servidor` e `scp arquivo servidor:` funcionam com o apelido. O arquivo aceita muitas outras opções, descritas em `man ssh_config`.
:::

## Compartilhamento de arquivos em rede

O SSH resolve bem a troca de arquivos entre máquinas Linux administradas por você. Para pastas compartilhadas de uso contínuo, acessadas por vários usuários como se fossem pastas locais, existem protocolos próprios. Aqui vamos apenas situá-los, para que você saiba o que pesquisar quando precisar.

O **SMB** (também chamado de CIFS) é o protocolo de compartilhamento nativo do Windows. No Linux, ele é implementado pelo projeto **Samba**, que permite tanto acessar pastas compartilhadas por máquinas Windows quanto oferecer pastas a elas. Como usuário, você já consegue acessar um compartilhamento existente pelo gerenciador de arquivos, digitando `smb://servidor/pasta` na barra de localização, como viu no Módulo 4. Montar um servidor Samba envolve definir compartilhamentos em `/etc/samba/smb.conf`, criar usuários do Samba e ajustar permissões e *firewall* [@hertzog2022 @nemeth2018].

O **NFS** (*Network File System*) é o protocolo tradicional de compartilhamento entre sistemas Unix e Linux. O servidor declara os diretórios exportados em `/etc/exports`, e os clientes os montam na árvore de diretórios, por exemplo em `/mnt/dados`. É simples e eficiente em redes confiáveis compostas apenas de máquinas Linux, mas exige atenção à correspondência de UIDs entre as máquinas e ao controle de quem pode montar.

Para trocas ocasionais em casa, considere alternativas mais simples: o `scp` e o `sftp` já vistos, um pendrive, ou o recurso de compartilhamento do próprio ambiente gráfico. A regra de ouro é a mesma dos serviços em geral: só ative um compartilhamento se houver necessidade, restrinja-o às pessoas certas e nunca o exponha diretamente à internet.

## Roteiro de diagnóstico: estou sem internet

Chegou a hora de juntar as peças. O método consiste em subir pelas camadas da figura apresentada no início da aula, de baixo para cima, testando uma coisa de cada vez. A vantagem de seguir sempre a mesma ordem é que cada teste que passa elimina uma camada inteira de suspeitas [@kurose2021 @debian_reference].

1. **Dispositivo e enlace.** Execute `ip -br link` e `nmcli device status`. A interface existe? Está `UP`? No cabo, há `NO-CARRIER`? Então verifique o cabo, a porta do roteador e as luzes do conector. No Wi-Fi, a máquina está associada à rede certa? O modo avião está desligado?
2. **Endereço.** Execute `ip -br addr`. Há um endereço IPv4 na interface, coerente com a rede (por exemplo, `192.168.1.x`)? Se não há endereço, o DHCP não respondeu: reative a conexão (`nmcli connection up nome`) e, se persistir, reinicie o roteador. Um endereço começando por `169.254` indica que a máquina desistiu de esperar o DHCP e atribuiu a si mesma um endereço provisório.
3. **Gateway.** Execute `ip route` e veja se existe a linha `default`. Em seguida, `ping -c 3` no endereço do *gateway*. Se o roteador não responde, o problema está entre a sua máquina e ele: sinal fraco, cabo, roteador travado, endereço fixo configurado errado.
4. **Saída para a internet.** Faça `ping -c 3` em um endereço IP externo que você saiba que responde, por exemplo o de um servidor DNS público que você utilize. Se o *gateway* responde e o endereço externo não, o defeito está do roteador para fora: o enlace do provedor. Confira as luzes do modem e, se necessário, acione o suporte.
5. **Nomes.** Faça `ping -c 3 debian.org` ou `dig +short debian.org`. Se números funcionam e nomes não, o problema é o DNS: confira os servidores com `resolvectl status` e teste outro servidor com `dig @endereço`.
6. **Aplicação.** Se tudo acima funciona e apenas um programa ou um site falha, o problema está na camada de cima: um *proxy* configurado indevidamente no navegador, o relógio da máquina errado (que invalida certificados de sites seguros; confira com `timedatectl`), um *firewall* bloqueando a porta ou o próprio site fora do ar. Teste com outro navegador e com outra máquina da mesma rede.

A figura a seguir resume o percurso e a conclusão de cada falha.

::: figura tipo=fluxo | titulo=Diagnóstico de rede em camadas, de baixo para cima
Enlace: ip -br link sem UP ou com NO-CARRIER indica cabo, Wi-Fi ou placa
Endereço: ip -br addr sem IPv4 indica falha do DHCP ou perfil incorreto
Gateway: ping no roteador sem resposta indica problema na rede local
Internet: ping em IP externo sem resposta indica falha do provedor
Nomes: IP responde e nome não resolve indica problema de DNS
Aplicação: só um programa falha indica proxy, relógio, firewall ou o próprio site
:::

Dois conselhos de quem já passou muitas horas nisso. Primeiro: teste com uma segunda máquina ou com o celular na mesma rede; se todos estão sem acesso, o problema não é do seu computador, e você economiza todo o roteiro. Segundo: mude uma coisa de cada vez e anote o que fez. Trocar o cabo, reiniciar o roteador e alterar o DNS ao mesmo tempo até pode resolver, mas você não saberá o que estava errado, e o problema voltará sem que você tenha aprendido nada com ele.

## Atividades de aprendizagem

### Atividade prática

Você vai inventariar a configuração de rede da sua máquina, alterar um perfil com segurança e praticar o acesso remoto. Para a parte de SSH, o ideal é usar duas máquinas: seu computador e a máquina virtual do Módulo 3 com a rede em modo *bridge* (ou duas máquinas virtuais na mesma rede interna). Se só tiver uma máquina, faça as conexões SSH para `localhost`. Reserve cerca de uma hora e meia e registre comandos e resultados em um arquivo de texto.

1. Execute `ip -br link`, `ip -br addr` e `ip route`. Anote: nome das interfaces, qual está ativa, endereço e máscara, endereço do *gateway*. Diga se o endereço é privado e a qual faixa do RFC 1918 pertence.
2. Descubra os servidores DNS em uso com `resolvectl status` (ou `cat /etc/resolv.conf`). Consulte `hostnamectl` e o conteúdo de `/etc/hosts`.
3. Execute `nmcli device status` e `nmcli connection show`. Identifique o perfil ativo e veja seus detalhes com `nmcli connection show "NOME"`, usando o `less` e procurando as linhas que começam com `ipv4`.
4. Teste a conectividade em camadas: `ping -c 4` no *gateway*, em um endereço IP externo e em um nome. Anote os tempos médios de cada teste e compare-os.
5. Execute `tracepath -n` para um site de sua escolha e conte quantos saltos aparecem. Identifique qual salto é o seu roteador.
6. Instale o `dnsutils` se necessário e compare as saídas de `dig +short debian.org`, `nslookup debian.org` e `getent hosts debian.org`.
7. Acrescente, com `sudoedit /etc/hosts`, uma linha associando o endereço do seu roteador ao nome `roteador`. Teste com `ping -c 2 roteador` e com `getent hosts roteador`. Explique por que `dig roteador` não encontra esse nome.
8. Na máquina que fará o papel de servidor, instale o `openssh-server` e confirme com `sudo ss -tlnp` que há um processo escutando na porta 22. Da outra máquina, conecte-se com `ssh usuario@endereço`, observe a pergunta sobre a impressão digital e execute `hostname` e `who` na sessão remota.
9. Gere um par de chaves com `ssh-keygen -t ed25519`, com frase secreta. Instale a chave pública com `ssh-copy-id` e conecte-se novamente. Em seguida, copie um arquivo para o servidor com `scp` e traga outro de volta.
10. Opcional, somente na máquina virtual: altere o perfil para endereço manual com `nmcli connection modify`, reative, confira com `ip -br addr` e `ping`, e depois retorne ao modo automático. Tire um *snapshot* antes, como aprendeu no Módulo 3.

### Exercícios de fixação

**Questão 1.** Explique a função de cada um dos quatro parâmetros de uma configuração IPv4 manual: endereço, máscara, *gateway* e DNS. O que deixa de funcionar quando cada um deles está errado?

**Questão 2.** Qual dos endereços abaixo NÃO pertence a uma faixa privada definida no RFC 1918?
a) 10.20.30.40
b) 172.20.1.5
c) 192.168.100.7
d) 200.150.10.3

**Questão 3.** Na saída de `ip addr`, uma interface cabeada aparece com `NO-CARRIER` e `state DOWN`, sem linha `inet`. O que isso indica e qual é a primeira verificação a fazer?

**Questão 4.** Um usuário consegue `ping 192.168.1.1` e `ping` em um endereço IP externo, mas `ping debian.org` devolve "falha temporária na resolução de nome". Em que camada está o problema? Cite dois comandos para investigá-lo.

**Questão 5.** Diferencie dispositivo e conexão (perfil) no NetworkManager e explique por que é preciso reativar a conexão depois de um `nmcli connection modify`.

**Questão 6.** Na autenticação SSH por chaves, qual arquivo fica no cliente, qual é copiado para o servidor e em que arquivo do servidor ele é gravado? Por que a chave privada deve ter frase secreta?

**Questão 7.** Na saída de `ss -tlnp`, um serviço escuta em `127.0.0.1:631` e outro em `0.0.0.0:22`. Qual deles pode ser acessado por outras máquinas da rede? Justifique.

**Questão 8.** Em que situações é preferível um endereço fixo a um endereço obtido por DHCP? Que cuidado evita conflitos de endereço?

### Pesquisa complementar orientada

1. Na Referência Debian, localize o capítulo sobre configuração de rede e faça um quadro comparando as formas de configuração descritas ali (NetworkManager, systemd-networkd e o método clássico com `ifupdown`), indicando para que tipo de máquina cada uma é sugerida.
2. Leia o texto do RFC 1918 no site do RFC Editor (seção que apresenta os três blocos de endereços) e escreva um parágrafo explicando, com suas palavras, a motivação para reservar endereços privados e as vantagens e desvantagens apontadas pelo documento.
3. No site oficial do OpenSSH, consulte as páginas de manual `ssh-keygen` e `sshd_config`. Liste cinco diretivas do `sshd_config` relacionadas à segurança, com o valor padrão e o efeito de cada uma.

## Resumo da aula

Você conheceu as peças mínimas de uma conexão: o endereço IP identifica a interface, a máscara separa a parte de rede da parte de máquina, o *gateway* é a saída para outras redes, o DNS traduz nomes em números e o DHCP entrega tudo isso automaticamente. Viu que as redes domésticas usam endereços privados e que o roteador faz a tradução para o mundo externo, e que as portas distinguem os serviços de uma mesma máquina.

Aprendeu a ler o estado da rede com `ip addr`, `ip route`, `resolvectl` e `hostnamectl`, a configurar perfis no NetworkManager pela interface gráfica, pelo `nmtui` e pelo `nmcli`, e a fixar um endereço com consciência dos riscos. Testou conectividade com `ping` e `tracepath`, nomes com `dig` e `getent`, e portas com `ss`.

Com o SSH, passou a administrar máquinas a distância, copiar arquivos com `scp` e autenticar-se com chaves, o método mais seguro e prático. Por fim, organizou tudo em um roteiro de diagnóstico em camadas, que transforma o vago "estou sem internet" em uma sequência de perguntas com resposta objetiva.

- Endereço, máscara, *gateway* e DNS são os quatro parâmetros de uma configuração IPv4.
- As faixas privadas são `10.0.0.0/8`, `172.16.0.0/12` e `192.168.0.0/16`.
- `ip -br addr` e `ip route` mostram o estado real; `nmcli` mostra e altera os perfis.
- Nunca configure a mesma interface em dois gerenciadores de rede.
- Endereço fixo só para o que precisa ser encontrado, e sempre fora da faixa do DHCP.
- Números funcionam e nomes não: o problema é DNS.
- `ss -tulnp` revela o que a máquina oferece à rede; `0.0.0.0` é diferente de `127.0.0.1`.
- No SSH, a chave privada nunca sai do cliente; a pública vai para `authorized_keys`.
- Diagnóstico de baixo para cima: enlace, endereço, *gateway*, internet, nomes, aplicação.
- Mude uma coisa de cada vez e anote.

## Estudo de caso

Caso fictício elaborado para fins didáticos; nomes de pessoas e de empresas não correspondem a entidades reais.

**Contexto.** O escritório Prado e Lacerda Contabilidade, em Campina Grande, tem seis computadores com Linux, uma impressora multifuncional de rede e um computador mais antigo, apelidado de "arquivo", onde ficam as pastas dos clientes. A rede é a do roteador fornecido pelo provedor, que distribui endereços por DHCP. Quem dá suporte, nas horas vagas, é Jussara Prado, sócia do escritório, que estudou Linux por conta própria.

**Problema.** Às vésperas do prazo de entrega de declarações, dois problemas aparecem na mesma semana. Primeiro: em alguns dias, ninguém consegue abrir as pastas do "arquivo", e a solução caseira tem sido desligar e ligar a máquina. Segundo: a estagiária Rafaela relata que seu computador "fica sem internet de vez em quando", enquanto os outros funcionam.

Jussara começa pelo "arquivo". Os computadores acessam as pastas por um endereço anotado em um papel colado no monitor: `192.168.0.108`. Ao executar `ip -br addr` na máquina, ela vê `192.168.0.131/24`. O endereço mudou. Ela entende o que acontece: a máquina recebe o endereço por DHCP; depois de ficar desligada no fim de semana, o empréstimo expira, e o roteador pode entregar outro número. Reiniciar "resolvia" apenas quando, por sorte, o endereço antigo era devolvido.

Para a máquina de Rafaela, ela aplica o roteiro em camadas. O enlace está ativo e há um endereço: `192.168.0.50/24`, marcado sem a palavra `dynamic`. O `ping` no roteador funciona, mas com perdas de 30 a 40%. Jussara estranha o endereço e consulta o perfil com `nmcli connection show`: o método IPv4 está como `manual`. Rafaela explica que um amigo configurou assim "para a internet ficar mais rápida". Na tela de administração do roteador, Jussara verifica que a faixa do DHCP vai de `192.168.0.2` a `192.168.0.254`, ou seja, inclui o `.50`. Na lista de aparelhos conectados, o `.50` aparece atribuído ao celular de um dos sócios. É um conflito de endereços: quando o celular está no escritório, os dois aparelhos disputam o mesmo número.

**Análise.** Os dois problemas têm a mesma raiz: endereços definidos sem planejamento. Um equipamento que precisava de endereço estável estava em modo automático, e um equipamento comum estava com endereço fixo dentro da faixa do DHCP. Jussara resolve assim: no roteador, reduz a faixa do DHCP para `.100` a `.200`, reservando os endereços abaixo de 100 para equipamentos fixos. No "arquivo", define com o `nmcli` o endereço `192.168.0.10`; na impressora, pelo painel do próprio equipamento, o `192.168.0.20`. Na máquina de Rafaela, devolve o perfil ao modo automático. Em cada computador do escritório, acrescenta ao `/etc/hosts` as linhas `192.168.0.10 arquivo` e `192.168.0.20 impressora`, para que ninguém mais dependa de papel colado no monitor. Por fim, cria uma planilha com os endereços fixos, o equipamento e a data, e aproveita para instalar o `openssh-server` no "arquivo", com autenticação por chave, para poder verificar a máquina de casa da rede interna sem precisar ir até a sala.

**Questões para reflexão**

1. Por que reiniciar o "arquivo" às vezes resolvia o problema e às vezes não? Que evidência Jussara usou para descartar a explicação de "defeito na máquina"?
2. Jussara optou por configurar o endereço fixo na própria máquina. Qual seria a alternativa usando o roteador, e que vantagens e desvantagens cada abordagem tem em um escritório pequeno?
3. A ideia de que endereço fixo deixa "a internet mais rápida" faz sentido? Que riscos essa configuração trouxe para a rede do escritório?
4. O uso do `/etc/hosts` em seis máquinas é sustentável? A partir de que tamanho de rede você consideraria outra solução, e qual?
5. Que cuidados de segurança Jussara deve observar ao habilitar o SSH em uma máquina que guarda documentos de clientes?
