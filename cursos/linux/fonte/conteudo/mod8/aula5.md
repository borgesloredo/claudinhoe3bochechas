# Comunidades, certificações e próximos passos

## Objetivos de aprendizagem

- Organizar uma rotina de estudo continuado de Linux, apoiada em prática, documentação oficial e registro do que foi aprendido.
- Selecionar, entre as obras e os manuais de referência do curso, os mais adequados a cada necessidade de aprofundamento.
- Utilizar os canais oficiais de suporte das distribuições, formulando perguntas completas e respeitando a etiqueta das comunidades.
- Descrever as certificações Linux Essentials e LPIC-1, do Linux Professional Institute, e avaliar criticamente o papel das certificações na formação.
- Comparar trilhas de aprofundamento (suporte, administração de sistemas, DevOps e nuvem, segurança, desenvolvimento) e os conhecimentos que cada uma exige.
- Planejar e executar um projeto final integrador: instalar, configurar, proteger, automatizar e documentar uma estação Linux.

## Introdução

Você chegou à última aula do curso. Vale a pena olhar pelo retrovisor por um instante. No primeiro módulo, "software livre" talvez fosse apenas uma expressão; hoje você sabe o que são as quatro liberdades e por que as licenças importam. Depois, escolheu uma distribuição, instalou-a, aprendeu a usar um ambiente gráfico, a mover-se pela árvore de diretórios com o terminal, a gerenciar usuários, permissões e pacotes. Neste módulo, passou a enxergar processos e serviços, configurou a rede, protegeu a máquina e escreveu seus primeiros scripts. É um percurso considerável.

Ao mesmo tempo, quem estuda Linux descobre cedo uma verdade um pouco desconcertante: quanto mais se aprende, mais se percebe o tamanho do que falta aprender. Isso não é defeito seu nem do curso; é a natureza de um ecossistema vasto, em constante mudança, construído por milhares de pessoas. Ninguém "termina" de aprender Linux. Os profissionais mais experientes consultam manuais todos os dias. O que os distingue não é saber tudo de cor, e sim saber **onde procurar**, **como perguntar** e **como testar** uma ideia com segurança.

Por isso esta aula é diferente das anteriores. Ela quase não traz comandos novos. Em vez disso, entrega o mapa para a continuação da viagem: os livros e manuais em que este curso se apoiou e para que serve cada um; os lugares onde a comunidade se ajuda e as regras de convivência que valem neles; as certificações de entrada e o que elas cobram; os caminhos de aprofundamento possíveis; e um método para seguir estudando por conta própria. No fim, um projeto integrador convida você a reunir tudo o que aprendeu em uma única entrega.

Um aviso de franqueza: esta aula não promete emprego, salário ou atalhos. Certificados e cursos abrem conversas; o que sustenta uma trajetória é a competência demonstrável, construída com prática constante. O que oferecemos aqui são critérios para você decidir, com autonomia, os seus próximos passos.

## Aprender a aprender Linux

### O que muda quando o curso termina

Durante o curso, alguém escolheu a ordem dos assuntos, preparou os exemplos e propôs os exercícios. A partir de agora, essa curadoria passa a ser sua. O risco mais comum nessa transição é o estudo passivo: assistir a vídeos em sequência, ler tutoriais sem digitar nada, colecionar favoritos. A sensação é de progresso, mas pouco se fixa. Habilidade técnica se forma do mesmo modo que a de tocar um instrumento: fazendo, errando e corrigindo.

Uma rotina que funciona tem quatro movimentos, representados na figura a seguir.

::: figura tipo=ciclo | titulo=Ciclo de estudo continuado
Definir: escolher um objetivo pequeno e concreto
Consultar: ler a documentação pertinente
Praticar: executar e errar no laboratório
Registrar: anotar comandos, erros e soluções
Compartilhar: explicar a alguém ou publicar
:::

**Definir** significa trocar metas vagas ("aprender redes") por metas verificáveis ("configurar um endereço fixo em uma máquina virtual e acessá-la por SSH com chave"). **Consultar** significa ir primeiro à documentação oficial, e não ao primeiro resultado do buscador. **Praticar** exige um ambiente em que errar não custe caro: a máquina virtual com *snapshots*, que você montou no Módulo 3. **Registrar** transforma experiência em memória: um caderno de laboratório, em papel ou em arquivos de texto, com data, objetivo, comandos, o erro que apareceu e como foi resolvido. E **compartilhar**, seja explicando a um colega, seja respondendo a uma dúvida em um fórum, é o teste definitivo de que você entendeu.

### Fontes primárias antes de tudo

Ao longo dos módulos, insistimos em uma hierarquia de fontes. Ela vale ainda mais agora:

1. **A documentação instalada na própria máquina**: `man`, `--help`, `info` e `/usr/share/doc`, que você aprendeu a usar no Módulo 5. É a única que corresponde exatamente à versão do programa que você tem.
2. **A documentação oficial da distribuição e dos projetos**: manuais, guias de administração, notas de lançamento.
3. **Livros de referência**, que organizam o conhecimento e explicam os porquês.
4. **Comunidades oficiais**, quando as três anteriores não bastaram.
5. **Tutoriais, vídeos e blogs**, por último e com espírito crítico: confira a data, a distribuição e a versão a que se referem, e nunca execute comandos que você não entende.

::: atencao
Tutoriais envelhecem. Um passo a passo de cinco anos atrás pode recomendar comandos descontinuados (você viu exemplos disso no Módulo 7, com a forma antiga de adicionar chaves de repositórios) ou práticas hoje consideradas inseguras. Antes de seguir qualquer instrução encontrada na internet, verifique a data de publicação, a versão do sistema a que se refere e se a documentação oficial atual confirma o procedimento.
:::

### O inglês técnico

Boa parte da documentação mais completa e atualizada está em inglês. Há muito material de qualidade em português, incluindo traduções oficiais da documentação do Debian, e este curso procurou indicá-lo sempre que possível. Ainda assim, desenvolver a leitura de inglês técnico amplia enormemente o que você consegue consultar. Não é preciso fluência: o vocabulário técnico é repetitivo, as frases são diretas, e as mensagens de erro, que você já está acostumado a ler, são um ótimo ponto de partida. Uma estratégia prática é ler a página de manual primeiro em português, quando houver tradução, e depois em inglês, comparando.

## Documentação oficial: o que existe e quando usar

Você já usa as páginas de manual. Além delas, cada grande projeto mantém documentação própria, gratuita e pública. Conhecer o que cada uma oferece poupa horas de busca. O quadro a seguir resume as principais fontes citadas neste curso.

::: quadro titulo=Fontes de documentação oficial e seus usos
| Fonte | O que oferece | Quando recorrer |
|---|---|---|
| Páginas de manual (*man pages*) | referência de comandos, arquivos de configuração e chamadas do sistema | dúvida sobre opção, sintaxe ou formato de arquivo |
| Referência Debian | guia amplo de administração pós-instalação, com muitos exemplos de linha de comando | entender como o sistema Debian é organizado |
| Guia de instalação do Debian | preparação, particionamento e instalação em detalhe | antes e durante uma instalação |
| The Debian Administrator's Handbook | livro completo de administração, do básico a serviços de rede | estudo sistemático de administração |
| Documentação do Ubuntu | guias de desktop e de servidor mantidos pela Canonical e pela comunidade | tarefas específicas no Ubuntu |
| Documentação do Fedora | guias de instalação, administração e notas de versão | ao trabalhar com a família Red Hat |
| Manuais do GNU | Bash, Coreutils, tar, GRUB e outros componentes | aprofundar uma ferramenta específica |
:::

Algumas observações sobre cada uma.

As **páginas de manual** das chamadas do sistema e dos formatos de arquivo são mantidas pelo projeto Linux man-pages, e as dos comandos, pelos projetos que os desenvolvem [@manpages]. O Debian publica todas as páginas dos seus pacotes em um serviço de consulta na web, o que permite ler o manual de um comando mesmo sem tê-lo instalado e comparar versões entre lançamentos [@debian_apt].

A **Referência Debian** é um guia extenso escrito para quem já instalou o sistema e quer entendê-lo: gerenciamento de pacotes, inicialização, autenticação, rede, ferramentas de texto, entre outros temas, com forte ênfase em exemplos de comandos [@debian_reference]. Tem tradução para o português. Use-a como segunda leitura dos assuntos deste módulo.

O ***Debian Administrator's Handbook***, de Raphaël Hertzog e Roland Mas, é um livro inteiro publicado sob licença livre e disponível para leitura no site do projeto [@hertzog2022]. Cobre desde a instalação até a configuração de serviços de rede, com estudos de caso. A edição disponível refere-se a uma versão anterior do Debian; os fundamentos permanecem válidos, mas confira detalhes de versão na documentação atual.

A **documentação do Ubuntu** reúne guias oficiais de desktop e de servidor e uma área de ajuda comunitária [@ubuntu_docs]. A **documentação do Fedora** segue a mesma linha para o Fedora e é uma boa porta de entrada para quem pretende trabalhar com distribuições da família Red Hat [@fedora_docs].

Os **manuais do GNU**, como o do Bash e o do Coreutils, são as referências definitivas das ferramentas que você usa todos os dias no terminal [@bash_manual @coreutils_manual]. São longos e nem sempre didáticos, mas respondem a qualquer dúvida de detalhe.

Por fim, não esqueça as **notas de lançamento** (*release notes*) de cada versão da distribuição: é nelas que se anunciam as mudanças que podem quebrar hábitos antigos. Lê-las antes de uma atualização de versão, como recomendado no Módulo 7, é um costume de profissional.

::: exemplo Resolvendo uma dúvida só com fontes primárias
A `maria` quer que um script seja executado dez minutos depois de cada inicialização do notebook, e lembra que o `cron` não faz isso diretamente. Ela pratica a hierarquia de fontes:

```
$ man -k timer | grep systemd
systemd.timer (5)    - Timer unit configuration
systemd.time (7)     - Time and date specifications
$ man systemd.timer
```

Na página `systemd.timer`, ela busca com `/OnBoot` e encontra a diretiva `OnBootSec=`, que define um tempo contado a partir da inicialização. Em seguida, consulta a Referência Debian para ver onde criar unidades de usuário e, com `systemctl --user list-timers`, confere exemplos já existentes na própria máquina. Em quinze minutos, sem depender de nenhum tutorial, ela tem a resposta, sabe em que versão ela vale (a instalada) e aprendeu um caminho que servirá para a próxima dúvida. O comando `man -k`, do Módulo 5, continua sendo a porta de entrada.
:::

## Livros para continuar

As obras a seguir compõem as referências deste curso. Nenhuma é obrigatória, e ninguém precisa de todas. A ideia é que você saiba para que serve cada uma e escolha conforme o próximo objetivo. Várias estão disponíveis em bibliotecas públicas e universitárias. Comentamos aqui o escopo geral de cada obra; consulte o sumário antes de adquirir e dê preferência à edição mais recente que encontrar.

### Para dominar a linha de comando

- **The Linux Command Line**, de William Shotts [@shotts2019]: introdução completa ao uso do terminal, da navegação básica à escrita de scripts. É a continuação natural dos Módulos 5 e 6 e da aula sobre scripts.
- **Linux Pocket Guide**, de Daniel Barrett [@barrett2024]: guia de consulta rápida, organizado por tarefas, para ter ao lado do teclado.
- **A Practical Guide to Linux Commands, Editors, and Shell Programming**, de Mark Sobell e Matthew Helmke [@sobell2017]: obra extensa sobre comandos, editores e programação de shell, útil como referência de consulta.
- **Learning the vi and Vim Editors**, de Arnold Robbins e Elbert Hannah [@robbins2021]: para quem decidiu ir além do essencial do `vim` apresentado no Módulo 6.

### Para escrever scripts melhores

- **Shell Script Profissional**, de Aurelio Marinho Jargas [@jargas2008]: obra em português dedicada a boas práticas e técnicas de programação em shell.
- **Learning the bash Shell**, de Cameron Newham e Bill Rosenblatt [@newham2005]: estudo sistemático do Bash como ambiente interativo e como linguagem.

### Para administrar sistemas

- **UNIX and Linux System Administration Handbook**, de Evi Nemeth e coautores [@nemeth2018]: referência abrangente de administração, de processos e armazenamento a redes e segurança. Há uma edição anterior traduzida para o português, o **Manual Completo do Linux: guia do administrador** [@nemeth2007], que ainda vale pelos fundamentos, embora anteceda mudanças importantes como o systemd.
- **How Linux Works**, de Brian Ward [@ward2021]: explica o funcionamento interno do sistema (inicialização, dispositivos, processos, rede) para quem quer entender o que acontece por baixo dos comandos.
- **Linux Bible**, de Christopher Negus [@negus2020]: guia amplo, do uso de desktop à administração de servidores.
- **Linux: guia do administrador do sistema**, de Rubem Ferreira [@ferreira2008]: obra em português sobre administração; como é mais antiga, use-a para conceitos e confira os comandos na documentação atual.
- **The Debian Administrator's Handbook** [@hertzog2022], já comentado na seção anterior.

### Para os fundamentos

- **Sistemas Operacionais Modernos**, de Tanenbaum e Bos [@tanenbaum2016]; **Fundamentos de Sistemas Operacionais**, de Silberschatz, Galvin e Gagne [@silberschatz2015]; e **Arquitetura de Sistemas Operacionais**, de Machado e Maia [@machado2013]: livros-texto de graduação, em português, sobre processos, memória, sistemas de arquivos e entrada e saída. São a base teórica do que você observou na prática neste módulo.
- **Redes de Computadores e a Internet**, de Kurose e Ross [@kurose2021]: o caminho para aprofundar o que vimos na aula de rede.
- **Virtualization Essentials**, de Matthew Portnoy [@portnoy2016]: fundamentos de virtualização, complementando o Módulo 3.

### Para entender a cultura do software livre

- **Free Software, Free Society**, coletânea de ensaios de Richard Stallman [@stallman2015], e **Software Livre: a luta pela liberdade do conhecimento**, de Sérgio Amadeu da Silveira [@silveira2004]: a dimensão ética e política discutida no Módulo 1.
- **The Cathedral and the Bazaar**, de Eric Raymond [@raymond2001], e **The Success of Open Source**, de Steven Weber [@weber2004]: análises do modelo de desenvolvimento colaborativo.
- **Só por Prazer**, de Linus Torvalds e David Diamond [@torvalds2001]: o relato do criador do kernel sobre a origem do Linux.

::: saiba Como ler um livro técnico
Livro técnico não se lê como romance. Comece pelo sumário e pelo capítulo que resolve o seu problema atual. Leia com o terminal aberto e digite os exemplos. Marque o que não entendeu e volte depois. E desconfie da tentação de "terminar o livro antes de começar a praticar": é a prática que dá sentido à leitura.
:::

## Comunidades e canais de suporte

### Por que a comunidade é parte do sistema

No Módulo 1 vimos que o software livre é desenvolvido de forma colaborativa. O suporte segue a mesma lógica: em vez de uma central de atendimento, há comunidades em que usuários e desenvolvedores se ajudam, em geral de forma voluntária. Entender isso muda a postura de quem pede ajuda: do outro lado não há um atendente obrigado a responder, e sim pessoas doando tempo. Tratar bem essa relação é ao mesmo tempo uma questão de educação e de eficácia, pois perguntas bem-feitas recebem respostas melhores e mais rápidas.

### Canais oficiais das principais distribuições

Cada projeto documenta os próprios canais de suporte. O quadro a seguir reúne os principais; consulte sempre a página oficial indicada, porque endereços e plataformas mudam com o tempo.

::: quadro titulo=Canais oficiais de suporte comunitário
| Projeto | Canais indicados pelo próprio projeto | Observações |
|---|---|---|
| Debian | listas de discussão, entre elas a `debian-user-portuguese`; documentação e wiki; sistema de acompanhamento de falhas | a página de suporte do projeto lista todas as opções |
| Ubuntu | Ubuntu Discourse, Ask Ubuntu e salas de conversa em Matrix e IRC | o suporte comunitário concentra-se nas versões ainda mantidas |
| Fedora | Ask Fedora, dentro do Fedora Discussion; salas de conversa | área de boas-vindas com orientações para iniciantes |
:::

No **Debian**, o suporte comunitário tradicional acontece por listas de discussão por e-mail. Existe uma lista específica para usuários que falam português, a `debian-user-portuguese`, aberta a perguntas sobre instalação, configuração e uso; seus arquivos são públicos e podem ser pesquisados sem inscrição. A página de suporte do projeto apresenta também a documentação, o wiki e o sistema de acompanhamento de falhas [@m8_debian_suporte].

No **Ubuntu**, a documentação do projeto indica, para ajuda técnica da comunidade, o Ubuntu Discourse, espaço de discussão do projeto, e o Ask Ubuntu, site de perguntas e respostas, além de salas de conversa em tempo real [@m8_ubuntu_suporte]. As comunidades concentram o suporte nas versões que ainda estão dentro do ciclo de manutenção, mais um motivo para não permanecer em versões abandonadas.

No **Fedora**, o canal indicado é o Ask Fedora, que funciona dentro da plataforma Fedora Discussion [@m8_fedora_ajuda].

Além dos canais das distribuições, cada programa costuma ter os seus: a página do projeto indica onde tirar dúvidas e onde relatar falhas. Existem ainda grupos locais de usuários, encontros e eventos de software livre, como comentado no Módulo 1; participar deles é uma ótima forma de aprender e conhecer pessoas da área. Procure os que existirem na sua região e confirme as informações nas páginas dos organizadores.

E as redes sociais, os grupos de mensagens e os assistentes automáticos? Podem ajudar, com a ressalva de sempre: confira o que receber nas fontes primárias antes de executar, sobretudo quando o comando envolver `sudo`.

### Antes de perguntar

Quem responde em comunidades costuma dizer que a maior parte das perguntas já foi respondida. Pesquisar antes é sinal de respeito e, frequentemente, resolve o problema:

1. **Leia a mensagem de erro inteira.** Como vimos na aula sobre serviços, a explicação costuma estar nela ou no registro (`journalctl`).
2. **Consulte o manual** do comando e a documentação da distribuição.
3. **Pesquise o texto exato do erro**, entre aspas, nos arquivos da lista ou do fórum e em um buscador.
4. **Tente isolar o problema.** Ele acontece com outro usuário? Em uma máquina virtual limpa? Depois de qual alteração começou?

Se, depois disso, a dúvida persistir, pergunte. E anote o que você já tentou: isso fará parte da pergunta.

### Como fazer uma boa pergunta

No Módulo 5 apresentamos a ideia; agora, com mais bagagem, podemos detalhá-la. Uma boa pergunta permite que um desconhecido, sem acesso à sua máquina, entenda a situação e consiga reproduzi-la. Ela contém:

- **Um título específico**: "Wi-Fi não conecta" é ruim; "Debian 13: placa Wi-Fi não aparece em `ip link` após a instalação" é bom.
- **O objetivo**: o que você está tentando fazer, e não apenas o passo em que travou.
- **O ambiente**: distribuição e versão (`cat /etc/os-release`), ambiente gráfico, hardware relevante.
- **O que foi feito**: os comandos exatos, copiados como texto.
- **O que aconteceu**: a mensagem de erro completa, copiada como texto, e não como foto da tela.
- **O que era esperado** e **o que já foi tentado**.

::: exemplo Uma pergunta ruim e uma pergunta boa
Pergunta ruim, do tipo que fica sem resposta:

"Socorro!!! Meu Linux não atualiza mais, alguém sabe resolver? Urgente."

Não se sabe a distribuição, a versão, o comando, nem o erro. Quem quiser ajudar terá de fazer cinco perguntas antes de começar. Agora, a mesma situação bem relatada:

"Assunto: Debian 13 (trixie): `apt update` falha com NO_PUBKEY após adicionar repositório de terceiros.

Olá. Uso o Debian 13 com GNOME em um notebook. Ontem adicionei o repositório de um programa de videoconferência seguindo as instruções do site do fornecedor. Desde então, o `sudo apt update` termina com erro. Saída completa:

(aqui, o texto copiado do terminal)

O arquivo que criei em `/etc/apt/sources.list.d/` contém:

(aqui, o conteúdo do arquivo)

Já tentei baixar novamente a chave e gravá-la em `/etc/apt/keyrings/`, sem sucesso. Verifiquei na documentação que a linha deveria conter `signed-by`, mas não tenho certeza do caminho correto. O que estou fazendo de errado? Obrigada."

Em um minuto de leitura, qualquer pessoa experiente identifica o problema, tema do Módulo 7. Repare também no que **não** está na pergunta: senhas, endereços públicos, dados pessoais de terceiros. Revise sempre o que copia do terminal antes de publicar.
:::

### Etiqueta e convivência

As comunidades têm regras de conduta, quase sempre publicadas na página de entrada do canal. Algumas valem em toda parte:

- **Seja cordial e paciente.** Ninguém é obrigado a responder, e fusos horários existem.
- **Use o canal e o idioma adequados.** Dúvida de uso vai para o canal de usuários, não para o de desenvolvimento. Nos canais internacionais, escreva em inglês simples; nos canais em português, em português.
- **Não repita a mesma pergunta em vários lugares** ao mesmo tempo.
- **Responda no próprio tópico** e evite mensagens privadas não solicitadas a quem ajudou.
- **Conte como terminou.** Quando resolver, descreva a solução e agradeça. Sua mensagem será encontrada por alguém com o mesmo problema daqui a um ano.
- **Aceite correções com serenidade** e corrija os outros com gentileza. Todos já foram iniciantes.
- **Proteja dados.** Nunca publique senhas, chaves privadas ou informações pessoais de terceiros.

### De quem pergunta a quem contribui

Há um momento em que você nota que sabe responder a uma dúvida de outra pessoa. Responder é a forma mais simples de contribuir, e uma das melhores maneiras de consolidar o que aprendeu. Outras formas, comentadas no Módulo 1, estão ao seu alcance desde já: relatar falhas com clareza (no Debian, a ferramenta `reportbug` conduz o processo), melhorar uma página de documentação, ajudar em traduções para o português. Nenhuma delas exige saber programar, e todas são atividades concretas e públicas, que mostram o que você sabe fazer.

## Certificações: o que são e o que cobram

### Para que serve uma certificação

Uma **certificação** é um exame, aplicado por uma entidade, que atesta que a pessoa demonstrou determinado conjunto de conhecimentos em determinada data. Para quem está começando, ela pode ter três utilidades: dar um **roteiro de estudos** organizado e reconhecido; oferecer uma **meta** com prazo, que ajuda a manter a disciplina; e servir como **evidência** de conhecimento para terceiros.

Ela também tem limites, que convém conhecer para não criar expectativas irreais. Um certificado não substitui a prática nem garante contratação; exames têm custo; alguns têm validade limitada; e o conteúdo cobrado nem sempre coincide com o que a sua realidade exige. A decisão de fazer um exame deve considerar o seu objetivo, o seu orçamento e o que as oportunidades que lhe interessam costumam pedir. Mesmo que você decida não fazer exame algum, os **objetivos** publicados pelas certificadoras são excelentes listas de verificação gratuitas para orientar o estudo.

### Linux Essentials

O **Linux Professional Institute** (LPI) é uma organização que oferece certificações independentes de distribuição. Sua certificação de entrada é o **Linux Essentials**, um certificado introdutório, voltado a quem está começando a trabalhar com Linux e software livre [@lpi_essentials]. Segundo as informações publicadas pelo LPI na data de elaboração desta apostila, o exame, identificado pelo código 010, tem 40 questões a serem respondidas em 60 minutos, e o certificado não exige renovação. Os objetivos atuais estão na versão 2.0 e organizam-se em cinco tópicos [@m8_lpi_010obj]:

- o sistema operacional Linux e o software de código aberto (distribuições, principais aplicativos, licenças, usos do Linux);
- fundamentos da linha de comando (uso do terminal, documentação, arquivos, diretórios e caminhos);
- processamento de dados;
- fundamentos de administração de sistemas Linux;
- segurança e permissões de arquivos.

Se você comparar essa lista com a matriz deste curso, verá grande sobreposição: software livre e distribuições (Módulos 1 e 2), linha de comando e arquivos (Módulos 5 e 6), administração básica, rede e segurança (Módulos 6 e 8). O curso não foi desenhado como preparatório para o exame, e os objetivos oficiais têm itens específicos que você precisará estudar à parte; ainda assim, a base está construída.

### LPIC-1

O passo seguinte na trilha do LPI é a **LPIC-1**, certificação de administrador de sistemas Linux em nível inicial [@lpi_lpic1]. De acordo com o LPI, para obtê-la é preciso ser aprovado em **dois exames**, o 101 e o 102, cada um com 60 questões e duração de 90 minutos, em formato de múltipla escolha e de preenchimento de lacunas. A certificação tem validade de cinco anos. Na versão vigente dos objetivos, os tópicos distribuem-se como mostra o quadro a seguir [@m8_lpi_101obj].

::: quadro titulo=Tópicos dos exames da LPIC-1 e módulos relacionados deste curso | fonte=@m8_lpi_101obj
| Exame | Tópico | Módulos relacionados |
|---|---|---|
| 101 | Arquitetura do sistema | 3 e 8 |
| 101 | Instalação do Linux e gerenciamento de pacotes | 3 e 7 |
| 101 | Comandos GNU e Unix | 5 e 6 |
| 101 | Dispositivos, sistemas de arquivos Linux e FHS | 3, 5 e 6 |
| 102 | Shells e scripts de shell | 5 e 8 |
| 102 | Interfaces e desktops | 4 |
| 102 | Tarefas administrativas | 6 e 8 |
| 102 | Serviços essenciais do sistema | 8 |
| 102 | Fundamentos de rede | 8 |
| 102 | Segurança | 6 e 8 |
:::

A LPIC-1 cobra profundidade bem maior do que este curso oferece: gerenciamento de pacotes também na família RPM, particionamento e LVM, expressões regulares, o editor `vi` em detalhe, configuração de serviços, criptografia com OpenSSH e GnuPG, entre outros. Encare-a como um objetivo de médio prazo, a ser perseguido com meses de estudo e prática.

::: atencao
Códigos de exame, versões dos objetivos, quantidade de questões, idiomas disponíveis, preços e regras de validade são alterados periodicamente pelas certificadoras. As informações desta seção refletem o que o LPI publicava na data de elaboração da apostila. Antes de se inscrever, de comprar material preparatório ou de planejar os estudos, consulte as páginas oficiais da certificação e baixe a versão vigente dos objetivos.
:::

### Outras certificações

Há outras certificações de administração de sistemas Linux no mercado. Duas, mantidas por entidades já citadas neste curso, diferem das do LPI pelo formato: em vez de questões de múltipla escolha, o candidato executa tarefas práticas em um sistema real. A Red Hat oferece a **RHCSA** (*Red Hat Certified System Administrator*), cujo exame é prático e baseado no Red Hat Enterprise Linux [@m8_redhat_rhcsa]. A Linux Foundation oferece a **LFCS** (*Linux Foundation Certified System Administrator*), também com exame prático e sem vínculo com uma distribuição específica [@m8_lf_lfcs]. Ambas pressupõem experiência de linha de comando superior à de um curso introdutório. Se alguma delas lhe interessar, a fonte de informação é a página oficial da entidade.

### Como estudar para um exame

O método é o mesmo de todo o resto, com um roteiro externo:

1. **Baixe os objetivos oficiais** e transforme-os em lista de verificação.
2. **Autoavalie-se** item por item: "sei fazer sem consultar", "sei com consulta", "não sei".
3. **Estude por objetivo**, sempre com prática em laboratório.
4. **Use os materiais de estudo oficiais** quando existirem; o LPI publica materiais de aprendizagem gratuitos em seu portal.
5. **Simule as condições do exame**: tempo cronometrado e sem consulta.
6. **Marque o exame** apenas quando a autoavaliação estiver consistentemente boa.

::: exemplo Autoavaliação a partir dos objetivos
A `maria` baixa os objetivos do Linux Essentials e monta uma planilha com três colunas. Um trecho:

- "Uso básico da linha de comando, variáveis e aspas": sei fazer sem consultar (Módulo 5 e aula de scripts).
- "Compactar e extrair arquivos com `tar`, `gzip`, `zip`": sei com consulta (Módulo 6); preciso praticar as opções sem olhar o manual.
- "Transformar comandos em um script": sei fazer; revisar `for` e códigos de saída.
- "Consultar a configuração de rede e testar a conexão": sei fazer (aula de rede).
- "Tipos de licença de código aberto": sei explicar as recíprocas e as permissivas (Módulo 1); revisar nomes e diferenças.
- "Onde os dados ficam armazenados: processos, registros, `/proc`": sei com consulta; refazer a primeira aula deste módulo.

Em uma tarde, ela tem um diagnóstico honesto: cerca de dois terços dos itens em verde e uma lista objetiva do que estudar nas semanas seguintes. A redação dos itens acima é uma paráfrase ilustrativa; a lista real deve ser obtida na página oficial.
:::

## Trilhas de aprofundamento

O Linux não é uma profissão; é uma base sobre a qual várias áreas se apoiam. No Módulo 1, vimos onde ele é usado profissionalmente. Agora, com o curso concluído, vale olhar para cinco direções de aprofundamento e para o que cada uma exige estudar. Não são caixas fechadas: há muita sobreposição entre elas, e é comum que uma pessoa transite de uma para outra ao longo do tempo. A figura a seguir compara os focos.

::: figura tipo=comparativo | titulo=Cinco trilhas de aprofundamento a partir do Linux
Suporte | atendimento a usuários; estações e periféricos; redes locais; documentação de chamados
Administração | servidores e serviços; usuários e armazenamento; backup; monitoramento
DevOps e nuvem | automação; contêineres; integração contínua; infraestrutura como código
Segurança | endurecimento de sistemas; análise de registros; resposta a incidentes; redes
:::

A quinta trilha, a de **desenvolvimento**, percorre todas as outras: quem programa usa o Linux como ambiente de trabalho, e as ferramentas de linha de comando fazem parte do seu dia a dia.

### Suporte técnico

É a porta de entrada mais frequente na área: instalar e configurar estações, resolver problemas de usuários, cuidar de impressoras e redes locais, registrar atendimentos. Do que você aprendeu, quase tudo se aplica diretamente: instalação e *dual boot* (Módulo 3), ambientes gráficos e aplicativos (Módulo 4), usuários e permissões (Módulo 6), pacotes (Módulo 7), e os roteiros de diagnóstico deste módulo. Para aprofundar: fundamentos de redes, com o livro de [@!kurose2021] como apoio; hardware; e, muito importante, comunicação: explicar com paciência, escrever procedimentos claros, documentar o que foi feito. Ambientes de suporte quase sempre são mistos, portanto conhecer também outros sistemas operacionais é uma vantagem.

### Administração de sistemas

Quem administra sistemas cuida de servidores: instala, configura, mantém atualizados e disponíveis os serviços de que outras pessoas dependem, como arquivos, web, bancos de dados e e-mail. É a continuação direta deste módulo. O que estudar: serviços de rede (servidor web, DNS, compartilhamento de arquivos), armazenamento (particionamento avançado, LVM, RAID), backup em escala, monitoramento, automação com scripts e noções de virtualização. A obra de [@!nemeth2018] e o manual de [@!hertzog2022] cobrem esse território, e os objetivos da LPIC-1 servem de roteiro. A prática se faz em laboratório: montar um pequeno servidor em máquina virtual, quebrá-lo e consertá-lo ensina mais do que qualquer leitura.

### DevOps e nuvem

Nessa trilha, a infraestrutura é tratada como software: em vez de configurar servidores à mão, escrevem-se arquivos que descrevem a configuração desejada, e ferramentas a aplicam de forma repetível. Os servidores, em geral, estão em provedores de nuvem, que você conheceu como forma de virtualização no Módulo 3. O que estudar, nesta ordem aproximada:

- **Versionamento com Git.** É o ponto de partida obrigatório: todo o trabalho dessa área, de scripts a arquivos de configuração, é mantido em repositórios versionados. O livro *Pro Git*, de Scott Chacon e Ben Straub, está disponível gratuitamente no site oficial do Git, com tradução para o português [@m8_progit].
- **Scripts de shell mais sólidos** e uma linguagem de uso geral, como Python.
- **Contêineres**, a forma leve de empacotar e isolar aplicações que situamos no Módulo 3, e, mais adiante, a orquestração de contêineres.
- **Automação de configuração** e **integração e entrega contínuas**, práticas que encadeiam testes e implantação.
- **Fundamentos de redes e de segurança**, que sustentam tudo isso.

É uma trilha que exige base firme de Linux. Quem tenta pular direto para as ferramentas da moda, sem entender processos, permissões, rede e serviços, costuma travar no primeiro problema real.

### Segurança

A aula sobre segurança básica mostrou a ponta de um campo enorme: proteção de sistemas e redes, análise de registros, resposta a incidentes, testes de segurança autorizados, conformidade com leis e normas. O que estudar: redes em profundidade (não há segurança sem entender protocolos), administração de sistemas (só se protege bem o que se conhece), criptografia aplicada, e os materiais do CERT.br sobre prevenção e tratamento de incidentes [@certbr]. Uma observação ética, já feita no Módulo 2 a propósito de distribuições voltadas a testes de segurança: técnicas de ataque só podem ser praticadas em ambientes próprios ou com autorização expressa. O laboratório em máquinas virtuais isoladas existe para isso.

### Desenvolvimento

Para quem quer programar, o Linux é um ambiente privilegiado: compiladores, interpretadores, bibliotecas e ferramentas estão a um `apt install` de distância, e o terminal integra tudo. O que estudar: uma linguagem de programação, do começo e com projetos próprios; Git, novamente; o editor de sua escolha em profundidade; e as ferramentas de texto do Módulo 6, que continuam úteis para sempre. Contribuir com projetos de software livre, começando por correções pequenas e documentação, é uma escola prática e pública.

O quadro a seguir resume os estudos prioritários por trilha.

::: quadro titulo=O que estudar em cada trilha, além do conteúdo deste curso
| Trilha | Prioridades de estudo | Primeiro projeto prático sugerido |
|---|---|---|
| Suporte técnico | redes locais, hardware, comunicação e documentação | manual de procedimentos de uma estação padronizada |
| Administração de sistemas | serviços de rede, armazenamento, backup, monitoramento | servidor de arquivos com backup automático em máquina virtual |
| DevOps e nuvem | Git, scripts, contêineres, automação | repositório com scripts que configuram uma máquina do zero |
| Segurança | redes, endurecimento, registros, resposta a incidentes | auditoria documentada de uma máquina de laboratório |
| Desenvolvimento | linguagem de programação, Git, ferramentas de texto | pequeno utilitário de linha de comando publicado com documentação |
:::

::: saiba Conhecimentos que servem a todas as trilhas
Três competências aparecem em todas as linhas do quadro e merecem investimento desde já: **redes**, porque quase todo problema real envolve comunicação entre máquinas; **Git**, porque é a forma padrão de guardar e compartilhar trabalho técnico; e **escrita**, porque documentar com clareza o que foi feito é o que torna o seu trabalho útil para outras pessoas, e para você mesmo no futuro.
:::

## Laboratório, portfólio e plano de estudos

### O laboratório caseiro

Um **laboratório** é qualquer ambiente em que você pode experimentar sem medo de causar prejuízo. Não exige equipamento caro. As opções, em ordem crescente de investimento:

- **Máquinas virtuais no seu computador**, como as do Módulo 3. Com *snapshots*, você volta no tempo depois de cada desastre. Duas máquinas virtuais em rede interna já permitem praticar SSH, *firewall*, compartilhamento de arquivos e relação entre cliente e servidor.
- **Um computador antigo** reaproveitado como servidor doméstico, sem monitor, administrado por SSH. Ensina o que as máquinas virtuais escondem: hardware real, discos reais, falhas reais.
- **Uma placa de baixo custo**, do tipo comentado no Módulo 3, para projetos pequenos que ficam ligados o tempo todo.

Regras de bom uso: mantenha o laboratório separado dos seus dados importantes; anote cada experimento no caderno de laboratório; e, de tempos em tempos, destrua tudo e reconstrua a partir das suas anotações. Se você consegue refazer do zero seguindo o que escreveu, é sinal de que aprendeu e de que documentou bem.

### O portfólio

Um **portfólio** é um conjunto organizado de evidências do que você sabe fazer. Para quem está começando, ele substitui com vantagem a frase "tenho conhecimentos em Linux". Pode conter: os scripts que você escreveu, comentados e com instruções de uso; relatos de projetos de laboratório ("como montei um servidor de arquivos com backup"); procedimentos que você documentou; contribuições a projetos e respostas úteis em comunidades. O lugar natural para publicá-lo é um repositório Git em uma plataforma de hospedagem de código, o que, de quebra, demonstra que você sabe usar Git.

Cuidados indispensáveis: **nunca publique senhas, chaves privadas, endereços e nomes de máquinas reais, nem dados de terceiros**. Revise cada arquivo antes de publicar, substitua informações reais por exemplos fictícios e escolha uma licença para o que publicar, como aprendeu no Módulo 1.

::: exemplo Um item de portfólio bem documentado
Cada projeto do portfólio deve ter um arquivo de apresentação, por convenção chamado `README`, que responda às perguntas de quem chega. A `maria` publica o script de backup da aula anterior com um texto assim:

```
backup-pessoal
==============
Script em Bash que gera uma cópia compactada da pasta pessoal em um
disco externo, com data no nome, registro em log e rotação das
cópias antigas.

Requisitos: Bash, GNU tar, disco de destino montado.
Uso:        backup.sh [DESTINO]
Exemplo:    backup.sh /media/maria/BACKUP
Agendar:    30 22 * * * flock -n /tmp/backup.lock ~/bin/backup.sh

O que aprendi: verificação de ponto de montagem, códigos de saída do
tar, rotação com ls e tail, agendamento com cron e flock.
Limitações: não faz cópia incremental; ver ideias em PENDENCIAS.
Licença: GPL-3.0-or-later.
```

Em vinte linhas, o leitor sabe o que o projeto faz, como usá-lo, o que a autora aprendeu e quais são os limites conhecidos. Reconhecer limitações não diminui o trabalho; mostra maturidade.
:::

### Um plano de estudos de 90 dias

Planos vagos não sobrevivem à segunda semana. O plano a seguir é um exemplo para quem dispõe de cerca de cinco a seis horas semanais e quer consolidar o conteúdo do curso, avançando um degrau. Adapte os temas à trilha que escolheu. O princípio é: um tema por quinzena, um resultado verificável ao fim de cada uma, e tudo registrado.

::: tabela titulo=Exemplo de plano de estudos de 90 dias
| Período | Tema | Resultado verificável |
|---|---|---|
| Semanas 1 e 2 | laboratório e revisão da linha de comando | duas máquinas virtuais em rede e caderno de laboratório iniciado |
| Semanas 3 e 4 | usuários, permissões e pacotes | pasta compartilhada com grupo e SGID; rotina de atualização documentada |
| Semanas 5 e 6 | serviços, registros e agendamento | serviço instalado, habilitado e monitorado; tarefa no `cron` com log |
| Semanas 7 e 8 | rede e SSH | endereço fixo, acesso por chave e *firewall* configurados e testados |
| Semanas 9 e 10 | scripts e Git | três scripts próprios versionados em repositório, com `README` |
| Semanas 11 e 12 | projeto integrador | estação instalada, protegida, automatizada e documentada |
| Semana 13 | revisão e autoavaliação | lista de objetivos de uma certificação marcada item a item; plano seguinte |
:::

Três conselhos para o plano sair do papel. Primeiro, **horário fixo**: três sessões de duas horas em dias definidos funcionam melhor do que "quando sobrar tempo". Segundo, **uma coisa de cada vez**: resista à vontade de abrir cinco frentes. Terceiro, **revisão quinzenal**: o que foi cumprido, o que atrasou, o que ajustar. Atrasar é normal; abandonar por causa do atraso é que não deve acontecer. A figura a seguir mostra a progressão.

::: figura tipo=fluxo | titulo=Progressão do plano de 90 dias
Base: laboratório montado e linha de comando revisada
Sistema: usuários, permissões e pacotes sob controle
Operação: serviços, registros e agendamentos funcionando
Conexão: rede, SSH e firewall configurados e testados
Automação: scripts próprios versionados com Git
Integração: projeto final entregue e próximos objetivos definidos
:::

## Revisão integradora e projeto final

### O curso em uma página

Antes do projeto, uma revisão em voo rasante do caminho percorrido, módulo a módulo, com a pergunta que cada um ensinou a responder:

1. **Software Livre e o Universo Linux**: o que é software livre, de onde vem o Linux e que direitos e deveres as licenças estabelecem?
2. **Distribuições Linux**: o que é uma distribuição, quais são as principais famílias e como escolher uma para cada situação?
3. **Dispositivos, Instalação e Virtualização**: como verificar a compatibilidade, preparar a mídia, particionar, instalar, conviver com outro sistema e montar máquinas virtuais?
4. **Ambientes de Desktop e Uso Cotidiano**: como funcionam os ambientes gráficos e como realizar as tarefas do dia a dia com aplicativos livres?
5. **Sistema de Arquivos e Terminal**: como a árvore de diretórios é organizada e como navegar, manipular arquivos e buscar ajuda pela linha de comando?
6. **Gerenciamento de Arquivos, Usuários e Permissões**: como controlar quem acessa o quê, fazer backup, editar configurações e combinar comandos com *pipes*?
7. **Gerenciamento de Pacotes com o APT**: como instalar, atualizar e remover software com segurança, e como resolver os problemas mais comuns?
8. **Configuração, Administração Básica e Próximos Passos**: como observar processos e serviços, configurar a rede, proteger e manter o sistema, automatizar tarefas e continuar aprendendo?

Se alguma dessas perguntas ainda lhe parece nebulosa, esse é o módulo a revisitar antes de seguir adiante.

### O projeto final

O projeto final reúne as competências do curso em uma única entrega: **instalar, configurar, proteger, automatizar e documentar uma estação Linux** para um cenário definido por você. Pode ser real (o computador de um familiar, de uma pequena organização que você ajuda, com a devida autorização e backup) ou simulado em máquina virtual, que é o recomendado para a primeira vez. A figura a seguir mostra as cinco etapas.

::: figura tipo=fluxo | titulo=Etapas do projeto final integrador
Planejar: descrever o cenário, os usuários, os requisitos e a distribuição escolhida
Instalar: preparar a mídia verificada, particionar e instalar o sistema
Configurar: criar usuários e grupos, instalar programas, ajustar rede e ambiente
Proteger: atualizar, ativar firewall, revisar privilégios e implantar backup
Automatizar: escrever e agendar scripts de backup e de relatório
Documentar: registrar decisões, procedimentos e resultados de testes
:::

O quadro a seguir detalha o que se espera em cada etapa e onde encontrar o conteúdo de apoio.

::: quadro titulo=Roteiro do projeto final e módulos de apoio
| Etapa | Entregas mínimas | Módulos de apoio |
|---|---|---|
| Planejar | descrição do cenário; justificativa da distribuição com critérios; licenças dos principais programas | 1 e 2 |
| Instalar | imagem verificada por soma de verificação; esquema de particionamento justificado; instalação concluída | 3 |
| Configurar | ambiente gráfico ajustado; ao menos três usuários e um grupo com pasta compartilhada; programas instalados pelo APT; nome da máquina e rede definidos | 4, 5, 6, 7 e 8 |
| Proteger | sistema atualizado e atualizações automáticas ativas; `ufw` configurado; revisão de `sudo` e de portas; backup testado com restauração | 6, 7 e 8 |
| Automatizar | script de backup e script de relatório agendados no `cron`, com registros | 8 |
| Documentar | relatório com decisões, comandos principais, testes realizados e lista de manutenção mensal | todos |
:::

A **documentação** é a parte que mais distingue um trabalho amador de um profissional, e a que os iniciantes mais negligenciam. O relatório do projeto deve permitir que outra pessoa, com conhecimentos equivalentes aos seus, entenda o que foi feito e consiga manter a máquina. Uma estrutura sugerida:

- **Cenário e requisitos**: para quem é a máquina, o que precisa fazer, que restrições existem.
- **Decisões e justificativas**: distribuição, particionamento, programas, política de usuários. Uma decisão sem justificativa não ensina nada a quem lê.
- **Procedimentos**: os comandos principais de cada etapa, na ordem, com comentários.
- **Testes**: como você verificou que cada item funciona, incluindo a restauração do backup e o acesso de cada usuário apenas ao que deve acessar.
- **Operação**: lista de manutenção mensal, localização dos registros e dos scripts, o que fazer em caso de problema.
- **Pendências e melhorias**: o que ficou por fazer e o que você faria diferente.

Na autoavaliação, pergunte-se: outra pessoa conseguiria reconstruir esta máquina a partir do meu relatório? Cada usuário tem apenas os privilégios de que precisa? O backup foi restaurado de verdade? Os scripts lidam com as falhas previsíveis? Se a resposta a todas for sim, você tem em mãos, além de uma estação bem montada, o primeiro item do seu portfólio.

## Atividades de aprendizagem

### Atividade prática

A atividade prática desta aula é o início do projeto final. Nesta sessão, de cerca de uma hora e meia, você fará o planejamento e a primeira parte da execução; as demais etapas seguem no seu ritmo, conforme o plano de estudos.

1. **Defina o cenário.** Escolha um caso concreto: a estação da secretaria de uma escola, o computador de um pequeno comércio, a máquina de estudos de uma família com três pessoas. Escreva um parágrafo descrevendo quem usa, para quê e com que restrições de hardware.
2. **Liste os requisitos.** Usuários e seus papéis, programas necessários, dados a proteger, necessidade de acesso remoto, impressora, rede.
3. **Escolha a distribuição** aplicando a matriz de decisão do Módulo 2 e registre a justificativa.
4. **Prepare o laboratório.** Crie uma máquina virtual nova, baixe a imagem do site oficial e verifique sua integridade, como no Módulo 3. Registre a soma de verificação obtida.
5. **Instale o sistema** com o esquema de particionamento que você justificou. Tire um *snapshot* ao final.
6. **Crie o esqueleto da documentação**: um diretório `projeto-final` com um arquivo `README` e as seções sugeridas na aula. Preencha "Cenário e requisitos" e "Decisões e justificativas".
7. **Crie os usuários e o grupo** do cenário e a pasta compartilhada com as permissões adequadas. Teste entrando com cada conta. Registre os comandos e o resultado dos testes.
8. **Planeje as próximas etapas** (configurar, proteger, automatizar) em uma lista com datas, distribuindo-as nas semanas seguintes.
9. **Monte seu plano de 90 dias** adaptando a tabela da aula à trilha de seu interesse e definindo dias e horários de estudo.

### Exercícios de fixação

**Questão 1.** Explique por que a documentação instalada na própria máquina (`man`, `/usr/share/doc`) deve ser a primeira fonte de consulta, antes de tutoriais encontrados na internet.

**Questão 2.** Associe cada necessidade à fonte mais indicada entre as apresentadas na aula: (I) entender em profundidade a organização de um sistema Debian já instalado; (II) lembrar a sintaxe de uma opção do `tar`; (III) estudar de forma sistemática a administração de sistemas; (IV) aprofundar a escrita de scripts em português.

**Questão 3.** Sobre a formulação de perguntas em comunidades, assinale a alternativa que reúne apenas boas práticas.
a) Título genérico, urgência no assunto e foto da tela com o erro.
b) Repetir a pergunta em vários canais e enviar mensagem privada a quem costuma responder.
c) Informar distribuição e versão, comandos e mensagens de erro como texto, e o que já foi tentado.
d) Omitir o que já foi tentado para não influenciar quem responde.

**Questão 4.** Cite três utilidades e três limites de uma certificação para quem está começando na área.

**Questão 5.** Segundo as informações do LPI apresentadas na aula, quantos exames compõem a LPIC-1 e qual é a diferença de formato entre os exames do LPI e os exames práticos de outras certificações citadas?

**Questão 6.** Por que o versionamento com Git é recomendado em todas as trilhas de aprofundamento? Dê dois exemplos de arquivos produzidos neste módulo que valeria a pena versionar.

**Questão 7.** Que cuidados devem ser tomados antes de publicar scripts e relatos de laboratório em um portfólio público?

**Questão 8.** No projeto final, por que a etapa de documentação inclui uma seção de testes? Dê dois exemplos de testes que comprovam que a etapa "proteger" foi bem executada.

### Pesquisa complementar orientada

1. Acesse as páginas oficiais do Linux Professional Institute sobre o Linux Essentials e a LPIC-1, baixe a versão vigente dos objetivos de um dos exames e produza uma planilha de autoavaliação com três níveis (sei fazer, sei com consulta, não sei), indicando, para cada item, o módulo deste curso relacionado.
2. Visite a página de suporte do Debian e a página de suporte comunitário do Ubuntu. Identifique, em cada uma, as regras de conduta ou orientações para quem pergunta e escreva um resumo comparativo de uma página.
3. No livro *Pro Git*, disponível no site oficial do Git, leia o capítulo inicial e o capítulo de fundamentos. Crie um repositório local com os scripts da aula anterior, faça ao menos três registros de alteração com mensagens claras e descreva o processo em seu caderno de laboratório.

## Resumo da aula

Esta aula entregou o mapa para depois do curso. O ponto de partida é o método: objetivos pequenos e concretos, documentação oficial em primeiro lugar, prática em laboratório, registro do que foi feito e compartilhamento do que foi aprendido. As fontes de consulta formam uma hierarquia, das páginas de manual instaladas na máquina aos manuais das distribuições e aos livros de referência, cada um com sua utilidade.

As comunidades oficiais das distribuições são o lugar para pedir ajuda quando a documentação não bastou, e a qualidade da resposta depende da qualidade da pergunta: título específico, ambiente, comandos, mensagens de erro e tentativas anteriores, sempre com cordialidade e sem expor dados sensíveis. As certificações de entrada do LPI, Linux Essentials e LPIC-1, oferecem roteiros de estudo reconhecidos; são úteis como meta e evidência, mas não substituem a prática nem garantem resultados profissionais.

A partir da base construída, abrem-se trilhas de aprofundamento em suporte, administração de sistemas, DevOps e nuvem, segurança e desenvolvimento, todas apoiadas em redes, Git e boa escrita. Um laboratório caseiro, um portfólio e um plano de 90 dias transformam intenção em rotina. E o projeto final integra o curso inteiro: instalar, configurar, proteger, automatizar e documentar uma estação Linux.

- Ninguém termina de aprender Linux; o que se desenvolve é a autonomia para procurar, perguntar e testar.
- Fontes primárias primeiro: manual instalado, documentação oficial, livros; tutoriais por último e com crítica.
- Cada obra das referências tem um papel: terminal, scripts, administração, fundamentos, cultura.
- Boa pergunta: título específico, ambiente, comandos e erros como texto, o que já foi tentado.
- Linux Essentials e LPIC-1: confira sempre os objetivos e as regras vigentes na página oficial.
- Redes, Git e escrita servem a todas as trilhas.
- Laboratório para errar com segurança; portfólio para mostrar o que sabe; plano com resultados verificáveis.
- Projeto final: planejar, instalar, configurar, proteger, automatizar e documentar.

## Estudo de caso

Caso fictício elaborado para fins didáticos; nomes de pessoas e de instituições não correspondem a entidades reais.

**Contexto.** Cleonice Batista, 38 anos, é auxiliar administrativa em uma cooperativa de agricultores familiares no sertão de Pernambuco. Sem formação em informática, tornou-se, aos poucos, a pessoa que "resolve os computadores": seis estações com Linux, doadas por um projeto de extensão universitária, uma impressora e a conexão com a internet. Concluiu um curso livre de Linux estudando à noite e quer continuar, mas se sente perdida diante da quantidade de vídeos, cursos e opiniões contraditórias que encontra.

**Problema.** Nas primeiras semanas depois do curso, Cleonice faz o que muita gente faz: assiste a dezenas de vídeos sobre assuntos variados, de contêineres a testes de invasão, sem praticar quase nada. Salva links que nunca reabre. Quando um colega pergunta como criar uma pasta compartilhada com permissões por grupo, algo que ela estudou, percebe que não lembra os comandos. Para piorar, segue um tutorial antigo para "acelerar o sistema" em uma das estações, desativando serviços com comandos que não entende; a máquina perde a rede, e ela leva uma tarde para descobrir, lendo o `journalctl`, que havia desabilitado o gerenciador de rede.

Frustrada, publica em um grupo de mensagens: "Alguém me ajuda com Linux? Não tô conseguindo nada". Ninguém responde. Ela conclui que "a comunidade não ajuda iniciantes" e pensa em gastar suas economias em um pacote de cursos que promete certificação e emprego em três meses.

**Análise.** Antes de decidir, Cleonice conversa com Josué, técnico do projeto de extensão que doou as máquinas. Ele não indica nenhum curso; faz perguntas. O que ela quer conseguir fazer daqui a três meses que hoje não consegue? Depois de pensar, ela responde: manter as seis estações atualizadas e padronizadas, ter backup automático dos documentos da cooperativa e parar de depender de tentativa e erro. É um objetivo de administração de sistemas em pequena escala, e não exige, por ora, nada do que os vídeos mostravam.

Juntos, montam um plano. Laboratório: uma máquina virtual na estação dela, com *snapshots*, onde tudo será testado antes de tocar nas máquinas da cooperativa; o episódio da rede perdida não teria acontecido se o tutorial fosse ensaiado ali. Método: uma meta por quinzena, com resultado verificável, e um caderno de laboratório. Fontes: páginas de manual e a Referência Debian antes de qualquer vídeo. Portfólio: um repositório com os scripts e os procedimentos que ela escrever, sem dados da cooperativa.

Sobre a comunidade, Josué mostra a diferença entre a mensagem que ela enviou e uma pergunta bem formulada. Na quinzena seguinte, ao travar em um erro do `rsync`, ela pesquisa nos arquivos da lista de usuários em português da sua distribuição, não encontra o caso e escreve: distribuição e versão, o comando exato, a mensagem de erro copiada como texto, o que já havia tentado. Recebe duas respostas no mesmo dia; uma delas aponta a barra final no caminho de origem, detalhe que ela havia visto no curso e esquecido. Ela responde agradecendo e descrevendo a solução.

Quanto ao pacote de cursos, ela decide esperar. Baixa os objetivos do Linux Essentials, faz a autoavaliação e descobre que domina boa parte dos itens. Define o exame como possibilidade para o semestre seguinte, a decidir conforme o orçamento, e não como solução mágica. Três meses depois, as seis estações têm atualização automática de segurança, contas individuais, backup noturno com registro e um documento de vinte páginas, escrito por ela, que explica como tudo funciona.

**Questões para reflexão**

1. Que diferenças você identifica entre o modo como Cleonice estudava no início e o método adotado depois da conversa com Josué? Relacione-as ao ciclo de estudo continuado.
2. Por que a primeira mensagem de Cleonice ao grupo ficou sem resposta? Reescreva-a como uma boa pergunta, inventando os detalhes necessários.
3. O incidente da estação sem rede poderia ter sido evitado? Que hábitos apresentados neste módulo teriam prevenido o problema ou encurtado o diagnóstico?
4. Como você avalia a decisão de adiar a compra do pacote de cursos e usar os objetivos da certificação como instrumento de autoavaliação? Que critérios usaria para decidir sobre um exame?
5. O documento de vinte páginas escrito por Cleonice tem valor para a cooperativa e para ela mesma. Explique esses dois valores e indique o que não poderia constar em uma versão publicada em portfólio.
