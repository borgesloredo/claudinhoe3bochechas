# Software livre no Brasil e no mercado de trabalho

## Objetivos de aprendizagem

- Descrever os principais marcos da adoção de software livre no setor público brasileiro e o que é o Software Público Brasileiro.
- Reconhecer comunidades e eventos brasileiros ligados ao software livre e as formas de participar deles.
- Explicar os modelos de negócio que sustentam empresas e projetos de software livre.
- Identificar as áreas em que o Linux é usado profissionalmente e os perfis e habilidades associados a elas.
- Planejar uma primeira contribuição a um projeto livre, respeitando a etiqueta das comunidades.
- Relacionar a auditabilidade do software livre aos princípios de transparência e segurança da LGPD, sem extrapolar essa relação.

## Introdução

Você chegou à última aula do módulo com uma base sólida: sabe o que é software livre, conhece a história que vai do Unix ao Linux, sabe pesar vantagens e limitações e aprendeu a ler uma licença. Falta trazer tudo isso para perto: para o país em que você vive e para a pergunta que, provavelmente, motivou a sua matrícula neste curso: o que eu posso fazer com esse conhecimento?

O Brasil tem uma relação antiga e interessante com o software livre. Governos estaduais e o governo federal experimentaram políticas de adoção, com acertos e tropeços. Há um portal oficial dedicado a compartilhar programas entre órgãos públicos. O equipamento mais simbólico da tecnologia nacional, a urna eletrônica, roda Linux. O país sedia eventos que reúnem milhares de pessoas, e brasileiros participam de projetos internacionais como desenvolvedores, tradutores e organizadores. Conhecer esse cenário ajuda a perceber que o Linux não é algo distante, "de fora".

Do lado profissional, o Linux deixou de ser especialidade de poucos. Ele está nos servidores, na nuvem, nos equipamentos embarcados e nas ferramentas de quem desenvolve e analisa dados. Quem lida com tecnologia, em quase qualquer função, acaba esbarrando nele. Vamos ver onde, com que habilidades e por quais caminhos se entra nesse universo, sem promessas fáceis: este material não garante emprego a ninguém, mas pode mostrar o mapa.

Por fim, falaremos de participação. O software livre é feito por pessoas, e a porta está aberta também para iniciantes: traduzir uma tela, melhorar um trecho de documentação, relatar bem um erro. Você verá como dar o primeiro passo e como se comportar em comunidades que funcionam à base de colaboração voluntária.

## Software livre no setor público brasileiro

### Por que governos se interessam pelo tema

Um órgão público tem motivos próprios para olhar com atenção para o software livre, além dos que valem para qualquer organização. O dinheiro gasto é público, e economizar em licenças libera recursos para outras finalidades. As informações guardadas pertencem aos cidadãos, e convém que o Estado saiba, e possa demonstrar, como os sistemas as tratam. Os documentos precisam continuar legíveis por décadas, o que favorece formatos abertos. Um programa desenvolvido com recursos de um órgão pode servir a outros, evitando que cada prefeitura pague de novo pela mesma solução. E há a questão da autonomia: depender de um único fornecedor estrangeiro para o funcionamento da máquina pública é um risco estratégico. Esses argumentos, de economia, autonomia tecnológica e desenvolvimento local, estão no centro do debate brasileiro desde o início dos anos 2000 [@silveira2004].

### Os primeiros movimentos

No Brasil, as primeiras iniciativas organizadas vieram de governos estaduais e municipais, no fim da década de 1990. O Rio Grande do Sul destacou-se nesse período, e foi em Porto Alegre que se realizou, em 2000, a primeira edição do Fórum Internacional Software Livre, o FISL, que por quase duas décadas seria o principal encontro do tema no país.

Na esfera federal, o assunto ganhou espaço institucional em 2003, quando um decreto instituiu comitês técnicos no âmbito do então Comitê Executivo do Governo Eletrônico, entre eles um dedicado à implementação do software livre [@m1_brasil2003]. Esse decreto foi revogado posteriormente, e a estrutura de governança digital do governo federal mudou várias vezes desde então, mas o período deixou resultados duradouros: migrações de servidores e de estações de trabalho em diversos órgãos, formação de equipes técnicas e um intenso debate público sobre o tema, registrado por autores que participaram diretamente daquele processo [@silveira2004].

A experiência também ensinou lições que coincidem com o que você estudou na Aula 3. As adoções que deram certo foram, em geral, as que começaram pelos servidores e pelos sistemas de bastidores, tiveram planejamento e capacitação e não dependeram de uma única pessoa ou gestão. As que fracassaram costumaram pecar por pressa, falta de treinamento ou descontinuidade administrativa: muda o governo, muda a prioridade, e o projeto fica pela metade.

### O Software Público Brasileiro

Uma iniciativa brasileira que merece destaque é o **Software Público Brasileiro** (SPB). A ideia é simples e poderosa: se um órgão público desenvolveu, ou pagou para desenvolver, um sistema que resolve um problema comum (gestão de protocolo, controle de almoxarifado, ouvidoria, gestão escolar), por que os demais órgãos deveriam gastar novamente para criar algo equivalente?

O Portal do Software Público Brasileiro foi criado em 2007 para ser o ambiente de compartilhamento dessas soluções. Segundo a página oficial do governo federal, o Software Público Brasileiro é um tipo específico de software livre, voltado às necessidades de modernização da administração pública e compartilhado sem ônus por meio do portal, com o propósito de racionalizar gastos e ampliar parcerias [@brasil_spb]. As regras para que um programa seja disponibilizado dessa forma constam de normas próprias do governo federal, que tratam, entre outros pontos, das licenças aceitas e da documentação exigida.

Para você, como estudante e futuro profissional, o SPB interessa por três razões. É um catálogo de sistemas reais, que podem ser estudados e instalados. É uma oportunidade de trabalho: prefeituras e outros órgãos que adotam essas soluções precisam de quem as instale, adapte e mantenha. E é um exemplo concreto, nacional, das liberdades 2 e 3 em ação.

::: saiba A regra geral para sistemas desenvolvidos por entes públicos
Em 2020, uma lei federal que trata de assinaturas eletrônicas incluiu também disposições sobre as licenças de programas desenvolvidos por entes públicos. Em linhas gerais, ela estabelece que os sistemas de informação e de comunicação desenvolvidos exclusivamente por órgãos e entidades da administração pública são regidos por licença de código aberto, de modo que possam ser utilizados, copiados, alterados e distribuídos pelos demais órgãos e entidades abrangidos, com exceções previstas no próprio texto, como os casos de restrição de acesso à informação [@m1_brasil2020]. Para conhecer o alcance exato e as exceções, leia o dispositivo no Portal da Legislação; a pesquisa complementar desta aula propõe essa leitura.
:::

### A urna eletrônica

Você já encontrou este exemplo na Aula 1, e ele merece ser retomado sob outro ângulo. Antes de 2008, as urnas eletrônicas brasileiras utilizavam sistemas operacionais de terceiros, diferentes conforme o modelo do equipamento. A Justiça Eleitoral decidiu unificar a plataforma e adotou um sistema baseado em Linux, adaptado por sua própria equipe técnica, que passou a equipar todos os modelos de urna [@m1_tse2019].

Do ponto de vista do que estudamos neste módulo, o caso ilustra três ideias. A **independência de fornecedor**: o órgão deixou de depender das decisões comerciais de fabricantes de sistemas operacionais. A **personalização**: o sistema contém apenas o necessário para a função da urna, sem os componentes de um sistema de uso geral. E a **auditabilidade**: como o órgão controla todo o código, pode submetê-lo aos procedimentos de fiscalização e de teste que a legislação eleitoral prevê.

### Na educação

O setor educacional também teve iniciativas relevantes. No âmbito do programa federal de informática nas escolas públicas, o Ministério da Educação desenvolveu uma distribuição própria, o Linux Educacional, que equipou laboratórios de escolas em todo o país. Pesquisas acadêmicas sobre essa experiência registram tanto o alcance da iniciativa quanto a sua principal dificuldade: onde não houve formação adequada dos professores, os laboratórios ficaram subutilizados. É a mesma conclusão a que chegamos, por outro caminho, ao analisar o cenário "escola" na Aula 3: o software é a parte fácil; a formação das pessoas é a parte decisiva.

A figura a seguir reúne os marcos citados nesta seção.

::: figura tipo=linha_tempo | titulo=Alguns marcos do software livre no setor público brasileiro
2000 | Primeira edição do FISL, em Porto Alegre
2003 | Decreto federal cria comitê técnico de implementação do software livre
2007 | Criação do Portal do Software Público Brasileiro
2008 | Urnas eletrônicas passam a usar sistema baseado em Linux
2020 | Lei federal trata das licenças de sistemas desenvolvidos por entes públicos
:::

::: atencao
Ao pesquisar sobre políticas públicas de software livre, confira sempre a data e a vigência do que lê. Decretos são revogados, portarias são alteradas, ministérios e secretarias mudam de nome e programas são encerrados ou reformulados. Use como fonte o Portal da Legislação e as páginas oficiais dos órgãos, e desconfie de textos que apresentem como atual uma situação de quinze ou vinte anos atrás.
:::

## Comunidades e eventos no Brasil

### O que é uma comunidade de software livre

Chama-se comunidade o conjunto de pessoas que se reúne em torno de um projeto ou de um tema: quem desenvolve, quem traduz, quem documenta, quem testa, quem tira dúvidas, quem organiza encontros e quem simplesmente usa e dá retorno. Não há carteirinha nem taxa de inscrição. Participa quem aparece e contribui.

As comunidades se organizam em dois recortes que se cruzam. Há as comunidades **por projeto**, como a de uma distribuição, de um ambiente gráfico ou de um aplicativo, quase sempre internacionais e com grupos locais de língua portuguesa. E há as comunidades **por região**, os grupos de usuários de uma cidade ou de uma universidade, que promovem encontros, oficinas e mutirões de instalação.

O Projeto Debian é um bom exemplo de comunidade por projeto com presença brasileira forte. O Debian define-se como uma associação de pessoas com o objetivo comum de criar um sistema operacional livre [@debian_sobre], e os participantes brasileiros mantêm uma comunidade local ativa, que traduz documentação, empacota programas e organiza encontros nacionais. O mesmo acontece, em escala variada, com as comunidades do Ubuntu, do Fedora, do LibreOffice, do KDE, do GNOME e de muitos outros projetos.

### Eventos brasileiros

Os eventos são a face mais visível das comunidades e uma excelente porta de entrada para quem está começando. Neles, você assiste a palestras de vários níveis, participa de oficinas práticas e, principalmente, conhece pessoas. Alguns dos encontros mais conhecidos:

- **Latinoware**, o Congresso Latino-Americano de Software Livre e Tecnologias Abertas, realizado anualmente em Foz do Iguaçu, no Paraná. É um dos maiores eventos do gênero no continente e reúne estudantes, profissionais e comunidades de vários países.
- **FLISoL**, o Festival Latino-Americano de Instalação de Software Livre. Acontece no mesmo dia, tradicionalmente o quarto sábado de abril, em dezenas de cidades da América Latina, muitas delas brasileiras. A atividade central é o mutirão de instalação: você leva seu computador, e voluntários ajudam a instalar o Linux e outros programas livres. É, talvez, o evento mais acolhedor para iniciantes.
- **MiniDebConf Brasil**, encontro nacional da comunidade Debian, realizado a cada edição em uma cidade diferente. O Brasil também já sediou a conferência mundial do projeto, a DebConf, cuja edição de 2019 ocorreu em Curitiba.
- **FISL**, o Fórum Internacional Software Livre, cuja primeira edição ocorreu em Porto Alegre em 2000 e que teve edições ao longo das duas décadas seguintes. É referência obrigatória na história do tema no país.

Além desses, universidades, institutos federais e grupos de usuários promovem semanas acadêmicas, encontros regionais e oficinas ao longo do ano. Datas e locais mudam a cada edição; consulte sempre o site oficial do evento.

::: exemplo Como aproveitar um primeiro evento
Larissa, estudante de um curso técnico em Macapá, no Amapá (personagem fictícia), descobre que haverá uma edição do FLISoL no instituto federal da cidade. Ela nunca foi a um evento de tecnologia e fica em dúvida se "tem nível" para participar.

Seguindo a orientação de uma professora, ela se prepara assim: consulta a programação no site oficial e escolhe duas palestras marcadas como introdutórias; faz cópia de segurança dos arquivos do notebook antes de levá-lo ao mutirão de instalação; anota três dúvidas que surgiram no curso; e separa um caderno para registrar nomes de programas e contatos.

No evento, um voluntário instala o sistema ao lado do que ela já usava e explica cada etapa. Na palestra, ela descobre um grupo de usuários que se reúne mensalmente na cidade. Volta para casa com o sistema funcionando, as dúvidas resolvidas e o endereço do grupo. Ninguém lhe perguntou que nível tinha.
:::

### Onde encontrar as comunidades

As comunidades se comunicam por canais públicos. Os mais tradicionais são as **listas de discussão** por correio eletrônico e os **fóruns** na *web*, cujos arquivos ficam abertos à consulta e formam uma enorme base de perguntas já respondidas. Somam-se a eles os grupos em aplicativos de mensagens, as plataformas de perguntas e respostas e os sistemas de acompanhamento de erros de cada projeto. As páginas oficiais das distribuições indicam os canais reconhecidos; comece sempre por elas. O Módulo 8 dedica uma aula a essas fontes e ao modo de usá-las para continuar aprendendo.

## Como o software livre gera renda

### A pergunta inevitável

"Se qualquer um pode copiar o programa de graça, como alguém ganha dinheiro com isso?" A dúvida é legítima, e a resposta está no que você aprendeu na Aula 3: na conta de qualquer organização, a licença é apenas uma parte do gasto com tecnologia. Implantação, adaptação, treinamento, suporte, hospedagem e garantia de funcionamento custam, e alguém precisa prestá-los. O software livre não elimina esse mercado; ele o desloca da venda de cópias para a venda de **serviços e de confiança** [@weber2004].

Já no ensaio que você conheceu na Aula 2, [@!raymond2001] observava que a maior parte do software produzido no mundo não é feita para ser vendida em caixas, e sim para uso interno das organizações, que pagam programadores para resolver seus próprios problemas. Para essas organizações, compartilhar a manutenção de uma base comum com outras é economia, e não perda.

### Os principais modelos

Com o tempo, consolidaram-se alguns modelos de negócio. Muitas empresas combinam mais de um.

**Suporte e assinaturas.** A empresa distribui software livre e cobra uma assinatura que dá direito a suporte técnico, atualizações testadas e certificadas, correções de segurança por longos períodos e garantias contratuais. O cliente não paga pelo programa, e sim pela tranquilidade. É o modelo dos grandes distribuidores de Linux para empresas.

**Serviços profissionais.** Consultoria, implantação, migração, integração com outros sistemas, desenvolvimento de adaptações sob medida e treinamento. É o modelo mais acessível a profissionais autônomos e pequenas empresas, e o que mais gera trabalho local.

**Núcleo aberto** (*open core*). A empresa mantém um produto central livre e vende módulos ou edições adicionais proprietárias, com recursos voltados a grandes clientes. É um modelo comum e também controverso: críticos apontam que a parte livre pode acabar limitada para valorizar a parte paga.

**Dupla licença.** O titular dos direitos oferece o mesmo programa sob duas licenças: uma recíproca, como a GPL, para quem aceita suas condições, e uma comercial, paga, para quem quer incorporar o código a um produto fechado sem cumprir o *copyleft*. Só quem detém os direitos sobre todo o código pode adotar esse modelo, o que você agora compreende, depois da Aula 4.

**Software como serviço e hospedagem.** A empresa opera o programa livre em seus servidores e cobra pelo acesso, poupando o cliente de instalar e manter. O código pode ser baixado por quem quiser operar por conta própria; o que se vende é a conveniência.

**Hardware e produtos.** Fabricantes usam software livre dentro dos equipamentos que vendem, de roteadores a automóveis. O lucro vem do produto, e contribuir para a base comum reduz o custo de desenvolvimento.

**Doações, patrocínios e fundações.** Muitos projetos são sustentados por fundações sem fins lucrativos, que recebem contribuições de empresas e de pessoas, e por programas de patrocínio a desenvolvedores.

A figura a seguir mostra, para quatro desses modelos, o que efetivamente se vende.

::: figura tipo=comparativo | titulo=Modelos de negócio com software livre e o que se vende em cada um
Assinatura e suporte | Atualizações certificadas; Correções por longo prazo; Atendimento com prazo; Garantias em contrato
Serviços | Implantação; Migração; Adaptação sob medida; Treinamento
Núcleo aberto e dupla licença | Módulos adicionais; Edição empresarial; Licença comercial; Recursos avançados
Serviço hospedado | Operação do sistema; Cópias de segurança; Disponibilidade; Escala sob demanda
:::

::: exemplo Um negócio local baseado em serviços
Dois técnicos de Santarém, no Pará (personagens fictícios), Edivaldo e Marta, abrem uma pequena empresa de suporte. Não desenvolvem programas nem vendem licenças. Seu catálogo tem quatro serviços, todos com software livre: instalação e manutenção de servidores de arquivos e de cópias de segurança para escritórios; implantação de um sistema livre de gestão de chamados para clínicas; recuperação de computadores antigos com distribuições leves para escolas; e treinamento em pacote de escritório livre.

O que eles vendem é tempo, conhecimento e responsabilidade. O cliente poderia baixar tudo gratuitamente, mas não sabe instalar, não quer se preocupar com atualizações e precisa de alguém a quem recorrer quando algo falha. Como os programas não têm custo por cópia, o orçamento que Edivaldo e Marta apresentam é composto só de serviço, e isso os torna competitivos frente a soluções que somam licença e serviço. Em contrapartida, o negócio depende inteiramente da qualidade do atendimento: não há licença que prenda o cliente.
:::

### Empresas e fundações que você precisa conhecer

Alguns nomes aparecem com tanta frequência que vale conhecê-los desde já. O quadro a seguir apresenta os principais; o Módulo 2 volta a vários deles ao tratar das distribuições.

::: quadro titulo=Algumas organizações relevantes no ecossistema do software livre
| Organização | Natureza | Atuação principal |
|---|---|---|
| Red Hat | Empresa | Distribuição empresarial por assinatura; apoia o Fedora |
| Canonical | Empresa | Mantém o Ubuntu e oferece suporte comercial |
| SUSE | Empresa | Distribuição empresarial; apoia o openSUSE |
| Linux Foundation | Fundação | Apoia o desenvolvimento do *kernel* e de outros projetos |
| Apache Software Foundation | Fundação | Abriga o servidor *web* Apache e muitos outros projetos |
| Free Software Foundation | Fundação | Projeto GNU, licenças GNU, defesa do software livre |
:::

Repare na convivência de empresas e de fundações. As **empresas** vendem produtos e serviços e empregam boa parte dos desenvolvedores. As **fundações** são entidades sem fins lucrativos que funcionam como terreno neutro: guardam as marcas, cuidam das questões legais, organizam eventos e garantem que nenhum participante isolado controle o projeto. A *Linux Foundation*, por exemplo, mantém a infraestrutura em que o desenvolvimento do *kernel* acontece [@kernel_org]. Há também projetos sem empresa alguma por trás, como o Debian, mantido por voluntários e regido por documentos públicos [@debian_contrato].

Essa mistura explica um fato que intriga os iniciantes: concorrentes diretos colaboram no mesmo código. Fabricantes rivais de processadores, por exemplo, contribuem para o mesmo *kernel*. Cada um melhora a parte que lhe interessa, e todos se beneficiam da base comum, competindo naquilo que constroem sobre ela.

## Onde o Linux é usado profissionalmente

Na Aula 1, você viu onde o software livre aparece no dia a dia do usuário. Vamos agora olhar para os mesmos lugares com os olhos de quem trabalha neles.

### Servidores e infraestrutura

O ambiente clássico do Linux é o servidor: a máquina que oferece serviços a outras, como páginas *web*, correio eletrônico, bancos de dados, arquivos compartilhados e autenticação de usuários. O trabalho aqui consiste em instalar, configurar, proteger, monitorar e manter esses serviços em funcionamento contínuo. É feito quase todo pelo terminal, muitas vezes a distância, em máquinas que nem sequer têm monitor. Os manuais de administração descrevem esse conjunto de tarefas como o núcleo do ofício de administrador de sistemas [@nemeth2018]. Tudo o que você aprenderá nos Módulos 5 a 8 (terminal, permissões, pacotes, serviços, rede) é a base desse trabalho.

### Computação em nuvem

Na nuvem, os servidores são máquinas virtuais alugadas em grandes centros de dados e criadas em minutos, por comandos ou por painéis de controle. A grande maioria delas roda Linux. O profissional de nuvem precisa das mesmas habilidades de administração, somadas ao conhecimento das plataformas e à capacidade de **automatizar**: em vez de configurar dez servidores à mão, escreve-se um roteiro que configura dez ou mil. A automação começa pelos *scripts* de *shell*, que você conhecerá no Módulo 8.

### Contêineres

Os contêineres são uma forma leve de empacotar uma aplicação com tudo de que ela precisa para funcionar e executá-la isolada das demais, usando recursos do próprio *kernel* Linux. Tornaram-se o modo predominante de implantar sistemas modernos, com ferramentas próprias para criá-los e para coordenar grandes quantidades deles. Não fazem parte do conteúdo deste curso, mas convém saber desde já que **não há como trabalhar bem com contêineres sem dominar os fundamentos de Linux**, porque um contêiner é, por dentro, um pequeno ambiente Linux.

### Sistemas embarcados

Roteadores, equipamentos de automação industrial e residencial, centrais multimídia, máquinas de cartão, dispositivos médicos: em muitos desses produtos há um Linux adaptado. O trabalho envolve montar sistemas mínimos, ajustar o *kernel* para o hardware e, como vimos no estudo de caso da Aula 4, cuidar do cumprimento das licenças. É uma área que combina eletrônica e software e que tem presença em polos industriais brasileiros.

### Desenvolvimento de software

Muitos programadores usam Linux como ambiente de trabalho, mesmo quando o produto final se destina a outro sistema. As razões são práticas: as ferramentas de desenvolvimento são nativas, os servidores onde os sistemas vão rodar são Linux, e o terminal agiliza tarefas repetitivas. As ferramentas de colaboração criadas no mundo do software livre, a começar pelo Git, mencionado na Aula 2, tornaram-se padrão em toda a indústria.

### Ciência de dados e pesquisa

A análise de grandes volumes de dados e o treinamento de modelos computacionais são feitos, em geral, em servidores e em agrupamentos de computadores com Linux, usando linguagens e bibliotecas livres. Pesquisadores valorizam a possibilidade de reproduzir experimentos com as mesmas ferramentas, sem barreiras de licença. Quem atua nessa área não precisa ser administrador de sistemas, mas precisa sentir-se à vontade no terminal.

### Suporte e atendimento

Por fim, há o trabalho mais próximo do usuário: instalar e manter estações de trabalho, dar suporte em empresas, escolas e órgãos públicos, recuperar equipamentos, treinar pessoas. É, para muitos, a porta de entrada na carreira, e é o tipo de atividade para o qual este curso prepara de forma mais direta.

A figura a seguir resume as áreas de atuação apresentadas e o que se faz em cada uma.

::: figura tipo=camadas | titulo=Áreas de atuação profissional com Linux e o que se faz em cada uma
Suporte e atendimento: instalar, manter e orientar usuários
Administração de servidores: configurar e manter serviços em operação
Nuvem e automação: criar e gerenciar infraestrutura por código
Desenvolvimento: programar em ambiente Linux e para Linux
Sistemas embarcados: adaptar o sistema a equipamentos
Dados e pesquisa: processar e analisar grandes volumes de informação
:::

## Perfis profissionais e habilidades

### Do suporte à especialização

Não existe "o profissional de Linux". Existem vários perfis, com graus diferentes de especialização, e é comum transitar entre eles ao longo da carreira. O quadro a seguir descreve os mais frequentes. Os nomes dos cargos variam de empresa para empresa; preste mais atenção às atividades do que aos títulos.

::: quadro titulo=Perfis profissionais relacionados a Linux
| Perfil | O que faz | Base neste curso |
|---|---|---|
| Técnico de suporte | Instala, configura e atende usuários | Módulos 3 a 7 |
| Administrador de sistemas | Mantém servidores e serviços | Módulos 5 a 8 |
| Profissional de infraestrutura e automação | Automatiza implantação e operação | Módulo 8 e estudos posteriores |
| Desenvolvedor | Programa usando ferramentas Linux | Módulos 5 e 6 |
| Analista de segurança | Protege, monitora e investiga sistemas | Módulos 6 e 8 |
:::

### Habilidades técnicas

Independentemente do perfil, há um conjunto de fundamentos que todos compartilham, e que coincide com o programa deste curso: usar o terminal com segurança; entender a estrutura de diretórios; gerenciar arquivos, usuários e permissões; instalar e atualizar programas; ler arquivos de registro; compreender o básico de redes; e escrever pequenos *scripts*. Esses são também os conteúdos cobrados nas certificações de entrada da área, como a Linux Essentials [@lpi_essentials], e, em maior profundidade, na primeira certificação profissional do mesmo instituto, a LPIC-1 [@lpi_lpic1]. O Módulo 8 apresenta as certificações com mais detalhe.

Uma observação sobre certificações: elas organizam o estudo e servem como comprovação de conhecimento, mas não substituem a prática nem garantem contratação. Use-as como roteiro e como meta, não como atalho.

### Habilidades que não são técnicas

Quem já contratou profissionais da área costuma dizer que as habilidades a seguir pesam tanto quanto as técnicas.

**Ler documentação.** No mundo do software livre, a resposta quase sempre está escrita em algum lugar: no manual do comando, na documentação da distribuição, no arquivo de configuração comentado. Saber procurar e ler com atenção, inclusive em inglês, é a habilidade que mais diferencia os profissionais. Não se assuste: o inglês técnico tem vocabulário limitado, repete-se muito, e melhora com o uso.

**Diagnosticar com método.** Diante de um problema, observar o que acontece, ler a mensagem de erro inteira, formular uma hipótese, testar uma mudança de cada vez e registrar o resultado. Mexer em tudo ao mesmo tempo e ver se resolve é o caminho mais curto para piorar a situação.

**Documentar o que faz.** Anotar as alterações feitas, os comandos usados e o motivo. Seu colega, e você mesmo daqui a seis meses, agradecerão.

**Comunicar-se bem.** Explicar um problema técnico a quem não é técnico, escrever um chamado claro, pedir ajuda de forma objetiva.

**Aprender continuamente.** As ferramentas mudam; os fundamentos permanecem. Quem domina os fundamentos aprende a ferramenta nova em pouco tempo.

**Agir com ética.** Um administrador de sistemas tem acesso a dados de outras pessoas e a recursos críticos. Confiança é a matéria-prima da profissão, e uma única quebra a destrói.

::: saiba Portfólio: mostrar vale mais do que afirmar
Uma das vantagens de quem aprende com software livre é poder exibir o que sabe. Suas contribuições a projetos são públicas: um erro bem relatado, uma tradução aceita, uma página de documentação melhorada, um *script* publicado com licença adequada. Tudo isso fica registrado com o seu nome e pode ser mostrado em uma entrevista. Para quem ainda não tem experiência formal, esse histórico é uma forma concreta de demonstrar conhecimento, iniciativa e capacidade de trabalhar em equipe.
:::

## Como contribuir com projetos de software livre

### Contribuir não é só programar

A ideia de que só programadores experientes contribuem com software livre é falsa e afasta muita gente. Projetos precisam de trabalho de vários tipos, e alguns dos mais necessários não envolvem código.

- **Tradução.** Interfaces, mensagens e manuais precisam ser traduzidos para o português do Brasil e revisados. As equipes de tradução dos grandes projetos recebem iniciantes e têm guias de estilo e glossários.
- **Documentação.** Corrigir um erro em um manual, atualizar um tutorial desatualizado, escrever o passo a passo que você gostaria de ter encontrado.
- **Relato de erros.** Informar aos desenvolvedores, com precisão, um defeito encontrado. Um bom relato vale mais do que muita gente imagina.
- **Testes.** Experimentar versões preliminares e relatar o que funciona e o que não funciona no seu equipamento.
- **Ajuda a outros usuários.** Responder dúvidas em fóruns e grupos. Ensinar é uma ótima forma de fixar o que se aprendeu.
- **Divulgação e organização.** Ajudar em eventos, ministrar oficinas, produzir material introdutório.
- **Arte e usabilidade.** Ícones, ilustrações, revisão de textos de interface, testes com usuários.
- **Código.** Corrigir erros e implementar recursos, começando pelas tarefas que os próprios projetos marcam como adequadas a novatos.
- **Apoio financeiro.** Doações a projetos e fundações também são contribuição.

A figura a seguir sugere uma progressão natural, do uso à contribuição com código. Não é obrigatório percorrer todos os degraus, nem nessa ordem.

::: figura tipo=fluxo | titulo=Um caminho possível de participação em projetos livres
Usar: adotar o programa no dia a dia e conhecer seus recursos
Ajudar: responder dúvidas de outros usuários nos canais do projeto
Relatar: registrar erros encontrados, com informações completas
Traduzir e documentar: melhorar textos, manuais e traduções
Testar: experimentar versões preliminares e dar retorno
Programar: propor correções e novos recursos
:::

### Anatomia de um bom relato de erro

Relatar erros é a contribuição mais ao alcance de quem está começando. Mas há uma grande distância entre "o programa não funciona, arrumem" e um relato que permita ao desenvolvedor encontrar e corrigir o problema. Um bom relato contém:

1. **Título específico.** Diga o que acontece e onde. "Planilha fecha ao colar tabela com células mescladas" é útil; "erro no programa" não é.
2. **Ambiente.** Nome e versão do programa, distribuição e versão, e, quando pertinente, o hardware.
3. **Passos para reproduzir.** Uma lista numerada, do início ao erro, que outra pessoa possa seguir.
4. **Resultado esperado e resultado obtido.** O que deveria acontecer e o que aconteceu.
5. **Evidências.** A mensagem de erro copiada por inteiro, um arquivo de exemplo, uma captura de tela.
6. **Pesquisa prévia.** A informação de que você procurou e não encontrou relato igual, ou o endereço de relatos parecidos.

Antes de enviar, verifique três coisas: se o erro ocorre na versão mais recente disponível para você; se já não foi relatado; e qual é o lugar certo para relatar. Em uma distribuição, erros em programas empacotados por ela costumam ser registrados primeiro no sistema de acompanhamento da própria distribuição, que os encaminha ao projeto de origem quando necessário. O Debian, por exemplo, mantém seu sistema de acompanhamento de erros aberto à consulta pública, em cumprimento ao compromisso de não esconder problemas [@debian_contrato].

::: exemplo Um relato de erro bem escrito
Veja um relato fictício, redigido conforme o roteiro acima.

```
Titulo: Leitor de PDF fecha ao imprimir pagina em formato paisagem

Ambiente:
  Programa: leitor-exemplo 4.2.1
  Sistema: Debian 13 (trixie), ambiente GNOME
  Impressora: laser monocromatica, conexao USB

Passos para reproduzir:
  1. Abrir o arquivo anexo (relatorio.pdf, 3 paginas).
  2. Ir ate a pagina 2, que esta em formato paisagem.
  3. Menu Arquivo > Imprimir > "Pagina atual" > Imprimir.

Resultado esperado: a pagina 2 e impressa.
Resultado obtido: o programa fecha sem mensagem; nada e impresso.

Observacoes:
  - Paginas em formato retrato imprimem normalmente.
  - O erro ocorre sempre (testei 5 vezes).
  - Procurei por "paisagem" e "landscape" e nao achei relato igual.
```

Com essas informações, um desenvolvedor consegue repetir o problema em poucos minutos. Compare com "a impressão não funciona" e imagine quantas mensagens de ida e volta seriam necessárias para chegar ao mesmo ponto.
:::

### Dando o primeiro passo

Um roteiro realista para a primeira contribuição: escolha um programa livre que você de fato usa; visite a página do projeto e procure a seção "Participe", "Contribua" ou "Comunidade"; leia o guia para novos colaboradores, se houver; acompanhe por alguns dias o canal de comunicação indicado, só observando; e então comece pequeno, com a correção de um erro de digitação na tradução, a revisão de um parágrafo da documentação ou a confirmação de que um erro já relatado também ocorre no seu sistema. Contribuições pequenas e bem-feitas constroem reputação e abrem caminho para as maiores.

## Ética e etiqueta nas comunidades

### As regras de convivência

Comunidades de software livre reúnem pessoas de países, idades e formações muito diferentes, que se comunicam quase só por texto e, na maior parte, colaboram voluntariamente. Para que isso funcione, desenvolveram-se regras de convivência. Muitos projetos as formalizam em um **código de conduta**, documento que descreve o comportamento esperado e os procedimentos para lidar com abusos. Outras são costumes não escritos, mas igualmente levados a sério.

**Pesquise antes de perguntar.** Consulte o manual, a documentação e os arquivos do fórum. Perguntar algo que está respondido na primeira página da documentação é pedir que um voluntário gaste o tempo que você não quis gastar.

**Pergunte com informação.** Descreva o que você quer fazer, o que tentou, o que aconteceu e qual é a mensagem de erro exata. A estrutura do bom relato de erro serve também para pedidos de ajuda.

**Lembre-se de que ninguém lhe deve resposta.** Quem responde em um fórum comunitário o faz por vontade própria. Cobrar urgência, insistir várias vezes ou reclamar da demora só afasta quem poderia ajudar. Se você precisa de prazo garantido, o caminho é o suporte contratado.

**Seja cortês e paciente, inclusive com quem sabe menos.** Um dia você foi iniciante. A tradição de responder com rispidez a perguntas básicas existiu em algumas comunidades e é cada vez menos tolerada.

**Critique ideias, não pessoas.** Divergências técnicas são normais e saudáveis. Ataques pessoais não são.

**Dê retorno.** Se uma sugestão resolveu seu problema, diga isso no mesmo lugar em que perguntou, explicando o que funcionou. A próxima pessoa com a mesma dúvida encontrará a solução.

**Respeite a língua e as normas do canal.** Em canais internacionais, escreve-se em inglês; nos de língua portuguesa, em português. Cada canal tem assuntos próprios; ofertas comerciais e temas alheios não são bem-vindos.

::: atencao
Nunca publique, em fóruns ou em relatos de erro, senhas, chaves de acesso, endereços internos da rede da empresa ou dados pessoais de terceiros. Arquivos de configuração e de registro frequentemente contêm esse tipo de informação. Antes de colar um trecho em um canal público, leia-o por inteiro e substitua o que for sensível. Esses canais são arquivados e indexados por mecanismos de busca, e o que foi publicado dificilmente pode ser apagado.
:::

### Ética no uso e na contribuição

Além da etiqueta, há deveres éticos que decorrem do que estudamos ao longo do módulo.

**Respeitar as licenças.** As liberdades vêm acompanhadas de condições. Cumpri-las, como vimos na Aula 4, é o mínimo que se deve aos autores. O mesmo vale no sentido inverso: quem defende o software livre não tem autoridade para isso se usa cópias irregulares de programas proprietários.

**Dar crédito.** Manter os nomes dos autores, citar as fontes, reconhecer a ajuda recebida.

**Contribuir apenas com o que é seu.** Não envie a um projeto código copiado de outro lugar sem verificar a licença, nem código escrito no trabalho sem autorização do empregador.

**Divulgar falhas com responsabilidade.** Se você descobrir uma falha de segurança, não a publique em um fórum aberto. Procure o canal reservado de segurança do projeto, como descrito no ciclo de tratamento de falhas da Aula 3, para que a correção chegue aos usuários antes que a falha seja explorada [@certbr].

**Retribuir.** Ninguém é obrigado, mas quem se beneficiou do trabalho de outros faz bem em devolver algo, por menor que seja: uma resposta em um fórum, uma tradução, um agradecimento.

## Software livre e a LGPD

### O que a lei exige de quem trata dados pessoais

A Lei Geral de Proteção de Dados Pessoais, a LGPD, estabelece regras para o tratamento de dados pessoais por pessoas físicas e jurídicas, de direito público ou privado. Entre os princípios que ela enumera estão o da **transparência**, que assegura aos titulares informações claras e acessíveis sobre o tratamento de seus dados; o da **segurança**, que exige medidas técnicas e administrativas aptas a proteger os dados; o da **prevenção** de danos; e o da **responsabilização e prestação de contas**, pelo qual o agente deve ser capaz de demonstrar a adoção de medidas eficazes de cumprimento das normas [@brasil2018].

Qualquer organização que guarde cadastros de clientes, alunos, pacientes ou funcionários está sujeita a essas regras, seja qual for o software que use.

### Onde o software livre ajuda

A relação entre software livre e LGPD passa por uma palavra que você já conhece: auditabilidade. Quem responde pelo tratamento dos dados precisa saber o que seus sistemas fazem com eles: que informações coletam, onde as armazenam, a quem as enviam. Com software de código fechado, essa verificação depende do que o fornecedor declara em contrato e em documentação. Com software livre, existe a possibilidade adicional de examinar o código, ou de contratar quem o examine, e de modificá-lo para, por exemplo, desativar uma coleta desnecessária.

O software livre pode contribuir ainda de outras formas: permite manter os dados em servidores sob controle da própria organização, quando isso for desejável; não impõe, por si, o envio de informações de uso a terceiros; e as correções de segurança são públicas e verificáveis. Tudo isso se relaciona com os princípios de transparência, segurança e prestação de contas.

### Onde a relação termina

É preciso, porém, não extrapolar. **Usar software livre não torna ninguém automaticamente adequado à LGPD.** A lei trata de como os dados são coletados, usados, compartilhados e protegidos, o que envolve finalidade legítima, base legal para o tratamento, atendimento aos direitos dos titulares, contratos, treinamento de pessoas e resposta a incidentes [@brasil2018]. Nenhum programa, livre ou proprietário, resolve isso sozinho.

Um servidor Linux com um banco de dados livre, mal configurado, sem atualizações e com senhas fracas, expõe dados pessoais tanto quanto qualquer outro sistema, e a organização responderá por isso. Da mesma forma, um programa proprietário bem configurado, operado por uma equipe preparada e com contratos adequados pode atender plenamente à lei. A auditabilidade é uma ferramenta a mais nas mãos de quem quer cumprir a lei, e não um certificado de cumprimento.

::: exemplo A dúvida da clínica
Uma clínica de fisioterapia fictícia, em Maringá, no Paraná, guarda fichas de pacientes em um sistema de agendamento. A proprietária, Dra. Elaine, ouve de um vendedor que, "para atender à LGPD", ela precisa trocar o sistema atual, que é livre e roda em um servidor da própria clínica, por um serviço fechado em nuvem. Em seguida, ouve de um conhecido o contrário: que, "por ser livre, o sistema atual já está dentro da lei".

Nenhuma das duas afirmações se sustenta. A adequação depende de perguntas como: que dados a clínica coleta e para quê? Quem tem acesso a eles? Há controle de senhas e de perfis de usuário? O servidor recebe atualizações? Existem cópias de segurança protegidas? Os pacientes são informados sobre o uso dos dados? Há um procedimento para o caso de vazamento?

O fato de o sistema ser livre ajuda em um ponto específico: o técnico que atende a clínica pode verificar no código e na configuração onde os dados ficam e se algo é enviado para fora. As demais respostas dependem da organização da clínica, e não da licença do programa.
:::

## Atividades de aprendizagem

### Atividade prática

**Do mapa ao primeiro passo: explorando o ecossistema e preparando uma contribuição**

Nesta atividade você vai explorar fontes oficiais brasileiras, mapear as habilidades pedidas no mercado e preparar um relato de erro ou uma sugestão de melhoria. Reserve cerca de uma hora e meia. Você precisará de acesso à internet e de um editor de textos.

1. **Visite o Software Público Brasileiro.** Acesse a página do Software Público Brasileiro no portal do governo federal (gov.br). Leia a apresentação e percorra o catálogo de soluções.
2. **Escolha uma solução.** Selecione um sistema do catálogo que poderia ser útil a uma organização que você conhece (escola, prefeitura, associação). Registre: nome, finalidade, órgão que o disponibilizou e licença informada.
3. **Aplique o que aprendeu.** Classifique a licença do sistema escolhido como permissiva ou recíproca, usando o que estudou na Aula 4, e escreva em duas linhas o que isso significa para um órgão que queira adaptá-lo e repassá-lo a outro.
4. **Localize um evento.** Pesquise no site oficial do FLISoL ou da Latinoware a edição mais recente ou a próxima. Anote data, cidade e duas atividades da programação que interessariam a um iniciante. Verifique se houve edição do FLISoL na sua cidade ou em cidade próxima.
5. **Encontre uma comunidade.** No site oficial de uma distribuição (por exemplo, Debian ou Ubuntu), localize a página que indica os canais da comunidade em português. Anote o endereço de um fórum ou lista e leia três tópicos recentes, apenas para observar como as perguntas e respostas são redigidas.
6. **Analise vagas.** Em um site de empregos de sua preferência, pesquise a palavra "Linux" e selecione cinco anúncios de vagas de nível inicial ou intermediário. Para cada um, liste as habilidades técnicas exigidas e as não técnicas. Não registre salários: o objetivo é mapear habilidades.
7. **Consolide.** Monte um quadro com as habilidades que apareceram, a quantidade de anúncios em que cada uma foi citada e o módulo deste curso em que ela é tratada (use a matriz do curso apresentada no início da apostila). Marque as que ficam fora do curso, como tema de estudo futuro.
8. **Escolha um projeto.** Selecione um programa livre que você usa. Na página do projeto, localize a seção sobre como contribuir e o sistema de acompanhamento de erros. Anote os endereços.
9. **Redija um relato.** Pense em um defeito, uma tradução ruim ou uma falta que você já notou nesse programa. Escreva um relato completo seguindo os seis itens da anatomia de um bom relato de erro. Se não se lembrar de nenhum defeito, redija uma sugestão de melhoria da documentação, indicando a página, o problema e a sua proposta de texto.
10. **Verifique duplicidade.** Pesquise no sistema de acompanhamento do projeto se já existe relato semelhante. Registre o resultado.
11. **Decida.** Se o relato for válido e inédito, e você se sentir seguro, envie-o. Se preferir, guarde-o para enviar depois de concluir os próximos módulos. Em qualquer caso, você terá praticado a redação.
12. **Trace seu plano.** Escreva dez linhas com o título "Meu plano para os próximos seis meses", indicando: a área de atuação que mais lhe interessou, três habilidades que pretende desenvolver, uma comunidade que pretende acompanhar e uma contribuição que pretende fazer.

Guarde o quadro de habilidades e o plano. Você os retomará na última aula do curso, no Módulo 8, para avaliar o que avançou.

### Exercícios de fixação

**Questão 1.** O Software Público Brasileiro pode ser descrito como:
a) um sistema operacional desenvolvido pelo governo federal para substituir o Linux.
b) um tipo específico de software livre voltado às necessidades da administração pública e compartilhado por meio de um portal oficial.
c) um conjunto de programas proprietários comprados pelo governo e cedidos gratuitamente às prefeituras.
d) uma lei que obriga todos os órgãos públicos a usar Linux.
e) uma certificação profissional para servidores públicos.

**Questão 2.** Cite três razões pelas quais um órgão público pode se interessar por software livre, além da economia com licenças.

**Questão 3.** Explique a diferença entre o modelo de negócio de "suporte e assinaturas" e o de "dupla licença". Por que o segundo só pode ser adotado por quem detém os direitos sobre todo o código?

**Questão 4.** Assinale a alternativa que apresenta apenas formas de contribuição que não exigem saber programar.
a) Corrigir erros no código e traduzir a interface.
b) Traduzir, documentar, relatar erros e ajudar outros usuários.
c) Implementar novos recursos e revisar código.
d) Compilar o *kernel* e escrever módulos.
e) Criar uma nova distribuição.

**Questão 5.** Liste os seis elementos de um bom relato de erro.

**Questão 6.** Um usuário publica em um fórum comunitário: "URGENTE!!! Meu servidor parou, alguém me ajude AGORA, já postei três vezes e ninguém responde". Aponte três problemas dessa mensagem, com base na etiqueta das comunidades, e indique o que o usuário deveria fazer.

**Questão 7.** Por que se afirma que não há como trabalhar bem com computação em nuvem e contêineres sem dominar os fundamentos de Linux?

**Questão 8.** Um fornecedor afirma: "Nosso sistema é de código aberto; portanto, sua empresa estará automaticamente em conformidade com a LGPD". Avalie essa afirmação, indicando o que há de correto e o que há de incorreto nela.

### Pesquisa complementar orientada

1. No Portal da Legislação (planalto.gov.br), localize a Lei nº 14.063, de 2020, e leia o capítulo que trata dos sistemas de informação e de comunicação dos entes públicos. Escreva um resumo de dez a quinze linhas indicando: a que sistemas a regra se aplica, que tipo de licença a lei determina, o que os órgãos abrangidos podem fazer com esses sistemas e quais exceções a lei prevê.
2. No site do Tribunal Superior Eleitoral (tse.jus.br), pesquise as páginas sobre a urna eletrônica e sobre os procedimentos de fiscalização e auditoria dos sistemas eleitorais. Produza um quadro com três colunas: etapa de verificação, quem pode participar e o que é verificado. Relacione, em um parágrafo, essas etapas ao conceito de auditabilidade estudado na Aula 3.
3. No site do *Linux Professional Institute* (lpi.org), em português, localize a página da certificação Linux Essentials e a lista de tópicos do exame. Compare os tópicos com a matriz deste curso e indique quais são cobertos por quais módulos e quais exigiriam estudo adicional.

## Resumo da aula

Nesta última aula do módulo, trouxemos o software livre para o contexto brasileiro e profissional. Vimos que o setor público do país tem uma trajetória própria no tema: iniciativas estaduais pioneiras, a institucionalização do assunto no governo federal em 2003, a criação do Portal do Software Público Brasileiro em 2007, a adoção de um sistema baseado em Linux nas urnas eletrônicas a partir de 2008, a distribuição Linux Educacional nos laboratórios escolares e, em 2020, uma lei federal com regras sobre as licenças dos sistemas desenvolvidos por entes públicos. Conhecemos comunidades e eventos, como a Latinoware, o FLISoL e os encontros da comunidade Debian.

Em seguida, respondemos à pergunta sobre como o software livre gera renda: por assinaturas e suporte, serviços profissionais, núcleo aberto, dupla licença, serviços hospedados, produtos de hardware e fundações. Percorremos as áreas de atuação (suporte, servidores, nuvem, contêineres, embarcados, desenvolvimento e dados), os perfis profissionais e as habilidades técnicas e não técnicas que eles exigem.

Por fim, tratamos da participação: as muitas formas de contribuir sem programar, a anatomia de um bom relato de erro, a etiqueta e a ética das comunidades. Encerramos com a relação entre software livre e LGPD, que existe e passa pela auditabilidade, mas não dispensa nenhuma das obrigações da lei.

Pontos-chave:

- O Software Público Brasileiro é software livre compartilhado entre órgãos públicos por um portal oficial.
- As adoções bem-sucedidas no setor público tiveram planejamento, capacitação e continuidade.
- Eventos como o FLISoL e a Latinoware são portas de entrada para iniciantes.
- O software livre desloca a receita da venda de cópias para serviços, suporte e confiança.
- Linux é base de servidores, nuvem, contêineres e sistemas embarcados.
- Fundamentos sólidos, leitura de documentação e método de diagnóstico valem mais do que decorar ferramentas.
- Traduzir, documentar, testar e relatar erros são contribuições tão válidas quanto programar.
- Pesquise antes de perguntar, pergunte com informação e dê retorno.
- Software livre favorece a transparência, mas não garante, sozinho, conformidade com a LGPD.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas, o município e as empresas citadas não existem.

**O protocolo digital da Prefeitura de Ribeirão das Garças**

Ribeirão das Garças é um município fictício de quarenta mil habitantes no interior de Mato Grosso do Sul. Até pouco tempo atrás, todo requerimento feito à prefeitura (pedido de poda de árvore, alvará, certidão) era registrado em livros e pastas de papel. Processos se perdiam entre secretarias, e o cidadão não tinha como acompanhar o andamento.

O setor de tecnologia da prefeitura tem três pessoas: o coordenador, Wagner, técnico em informática com quinze anos de casa; Priscila, analista recém-concursada; e Abel, estagiário de um curso de Redes. O orçamento anual do setor mal cobre a manutenção dos computadores.

O secretário de Administração, pressionado pela Câmara de Vereadores, determinou a implantação de um protocolo digital em seis meses. Chegaram duas propostas. A primeira, de uma empresa de outro estado, oferecia um sistema proprietário como serviço em nuvem, com mensalidade por usuário, implantação em trinta dias e suporte por telefone. Os dados ficariam nos servidores da empresa; o contrato, de quarenta e oito meses, não detalhava em que formato os dados seriam devolvidos ao final. A segunda ideia veio de Priscila: ela havia encontrado, no catálogo do Software Público Brasileiro, um sistema livre de protocolo e gestão de documentos, usado por outros órgãos, que poderia ser instalado em um servidor da própria prefeitura, sem custo de licença.

Wagner ficou dividido. Reconhecia as vantagens da segunda opção, mas sua equipe nunca havia administrado um servidor Linux em produção; os dois servidores existentes rodavam outro sistema e tinham sido configurados por uma empresa contratada anos antes. Priscila tinha estudado Linux na faculdade e mantinha um servidor em casa. Abel usava Linux diariamente e participava de um grupo de usuários na capital, mas era estagiário, com contrato até o fim do ano.

Priscila propôs um plano. Montaria, em duas semanas, um ambiente de teste em uma máquina virtual. Procuraria, na comunidade do sistema, outros municípios que o utilizavam, para saber das dificuldades. Sugeriu contratar, por licitação, uma empresa da região para apoiar a implantação e treinar a equipe, usando parte do valor que seria gasto com as mensalidades. E defendeu que as adaptações de que a prefeitura precisasse fossem devolvidas à comunidade, para que outros municípios se beneficiassem.

Na fase de testes, surgiram questões. O sistema exigia um banco de dados e um servidor *web* que ninguém da equipe dominava. A documentação era extensa, mas parte estava desatualizada. Abel encontrou um erro na tela de cadastro de requerentes e quis publicar no fórum da comunidade, para pedir ajuda, o arquivo de registro completo do servidor de testes, que continha nomes e números de CPF de servidores municipais usados nos testes. A procuradoria do município perguntou como cada opção se comportava em relação à LGPD, e o vendedor da primeira proposta respondeu que seu produto era "cem por cento adequado à lei", enquanto um vereador, entusiasta de tecnologia, sustentou que a segunda opção era "naturalmente adequada, por ser código aberto".

Faltando quatro meses para o prazo, o secretário pediu a Wagner um parecer com a recomendação técnica.

**Questões para reflexão**

1. Compare as duas propostas usando os critérios da Aula 3 (custo total, dependência de fornecedor, formatos e custo de saída, suporte) e os desta aula. Que informações faltam para decidir?
2. A equipe da prefeitura tem um ponto fraco evidente para a segunda opção. Qual é, e como o plano de Priscila procura reduzi-lo? Que risco permanece em relação a Abel?
3. O que Abel deveria fazer antes de publicar o arquivo de registro no fórum? Reescreva, em linhas gerais, como deveria ser o relato do erro que ele encontrou.
4. Avalie as duas afirmações sobre a LGPD, a do vendedor e a do vereador. O que a procuradoria deveria perguntar, de fato, a respeito de cada opção?
5. A proposta de devolver as adaptações à comunidade traz que benefícios para a própria prefeitura, além de ajudar outros municípios?
