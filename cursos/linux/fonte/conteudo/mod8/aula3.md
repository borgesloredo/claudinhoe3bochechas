# Segurança básica e manutenção do sistema

## Objetivos de aprendizagem

- Aplicar os princípios de privilégio mínimo, atualização constante, defesa em camadas e backup na administração de uma estação Linux.
- Adotar boas práticas de senhas, verificação em duas etapas e uso consciente do `sudo`.
- Ativar e configurar um *firewall* simples com o `ufw`, liberando apenas os serviços necessários.
- Reconhecer as ameaças mais comuns a usuários de Linux, incluindo *malware*, engenharia social e *phishing*, sem alarmismo.
- Executar rotinas de manutenção: monitorar espaço em disco, registros e a saúde dos discos.
- Relacionar os princípios da LGPD com as responsabilidades de quem administra máquinas com dados de terceiros e esboçar um plano simples de resposta a incidentes.

## Introdução

Nas duas aulas anteriores você aprendeu a observar o que acontece dentro da máquina e a conectá-la a outras. Com isso, ganhou poder: sabe iniciar serviços, abrir portas, acessar computadores a distância. Poder pede responsabilidade, e esta aula trata exatamente disso: como manter o sistema seguro e saudável ao longo do tempo.

Circula por aí a ideia de que "Linux não pega vírus" e, portanto, não exige cuidados. É uma meia verdade perigosa. O Linux tem, de fato, uma arquitetura que ajuda: separação rígida entre usuário comum e administrador, programas instalados a partir de repositórios assinados, correções distribuídas rapidamente. Mas nenhuma arquitetura protege contra uma senha fraca, um sistema que não é atualizado há dois anos, um serviço exposto sem necessidade ou um clique em um link fraudulento. A maior parte dos incidentes reais não depende de falhas sofisticadas; depende de descuidos simples.

O outro extremo também não ajuda: o medo paralisante, que leva a instalar dezenas de ferramentas que ninguém entende ou a desistir de usar o computador para tarefas importantes. Segurança não é um produto que se instala; é um conjunto de hábitos proporcionais ao que se quer proteger. O notebook em que você estuda pede certos cuidados; o computador da secretaria de uma escola, que guarda dados de centenas de alunos, pede outros, inclusive por força de lei.

A aula está organizada em três blocos. No primeiro, os princípios e as defesas: autenticação, privilégios, *firewall*, ameaças e criptografia. No segundo, a manutenção: espaço, registros, saúde dos discos e uma lista de verificação mensal. No terceiro, as responsabilidades: o que a Lei Geral de Proteção de Dados Pessoais espera de quem cuida de máquinas com dados de outras pessoas, e o que fazer quando, apesar de tudo, algo dá errado.

## Princípios de segurança

### O que estamos protegendo

Antes de falar em ferramentas, convém perguntar: proteger o quê, e contra o quê? A área de segurança da informação costuma resumir os objetivos em três propriedades. **Confidencialidade**: a informação só é vista por quem tem autorização. **Integridade**: a informação não é alterada indevidamente. **Disponibilidade**: a informação e os sistemas estão acessíveis quando são necessários [@tanenbaum2016 @silberschatz2015]. Um arquivo de notas dos alunos lido por um estranho é quebra de confidencialidade; alterado por alguém mal-intencionado, quebra de integridade; perdido porque o disco queimou e não havia cópia, quebra de disponibilidade. Repare que o terceiro caso não envolve nenhum atacante: segurança também é proteger-se de acidentes.

Quatro princípios orientam quase todas as decisões desta aula. Você já praticou cada um deles em módulos anteriores, talvez sem dar nome.

### Privilégio mínimo

Cada pessoa e cada programa deve ter apenas os poderes necessários para fazer o seu trabalho, e nada além disso. É a razão de você usar o sistema como usuário comum e recorrer ao `sudo` somente para tarefas administrativas, como estudou no Módulo 6. Se um programa executado pela `maria` tiver um defeito ou for malicioso, o estrago se limita ao que a `maria` pode fazer: seus próprios arquivos. Se o mesmo programa for executado como root, o estrago não tem limite. O princípio vale também para permissões de arquivos (nada de `chmod 777`), para grupos (cada usuário apenas nos grupos de que precisa) e para serviços (cada serviço rodando com um usuário próprio e restrito, como você viu na coluna `USER` do `ps`).

### Atualização constante

Programas têm falhas, e algumas delas permitem que um atacante faça o que não deveria. Quando uma falha é descoberta, os desenvolvedores publicam a correção; a partir desse momento, a falha passa a ser de conhecimento público, e os sistemas que não aplicaram a correção se tornam alvos fáceis. Atualizar é fechar portas que já se sabe que estão abertas. No Módulo 7 você aprendeu a rotina com `apt update` e `apt upgrade` e conheceu as atualizações automáticas de segurança; nesta aula, elas entram como item fixo da lista de manutenção. Faz parte do mesmo princípio usar apenas versões da distribuição que ainda recebem suporte: um sistema fora do ciclo de vida não recebe mais correções, por melhor que seja a sua rotina [@debian_reference @ubuntu_ciclo].

### Defesa em camadas

Nenhuma barreira é perfeita; por isso, usam-se várias, de modo que a falha de uma não comprometa o conjunto. Pense em uma casa: muro, portão, porta com fechadura, e os documentos importantes dentro de um cofre. No computador, as camadas são, de fora para dentro: a rede (roteador, *firewall*), os serviços (apenas os necessários, bem configurados), as contas (senhas fortes, segundo fator), os privilégios (usuário comum, `sudo`), os dados (permissões, criptografia) e, por trás de tudo, o backup [@nemeth2018]. A figura a seguir representa essa ideia.

::: figura tipo=camadas | titulo=Defesa em camadas em uma estação de trabalho
Rede: roteador com NAT e firewall filtram o que chega de fora
Serviços: apenas os necessários, atualizados e bem configurados
Contas: senhas fortes, exclusivas e verificação em duas etapas
Privilégios: uso diário como usuário comum e sudo consciente
Dados: permissões corretas e criptografia do que é sensível
Backup: cópias testadas permitem recomeçar quando tudo o mais falha
:::

### Backup

O backup é a única defesa que funciona contra todas as ameaças ao mesmo tempo: defeito de hardware, erro humano, roubo do equipamento, incêndio, programa malicioso que cifra os arquivos e exige resgate. No Módulo 6 você aprendeu a regra 3-2-1 e a fazer cópias com `tar` e `rsync`. Aqui cabe reforçar dois pontos do ponto de vista da segurança. Primeiro: uma cópia que fica permanentemente conectada à máquina (o HD externo sempre plugado, a pasta de rede sempre montada) pode ser atingida pelo mesmo incidente que atingir os originais; mantenha ao menos uma cópia desconectada ou em outro local. Segundo: backup que nunca foi restaurado é apenas uma esperança; teste a restauração periodicamente.

::: saiba Segurança é gestão de risco
Não existe sistema totalmente seguro, e nem todo dado merece o mesmo esforço. A pergunta prática é: o que aconteceria se esta informação fosse perdida, alterada ou divulgada? Quanto pior a resposta, mais camadas se justificam. Fotos de família pedem, sobretudo, backup. A planilha de clientes de um escritório pede backup, controle de acesso e criptografia. Proporcionalidade evita tanto o descuido quanto o exagero que ninguém consegue manter.
:::

## Contas, senhas e privilégios

### Senhas que resistem

A senha ainda é a principal chave de acesso às contas, e os ataques contra ela são conhecidos: adivinhação a partir de dados pessoais, teste automático de listas de senhas comuns, reaproveitamento de senhas vazadas de outros serviços e observação direta. As orientações da Cartilha de Segurança para Internet, do CERT.br, apontam um caminho simples de seguir [@certbr]:

- **Comprimento vale mais do que complicação.** Uma frase longa, formada por várias palavras sem relação óbvia entre si, é mais difícil de quebrar e mais fácil de lembrar do que uma sequência curta cheia de símbolos.
- **Nada de dados pessoais ou sequências.** Nomes, datas de nascimento, placas, times, "123456" e padrões de teclado estão entre as primeiras tentativas de qualquer atacante.
- **Uma senha para cada serviço.** Quando um site sofre vazamento, os atacantes testam a mesma combinação de e-mail e senha em outros serviços. Senhas exclusivas limitam o estrago a uma conta.
- **Use um gerenciador de senhas.** Como ninguém memoriza dezenas de senhas longas e diferentes, um gerenciador guarda todas em um cofre cifrado, protegido por uma única senha mestra forte. Existem opções livres nos repositórios das distribuições, como o KeePassXC.
- **Troque a senha quando houver suspeita** de que foi exposta, e não por calendário fixo que leva a variações previsíveis.

No Linux, você altera a própria senha com `passwd`. Quem administra a máquina pode consultar a situação de uma conta e definir regras de validade com os comandos vistos no Módulo 6; por exemplo, `sudo passwd -S maria` mostra o estado da senha e `sudo chage -l maria` mostra as datas de expiração.

### Verificação em duas etapas

A **verificação em duas etapas**, também chamada de autenticação de dois fatores, acrescenta à senha (algo que você **sabe**) um segundo elemento: algo que você **tem**, como o celular com um aplicativo gerador de códigos ou uma chave de segurança física, ou algo que você **é**, como a impressão digital. Assim, mesmo que a senha seja descoberta, o invasor ainda precisa do segundo fator. O CERT.br recomenda ativar esse recurso em todos os serviços que o ofereçam, começando pelos mais críticos: e-mail, bancos, armazenamento em nuvem e redes sociais [@certbr].

Por que o e-mail em primeiro lugar? Porque é por ele que se redefinem as senhas de quase todos os outros serviços. Quem controla seu e-mail controla suas contas. Ao ativar a verificação em duas etapas, guarde os códigos de recuperação em local seguro (impressos, ou no gerenciador de senhas), para não ficar trancado do lado de fora se perder o celular. E desconfie sempre de quem pede, por telefone ou mensagem, o código que chegou ao seu aparelho: nenhum serviço legítimo solicita isso.

No próprio Linux, a autenticação SSH por chaves com frase secreta, que você configurou na aula passada, já combina dois elementos: o arquivo da chave (algo que você tem) e a frase (algo que você sabe).

### sudo com consciência

O `sudo` é uma ferramenta de privilégio mínimo: em vez de trabalhar o tempo todo como root, você eleva o privilégio de um comando por vez, e cada uso fica registrado. Mas ele só protege se for usado com atenção. Algumas regras de convivência [@nemeth2018 @hertzog2022]:

- **Leia o comando inteiro antes de confirmar**, principalmente se foi copiado de um site. Você aprendeu no Módulo 5 a desconfiar de comandos colados da internet; com `sudo` na frente, a desconfiança deve dobrar.
- **Não use `sudo` para "ver se resolve".** Se um comando falha por falta de permissão, entenda o motivo. Muitas vezes o caminho está errado ou o arquivo nem deveria ser alterado por você.
- **Não rode programas gráficos comuns com `sudo`** (navegador, editor de escritório). Além do risco, isso costuma criar arquivos pertencentes ao root dentro da sua pasta pessoal, causando erros de permissão depois.
- **Evite sessões prolongadas como root** (`sudo -i`, `sudo su`). Se precisar de uma, feche-a assim que terminar.
- **Dê `sudo` a poucas pessoas.** Em um computador compartilhado, apenas quem administra deve pertencer ao grupo `sudo`. Verifique com `getent group sudo`.

Para saber o que a sua conta pode fazer, use `sudo -l`. Para auditar o uso recente:

```
$ sudo journalctl -t sudo --since yesterday --no-pager | tail -n 4
dez 01 09:12:44 notebook sudo[3310]:    maria : TTY=pts/0 ; PWD=/home/
    maria ; USER=root ; COMMAND=/usr/bin/apt update
dez 01 09:13:02 notebook sudo[3355]:    maria : TTY=pts/0 ; PWD=/home/
    maria ; USER=root ; COMMAND=/usr/bin/apt upgrade
```

Cada registro informa quem executou, de qual terminal, em qual diretório e qual comando. Em sistemas com o `rsyslog`, a mesma informação está em `/var/log/auth.log`. Esse rastro é precioso quando várias pessoas administram a mesma máquina e é uma das razões para não compartilhar a senha do root.

::: exemplo Revisando quem pode o quê
Em um computador usado por três pessoas de uma pequena ONG, a `maria` faz uma revisão rápida das contas:

```
$ getent group sudo
sudo:x:27:maria,estagio
$ awk -F: '$3 >= 1000 && $3 < 60000 {print $1, $7}' /etc/passwd
maria /bin/bash
joao /bin/bash
estagio /bin/bash
visitante /bin/bash
$ sudo passwd -S visitante
visitante NP 2026-03-10 0 99999 7 -1
```

Dois achados. A conta `estagio`, usada por estagiários que se revezam, está no grupo `sudo` sem necessidade; ela remove com `sudo gpasswd -d estagio sudo`. E a conta `visitante` aparece com `NP` (*no password*), isto é, sem senha definida; como ninguém a usa há meses, ela bloqueia a conta com `sudo usermod -L visitante` e combina com a equipe a remoção definitiva. O `awk` da segunda linha, que você conheceu no Módulo 6, lista as contas de pessoas (UID a partir de 1000) e o shell de cada uma.
:::

## Firewall com o ufw

### O que um firewall faz

Um ***firewall*** é um filtro de tráfego de rede: ele examina cada conexão que chega ou sai e decide, com base em regras, se a permite ou bloqueia. No Linux, a filtragem é feita pelo próprio kernel, por um subsistema chamado *netfilter*, configurado por ferramentas como `nftables` e `iptables`. A sintaxe dessas ferramentas é poderosa, porém extensa. Para o uso do dia a dia, o Ubuntu criou o **ufw** (*Uncomplicated Firewall*), uma interface simplificada que traduz comandos curtos nas regras correspondentes [@ubuntu_docs]. Ele também está disponível nos repositórios do Debian. Na família Red Hat, o papel equivalente é do `firewalld`, com o comando `firewall-cmd`.

A política sensata para uma estação de trabalho cabe em uma frase: **bloquear tudo o que chega sem ter sido pedido, permitir tudo o que sai, e abrir exceções apenas para os serviços que a máquina realmente oferece**. Navegar, atualizar o sistema e enviar e-mail são conexões de saída, iniciadas por você; as respostas a elas são reconhecidas e aceitas automaticamente. O que o *firewall* barra são tentativas de conexão iniciadas por outros.

Se o roteador de casa já impede conexões vindas da internet, para que um *firewall* na máquina? Por causa da defesa em camadas: ele protege contra outros aparelhos da mesma rede local (um computador infectado, um visitante no Wi-Fi) e, principalmente, protege o notebook quando ele sai de casa e se conecta à rede de um café, de um aeroporto ou de uma escola.

### Instalação e ativação

No Ubuntu, o `ufw` vem instalado, porém desativado. No Debian, instale com `sudo apt install ufw`. Comece consultando o estado:

```
$ sudo ufw status
Status: inactive
```

Antes de ativar, defina as políticas padrão e, **se a máquina for acessada por SSH, libere o SSH primeiro**:

```
$ sudo ufw default deny incoming
Default incoming policy changed to 'deny'
$ sudo ufw default allow outgoing
Default outgoing policy changed to 'allow'
$ sudo ufw allow ssh
Rules updated
Rules updated (v6)
$ sudo ufw enable
Command may disrupt existing ssh connections. Proceed with operation
(y|n)? y
Firewall is active and enabled on system startup
```

::: atencao
Se você estiver conectado por SSH e ativar o *firewall* sem antes liberar o SSH, perderá o acesso e precisará ir fisicamente até a máquina. A própria ferramenta avisa disso na ativação. A ordem segura é sempre: criar a regra do SSH, conferir, e só então executar `ufw enable`. Em uma estação que não oferece nenhum serviço, a regra do SSH é desnecessária: basta definir as políticas padrão e ativar.
:::

O `enable` ativa o *firewall* imediatamente e o configura para iniciar com o sistema. Confira o resultado com a forma detalhada:

```
$ sudo ufw status verbose
Status: active
Logging: on (low)
Default: deny (incoming), allow (outgoing), disabled (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW IN    Anywhere
22/tcp (v6)                ALLOW IN    Anywhere (v6)
```

A linha `Default` confirma a política: negar entradas, permitir saídas. A tabela lista as exceções: a porta 22 com TCP está liberada para qualquer origem, em IPv4 e em IPv6. Conforme o idioma do sistema, as mensagens podem aparecer traduzidas.

### Regras do dia a dia

As regras podem citar o serviço pelo nome (o `ufw` consulta `/etc/services`), pelo número da porta, com ou sem protocolo, e podem restringir a origem. O quadro a seguir reúne as formas mais usadas.

::: quadro titulo=Comandos essenciais do ufw | fonte=@ubuntu_docs
| Comando | Efeito |
|---|---|
| `sudo ufw status numbered` | lista as regras com números |
| `sudo ufw allow 80/tcp` | libera a porta 80 com TCP para qualquer origem |
| `sudo ufw allow from 192.168.1.0/24 to any port 631 proto tcp` | libera a porta 631 só para a rede local |
| `sudo ufw allow from 192.168.1.30` | libera tudo que vier de um endereço específico |
| `sudo ufw limit ssh` | libera o SSH, mas bloqueia origens com tentativas repetidas |
| `sudo ufw deny 23/tcp` | bloqueia explicitamente a porta 23 |
| `sudo ufw delete 3` | remove a regra de número 3 |
| `sudo ufw delete allow 80/tcp` | remove a regra indicada pelo próprio texto |
| `sudo ufw app list` | mostra perfis de aplicativos instalados |
| `sudo ufw disable` | desativa o *firewall* |
:::

A regra `limit` merece destaque: ela aceita conexões, mas passa a recusar temporariamente um endereço que tente abrir muitas conexões em poucos segundos. É uma proteção simples contra programas que testam senhas em série no SSH. Outra boa prática é a regra restrita à rede local: se a impressora compartilhada só precisa ser alcançada pelos computadores do escritório, não há motivo para liberá-la a "qualquer origem".

::: exemplo Firewall para o computador que compartilha a impressora
O computador da recepção, de endereço `192.168.1.20`, compartilha a impressora (porta 631) com a rede do escritório e é administrado por SSH a partir de um único computador, o `192.168.1.30`. A configuração:

```
$ sudo ufw default deny incoming
$ sudo ufw default allow outgoing
$ sudo ufw allow from 192.168.1.30 to any port 22 proto tcp
$ sudo ufw allow from 192.168.1.0/24 to any port 631 proto tcp
$ sudo ufw enable
$ sudo ufw status numbered
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] 22/tcp                     ALLOW IN    192.168.1.30
[ 2] 631/tcp                    ALLOW IN    192.168.1.0/24
```

O SSH só é aceito da máquina da administradora; a impressão, de qualquer computador da rede local; todo o resto que chegar é descartado. Para conferir se as regras correspondem à realidade, ela cruza a tabela com a saída de `sudo ss -tulnp`, vista na aula anterior: toda porta em escuta em `0.0.0.0` que não tenha regra está protegida pelo bloqueio padrão, e toda regra deve corresponder a um serviço que de fato existe. Regra para serviço que não existe mais é lixo a remover.
:::

Alguns erros comuns: liberar portas "por via das dúvidas" (cada regra é uma porta aberta que alguém precisará lembrar de fechar); desativar o *firewall* para testar e esquecer de reativar; e supor que o *firewall* resolve tudo. Ele não protege contra o que você mesmo executa nem contra conexões de saída feitas por um programa malicioso. Quem prefere interface gráfica pode instalar o `gufw`, que opera sobre o mesmo `ufw`.

## Ameaças reais, sem alarmismo

### Malware no Linux

*Malware* é o nome genérico para programas feitos com intenção maliciosa: vírus, cavalos de troia, programas espiões, mineradores clandestinos de criptomoedas, sequestradores de dados (*ransomware*). O Linux não é imune a eles. O que muda, em relação a outros sistemas, é o caminho mais comum de entrada e o perfil dos alvos [@certbr @nemeth2018].

Em estações de trabalho, a infecção "automática", sem ação do usuário, é rara quando o sistema está atualizado. As portas de entrada realistas são outras:

- **Software de origem duvidosa.** Scripts de instalação baixados de sites desconhecidos e executados com `sudo`, repositórios de terceiros adicionados sem critério, pacotes `.deb` recebidos por mensagem, programas "crackeados". No Módulo 7 você viu a ordem de preferência das fontes de software; ela é, antes de tudo, uma medida de segurança.
- **Extensões de navegador e complementos.** Rodam dentro do navegador, com acesso ao que você vê e digita, em qualquer sistema operacional.
- **Serviços expostos e desatualizados.** Em servidores, é a via principal: um SSH com senha fraca, um sistema web sem correções.
- **Documentos e macros.** Menos comuns no Linux, mas arquivos maliciosos podem explorar falhas de leitores e suítes de escritório desatualizados.
- **O próprio usuário, enganado.** É o tema da próxima subseção.

E o antivírus? No uso doméstico típico do Linux, com software vindo dos repositórios oficiais e sistema atualizado, um antivírus residente não é considerado indispensável como em outras plataformas. Existem ferramentas livres, como o ClamAV, usadas principalmente para examinar arquivos que serão repassados a outros sistemas, por exemplo em servidores de e-mail e de arquivos. Em ambientes corporativos, políticas internas podem exigir soluções específicas. Mais importante do que qualquer ferramenta é o conjunto de hábitos: fontes confiáveis, atualização, privilégio mínimo e backup.

::: atencao
Desconfie de qualquer instrução no formato "copie e cole este comando no terminal" que baixe algo da internet e o execute diretamente, sobretudo com `sudo`. Se precisar mesmo usar um script de instalação, baixe-o primeiro para um arquivo, leia-o com o `less` e só então decida. Você estará apto a ler scripts depois da próxima aula.
:::

### Engenharia social e phishing

A forma mais barata de invadir um sistema não é quebrar a tecnologia: é convencer uma pessoa. **Engenharia social** é o conjunto de técnicas de persuasão usadas para induzir alguém a entregar informações ou executar ações. Sua forma mais difundida é o ***phishing***: mensagens que se passam por uma instituição conhecida (banco, loja, órgão público, operadora, o próprio suporte de informática) para levar a vítima a clicar em um link, informar senha e códigos ou abrir um anexo [@certbr]. O golpe independe do sistema operacional: a página falsa do banco abre igualmente bem em qualquer navegador.

O quadro a seguir lista sinais de alerta e a conduta recomendada.

::: quadro titulo=Sinais de phishing e como agir | fonte=@certbr
| Sinal de alerta | O que fazer |
|---|---|
| Urgência ou ameaça ("sua conta será bloqueada hoje") | parar e respirar; golpistas exploram a pressa |
| Pedido de senha, código ou dados de cartão | nunca informar; instituições não pedem isso por mensagem |
| Link com endereço estranho ou encurtado | não clicar; digitar o endereço oficial no navegador |
| Anexo inesperado, mesmo de conhecido | confirmar com o remetente por outro canal |
| Oferta boa demais, prêmio, vaga sem seleção | desconfiar; pesquisar em fontes oficiais |
| Pedido de instalar programa de acesso remoto | recusar; suporte legítimo não aborda dessa forma |
:::

Em um escritório ou escola, vale combinar regras simples com todos: ninguém da equipe de informática pede senha por mensagem; pagamentos e alterações de dados bancários são confirmados por telefone, em número já conhecido; na dúvida, pergunta-se antes de clicar. Uma pessoa atenta vale mais do que muitas barreiras técnicas.

### Redes Wi-Fi públicas

Na aula passada, vimos na listagem do `nmcli` uma rede aberta, sem segurança. Em redes públicas, abertas ou com senha compartilhada por todos, considere que outras pessoas podem observar ou tentar interferir no tráfego. As recomendações: mantenha o *firewall* ativo; prefira sites e serviços com conexão cifrada (HTTPS, indicado pelo cadeado do navegador) e não ignore avisos de certificado inválido; evite operações sensíveis, como acesso a banco, quando puder esperar por uma rede confiável; e desative o compartilhamento de arquivos. Para quem trabalha com frequência fora do escritório, uma rede privada virtual fornecida pela organização acrescenta uma camada de proteção, tema que fica indicado para estudo posterior.

## Criptografia de discos e de arquivos

Permissões de arquivo protegem os dados enquanto o sistema está em funcionamento e é ele quem decide quem lê o quê. Mas, se alguém tiver o notebook em mãos, pode iniciar outro sistema por um pendrive ou retirar o disco e ler tudo, ignorando as permissões. A defesa contra a perda ou o roubo do equipamento é a **criptografia**: os dados ficam gravados de forma embaralhada e só se tornam legíveis com a chave correta.

A **criptografia de disco inteiro** é oferecida pelos instaladores do Debian e do Ubuntu, como você viu de passagem no Módulo 3, usando o padrão LUKS do kernel Linux. Ao ligar a máquina, é pedida uma frase secreta; sem ela, o disco é apenas ruído [@debian_install @ward2021]. É a medida recomendada para qualquer notebook que guarde dados de terceiros, e o custo de desempenho em equipamentos atuais costuma ser imperceptível. Dois avisos importantes: a opção é escolhida na instalação (aplicá-la depois exige reinstalar ou procedimentos avançados), e, se a frase for esquecida, não há como recuperar os dados. A criptografia aumenta a necessidade de backup, não a substitui.

Para proteger **arquivos avulsos**, por exemplo antes de gravá-los em um pendrive ou enviá-los por e-mail, há ferramentas simples. O GnuPG, já instalado na maioria das distribuições, cifra um arquivo com uma frase secreta:

```
$ gpg -c folha-pagamento.ods
$ ls folha*
folha-pagamento.ods  folha-pagamento.ods.gpg
$ gpg -d folha-pagamento.ods.gpg > folha-recuperada.ods
```

A opção `-c` usa criptografia simétrica: a mesma frase cifra e decifra. O arquivo `.gpg` é o que pode ser transportado; o original continua no disco e deve ser tratado conforme o caso. A frase deve ser comunicada ao destinatário por outro canal, nunca na mesma mensagem que leva o arquivo. Programas de compactação com suporte a senha, como o `7z`, e contêineres cifrados são alternativas. A criptografia com par de chaves do GnuPG, usada para assinar e cifrar e-mails e para verificar a autenticidade de imagens de instalação (Módulo 3) e de pacotes (Módulo 7), é um bom tema de aprofundamento.

Um cuidado final: apagar um arquivo com `rm` não destrói seu conteúdo no disco imediatamente. Ao descartar ou doar um computador que guardou dados pessoais, é preciso sanitizar o disco com ferramentas próprias; se o disco esteve cifrado desde o início, o descarte é muito mais simples, pois sem a chave os dados são ilegíveis.

## Manutenção preventiva do sistema

Segurança e manutenção andam juntas: um disco cheio derruba serviços, um disco com defeito destrói dados, um log que ninguém lê esconde tanto falhas quanto tentativas de invasão. A boa notícia é que a manutenção de uma estação Linux é leve. Não há "desfragmentação" a fazer nem programas de "limpeza e aceleração" a instalar; o que há é um pequeno conjunto de verificações periódicas [@nemeth2018 @hertzog2022].

### Espaço em disco: df, du e ncdu

No Módulo 5 você conheceu o `df`, que mostra a ocupação de cada sistema de arquivos, e o `du`, que mede o tamanho de diretórios. Do ponto de vista da manutenção, a rotina é: olhar o `df`, e, se alguma partição passar de uns 85 a 90% de uso, descobrir com o `du` quem está ocupando o espaço.

```
$ df -h -x tmpfs -x devtmpfs
Sist. Arq.      Tam. Usado Disp. Uso% Montado em
/dev/nvme0n1p2  234G  198G   25G  89% /
/dev/nvme0n1p1  511M  6,2M  505M   2% /boot/efi
$ sudo du -xh --max-depth=1 / 2>/dev/null | sort -h | tail -n 5
6,1G    /usr
9,8G    /var
178G    /home
198G    /
$ du -h --max-depth=1 /home/maria | sort -h | tail -n 4
11G     /home/maria/Downloads
38G     /home/maria/.local
96G     /home/maria/Vídeos
176G    /home/maria
```

O `-x` do `df` omite sistemas de arquivos virtuais, deixando a saída limpa. No `du`, `-x` impede que ele entre em outras partições, `--max-depth=1` limita o detalhamento a um nível, e o `sort -h` ordena tamanhos "humanos" (com K, M, G), recurso do GNU Coreutils que você encontrou ao estudar filtros [@coreutils_manual]. Lendo o resultado: a raiz está em 89%; o grosso está em `/home`; dentro da pasta da `maria`, os vídeos e o diretório oculto `.local` são os maiores.

Para explorar de forma interativa, o `ncdu` (pacote de mesmo nome) apresenta os diretórios ordenados por tamanho e permite navegar com as setas e Enter: `ncdu ~` para a pasta pessoal ou `sudo ncdu -x /` para o sistema. Os ambientes gráficos têm equivalentes, como o Analisador de Uso de Disco do GNOME.

Onde costuma haver espaço recuperável sem risco:

- **Cache de pacotes do APT**: `sudo apt clean` e `sudo apt autoremove`, como visto no Módulo 7.
- **Journal do systemd**: `journalctl --disk-usage` e `sudo journalctl --vacuum-time=2weeks`, vistos na primeira aula deste módulo.
- **Lixeira e Downloads**: a lixeira gráfica fica em `~/.local/share/Trash`; arquivos apagados pela interface continuam ocupando espaço até ela ser esvaziada.
- **Caches de aplicativos** em `~/.cache`: podem ser removidos com os programas fechados; serão recriados conforme o uso.
- **Versões antigas de pacotes Snap e dados não usados de Flatpak**: `flatpak uninstall --unused` e os comandos de manutenção vistos no Módulo 7.
- **Arquivos grandes esquecidos**: `find ~ -type f -size +500M` localiza candidatos, aplicando o `find` do Módulo 5.

::: atencao
Não apague arquivos de `/var`, `/usr`, `/boot` ou `/etc` "no olho" para ganhar espaço, e nunca remova manualmente arquivos de pacotes: use o gerenciador de pacotes. Se a partição chegou a 100% e o sistema nem inicia a sessão gráfica, entre por um console de texto (Ctrl+Alt+F3), libere espaço com `sudo apt clean` e `sudo journalctl --vacuum-size=100M`, e só então investigue com calma.
:::

### Registros e rotação

Na primeira aula você aprendeu a consultar registros com `journalctl` e em `/var/log`. Na manutenção, a ideia é criar o hábito de uma leitura rápida e periódica, em busca de três coisas: serviços que falham (`systemctl --failed`), erros recorrentes (`sudo journalctl -p err --since "7 days ago"`) e acessos estranhos. Para estes últimos, os comandos `last` e `lastb` ajudam:

```
$ last -n 5
maria    pts/1    192.168.1.30   Tue Dec  1 08:55   still logged in
maria    tty2     tty2           Tue Dec  1 08:02   still logged in
reboot   system boot  6.12.48+deb13 Tue Dec  1 08:01   still running
maria    tty2     tty2           Mon Nov 30 08:04 - 18:22  (10:18)
$ sudo lastb -n 3
admin    ssh:notty    192.168.1.77   Tue Dec  1 03:12 - 03:12  (00:00)
root     ssh:notty    192.168.1.77   Tue Dec  1 03:12 - 03:12  (00:00)
```

O `last` lista os logins bem-sucedidos e as reinicializações; o `lastb`, as tentativas que falharam. No exemplo, alguém na rede local tentou entrar como `admin` e `root` às três da manhã, a partir do endereço `192.168.1.77`. Não é motivo de pânico, mas é motivo de investigação: que aparelho é esse? Em máquinas expostas à internet, tentativas assim acontecem aos milhares e são a razão das recomendações sobre SSH da aula anterior.

Para que os arquivos de `/var/log` não cresçam indefinidamente, o sistema usa o **logrotate**: uma tarefa diária que, conforme regras, renomeia o arquivo atual (`syslog` vira `syslog.1`), compacta os antigos (`syslog.2.gz`) e apaga os que excedem a quantidade definida. As regras gerais ficam em `/etc/logrotate.conf` e as de cada programa, em `/etc/logrotate.d/`:

```
$ cat /etc/logrotate.d/apt
/var/log/apt/term.log {
  rotate 12
  monthly
  compress
  missingok
  notifempty
}
```

Lê-se assim: rotacionar mensalmente, manter doze arquivos antigos, compactá-los, não reclamar se o arquivo não existir e não rotacionar se estiver vazio. Você raramente precisará alterar essas regras, mas é útil saber que existem, sobretudo quando um programa instalado por fora, ou um script seu, passa a gravar um log sem rotação e enche o disco. O journal do systemd tem controle próprio de tamanho, como já vimos.

### Saúde dos discos com SMART

Discos rígidos e unidades de estado sólido monitoram a si mesmos por meio de uma tecnologia chamada SMART (*Self-Monitoring, Analysis and Reporting Technology*), que contabiliza erros de leitura, setores realocados, horas de uso e temperatura. O pacote `smartmontools` fornece o comando `smartctl` para consultar esses dados:

```
$ sudo apt install smartmontools
$ sudo smartctl -H /dev/sda
=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED
```

A opção `-H` pede o veredito resumido de saúde; `-a` mostra o relatório completo. Para unidades NVMe, o dispositivo tem nome como `/dev/nvme0`; use `lsblk` para descobrir os nomes, como no Módulo 3. Um resultado diferente de `PASSED`, ou o crescimento de contadores como setores realocados e setores pendentes, é sinal para providenciar backup imediato e planejar a troca do disco. Interprete com prudência: o SMART avisa de muitos defeitos com antecedência, mas não de todos; um disco pode falhar de repente mesmo com relatório limpo. Mais um motivo para o backup. O aplicativo Discos, do GNOME, mostra as mesmas informações em modo gráfico.

Mensagens do kernel também denunciam discos em sofrimento. Erros de entrada e saída em `sudo journalctl -k -p err` associados a um dispositivo de armazenamento devem ser levados a sério.

### Atualizações e reinicializações

Como estudado no Módulo 7, mantenha as atualizações de segurança automáticas ativadas com o `unattended-upgrades` e faça, periodicamente, a atualização completa manual, lendo a tela de confirmação. Na rotina de manutenção, acrescente a verificação de que as atualizações automáticas estão de fato acontecendo (os registros ficam em `/var/log/unattended-upgrades/`) e de que não há reinicialização pendente. Atualizações de kernel e de bibliotecas centrais só têm efeito pleno após reiniciar; uma máquina que nunca é reiniciada pode estar, na prática, rodando código antigo e vulnerável.

### Lista de verificação mensal

Reunindo tudo, o quadro a seguir propõe uma rotina mensal para uma estação de trabalho ou um pequeno servidor. Com prática, leva de vinte a trinta minutos. Adapte à sua realidade e mantenha um registro simples do que foi feito.

::: quadro titulo=Lista de verificação mensal de manutenção e segurança
| Item | Comando ou ação | O que observar |
|---|---|---|
| Atualizações | `sudo apt update` e `sudo apt full-upgrade` | pendências, pacotes retidos, reinício necessário |
| Espaço em disco | `df -h` | partições acima de 85% |
| Serviços | `systemctl --failed` | lista vazia |
| Erros recentes | `sudo journalctl -p err --since "30 days ago"` | erros repetidos, falhas de disco |
| Acessos | `last`, `sudo lastb`, `journalctl -t sudo` | logins e usos de `sudo` inesperados |
| Contas | `getent group sudo` | apenas administradores atuais |
| Portas e firewall | `sudo ss -tulnp`, `sudo ufw status` | serviços e regras desnecessários |
| Saúde do disco | `sudo smartctl -H dispositivo` | resultado diferente de `PASSED` |
| Backup | restaurar um arquivo de teste | cópia recente e legível |
| Limpeza | `sudo apt autoremove`, `sudo apt clean` | espaço recuperado |
:::

A figura a seguir mostra essa rotina como um ciclo: manutenção não é um evento, é um hábito que se repete.

::: figura tipo=ciclo | titulo=Ciclo mensal de manutenção
Atualizar: aplicar correções pendentes
Verificar: disco, serviços e registros
Revisar: contas, portas e firewall
Testar: restaurar um backup
Registrar: anotar o que foi feito
:::

::: exemplo Uma manutenção mensal comentada
Primeira segunda-feira do mês. A `maria` executa a rotina no computador da secretaria e anota os achados:

```
$ sudo apt update && sudo apt full-upgrade
...
14 atualizados, 0 novos instalados, 0 a serem removidos
$ ls /var/run/reboot-required 2>/dev/null
/var/run/reboot-required
$ df -h / | tail -n 1
/dev/sda2       110G   71G   34G  68% /
$ systemctl --failed --no-legend | wc -l
0
$ sudo smartctl -H /dev/sda | tail -n 2
SMART overall-health self-assessment test result: PASSED
$ sudo ufw status | head -n 1
Status: active
$ ls /media/maria/BACKUP/Documentos 2>/dev/null | wc -l
0
```

Resultado: quatorze pacotes atualizados e reinicialização pendente (no Ubuntu, a existência do arquivo `/var/run/reboot-required` sinaliza isso), que ela agenda para o fim do expediente. Disco em 68%, nenhum serviço com falha, disco saudável, *firewall* ativo. A última linha, porém, revela um problema: ao preparar o teste de restauração, a pasta de backup aparece vazia. Ao investigar, ela descobre que o HD de backup está montado com outro nome desde a troca do cabo, e o script de backup vinha falhando em silêncio há duas semanas. Sem o item "testar a restauração", o problema só apareceria no dia em que o backup fosse necessário.
:::

## LGPD para quem administra máquinas com dados de terceiros

### Por que isso é assunto de quem cuida de computadores

Se você administra apenas o seu computador pessoal, com suas próprias fotos e documentos, as regras desta seção não se aplicam ao seu caso: a própria lei exclui o tratamento de dados feito por pessoa natural para fins exclusivamente particulares e não econômicos. Mas, no momento em que você passa a cuidar do computador de um escritório, de uma escola, de uma associação, de uma loja ou do seu próprio negócio como microempreendedor, as máquinas passam a guardar dados de outras pessoas: clientes, alunos, pacientes, funcionários. A partir daí, entra em cena a **Lei Geral de Proteção de Dados Pessoais** (LGPD), a Lei nº 13.709, de 2018, que disciplina o tratamento de dados pessoais, inclusive nos meios digitais, por pessoas físicas e jurídicas, com o objetivo de proteger os direitos fundamentais de liberdade e de privacidade [@brasil2018].

Esta seção não é aconselhamento jurídico, e as decisões sobre o tratamento de dados cabem à organização e a quem a assessora. O objetivo é que você, como responsável técnico pelas máquinas, entenda o vocabulário da lei e perceba como as práticas desta aula se relacionam com ela.

### Vocabulário essencial

A lei define alguns termos que convém conhecer [@brasil2018]:

- **Dado pessoal**: informação relacionada a pessoa natural identificada ou identificável. Nome, CPF, endereço, telefone, e-mail, nota de um aluno associada ao seu nome.
- **Dado pessoal sensível**: categoria com proteção reforçada, que inclui dados sobre origem racial ou étnica, convicção religiosa, opinião política, saúde, vida sexual, dados genéticos e biométricos, entre outros.
- **Titular**: a pessoa a quem os dados se referem.
- **Tratamento**: toda operação realizada com dados pessoais, como coleta, armazenamento, uso, compartilhamento e eliminação. Guardar uma planilha em um servidor é tratamento. Fazer backup dela também.
- **Controlador**: quem toma as decisões sobre o tratamento (em geral, a organização). **Operador**: quem realiza o tratamento em nome do controlador.
- **Autoridade nacional**: a Autoridade Nacional de Proteção de Dados (ANPD), órgão responsável por zelar pelo cumprimento da lei.

### Princípios e o que significam na prática

A lei estabelece que o tratamento de dados pessoais deve observar a boa-fé e um conjunto de princípios. Alguns deles conversam diretamente com decisões técnicas do dia a dia, como mostra o quadro a seguir.

::: quadro titulo=Princípios da LGPD e reflexos na administração de máquinas | fonte=@brasil2018
| Princípio | Ideia central | Reflexo prático |
|---|---|---|
| Finalidade e adequação | tratar para propósitos legítimos, específicos e informados | não reaproveitar cadastros para outros fins |
| Necessidade | limitar ao mínimo necessário | não guardar cópias e dados que ninguém usa |
| Qualidade dos dados | manter dados exatos e atualizados | evitar várias versões divergentes de planilhas |
| Segurança | medidas técnicas e administrativas de proteção | contas individuais, permissões, criptografia, backup |
| Prevenção | agir antes que o dano ocorra | atualização, *firewall*, manutenção periódica |
| Responsabilização e prestação de contas | demonstrar as medidas adotadas | registrar rotinas, acessos e incidentes |
:::

A lei menciona ainda os princípios do livre acesso, da transparência e da não discriminação, mais ligados à relação da organização com os titulares do que à administração das máquinas.

O princípio da segurança é detalhado em outro ponto da lei, que determina aos agentes de tratamento a adoção de medidas de segurança, técnicas e administrativas, aptas a proteger os dados pessoais de acessos não autorizados e de situações acidentais ou ilícitas de destruição, perda, alteração ou comunicação indevida [@brasil2018]. Repare que a redação abrange tanto o ataque quanto o acidente: perder todos os cadastros porque o disco falhou e não havia backup também é uma falha de proteção.

Traduzindo para a rotina de quem administra:

- **Contas individuais**, nunca uma conta compartilhada por toda a equipe. Só assim é possível saber quem acessou o quê (Módulo 6).
- **Permissões e grupos** de modo que cada pessoa alcance apenas as pastas de que precisa: é o privilégio mínimo aplicado aos dados.
- **Criptografia** em notebooks e em mídias removíveis que transportem dados pessoais.
- **Backup protegido**: a cópia de segurança contém os mesmos dados e merece o mesmo cuidado, inclusive criptografia quando sai do local.
- **Descarte seguro** de equipamentos e mídias, e eliminação dos dados que já não têm finalidade.
- **Registros**: guardar os logs por tempo razoável e anotar manutenções e incidentes ajuda a demonstrar diligência.

A lei prevê também que, se ocorrer um incidente de segurança que possa acarretar risco ou dano relevante aos titulares, o controlador deve comunicá-lo à autoridade nacional e aos titulares [@brasil2018]. Para você, a consequência é direta: se suspeitar de um incidente em uma máquina com dados de terceiros, **não esconda nem "resolva em silêncio"**. Avise imediatamente o responsável pela organização, para que as decisões cabíveis, inclusive as comunicações previstas em lei, sejam tomadas por quem tem competência para isso.

::: saiba Software livre e transparência
No Módulo 1 comentamos a relação entre software livre e auditabilidade. Ela reaparece aqui: com código aberto, é possível verificar o que um programa faz com os dados, e a organização não depende de um único fornecedor para corrigir falhas. Isso não torna um sistema automaticamente adequado à lei: a adequação depende de como os dados são tratados e protegidos, e não apenas das ferramentas escolhidas.
:::

## Resposta a incidentes: quando algo dá errado

### Sinais de comprometimento

Mesmo com todos os cuidados, incidentes acontecem. O primeiro desafio é perceber. Alguns sinais que justificam investigação: logins em horários ou a partir de endereços estranhos no `last`; contas de usuário que ninguém criou; usos de `sudo` que ninguém reconhece; processos desconhecidos consumindo processador continuamente (lembre-se dos mineradores clandestinos); portas em escuta que não existiam no último mês; tarefas agendadas inesperadas na `crontab` ou em `/etc/cron.d`; arquivos alterados, cifrados ou desaparecidos; avisos de serviços externos sobre acessos à sua conta. Nenhum deles é prova isolada, pois muitas "esquisitices" têm explicação inocente, mas vários juntos formam um quadro.

### Um plano simples em seis passos

Em uma situação de estresse, as pessoas tomam decisões piores. Por isso existe o plano: decidir com calma, antes, o que será feito na hora. O roteiro abaixo é adequado a uma estação ou a um pequeno servidor; organizações maiores têm equipes e processos formais para isso [@nemeth2018 @certbr]. A figura a seguir o resume.

::: figura tipo=fluxo | titulo=Plano simples de resposta a incidentes
Identificar: reunir os sinais e confirmar que há algo anormal
Conter: isolar a máquina da rede para impedir que o dano se espalhe
Preservar: anotar horários e guardar cópias de registros e evidências
Comunicar: avisar o responsável e os envolvidos, sem esconder o ocorrido
Recuperar: reinstalar de fonte confiável, restaurar backup e trocar senhas
Aprender: descobrir a porta de entrada e corrigir o que permitiu o incidente
:::

1. **Identificar.** Reúna os indícios com os comandos que você já conhece: `last`, `lastb`, `ps aux`, `ss -tulnp`, `journalctl`, `crontab -l`. Anote o que viu e quando.
2. **Conter.** Desconecte a máquina da rede: retire o cabo ou desative o Wi-Fi. Isso interrompe o acesso do invasor e protege as demais máquinas. Evite, se possível, desligar imediatamente, pois informações úteis à investigação estão na memória; mas, se houver destruição de dados em andamento (arquivos sendo cifrados, por exemplo), desligar é a contenção correta.
3. **Preservar.** Antes de "limpar", registre: fotografe a tela, copie os registros relevantes para uma mídia externa, anote horários. Em casos graves, que possam envolver crime ou dados de terceiros, não mexa mais do que o necessário e procure orientação especializada.
4. **Comunicar.** Avise o responsável pela organização. Se houver dados pessoais de terceiros envolvidos, caberá a ele avaliar as comunicações previstas na LGPD. Avise também as pessoas cujas contas possam ter sido afetadas.
5. **Recuperar.** A partir de **outro** equipamento, confiável, troque as senhas de todas as contas usadas na máquina afetada, começando pelo e-mail, e encerre sessões abertas. Quanto à máquina: se houve acesso com privilégio de root, não há como garantir que ela está limpa. A conduta segura é reinstalar o sistema a partir de uma imagem oficial verificada (Módulo 3) e restaurar os dados de um backup anterior ao incidente, examinando o que for restaurado. Revogue chaves SSH que estavam na máquina.
6. **Aprender.** Descubra, na medida do possível, por onde o problema entrou, e corrija a causa: a senha fraca, o serviço exposto, a atualização pendente, o hábito de instalar programas de qualquer origem. Registre o incidente e ajuste a lista de verificação.

::: exemplo Um susto e uma resposta proporcional
A `maria` recebe um e-mail do provedor de sua conta de e-mail informando um novo acesso a partir de outro estado. Ela não clica em nenhum link da mensagem (pode ser *phishing* imitando o aviso). Abre o navegador, digita o endereço oficial do serviço e consulta a página de atividade da conta: o acesso é real. Do próprio notebook, que não apresenta nenhum sinal estranho, ela troca a senha por uma nova e exclusiva, encerra as demais sessões, ativa a verificação em duas etapas e confere se não foram criados filtros ou redirecionamentos de mensagens. Em seguida, lembra que usava a mesma senha em duas lojas virtuais e as troca também. Por fim, verifica a máquina: `last`, `sudo lastb` e `journalctl -t sudo` não mostram nada fora do comum. Conclusão provável: a senha vazou de algum outro serviço em que era reaproveitada, e não houve comprometimento do computador. A resposta foi rápida, proporcional e atacou a causa: o reúso de senhas.
:::

A lição do exemplo vale para toda a aula: a maior parte da segurança cotidiana está em hábitos simples, mantidos com constância. Ferramentas ajudam, mas não substituem atenção.

## Atividades de aprendizagem

### Atividade prática

Você fará uma auditoria básica e o endurecimento inicial da sua instalação (ou da máquina virtual do Módulo 3; se for mexer no *firewall* de uma máquina acessada por SSH, tire um *snapshot* antes). Reserve cerca de uma hora e meia. Registre comandos, saídas relevantes e decisões em um arquivo chamado `auditoria.txt`.

1. **Contas e privilégios.** Liste as contas de pessoas com o comando `awk` do exemplo da aula e os membros do grupo `sudo` com `getent group sudo`. Execute `sudo -l` e interprete a saída. Há alguma conta que não deveria existir ou que não deveria administrar a máquina?
2. **Uso do sudo e acessos.** Consulte `journalctl -t sudo --since "7 days ago"`, `last -n 10` e `sudo lastb -n 10`. Anote qualquer registro que você não reconheça.
3. **Serviços expostos.** Execute `sudo ss -tulnp` e faça uma tabela com porta, endereço de escuta e processo. Marque quais escutam apenas em `127.0.0.1` e quais em todas as interfaces. Para cada um destes, responda: é necessário?
4. **Firewall.** Instale o `ufw` se preciso. Defina as políticas padrão, crie as regras estritamente necessárias (se usar SSH, libere-o antes), ative e registre a saída de `sudo ufw status verbose`. Crie uma regra de teste para a porta 8080, liste com `status numbered` e remova-a pelo número.
5. **Espaço em disco.** Registre a saída de `df -h` e descubra os três maiores diretórios da sua pasta pessoal com `du` e `sort -h`. Instale o `ncdu` e explore `~`. Verifique o tamanho do journal e do cache do APT (`du -sh /var/cache/apt/archives`).
6. **Saúde do disco.** Instale o `smartmontools`, identifique o disco com `lsblk` e execute `sudo smartctl -H` nele. Em máquinas virtuais, o disco virtual pode não oferecer SMART; nesse caso, registre a mensagem obtida.
7. **Registros.** Execute `systemctl --failed` e `sudo journalctl -p err --since "7 days ago" --no-pager | tail -n 20`. Escolha uma mensagem e pesquise seu significado na documentação.
8. **Criptografia de arquivo.** Crie um arquivo de texto de teste, cifre-o com `gpg -c`, apague o original, decifre e compare o resultado com o esperado.
9. **Senhas.** Sem registrar nenhuma senha no arquivo, faça um inventário pessoal: em quais serviços críticos (e-mail, banco, nuvem) a verificação em duas etapas está ativa? Há senhas reutilizadas? Escreva um plano de ação com prazos.
10. Conclua o `auditoria.txt` com um parágrafo de avaliação: os três pontos mais fortes e os três pontos a melhorar na segurança da sua máquina.

### Exercícios de fixação

**Questão 1.** Explique o princípio do privilégio mínimo e dê dois exemplos de aplicação em um sistema Linux, um relativo a usuários e outro relativo a serviços.

**Questão 2.** Por que se diz que o backup é a defesa que funciona contra todas as ameaças? Que cuidado adicional o backup exige diante de programas que cifram arquivos para pedir resgate?

**Questão 3.** Sobre a ativação do `ufw` em uma máquina administrada remotamente por SSH, assinale a sequência correta.
a) `ufw enable`; `ufw default deny incoming`; `ufw allow ssh`
b) `ufw default deny incoming`; `ufw allow ssh`; `ufw enable`
c) `ufw allow ssh`; `ufw disable`; `ufw default allow incoming`
d) `ufw enable`; `ufw delete allow ssh`; `ufw status`

**Questão 4.** Qual é a diferença de efeito entre `sudo ufw allow 631/tcp` e `sudo ufw allow from 192.168.1.0/24 to any port 631 proto tcp`? Em que situação a segunda forma é preferível?

**Questão 5.** Cite quatro sinais que ajudam a reconhecer uma mensagem de *phishing* e descreva a conduta segura diante de um e-mail que pede a "atualização cadastral" por meio de um link.

**Questão 6.** O que a criptografia de disco inteiro protege e o que ela não protege? Por que ela aumenta a importância do backup?

**Questão 7.** Uma partição `/` aparece com 97% de uso. Descreva os comandos que você usaria para localizar o que ocupa espaço e cite três ações seguras para liberar espaço.

**Questão 8.** Um colega que administra o computador de uma clínica percebe um acesso indevido às fichas de pacientes e pretende apenas trocar a senha e não contar a ninguém. Com base nos princípios da LGPD e no plano de resposta a incidentes, explique por que essa conduta é inadequada e o que ele deveria fazer.

### Pesquisa complementar orientada

1. Na Cartilha de Segurança para Internet, do CERT.br (cartilha.cert.br), localize os materiais sobre autenticação e sobre verificação em duas etapas. Produza um folheto de uma página, em linguagem simples, para orientar colegas de trabalho ou familiares.
2. No texto da Lei nº 13.709/2018, no portal do Planalto, leia os artigos que tratam dos princípios e da segurança e do sigilo de dados. Elabore um quadro relacionando três princípios a medidas técnicas concretas que você adotaria no computador de uma pequena organização.
3. Na documentação oficial do Ubuntu sobre *firewall* e na página de manual `man ufw`, pesquise os perfis de aplicativos (`ufw app list`) e o registro de eventos (`ufw logging`). Escreva um resumo explicando para que servem e como consultar os eventos registrados.

## Resumo da aula

Segurança, nesta aula, deixou de ser um assunto misterioso para se tornar um conjunto de hábitos. Os princípios são poucos: dar a cada pessoa e a cada programa apenas o poder necessário; manter o sistema atualizado; empilhar defesas para que a falha de uma não seja fatal; e ter backup testado. Sobre eles se apoiam as práticas: senhas longas e exclusivas guardadas em um gerenciador, verificação em duas etapas, `sudo` usado com atenção, *firewall* negando por padrão o que chega e liberando apenas o necessário.

Você viu que o Linux não é imune a programas maliciosos, mas que os caminhos de entrada mais prováveis são software de origem duvidosa, serviços expostos e, acima de tudo, pessoas enganadas por mensagens fraudulentas. Conheceu a criptografia de disco e de arquivos como proteção contra perda e roubo de equipamentos.

Na manutenção, aprendeu a vigiar espaço em disco, registros e saúde dos discos, e a seguir uma lista de verificação mensal. Por fim, entendeu que administrar máquinas com dados de outras pessoas traz deveres previstos na LGPD e que um plano simples de resposta a incidentes ajuda a agir bem sob pressão.

- Confidencialidade, integridade e disponibilidade são os três objetivos da segurança.
- Privilégio mínimo, atualização, defesa em camadas e backup orientam todas as decisões.
- Senhas longas, exclusivas, em gerenciador; segundo fator ativado, a começar pelo e-mail.
- `ufw`: negar entradas por padrão, liberar o SSH antes de ativar, restringir regras à origem necessária.
- *Phishing* explora pressa e confiança; nunca informe senhas ou códigos por mensagem.
- Criptografia protege o equipamento perdido; não substitui o backup.
- `df`, `du` e `ncdu` para espaço; `journalctl`, `last` e `lastb` para registros; `smartctl` para discos.
- A LGPD exige medidas técnicas e administrativas de proteção e a comunicação de incidentes relevantes.
- Diante de um incidente: identificar, conter, preservar, comunicar, recuperar e aprender.

## Estudo de caso

Caso fictício elaborado para fins didáticos; nomes de pessoas e de organizações não correspondem a entidades reais.

**Contexto.** A Associação Comunitária Flor do Cerrado, em uma cidade do entorno de Goiânia, oferece reforço escolar e distribuição de cestas básicas. Tem três computadores doados, com Linux, e um notebook usado nas visitas às famílias. Nas máquinas ficam as fichas de cadastro de cerca de quatrocentas famílias: nomes, documentos, endereços, renda declarada e, em alguns casos, informações de saúde de crianças atendidas. O voluntário Edivaldo Marques, técnico em eletrônica, instalou os sistemas e é chamado quando "dá problema".

**Problema.** Em uma quinta-feira, a coordenadora Lucineide Farias liga para Edivaldo: o notebook das visitas foi esquecido em um ônibus e não foi encontrado. Ela pergunta se "tem como bloquear a distância". Edivaldo, que acabou de estudar segurança básica, faz um levantamento honesto da situação antes de responder.

O notebook tinha uma única conta, `associacao`, usada por todos os voluntários, com uma senha curta escrita em uma etiqueta colada na tampa. O disco não era cifrado. As fichas estavam em uma planilha na pasta Documentos, e havia também uma cópia antiga em um pendrive que ficava na mesma mochila. O navegador mantinha aberta a sessão do e-mail da associação, por onde chegam os pedidos de ajuda. O último backup da planilha tinha sido feito "há uns meses", para o HD de um dos computadores da sede.

Nos computadores da sede, a situação era parecida: a mesma conta e a mesma senha em todos, a conta com poderes de `sudo`, nenhum *firewall* ativo e atualizações pendentes havia muito tempo. Um dos computadores tinha o servidor SSH instalado, de uma experiência antiga, com autenticação por senha.

**Análise.** Edivaldo explica a Lucineide que não há como bloquear o notebook a distância e que, sem criptografia, quem estiver com o aparelho consegue ler as fichas, com ou sem a senha da etiqueta. Trata-se de um incidente de segurança envolvendo dados pessoais, inclusive dados sensíveis, e não pode ser tratado como simples perda de equipamento.

Ele propõe agir em três frentes. Contenção imediata: de um computador da sede, trocar a senha do e-mail da associação, encerrar todas as sessões abertas, ativar a verificação em duas etapas e trocar as senhas de quaisquer serviços usados no notebook. Comunicação: registrar o boletim de ocorrência da perda e levar o caso à diretoria da associação, para que avalie, com a orientação adequada, as comunicações previstas na LGPD à autoridade nacional e às famílias; Edivaldo deixa claro que essa decisão não é dele, mas que omitir o fato não é uma opção. Recuperação: localizar o backup mais recente e verificar o quanto do cadastro será preciso refazer.

Em seguida, vem a correção das causas, em um mutirão de sábado. O notebook substituto é instalado com criptografia de disco inteiro. Cada voluntário recebe uma conta individual, sem `sudo`; apenas Edivaldo e Lucineide administram. Etiquetas com senha são abolidas, e a associação adota um gerenciador de senhas. Nos computadores da sede, o sistema é atualizado, as atualizações automáticas de segurança são ativadas, o `ufw` é configurado para negar entradas e o servidor SSH sem uso é removido. A planilha ganha permissões restritas a um grupo, e o backup passa a ser semanal, cifrado, com teste de restauração mensal. A diretoria revisa, ainda, quais informações realmente precisam constar das fichas levadas às visitas, concluindo que os dados de saúde podem ficar apenas na sede.

**Questões para reflexão**

1. Liste as falhas de segurança existentes antes da perda do notebook e associe cada uma ao princípio violado (privilégio mínimo, atualização, defesa em camadas, backup).
2. Se o disco do notebook estivesse cifrado, o que mudaria na gravidade do incidente? E se, além disso, houvesse backup recente?
3. Por que a decisão sobre comunicar o incidente não cabe ao voluntário técnico, e qual é o papel dele nesse processo?
4. A diretoria decidiu não levar mais os dados de saúde nas visitas. A qual princípio da LGPD essa decisão corresponde, e que outras aplicações desse princípio você sugeriria?
5. Considerando que a associação depende de voluntários e de equipamentos doados, quais das medidas adotadas têm custo financeiro? O que isso indica sobre a relação entre segurança e hábitos?
