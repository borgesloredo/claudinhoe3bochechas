# Identificação do curso

::: quadro titulo=Dados de identificação do curso
| Item | Descrição |
|---|---|
| Nome do curso | Linux: Fundamentos, Comandos e Administração Básica |
| Instituição ofertante | Grupo Bolsa+ Brasil |
| Área | Tecnologia da Informação – sistemas operacionais |
| Natureza | Curso livre de formação inicial e continuada (qualificação profissional) |
| Modalidade | Educação a distância (EAD), autoinstrucional, 100% online |
| Carga horária total | 200 horas |
| Estrutura | 8 módulos de 25 horas; 40 aulas de 5 horas |
| Público-alvo | Iniciantes em informática, estudantes, profissionais de suporte e de escritório e demais interessados em usar o Linux em atividades pessoais e profissionais |
| Pré-requisitos | Informática básica (uso de computador, navegador e arquivos); acesso a um computador com internet. Não há exigência de escolaridade mínima |
| Prazo sugerido de conclusão | 20 semanas (cerca de 5 meses), com dedicação de 10 horas semanais; prazo mínimo recomendado de 10 semanas |
| Certificação | Certificado de conclusão de curso livre, com carga horária de 200 horas |
:::

# Apresentação e justificativa

O curso livre **Linux: Fundamentos, Comandos e Administração Básica** apresenta o sistema operacional Linux a quem nunca o utilizou e conduz o estudante, passo a passo, da compreensão do que é software livre até a administração básica de uma estação de trabalho. O percurso segue a espinha dorsal definida pela instituição para o curso: introdução ao software livre, distribuições Linux, dispositivos e sistemas operacionais, introdução ao Linux, uso do APT e indicação de caminhos para a continuidade dos estudos. Esses temas foram organizados em oito módulos e aprofundados com conteúdos de gerenciamento de arquivos, configuração e administração básica, de modo a cumprir o que a proposta do curso anuncia: desenvolver conhecimentos essenciais para a utilização do ambiente Linux em atividades pessoais e profissionais.

A escolha do tema se justifica por três razões. A primeira é técnica: o Linux é um sistema operacional completo, multitarefa e multiusuário, herdeiro da tradição Unix, cujo estudo permite compreender de forma concreta os conceitos de sistemas operacionais — processos, sistema de arquivos, usuários, permissões e dispositivos [@tanenbaum2016 @silberschatz2015]. A segunda é formativa: por ser software livre, o Linux pode ser executado, estudado, copiado e modificado por qualquer pessoa, nos termos das quatro liberdades essenciais definidas pela Free Software Foundation [@fsf_freesw]; isso faz dele um ambiente de aprendizagem aberto, em que o estudante pode examinar como o sistema funciona em vez de apenas operá-lo. A terceira é prática: a administração de sistemas Linux é uma competência documentada em manuais profissionais consagrados [@nemeth2018] e em programas de certificação reconhecidos internacionalmente, como os do Linux Professional Institute [@lpi_essentials], o que dá ao estudante um horizonte claro de continuidade.

No contexto brasileiro, o tema dialoga ainda com a legislação que protege a propriedade intelectual de programas de computador [@brasil1998a] e com as iniciativas governamentais de compartilhamento de software, como o Software Público Brasileiro [@brasil_spb], assuntos tratados no Módulo 1.

O curso foi desenhado para a modalidade autoinstrucional: o estudante avança no próprio ritmo, sem tutoria síncrona, apoiado em apostilas completas e ilustradas, com atividades práticas que podem ser realizadas em um computador comum, por meio de máquina virtual ou de inicialização em modo de demonstração (*live*), sem risco para os dados do equipamento.

# Objetivos

## Objetivo geral

Capacitar o estudante a instalar, utilizar e administrar, em nível básico, um sistema operacional Linux, compreendendo os fundamentos do software livre e empregando com segurança a interface gráfica, a linha de comando e o gerenciador de pacotes APT em atividades pessoais e profissionais.

## Objetivos específicos

- Explicar o que é software livre, suas liberdades, vantagens e principais licenças, com ênfase na GNU General Public License (GPL).
- Diferenciar as principais distribuições Linux e escolher a mais adequada a cada necessidade.
- Identificar dispositivos compatíveis, preparar mídias de instalação e instalar o Linux em instalação única, em *dual boot* ou em máquina virtual.
- Utilizar ambientes de desktop (GNOME, KDE Plasma e XFCE) e aplicativos livres de uso cotidiano.
- Navegar pela estrutura de diretórios e operar o terminal com os comandos essenciais.
- Gerenciar arquivos, usuários, grupos e permissões, realizar cópias de segurança e editar arquivos de configuração.
- Instalar, atualizar e remover programas com o APT e resolver os problemas mais comuns de pacotes.
- Executar tarefas de administração básica: processos, serviços, rede, segurança, manutenção e automação com scripts simples.
- Planejar a continuidade dos estudos, reconhecendo comunidades, documentação oficial e certificações da área.

# Perfil do egresso e competências desenvolvidas

Ao concluir o curso, o egresso é um usuário autônomo de Linux, capaz de preparar e manter a própria estação de trabalho e de apoiar, em nível básico, a adoção do sistema em pequenos ambientes (residências, escritórios, laboratórios escolares e pequenos negócios). Não se trata de habilitação profissional regulamentada nem de formação técnica de nível médio: é uma qualificação inicial, que serve de base para estudos posteriores em administração de sistemas, redes, segurança e computação em nuvem.

::: quadro titulo=Competências desenvolvidas e módulos correspondentes
| Competência | Módulos |
|---|---|
| Compreender os fundamentos, a história e as licenças do software livre | 1 |
| Selecionar distribuições Linux segundo critérios técnicos e de uso | 2 |
| Instalar o Linux com segurança, inclusive em *dual boot* e em máquinas virtuais | 3 |
| Operar ambientes de desktop e aplicativos livres de produtividade | 4 |
| Utilizar a linha de comando para navegar, manipular e localizar arquivos | 5 |
| Administrar usuários, permissões, cópias de segurança e arquivos de texto | 6 |
| Gerenciar programas e atualizações com o APT e outros gerenciadores | 7 |
| Realizar a administração básica do sistema (processos, serviços, rede, segurança e scripts) | 8 |
| Aprender de forma autônoma com documentação oficial e comunidades | 1 a 8 |
:::

# Metodologia de ensino

O curso adota a metodologia autoinstrucional, própria dos cursos livres a distância: todo o percurso está contido no material didático, que explica, exemplifica, propõe a prática e oferece meios para o estudante verificar a própria aprendizagem. Cada módulo corresponde a uma apostila, e cada aula segue a mesma sequência didática:

1. título e objetivos de aprendizagem, que indicam o que o estudante será capaz de fazer ao final;
2. introdução, que relaciona o tema às aulas anteriores e a situações do cotidiano;
3. desenvolvimento em seções numeradas, com explicações completas, exemplos práticos, ilustrações (figuras, quadros e tabelas) e boxes padronizados "Saiba mais", "Atenção" e "Exemplo prático";
4. atividades de aprendizagem: atividade prática guiada, exercícios de fixação e pesquisa complementar orientada em fontes oficiais;
5. resumo da aula;
6. estudo de caso, ambientado no contexto brasileiro, com questões para reflexão.

A abordagem é a do "aprender fazendo": os comandos e procedimentos são sempre apresentados com sintaxe, exemplo comentado e resultado esperado, para que o estudante os reproduza em seu próprio ambiente de prática. Recomenda-se o uso de uma máquina virtual (ensinada no Módulo 3), que permite errar e recomeçar sem prejuízo ao computador. A distribuição de referência para os exemplos é a família Debian/Ubuntu, que utiliza o APT, indicando-se as diferenças em relação a outras famílias quando pertinente.

O conteúdo das apostilas apoia-se em obras de referência sobre sistemas operacionais e administração de sistemas [@machado2013 @nemeth2007 @ferreira2008 @ward2021 @negus2020], em guias de linha de comando e de programação em shell [@shotts2019 @jargas2008 @bash_manual], em textos fundadores do movimento do software livre [@stallman2015 @raymond2001 @torvalds2001 @silveira2004 @fsf_gpl3], na documentação oficial dos projetos estudados [@debian_reference @hertzog2022 @debian_apt @ubuntu_docs @fedora_docs @fhs2015], em material de redes e de segurança [@kurose2021 @certbr] e na legislação brasileira aplicável [@brasil1998b @brasil2018]. Todas as fontes citadas nas apostilas constam das respectivas listas de referências.

A carga horária de cada aula (5 horas) contempla todas as atividades previstas, conforme o quadro a seguir.

::: tabela titulo=Composição da carga horária de uma aula (em horas)
| Atividade | Horas por aula | Horas por módulo (5 aulas) |
|---|---|---|
| Leitura e estudo do conteúdo | 2,0 | 10,0 |
| Exercícios de fixação | 0,5 | 2,5 |
| Atividade prática e estudo de caso | 1,5 | 7,5 |
| Pesquisa complementar orientada | 0,5 | 2,5 |
| Revisão e avaliação | 0,5 | 2,5 |
| Total | 5,0 | 25,0 |
:::

# Matriz curricular

::: tabela titulo=Matriz curricular: módulos, aulas e carga horária
| Módulo | Aulas | Carga horária (h) |
|---|---|---|
| 1. Software Livre e o Universo Linux | 5 | 25 |
| 2. Distribuições Linux | 5 | 25 |
| 3. Dispositivos, Instalação e Virtualização | 5 | 25 |
| 4. Ambientes de Desktop e Uso Cotidiano | 5 | 25 |
| 5. Sistema de Arquivos e Terminal | 5 | 25 |
| 6. Gerenciamento de Arquivos, Usuários e Permissões | 5 | 25 |
| 7. Gerenciamento de Pacotes com o APT | 5 | 25 |
| 8. Configuração, Administração Básica e Próximos Passos | 5 | 25 |
| Total do curso | 40 | 200 |
:::

::: quadro titulo=Aulas de cada módulo (5 horas por aula)
| Módulo | Aulas |
|---|---|
| 1 | 1.1 O que é software livre; 1.2 História: do Unix ao GNU e ao Linux; 1.3 Vantagens do software livre; 1.4 Licenças de software livre e a GPL; 1.5 Software livre no Brasil e no mercado de trabalho |
| 2 | 2.1 O que é uma distribuição Linux; 2.2 Debian e Ubuntu; 2.3 Fedora, CentOS e a família Red Hat; 2.4 Outras distribuições e usos específicos; 2.5 Como escolher a distribuição adequada |
| 3 | 3.1 Dispositivos compatíveis com Linux; 3.2 Preparação: mídia de instalação e modo *live*; 3.3 Instalação passo a passo e particionamento; 3.4 *Dual boot*: Linux ao lado de outros sistemas; 3.5 Virtualização: Linux em máquinas virtuais |
| 4 | 4.1 Ambientes gráficos: conceitos e componentes; 4.2 O ambiente GNOME; 4.3 O ambiente KDE Plasma; 4.4 XFCE e outros ambientes leves; 4.5 Aplicativos do dia a dia e personalização |
| 5 | 5.1 A estrutura de diretórios do Linux; 5.2 Primeiros passos no terminal e no shell; 5.3 Comandos de navegação; 5.4 Comandos de manipulação de arquivos e diretórios; 5.5 Ajuda, visualização e busca de conteúdo |
| 6 | 6.1 Usuários e grupos; 6.2 Permissões e propriedade de arquivos; 6.3 Compactação, empacotamento e backup; 6.4 Editores de texto no terminal; 6.5 Redirecionamentos, *pipes* e filtros de texto |
| 7 | 7.1 Pacotes, repositórios e o APT; 7.2 Instalando e removendo pacotes com o APT; 7.3 Atualizando o sistema com o APT; 7.4 Repositórios, dpkg e solução de problemas; 7.5 Outros formatos e gerenciadores de pacotes |
| 8 | 8.1 Processos e serviços; 8.2 Configuração básica de rede; 8.3 Segurança básica e manutenção do sistema; 8.4 Introdução a scripts de shell; 8.5 Comunidades, certificações e próximos passos |
:::

# Ementário

## Módulo 1 – Software Livre e o Universo Linux (25 horas)

**Ementa:** Conceito de software livre e as quatro liberdades essenciais. Software livre, código aberto e software proprietário. História do Unix, do Projeto GNU e do kernel Linux. Vantagens e limitações do software livre. Direito autoral de programas de computador no Brasil. Licenças permissivas e recíprocas, com ênfase na GPL. Software livre no setor público e no mercado de trabalho.

**Objetivos:** conceituar software livre e distingui-lo de outras categorias de software; relatar a origem do GNU e do Linux; avaliar vantagens e desafios da adoção; interpretar as obrigações das principais licenças; reconhecer modelos de negócio e formas de participação em comunidades.

**Conteúdos programáticos:** software, código-fonte e binário; as quatro liberdades; *copyleft*; Unix, BSD, GNU, Minix e Linux; modelo colaborativo de desenvolvimento; custo, segurança, independência de fornecedor e padrões abertos; Lei nº 9.609/1998 e Lei nº 9.610/1998; MIT, BSD, Apache, LGPL, GPLv2 e GPLv3; Software Público Brasileiro; carreiras e contribuição.

## Módulo 2 – Distribuições Linux (25 horas)

**Ementa:** Conceito e componentes de uma distribuição. Famílias de distribuições e modelos de lançamento. Debian e Ubuntu. Fedora, CentOS, CentOS Stream e a família Red Hat. Outras distribuições e usos específicos. Critérios e método para a escolha de uma distribuição.

**Objetivos:** explicar o que é uma distribuição e de que partes se compõe; caracterizar as principais distribuições; compreender ciclos de lançamento e de suporte; aplicar critérios objetivos para escolher a distribuição adequada a um cenário.

**Conteúdos programáticos:** kernel, ferramentas GNU, gerenciador de pacotes, instalador e repositórios; versões fixas, LTS e *rolling release*; Debian (Contrato Social, ramos e componentes); Ubuntu (cadência, sabores e componentes); Fedora, RHEL, CentOS Stream e distribuições compatíveis; openSUSE, Arch, Linux Mint e distribuições leves e especializadas; matriz de decisão.

## Módulo 3 – Dispositivos, Instalação e Virtualização (25 horas)

**Ementa:** Dispositivos e arquiteturas compatíveis com Linux. Drivers e *firmware*. Preparação para a instalação: cópia de segurança, imagem ISO, verificação de integridade, mídia inicializável, BIOS/UEFI e modo *live*. Particionamento e sistemas de arquivos. Instalação passo a passo. *Dual boot*. Virtualização.

**Objetivos:** verificar a compatibilidade de um equipamento; preparar e validar a mídia de instalação; planejar o particionamento; instalar o Linux em instalação única e em *dual boot*; criar e administrar máquinas virtuais para estudo.

**Conteúdos programáticos:** tipos de dispositivos e arquiteturas; comandos de inventário de hardware; SHA256 e assinaturas; UEFI e *Secure Boot*; MBR e GPT; ext4 e outros sistemas de arquivos; *swap*; GRUB; convivência com o Windows; hipervisores, VirtualBox, KVM/QEMU, *snapshots* e redes virtuais.

## Módulo 4 – Ambientes de Desktop e Uso Cotidiano (25 horas)

**Ementa:** Componentes da interface gráfica no Linux. Ambientes de desktop populares: GNOME, KDE Plasma e XFCE. Outros ambientes leves. Aplicativos livres para o dia a dia. Personalização, acessibilidade e periféricos.

**Objetivos:** descrever a pilha gráfica do Linux; utilizar e configurar os ambientes GNOME, KDE Plasma e XFCE; escolher um ambiente conforme o equipamento e o perfil de uso; empregar aplicativos livres de escritório, internet e multimídia.

**Conteúdos programáticos:** servidor de exibição (X11 e Wayland), gerenciador de janelas e gerenciador de login; visão geral, aplicativos centrais e configurações de cada ambiente; ambientes para computadores modestos; LibreOffice e formatos abertos; navegadores, e-mail, imagem e mídia; impressoras; temas, atalhos e cópia das configurações pessoais.

## Módulo 5 – Sistema de Arquivos e Terminal (25 horas)

**Ementa:** Estrutura de diretórios do Linux segundo o *Filesystem Hierarchy Standard*. Caminhos absolutos e relativos. Terminal e shell. Anatomia de um comando. Comandos de navegação. Comandos de manipulação de arquivos e diretórios. Sistemas de ajuda. Visualização e busca de conteúdo.

**Objetivos:** localizar-se na árvore de diretórios; operar o shell Bash com eficiência; navegar, criar, copiar, mover e remover arquivos e diretórios com segurança; consultar a documentação do sistema; localizar arquivos e textos.

**Conteúdos programáticos:** finalidade dos diretórios do sistema; tipos de arquivo; *prompt*, opções e argumentos; histórico e autocompletar; `pwd`, `cd`, `ls`, `tree`, `du`, `df`; curingas; `mkdir`, `touch`, `cp`, `mv`, `rm`, `ln`; `man`, `--help`, `info`; `cat`, `less`, `head`, `tail`; `find`, `locate` e `grep`.

## Módulo 6 – Gerenciamento de Arquivos, Usuários e Permissões (25 horas)

**Ementa:** Sistema multiusuário: usuários, grupos e privilégios. Permissões e propriedade de arquivos. Compactação, empacotamento e cópias de segurança. Editores de texto no terminal. Redirecionamentos, *pipes* e filtros de texto.

**Objetivos:** criar e administrar contas e grupos; interpretar e alterar permissões; empacotar, compactar e sincronizar arquivos; planejar e testar cópias de segurança; editar arquivos de configuração; combinar comandos para processar textos.

**Conteúdos programáticos:** root, `sudo` e privilégio mínimo; `/etc/passwd`, `/etc/shadow` e `/etc/group`; `chmod`, `chown`, `umask` e bits especiais; `tar`, `gzip`, `xz`, `zip` e `rsync`; regra 3-2-1; `nano` e `vim`; entrada, saída e erro padrão; `sort`, `uniq`, `cut`, `tr`, `sed` e `awk` em nível básico.

## Módulo 7 – Gerenciamento de Pacotes com o APT (25 horas)

**Ementa:** Pacotes, dependências e repositórios. O APT (*Advanced Package Tool*) e sua relação com o dpkg. Instalação e remoção de pacotes. Atualização do sistema. Repositórios adicionais e solução de problemas. Outros formatos e gerenciadores de pacotes.

**Objetivos:** explicar o funcionamento do sistema de pacotes; pesquisar, instalar, remover e atualizar programas com o APT; manter o sistema atualizado com segurança; diagnosticar e corrigir os erros mais comuns; comparar o APT com Snap, Flatpak, AppImage, DNF, Zypper e Pacman.

**Conteúdos programáticos:** pacotes `.deb`; fontes de pacotes e componentes; verificação de assinaturas; `apt update`, `search`, `show`, `install`, `remove`, `purge`, `autoremove`, `upgrade` e `full-upgrade`; atualizações automáticas; repositórios de terceiros e chaves; pacotes quebrados e travas; formatos universais e equivalência de comandos entre famílias.

## Módulo 8 – Configuração, Administração Básica e Próximos Passos (25 horas)

**Ementa:** Processos e serviços. Inicialização com systemd e registros do sistema. Configuração básica de rede e acesso remoto. Segurança básica e manutenção. Introdução a scripts de shell. Comunidades, documentação, certificações e planejamento da continuidade dos estudos.

**Objetivos:** monitorar e controlar processos e serviços; configurar e diagnosticar a rede; aplicar medidas básicas de segurança e uma rotina de manutenção; automatizar tarefas com scripts simples; elaborar um plano de estudos para avançar na área.

**Conteúdos programáticos:** `ps`, `top`, sinais e `kill`; `systemctl` e `journalctl`; agendamento de tarefas; endereçamento IP, DNS e DHCP; `ip`, `ping`, `nmcli` e `ssh`; firewall, senhas e atualizações; LGPD para quem administra equipamentos com dados de terceiros; variáveis, condições e laços em Bash; livros, documentação oficial, comunidades e certificações; projeto integrador.

# Sistema de avaliação e critérios de aprovação

A avaliação é processual e somativa, compatível com a modalidade autoinstrucional.

- **Avaliação formativa:** em todas as aulas há exercícios de fixação, atividade prática e estudo de caso com questões para reflexão. Essas atividades não compõem a nota; servem para que o estudante verifique a própria aprendizagem, e suas respostas comentadas constam do caderno de gabaritos de cada módulo.
- **Avaliação somativa:** ao final de cada módulo há uma avaliação com 20 questões objetivas de múltipla escolha (quatro por aula), cada uma valendo 0,5 ponto, totalizando 10 pontos.
- **Critério de aprovação no módulo:** aproveitamento mínimo de 70%, isto é, 14 acertos (7,0 pontos).
- **Critério de aprovação no curso:** aprovação em todos os oito módulos. A nota final do curso é a média aritmética das notas dos módulos.
- **Recuperação:** o estudante que não atingir o mínimo deve revisar as aulas indicadas no gabarito comentado e refazer a avaliação, conforme as regras do ambiente virtual da instituição.

::: tabela titulo=Composição da avaliação somativa do curso
| Instrumento | Questões | Pontos | Mínimo para aprovação |
|---|---|---|---|
| Avaliação de cada módulo (8 no curso) | 20 | 10,0 | 7,0 (70%) |
| Total do curso | 160 | Média dos 8 módulos | 7,0 em cada módulo |
:::

# Certificação

O estudante aprovado em todos os módulos recebe **certificado de conclusão de curso livre**, com a indicação do nome do curso, da carga horária total de 200 horas e do conteúdo programático.

Este é um curso livre de **formação inicial e continuada (qualificação profissional)**. Sua base legal é a Lei nº 9.394/1996 (Lei de Diretrizes e Bases da Educação Nacional), cujo art. 39, § 2º, inciso I, inclui entre os cursos da educação profissional e tecnológica os de formação inicial e continuada ou qualificação profissional, e cujo art. 42 prevê a oferta de cursos especiais, abertos à comunidade, com matrícula condicionada à capacidade de aproveitamento e não necessariamente ao nível de escolaridade [@brasil1996]. A matéria é regulamentada pelo Decreto nº 5.154/2004, que trata da qualificação profissional, inclusive formação inicial e continuada de trabalhadores, em seus arts. 1º, inciso I, e 3º [@brasil2004].

Em consequência dessa natureza:

- o certificado comprova a participação e a aprovação no curso e pode ser utilizado para fins curriculares, como comprovação de qualificação e de atualização profissional, a critério de quem o recebe;
- o curso não se confunde com curso técnico de nível médio, graduação ou pós-graduação, e o certificado não confere grau acadêmico, diploma, título profissional ou habilitação para o exercício de profissão regulamentada;
- por se tratar de curso livre, sua oferta não depende de ato de autorização ou de reconhecimento do Ministério da Educação, razão pela qual o curso não deve ser divulgado como "autorizado" ou "reconhecido" pelo MEC;
- eventual aproveitamento de estudos em cursos regulares depende exclusivamente dos critérios da instituição de ensino que receber o pedido.

# Recursos didáticos

- Oito apostilas digitais (uma por módulo), em formato PDF e DOCX, completas e ilustradas, com avaliação ao final de cada módulo.
- Caderno de gabaritos comentados de cada módulo, disponibilizado separadamente.
- Ambiente virtual de aprendizagem da instituição, para acesso ao material e realização das avaliações.
- Computador com acesso à internet, com no mínimo 4 GB de memória RAM (8 GB recomendados para o uso de máquinas virtuais) e cerca de 30 GB livres em disco para o ambiente de prática. Esses valores são orientações do curso para o laboratório de estudos; os requisitos oficiais de cada distribuição devem ser consultados na respectiva documentação.
- Software livre e gratuito para a prática: imagem de instalação de uma distribuição da família Debian/Ubuntu e programa de virtualização (apresentados no Módulo 3).
- Documentação oficial indicada ao longo das aulas para as pesquisas complementares orientadas (Projeto GNU, Debian, Ubuntu, Fedora, páginas de manual do sistema e Cartilha de Segurança para Internet do CERT.br).

# Referências

## Referências básicas

@@refs: tanenbaum2016 silberschatz2015 nemeth2007 ferreira2008 shotts2019 fsf_freesw debian_reference hertzog2022 brasil1996 brasil2004 brasil1998a

## Referências complementares

@@refs: nemeth2018 ward2021 stallman2015 raymond2001 torvalds2001 silveira2004 machado2013 negus2020 jargas2008 kurose2021 fhs2015 fsf_gpl3 ubuntu_docs fedora_docs certbr lpi_essentials brasil1998b brasil2018 brasil_spb bash_manual debian_apt
