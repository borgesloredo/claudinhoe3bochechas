# Vantagens do software livre

## Objetivos de aprendizagem

- Calcular, de forma simplificada, o custo total de propriedade de uma solução de software, separando licença, implantação, treinamento e suporte.
- Explicar como a disponibilidade do código-fonte contribui para a segurança e a auditabilidade, sem tratá-la como garantia absoluta.
- Reconhecer situações de aprisionamento tecnológico (*lock-in*) e o papel dos padrões abertos na interoperabilidade.
- Relacionar o software livre à longevidade dos equipamentos, à personalização e às formas de suporte disponíveis.
- Identificar, com honestidade, as limitações e os desafios da adoção de software livre.
- Aplicar um roteiro de avaliação para decidir se a adoção vale a pena em diferentes cenários.

## Introdução

Nas duas primeiras aulas, você aprendeu o que é software livre e de onde ele veio. Agora vem a pergunta que qualquer pessoa prática faz: "Certo, mas o que eu ganho com isso?". É a pergunta do dono da padaria que precisa informatizar o caixa, da diretora que quer reativar a sala de informática, do gestor público que tem de justificar uma contratação e também a sua, que está investindo tempo neste curso.

A resposta honesta tem duas partes. A primeira é que o software livre oferece vantagens reais e verificáveis: controle sobre os custos, possibilidade de auditoria, independência em relação a fornecedores, vida mais longa para os equipamentos, liberdade para adaptar e uma comunidade disposta a ajudar. A segunda é que nenhuma dessas vantagens é automática. Elas dependem do cenário, das pessoas envolvidas e de como a adoção é conduzida. E existem limitações concretas, que precisam ser postas na mesa antes da decisão, e não descobertas depois.

Por isso, esta aula não é uma lista de elogios. Você vai encontrar aqui argumentos a favor, ressalvas e um método para pesar uns e outros. Desconfie de quem diz que o software livre "é sempre melhor" tanto quanto de quem diz que "não serve para nada sério". O profissional que conhece Linux de verdade sabe recomendar a adoção quando ela faz sentido e sabe dizer "neste caso, ainda não" quando é o caso.

Ao final, vamos aplicar o método a quatro cenários típicos: o usuário doméstico, a escola, a pequena empresa e o órgão público. Tenha à mão o inventário de programas que você montou na atividade prática da Aula 1, porque ele será reaproveitado.

## Custo: muito além do preço da licença

### O conceito de custo total de propriedade

Quando se compara software, a tentação é olhar apenas o preço de aquisição: "este custa tanto por computador; aquele é de graça". Essa conta está incompleta. Um programa, depois de adquirido, precisa ser instalado, configurado, integrado ao que já existe; as pessoas precisam aprender a usá-lo; alguém tem de mantê-lo atualizado e resolver os problemas que aparecerem; e, um dia, será preciso substituí-lo e levar os dados para outro lugar.

A soma de todos esses gastos ao longo do tempo é chamada de **custo total de propriedade**, conhecida pela sigla em inglês TCO (*total cost of ownership*). É esse número, e não o preço de etiqueta, que deve orientar uma decisão. A figura a seguir mostra os principais componentes, lado a lado, para os dois modelos.

::: figura tipo=comparativo | titulo=Componentes típicos do custo total em dois modelos de software
Modelo proprietário | Licença ou assinatura por usuário; Renovações periódicas; Implantação; Treinamento; Suporte do fabricante; Troca de hardware exigida
Modelo livre | Sem licença por cópia; Implantação; Migração de dados; Treinamento da equipe; Suporte contratado ou interno; Adaptações sob medida
:::

Note que vários itens aparecem nas duas colunas. Implantação, treinamento e suporte existem em qualquer modelo. A diferença está em **onde** o dinheiro vai e em **quem controla** o gasto.

### O que o software livre elimina e o que ele não elimina

O que o software livre elimina, na maioria dos casos, é o custo de **licenciamento por cópia**. Como a liberdade 2 permite redistribuir, você instala o mesmo programa em um computador ou em duzentos sem pagar por unidade e sem precisar contar instalações. Isso tem um efeito secundário importante: desaparece também o custo de **controle de licenças**, ou seja, o trabalho de manter registro de quantas cópias existem, em que máquinas, com que chaves e com que validade, para não ficar em situação irregular.

O que o software livre **não** elimina é todo o resto. Alguém precisa instalar. Os dados antigos precisam ser convertidos. As pessoas precisam de treinamento, e durante a adaptação a produtividade cai um pouco. Se algo parar de funcionar, alguém tem de consertar: um funcionário capacitado, um técnico autônomo ou uma empresa de suporte, e todos custam. Estudos sobre a economia do software livre observam que, nas organizações, a maior parte do gasto com tecnologia está justamente nesses serviços, e não nas licenças [@weber2004].

Há ainda uma diferença de **destino** do dinheiro. O valor pago em licenças costuma ir para o fabricante, frequentemente sediado em outro país. O valor pago em implantação, treinamento e suporte de software livre pode ficar com profissionais e empresas da própria região. Esse argumento, de desenvolvimento de capacidade local, teve bastante peso nas discussões brasileiras sobre o tema [@silveira2004].

::: atencao
Nunca apresente o software livre a um cliente ou chefe como "custo zero". Além de falso, o argumento se volta contra você: no primeiro gasto com treinamento ou suporte, a decisão inteira será questionada. Apresente uma conta completa, com todos os componentes, e mostre onde está a economia real e onde haverá investimento.
:::

### Um cálculo comentado

Vamos fazer uma conta de exemplo. Os valores a seguir são **hipotéticos**, escolhidos apenas para mostrar o raciocínio; em um caso real, você deve substituí-los por orçamentos obtidos no mercado.

::: exemplo Custo total em três anos para um escritório com dez computadores
Um escritório fictício de contabilidade, com dez computadores, precisa de um pacote de escritório (textos, planilhas e apresentações) e compara duas opções para um período de três anos.

**Opção A, pacote proprietário por assinatura.** Suponha uma assinatura hipotética de R$ 50,00 por usuário ao mês. Em três anos: 10 usuários × R$ 50,00 × 36 meses = R$ 18.000,00. Como a equipe já conhece o produto, o treinamento é zero. Implantação por um técnico: R$ 500,00. Total: R$ 18.500,00.

**Opção B, pacote livre.** Licenças: zero. Implantação e conversão dos modelos de documento por um técnico: R$ 1.500,00. Treinamento de oito horas para a equipe: R$ 2.000,00. Horas de produtividade perdidas na adaptação, estimadas em R$ 1.500,00. Contrato de suporte sob demanda, estimado em R$ 1.000,00 por ano: R$ 3.000,00. Total: R$ 8.000,00.

Nesse cenário hipotético, a opção B custa menos da metade. Mas veja o que acontece se mudarmos uma premissa: se o escritório depender de um suplemento de planilha que só existe para o produto proprietário, e a alternativa for encomendar um desenvolvimento sob medida de R$ 15.000,00, a opção B passa a R$ 23.000,00 e deixa de compensar. A conclusão depende das premissas, e por isso é preciso levantá-las com cuidado.
:::

O quadro a seguir organiza os mesmos números. Em uma avaliação real, você pode usar esse formato como modelo.

::: tabela titulo=Exemplo hipotético de custo total em três anos, para dez computadores
| Componente | Opção A (R$) | Opção B (R$) |
|---|---|---|
| Licenças ou assinaturas | 18.000,00 | 0,00 |
| Implantação e migração | 500,00 | 1.500,00 |
| Treinamento | 0,00 | 2.000,00 |
| Produtividade na adaptação | 0,00 | 1.500,00 |
| Suporte em três anos | incluído | 3.000,00 |
| Total | 18.500,00 | 8.000,00 |
:::

### Custos que aparecem só no longo prazo

Dois custos costumam ficar fora das planilhas e merecem atenção. O primeiro é o **custo de saída**: quanto custará, no futuro, abandonar a solução escolhida? Se os seus dados estiverem em um formato que só um programa lê, sair será caro. Voltaremos a isso na seção sobre independência de fornecedor. O segundo é o **custo de hardware induzido**: quando uma nova versão de um sistema exige máquinas mais potentes, a atualização do software obriga a trocar computadores que ainda funcionam. Esse tema aparece na seção sobre longevidade.

## Segurança e auditabilidade

### Por que ver o código importa

Um programa de computador faz exatamente o que seu código manda, e nada garante, a princípio, que ele faça apenas o que o manual diz. Ele pode conter erros que abrem brechas para invasores. Pode, também, conter funções não documentadas: coleta de dados além do necessário, mecanismos de acesso remoto, limitações artificiais. Com software fechado, o usuário só tem a palavra do fabricante. Com software livre, existe a possibilidade de conferir.

Essa possibilidade chama-se **auditabilidade**. Não significa que você, pessoalmente, vá ler milhões de linhas de código. Significa que qualquer parte interessada e capacitada pode fazê-lo: pesquisadores de universidades, empresas de segurança, equipes técnicas de governos, concorrentes, voluntários curiosos. Para [@!stallman2015], esse é um ponto central: um programa cujo funcionamento não pode ser examinado pelos usuários é um programa que os controla, em vez de ser controlado por eles.

Vimos na Aula 1 que esconder o funcionamento de um sistema não o torna seguro. O princípio aceito em segurança da informação é o oposto: um sistema deve ser projetado para continuar seguro mesmo que o adversário conheça todos os seus detalhes, exceto as chaves e as senhas. O software livre obriga os projetos a seguir esse princípio, porque não há como contar com o segredo do código.

### Como as falhas são tratadas

Todo software tem falhas, livre ou não. O que diferencia os bons projetos é a maneira de lidar com elas. Nos projetos livres bem organizados, existe um processo público e conhecido, resumido na figura a seguir.

::: figura tipo=ciclo | titulo=Ciclo de tratamento de uma falha de segurança em um projeto livre
Descoberta: alguém encontra a falha
Relato reservado: equipe de segurança é avisada
Correção: desenvolvedores preparam o reparo
Revisão: outros conferem a correção
Publicação: aviso e versão corrigida
Atualização: usuários instalam o reparo
:::

Alguns aspectos desse ciclo merecem destaque. O relato inicial costuma ser feito de forma reservada, para que a falha não seja explorada antes de existir correção. Quando a correção sai, ela é pública: qualquer pessoa pode verificar o que foi alterado. As distribuições mantêm equipes de segurança que acompanham os projetos de origem e repassam as correções aos usuários por meio do sistema de atualizações. O Debian, por exemplo, assume em seu contrato social o compromisso de não esconder problemas, mantendo público o seu registro de erros [@debian_contrato].

O último passo do ciclo depende de você. De nada adianta a correção existir se o sistema não for atualizado. Manter os programas em dia é uma das recomendações básicas de segurança para qualquer usuário de internet, em qualquer sistema [@certbr]. No Módulo 7 você aprenderá a atualizar todo o sistema com dois comandos, e no Módulo 8 voltaremos ao tema da manutenção.

::: saiba Atualização centralizada
Em uma distribuição Linux, o sistema operacional e praticamente todos os aplicativos instalados vêm de um mesmo lugar, os repositórios da distribuição, e são atualizados juntos por uma única ferramenta. Não é preciso que cada programa tenha o seu próprio atualizador rodando em segundo plano, nem baixar instaladores de sites diversos. Além da comodidade, isso reduz um risco conhecido: o de instalar, por engano, um programa adulterado obtido em um site falso. O funcionamento dos repositórios é assunto do Módulo 7.
:::

### Outros fatores que ajudam

A abertura do código não é a única característica que favorece a segurança em sistemas Linux. Há fatores de projeto, herdados do Unix, que você conhecerá em detalhe mais adiante. O sistema nasceu multiusuário, com separação clara entre o usuário comum e o administrador: no uso diário, você trabalha sem privilégios de administração, e um programa executado por engano tem alcance limitado. Os manuais de administração insistem nesse princípio do menor privilégio como base da segurança do sistema [@nemeth2018]. Além disso, como os programas são instalados a partir de repositórios assinados digitalmente, a prática de baixar e executar arquivos de origem desconhecida é bem menos comum.

### O que a abertura não garante

Agora, as ressalvas, tão importantes quanto as vantagens.

**Código aberto não é código revisado.** A possibilidade de auditar não significa que a auditoria tenha sido feita. Projetos muito usados e bem financiados recebem atenção constante; projetos pequenos, mantidos por uma ou duas pessoas nas horas vagas, podem passar anos sem que ninguém de fora examine o código. A frase dos "muitos olhos", que você conheceu na Aula 2, descreve uma tendência, e não uma lei.

**Linux não é imune a ataques.** Existem programas maliciosos para Linux, e servidores Linux mal configurados são invadidos todos os dias. A maior parte dos incidentes, em qualquer sistema, não vem de falhas sofisticadas, e sim de senhas fracas, programas desatualizados e descuido do usuário [@certbr].

**Segurança depende de configuração.** Um sistema livre instalado com senha "123456", sem atualizações e com serviços desnecessários expostos à internet é inseguro, por mais auditável que seja o código.

::: atencao
Evite a frase "Linux não pega vírus". Ela é incorreta e perigosa, porque induz ao descuido. O correto é dizer que o modelo de permissões, a instalação por repositórios e a rapidez das correções reduzem certos riscos, e que as boas práticas de segurança continuam indispensáveis. O Módulo 8 tem uma aula dedicada a elas.
:::

::: exemplo Auditoria na prática: a dúvida da cooperativa
Uma cooperativa de crédito fictícia, em Erechim, no Rio Grande do Sul, avalia dois programas de cópia de segurança para os computadores das agências. O primeiro é fechado; o fabricante afirma, no material de divulgação, que os dados são cifrados antes de sair da máquina. O segundo é livre.

A responsável pela área de tecnologia, Noemi, precisa demonstrar à auditoria interna que os dados dos cooperados não trafegam sem proteção. Com o primeiro programa, a única evidência disponível é a declaração do fabricante. Com o segundo, ela pode: consultar a documentação técnica pública; verificar, no repositório do projeto, o trecho do código que realiza a cifragem; conferir se o projeto já passou por análises independentes e o que elas apontaram; e, se a cooperativa julgar necessário, contratar um especialista para examinar o código.

Isso não torna o segundo programa automaticamente melhor. Mas muda a natureza da confiança: de "acreditar no que dizem" para "poder verificar".
:::

## Independência de fornecedor e padrões abertos

### O que é aprisionamento tecnológico

Imagine que você compra uma cafeteira que só aceita cápsulas de um fabricante. Enquanto o preço das cápsulas for razoável, tudo bem. Se ele dobrar, você pode reclamar, mas terá de pagar ou jogar a cafeteira fora. Você está preso.

No mundo do software, essa situação se chama **aprisionamento tecnológico**, ou, em inglês, *vendor lock-in*. Ela ocorre quando trocar de fornecedor fica tão caro ou difícil que o cliente, na prática, perde o poder de escolha. O aprisionamento raramente é resultado de uma única decisão. Ele se forma aos poucos: anos de documentos salvos em um formato que só um programa abre bem, rotinas automatizadas com recursos exclusivos de um produto, funcionários treinados em uma única ferramenta, sistemas que só conversam com outros do mesmo fabricante.

Um cliente aprisionado fica exposto a várias decisões que não controla: aumento de preços, mudança do modelo de venda (por exemplo, de licença permanente para assinatura mensal), encerramento do suporte à versão que ele usa, descontinuação do produto, ou até o fechamento da empresa fornecedora.

### Como o software livre reduz o aprisionamento

O software livre ataca o problema de três maneiras. Primeiro, **o código não pode ser tirado de você**. Se a empresa que mantém um programa livre mudar de rumo, a versão que você tem continua sua, com as quatro liberdades. Segundo, **qualquer um pode dar suporte**. Como o código é acessível, o conhecimento não é monopólio do autor original: se o seu fornecedor de suporte não atende bem, você contrata outro. Terceiro, existe a possibilidade de **bifurcação** (*fork*): quando os mantenedores de um projeto tomam decisões que desagradam à comunidade, outro grupo pode pegar o código e seguir com uma versão própria. O pacote LibreOffice, por exemplo, nasceu assim, como continuação comunitária de um projeto anterior.

Atenção para não exagerar: o software livre **reduz** o aprisionamento, mas não o elimina. Uma organização pode ficar dependente de um único técnico que configurou tudo e não documentou nada, ou de adaptações tão específicas que ninguém mais entende. A dependência de pessoas é tão real quanto a de fabricantes, e combate-se com documentação e com capacitação de mais de uma pessoa.

### Padrões abertos e interoperabilidade

Um conceito irmão do software livre, mas distinto dele, é o de **padrão aberto**. Um padrão é um conjunto de regras que define como algo deve ser feito para que produtos diferentes funcionem juntos: o formato de um arquivo, a maneira de dois computadores trocarem mensagens. Um padrão é aberto quando sua especificação é pública, pode ser implementada por qualquer interessado sem pagamento de *royalties* e é mantida por um organismo de normalização, e não por uma única empresa.

A capacidade de sistemas diferentes trabalharem juntos chama-se **interoperabilidade**. Você se beneficia dela o tempo todo sem perceber. A internet funciona porque todos os equipamentos, de qualquer marca, seguem os mesmos protocolos públicos. Uma página da *web* abre em qualquer navegador porque seus formatos são padronizados. Um correio eletrônico enviado de um provedor chega a outro porque ambos seguem as mesmas regras.

Nos documentos de escritório, o padrão aberto mais conhecido é o **ODF** (*OpenDocument Format*), usado como formato nativo pelo LibreOffice, com as extensões `.odt` para textos, `.ods` para planilhas e `.odp` para apresentações. O ODF é uma norma internacional, publicada pela ISO, e foi adotado como norma brasileira pela ABNT. Para a troca de documentos que não precisam mais ser editados, o formato PDF, também normalizado, cumpre papel semelhante.

Software livre e padrões abertos costumam andar juntos por uma razão simples: um projeto cujo código é público não tem como manter um formato em segredo. Mas são coisas diferentes. Um programa proprietário pode usar padrões abertos, e muitos usam.

::: exemplo O arquivo que ninguém mais consegue abrir
Uma associação de moradores fictícia, em Belém, no Pará, registrou durante doze anos as atas de suas assembleias em um programa de editoração que veio em um CD de revista. O programa gravava os arquivos em formato próprio. A empresa que o produzia fechou; o programa não funciona nas versões atuais do sistema operacional; nenhum outro programa lê aquele formato. As atas existem, estão no disco, e ninguém consegue abri-las.

Se tivessem sido gravadas em um formato aberto e documentado, qualquer programa atual, ou futuro, poderia lê-las, porque a especificação é pública. A lição vale para qualquer pessoa: ao escolher onde guardar informação que precisa durar, **o formato importa mais do que o programa**. Pergunte sempre: daqui a vinte anos, alguém conseguirá abrir isto?
:::

O quadro a seguir lista sinais de que uma organização está se aprisionando e a medida preventiva correspondente a cada um.

::: quadro titulo=Sinais de aprisionamento tecnológico e medidas preventivas
| Sinal de alerta | Medida preventiva |
|---|---|
| Arquivos em formato que só um programa abre | Preferir formatos abertos e documentados |
| Dados que não podem ser exportados | Exigir exportação completa em formato padrão |
| Só o fabricante presta suporte | Verificar se há outros prestadores no mercado |
| Sistemas que só integram com a mesma marca | Exigir integração por protocolos públicos |
| Um único funcionário sabe como tudo funciona | Documentar e capacitar mais de uma pessoa |
:::

## Longevidade e reaproveitamento de equipamentos

### Por que computadores "ficam velhos"

Um computador não fica mais lento com o tempo por desgaste, como um motor. O processador de um notebook de oito anos executa o mesmo número de operações por segundo que executava no dia em que saiu da loja. O que muda é o software: cada nova versão de sistemas e aplicativos tende a exigir mais memória, mais processamento e mais espaço em disco. Chega um momento em que o fabricante do sistema encerra o suporte à versão antiga e a nova não aceita aquele hardware. A máquina funciona, mas fica sem atualizações de segurança, e usá-la na internet torna-se arriscado. É o que se chama de obsolescência por software.

### O que o Linux oferece nesse ponto

No universo Linux, há escolha. Como o sistema é montado a partir de componentes intercambiáveis, existem distribuições e ambientes gráficos de vários "pesos". Em um computador recente, pode-se usar um ambiente completo, cheio de efeitos visuais. Em um computador antigo, pode-se instalar um ambiente leve, que consome muito menos memória e oferece as mesmas funções essenciais: navegar, editar textos, imprimir, assistir a vídeos. Os ambientes leves são tema de uma aula do Módulo 4, e a escolha da distribuição conforme o hardware é tratada no Módulo 2.

Além disso, o *kernel* Linux mantém suporte a uma variedade muito grande de dispositivos, inclusive antigos, e é o mesmo núcleo em máquinas pequenas e grandes [@ward2021]. E as distribuições com versões de suporte prolongado oferecem correções de segurança por vários anos sem exigir troca de equipamento: no Ubuntu, por exemplo, as versões LTS recebem manutenção padrão por cinco anos [@ubuntu_ciclo]; o Debian também publica o calendário de suporte de cada versão [@debian_releases]. Consulte sempre as páginas oficiais para saber os prazos vigentes.

O resultado prático é que computadores que seriam descartados podem ganhar anos de vida útil. Para uma família, isso significa adiar uma compra cara. Para uma escola ou uma organização social, pode ser a diferença entre ter e não ter uma sala de informática. Há também um ganho ambiental: equipamentos eletrônicos contêm materiais de difícil descarte, e usá-los por mais tempo reduz a geração de lixo eletrônico.

::: exemplo O notebook da faculdade
Vanessa, estudante de Pedagogia em Teresina, no Piauí (personagem fictícia), herdou da irmã um notebook com oito anos de uso e pouca memória. Com o sistema que veio de fábrica, a máquina leva vários minutos para iniciar, o navegador trava com três abas abertas, e o sistema deixou de receber atualizações.

Um colega sugere testar uma distribuição Linux com ambiente gráfico leve. Eles fazem o teste sem instalar nada, iniciando o sistema por um *pendrive* (o chamado modo *live*, que você aprenderá no Módulo 3). O notebook inicia em menos de um minuto e o navegador funciona com fluidez razoável. Vanessa confirma que consegue fazer o que precisa: editar trabalhos, acessar o ambiente virtual da faculdade, participar de videochamadas.

Ela decide instalar. Não ganhou um computador novo: programas pesados continuam inviáveis, e a bateria, que é hardware, continua fraca. Mas ganhou uma máquina utilizável e atualizada, adiando uma despesa que não cabia no orçamento.
:::

### Os limites do reaproveitamento

Convém não prometer milagres. Software leve não conserta defeito físico: disco com setores danificados, bateria viciada, tela quebrada e teclado falhando continuam sendo problemas de hardware. Máquinas muito antigas podem não dar conta da *web* atual, pois os sites ficaram pesados e o navegador é hoje o programa que mais exige do computador, em qualquer sistema. Alguns componentes, em especial certas placas de rede sem fio e de vídeo, dependem de programas de controle que os fabricantes não publicam como software livre, o que pode exigir passos adicionais na instalação; o Módulo 3 trata da compatibilidade de dispositivos. E, quando o custo do técnico para recuperar uma máquina supera o valor de uma usada em melhor estado, o reaproveitamento deixa de valer a pena.

::: saiba Medir antes de decidir
Para saber se um computador antigo vai responder bem, o melhor método é o experimento: iniciar a distribuição pelo *pendrive*, sem instalar, e usá-la por meia hora nas tarefas reais do dia a dia. Nenhuma tabela de requisitos substitui esse teste. O passo a passo está no Módulo 3, e as ferramentas para medir o consumo de memória aparecem no Módulo 4.
:::

## Personalização, comunidade e aprendizado

### Um sistema que se adapta a você

Com software fechado, você se adapta ao programa. Com software livre, existe a possibilidade inversa. A personalização acontece em vários níveis. No mais simples, você escolhe entre componentes prontos: qual ambiente gráfico, qual navegador, qual gerenciador de arquivos. Quase tudo no Linux é substituível, herança direta do desenho modular do Unix. Em um nível intermediário, você ajusta o comportamento por meio de arquivos de configuração em texto simples, que podem ser lidos, copiados e versionados. No nível mais profundo, quem tem conhecimento, ou contrata quem tem, altera o próprio código.

Para organizações, isso abre possibilidades concretas: montar uma versão do sistema com os programas e as configurações de que a instituição precisa e replicá-la em todas as máquinas; remover o que não será usado; traduzir a interface para uma língua que o fabricante de um produto comercial jamais atenderia; criar um terminal de consulta que só abre um aplicativo. Fabricantes de equipamentos fazem isso em escala industrial, como vimos ao falar de sistemas embarcados na Aula 1.

Um aviso de quem já viu acontecer: personalização excessiva tem custo. Cada adaptação feita por conta própria é algo que você precisará manter e refazer a cada nova versão. A recomendação dos administradores experientes é mudar apenas o necessário e registrar o que foi mudado [@nemeth2018].

### Comunidade e canais de suporte

"Se der problema, para quem eu ligo?" Essa é, com justiça, uma das primeiras perguntas de quem pensa em adotar software livre. A resposta é que há vários canais, com características diferentes, e a escolha depende do quanto a sua atividade tolera esperar. O quadro a seguir compara os principais.

::: quadro titulo=Canais de suporte para software livre
| Canal | Custo | Tempo de resposta | Indicado para |
|---|---|---|---|
| Documentação oficial | Gratuito | Imediato | Primeira consulta, sempre |
| Fóruns e listas da comunidade | Gratuito | Variável, sem garantia | Dúvidas e problemas comuns |
| Técnico ou empresa local | Pago por serviço | Combinado | Pequenas empresas e escolas |
| Suporte comercial do distribuidor | Assinatura | Garantido em contrato | Ambientes críticos |
:::

A **documentação oficial** é o ponto de partida. As grandes distribuições mantêm manuais extensos, e parte deles está traduzida para o português, como a documentação do Ubuntu [@ubuntu_docs] e o manual do administrador Debian [@hertzog2022]. As **comunidades** de usuários ajudam por meio de fóruns, listas de discussão e grupos de mensagens. A ajuda é voluntária: ninguém tem obrigação de responder, e a qualidade da resposta depende muito da qualidade da pergunta. Na Aula 5 você aprenderá a etiqueta dessas comunidades e, no Módulo 8, como formular um bom pedido de ajuda.

Para quem não pode depender da boa vontade alheia, existe o **suporte pago**: profissionais autônomos e empresas locais, que atendem por chamado ou por contrato, e os próprios distribuidores comerciais, que oferecem assinaturas com prazo de atendimento garantido. É importante desfazer a ideia de que software livre não tem suporte formal. Tem, e é um mercado de trabalho, do qual você poderá fazer parte.

### Aprender com o sistema aberto

Há uma vantagem que interessa especialmente a quem está estudando: o software livre é um excelente material de aprendizado. Tudo está à vista. Você pode abrir o arquivo de configuração de qualquer serviço e ver como ele foi ajustado. Pode ler o *script* que inicia um programa. Pode consultar o manual de cada comando sem sair do terminal. Pode instalar o sistema em uma máquina virtual, quebrá-lo de propósito e reinstalá-lo quantas vezes quiser, sem custo e sem infringir licença alguma.

Foi assim, lendo o código do Unix, que se formou a geração de profissionais de que falamos na Aula 2. O princípio continua válido. E o que se aprende em Linux é conhecimento transferível: os conceitos de processos, permissões, sistemas de arquivos e redes são os mesmos descritos nos livros de sistemas operacionais e valem para qualquer plataforma [@tanenbaum2016]. Esse conhecimento é também o conteúdo das certificações profissionais de entrada na área, como a Linux Essentials [@lpi_essentials], de que trataremos no Módulo 8.

## Limitações e desafios

Chegou o momento de olhar o outro lado com a mesma atenção. Conhecer as limitações não diminui o software livre; ao contrário, é o que permite recomendá-lo com responsabilidade.

### Curva de aprendizagem

Mudar de sistema exige reaprender hábitos. Os menus estão em outros lugares, os programas têm outros nomes, os atalhos são diferentes. Para quem usa o computador de forma básica (navegador, textos, vídeos), a adaptação costuma levar poucos dias. Para quem domina recursos avançados de um programa específico, pode levar semanas, e é natural que haja frustração no caminho. Em uma organização, a resistência das pessoas é, com frequência, um obstáculo maior do que qualquer dificuldade técnica. Migrações impostas sem explicação e sem treinamento tendem a fracassar, por melhor que seja o software.

### Compatibilidade de programas e de jogos

Esta é a limitação mais concreta. Alguns programas profissionais muito difundidos não têm versão para Linux. Isso ocorre com certos pacotes de edição de imagem e vídeo, de projeto de engenharia e arquitetura, e com muitos sistemas de gestão e aplicativos fiscais de uso comum no Brasil, desenvolvidos apenas para outro sistema operacional. Em vários casos existem alternativas livres competentes; em outros, a alternativa não lê bem os arquivos que clientes e parceiros enviam; em outros ainda, simplesmente não há alternativa equivalente.

Existem técnicas para contornar o problema, como camadas de compatibilidade que executam programas de outro sistema, máquinas virtuais (Módulo 3) e a instalação de dois sistemas na mesma máquina (o *dual boot*, também no Módulo 3). Todas têm custos e limites. Com os jogos, a situação melhorou bastante nos últimos anos, mas parte dos títulos comerciais, especialmente alguns jogos competitivos em rede, continua sem funcionar. Quem depende de um programa ou jogo específico deve verificar a compatibilidade **antes** de migrar.

A compatibilidade de formatos também merece cuidado. O LibreOffice abre e grava os formatos de documentos do pacote proprietário mais usado, mas documentos com formatação complexa, planilhas com automações e apresentações com efeitos elaborados podem sofrer alterações na conversão. O Módulo 4 trata desse assunto com exemplos.

### Suporte formal e mão de obra

Em grandes centros, encontrar profissionais e empresas que deem suporte a Linux é relativamente fácil. Em cidades pequenas, pode ser difícil, e a organização fica dependente de um único técnico. Além disso, certos fabricantes de equipamentos e de programas só prestam assistência se o cliente usar o sistema operacional que eles homologaram. Se o suporte do fornecedor do seu sistema de gestão disser "não atendemos nesse sistema", você terá um problema, ainda que tudo funcione.

### Hardware e periféricos

A maior parte do hardware comum funciona no Linux sem intervenção. Mas há exceções: alguns modelos de impressoras multifuncionais, leitores biométricos, mesas digitalizadoras e dispositivos muito novos ou muito específicos podem não ter suporte, ou tê-lo apenas parcialmente. A regra, mais uma vez, é testar antes.

### Variedade que confunde

A liberdade de modificar e redistribuir gerou centenas de distribuições, vários ambientes gráficos e, muitas vezes, três ou quatro programas para a mesma tarefa. Para quem conhece, é riqueza. Para quem chega, pode ser paralisante: por onde começar? Este curso resolve a questão adotando uma família de referência, a do Debian e do Ubuntu, e o Módulo 2 oferece um método de escolha.

A figura a seguir reúne, em um só quadro visual, as vantagens e as limitações discutidas nesta aula.

::: figura tipo=comparativo | titulo=Síntese de vantagens e limitações do software livre
Vantagens | Sem licença por cópia; Código auditável; Menor dependência de fornecedor; Vida longa ao hardware; Personalização; Aprendizado aberto
Limitações | Curva de aprendizagem; Programas sem versão Linux; Parte dos jogos; Suporte local escasso; Periféricos específicos; Excesso de opções
:::

## Como avaliar se vale a pena

### Um roteiro em seis passos

Com vantagens e limitações em mãos, falta o método. O roteiro a seguir serve para qualquer cenário, do computador de casa ao parque de máquinas de uma prefeitura. A figura apresenta os passos; em seguida, comentamos cada um.

::: figura tipo=fluxo | titulo=Roteiro de avaliação para adoção de software livre
Levantar necessidades: listar as tarefas reais e quem as executa
Inventariar: registrar programas, formatos, periféricos e integrações
Verificar compatibilidade: buscar equivalentes e testar os arquivos reais
Calcular o custo total: licenças, migração, treinamento e suporte
Fazer um piloto: testar com poucas pessoas por tempo definido
Decidir e planejar: adotar total, parcial ou adiar, com cronograma
:::

**Levantar necessidades.** Comece pelas tarefas, e não pelos programas. "Emitir notas fiscais", "editar ofícios", "fazer videochamadas", "tratar fotos de produtos". Pergunte às pessoas que executam o trabalho, pois quem decide nem sempre sabe o que é usado no dia a dia.

**Inventariar.** Liste os programas instalados, os formatos de arquivo que circulam, os periféricos (impressoras, leitores, certificados digitais em cartão ou *token*) e os sistemas externos com que a organização precisa se comunicar, como portais de bancos e de órgãos públicos. O inventário da Aula 1 é o embrião deste passo.

**Verificar compatibilidade.** Para cada item, procure o equivalente livre ou confirme se o próprio programa tem versão para Linux. Teste com arquivos reais, e não com exemplos simples. Marque cada item como "resolvido", "resolvido com ressalva" ou "impeditivo". Um único item impeditivo, se for essencial, muda a decisão.

**Calcular o custo total.** Monte a planilha como no exemplo desta aula, para um horizonte de três a cinco anos, incluindo os custos de permanecer como está (renovações, troca de máquinas).

**Fazer um piloto.** Antes de mudar tudo, mude pouco: dois ou três computadores, usuários dispostos, um mês de uso real. O piloto revela os problemas que nenhum levantamento prevê.

**Decidir e planejar.** A decisão não precisa ser "tudo ou nada". Muitas adoções bem-sucedidas são parciais.

### Adoção em degraus

Entre "continuar como está" e "trocar tudo" há degraus intermediários, e subir um de cada vez reduz o risco:

1. Adotar **aplicativos livres no sistema atual**: navegador, pacote de escritório, reprodutor de mídia. As pessoas se habituam aos programas sem trocar de sistema.
2. Passar a gravar os documentos em **formatos abertos**.
3. Migrar para Linux os **servidores e serviços de bastidores**, que os usuários não veem.
4. Migrar as **estações de trabalho** cujas tarefas estão todas resolvidas, mantendo as demais.
5. Migrar o restante, se e quando os impeditivos desaparecerem.

### Quatro cenários comentados

Vejamos como o roteiro se aplica a quatro situações típicas. As conclusões abaixo são tendências; cada caso concreto precisa do seu próprio levantamento.

**Usuário doméstico.** As tarefas costumam ser navegação, vídeos, redes sociais, documentos simples, serviços bancários pelo navegador e videochamadas. Todas estão bem atendidas. Os pontos de atenção são os jogos, algum programa específico de trabalho ou estudo e os periféricos. O custo de experimentar é quase nulo, porque dá para testar pelo *pendrive* sem alterar o computador. Tendência: muito favorável, sobretudo em máquinas mais antigas.

**Escola.** O uso é pedagógico: pesquisa, produção de textos e apresentações, programas educativos, introdução à programação. A ausência de custo por cópia permite que o aluno leve os mesmos programas para casa, e o reaproveitamento de máquinas é um ganho importante. Os pontos de atenção são a formação dos professores, sem a qual o laboratório fica subutilizado, e a manutenção contínua. Tendência: favorável, desde que haja plano de formação e alguém responsável pela sala.

**Pequena empresa.** Aqui o roteiro é indispensável. O ponto crítico costuma ser o sistema de gestão e os aplicativos fiscais, além da exigência de formatos por parte de clientes e do contador. Se o sistema de gestão funcionar pelo navegador, o caminho fica aberto; se exigir um sistema operacional específico, a adoção será parcial. Tendência: depende do inventário; a adoção em degraus é a estratégia mais segura.

**Órgão público.** Somam-se critérios próprios: economia de recursos públicos, transparência, preservação de documentos por longo prazo, autonomia tecnológica e possibilidade de compartilhar soluções entre órgãos. Em contrapartida, há sistemas legados, contratos em vigor e um número grande de usuários a capacitar. A Aula 5 trata da experiência brasileira no setor público. Tendência: favorável nos servidores e nos formatos de documentos; nas estações de trabalho, exige planejamento de longo prazo.

O quadro a seguir resume os quatro cenários.

::: quadro titulo=Síntese da avaliação por cenário
| Cenário | Principal ganho | Principal risco | Estratégia sugerida |
|---|---|---|---|
| Usuário doméstico | Máquina atualizada sem gasto | Jogo ou programa específico | Testar em modo *live* |
| Escola | Mesmos programas para todos | Falta de formação docente | Piloto com formação |
| Pequena empresa | Menor custo recorrente | Sistema de gestão e fiscal | Adoção em degraus |
| Órgão público | Autonomia e transparência | Sistemas legados | Plano de longo prazo |
:::

## Atividades de aprendizagem

### Atividade prática

**Estudo de viabilidade: vale a pena adotar software livre neste cenário?**

Você vai aplicar o roteiro de seis passos a um cenário real e produzir um pequeno relatório de viabilidade. Reserve cerca de uma hora e meia. Você precisará do inventário feito na Aula 1, de um programa de planilhas (pode ser o que você já usa) e de acesso à internet.

1. **Escolha o cenário.** Pode ser a sua casa, a empresa em que você trabalha, a escola de um familiar, uma igreja, uma associação ou o negócio de um conhecido. Se não tiver um cenário real, use este: uma loja de roupas com quatro computadores (dois no caixa, um no escritório, um no estoque), uma impressora multifuncional e um sistema de vendas acessado pelo navegador.
2. **Levante as tarefas.** Liste, em uma coluna da planilha, pelo menos dez tarefas realizadas nos computadores do cenário. Escreva tarefas, e não nomes de programas. Se for um cenário real, pergunte a pelo menos uma pessoa que usa as máquinas.
3. **Inventarie.** Ao lado de cada tarefa, registre o programa usado hoje, o formato de arquivo envolvido e o periférico necessário, se houver.
4. **Classifique os programas.** Usando o que aprendeu na Aula 1, indique a categoria de cada programa: livre, proprietário pago, *freeware* ou serviço acessado pelo navegador.
5. **Busque equivalentes.** Para cada programa proprietário, pesquise no site oficial do fabricante se há versão para Linux. Se não houver, procure um equivalente livre e anote o nome e o site oficial do projeto.
6. **Marque a situação.** Crie uma coluna "situação" e preencha com "resolvido", "resolvido com ressalva" (explique a ressalva) ou "impeditivo".
7. **Teste um formato.** Se você tiver o LibreOffice instalado (ou instalou na atividade da Aula 1), abra nele um documento real e complexo do cenário, com tabelas, imagens ou fórmulas. Registre o que foi preservado e o que mudou.
8. **Monte a planilha de custo total.** Em outra aba, crie o quadro de componentes (licenças, implantação, treinamento, produtividade, suporte) para duas opções, em um horizonte de três anos. Use preços reais sempre que conseguir consultá-los em sites oficiais; quando estimar, escreva "estimativa" ao lado. Use fórmulas para somar os totais.
9. **Teste a sensibilidade.** Duplique a planilha e altere uma premissa importante, como o custo de treinamento ou a quantidade de máquinas. Observe se a conclusão se mantém.
10. **Redija o parecer.** Em um texto de quinze a vinte linhas, apresente: o cenário, os itens impeditivos (se houver), a comparação de custos, a sua recomendação (adoção total, adoção em degraus, piloto ou adiamento) e o primeiro passo concreto a dar.

Guarde a planilha e o parecer. Esse tipo de documento é exatamente o que um profissional entrega a um cliente antes de uma migração.

### Exercícios de fixação

**Questão 1.** O que é custo total de propriedade?
a) O preço da licença multiplicado pelo número de computadores.
b) A soma de todos os gastos com uma solução ao longo do tempo, incluindo aquisição, implantação, treinamento, suporte e substituição.
c) O valor gasto apenas com hardware.
d) O custo de desenvolvimento do software para o fabricante.
e) O valor da assinatura mensal de suporte.

**Questão 2.** Cite dois componentes de custo que o software livre geralmente elimina e três que ele não elimina.

**Questão 3.** Explique a diferença entre "código auditável" e "código auditado". Por que essa diferença é importante ao avaliar a segurança de um programa livre?

**Questão 4.** Assinale a alternativa que apresenta um exemplo de aprisionamento tecnológico.
a) Uma empresa grava seus documentos em formato aberto e usa dois programas diferentes para editá-los.
b) Uma escola treina professores em um pacote de escritório livre.
c) Um escritório tem dez anos de projetos em um formato que só um programa abre, e o fabricante acaba de triplicar o preço da assinatura.
d) Um usuário testa uma distribuição em modo *live* antes de instalar.
e) Uma prefeitura contrata uma empresa local para dar suporte a seus servidores Linux.

**Questão 5.** Qual é a diferença entre software livre e padrão aberto? Dê um exemplo de padrão aberto para documentos.

**Questão 6.** Um amigo diz que vai instalar Linux em um computador de quinze anos, com o disco apresentando erros, "para ele ficar novo". Que ressalvas você faria?

**Questão 7.** Aponte três limitações reais da adoção de software livre e, para cada uma, uma forma de reduzir o problema.

**Questão 8.** Ordene os passos do roteiro de avaliação: calcular o custo total; fazer um piloto; levantar necessidades; decidir e planejar; verificar compatibilidade; inventariar.

### Pesquisa complementar orientada

1. No site do Ubuntu (ubuntu.com), localize a página que descreve o ciclo de lançamento e de suporte das versões. Elabore um quadro com as versões LTS atualmente mantidas, a data de lançamento de cada uma e o fim previsto da manutenção padrão. Indique qual delas você escolheria para um computador que precisa funcionar por quatro anos sem troca de versão, justificando.
2. Na Cartilha de Segurança para Internet, do CERT.br (cartilha.cert.br), leia o material sobre atualização de sistemas e programas. Produza uma lista de cinco recomendações que valem para qualquer sistema operacional e comente, em uma linha cada, como a atualização centralizada das distribuições Linux facilita o cumprimento delas.
3. No site do projeto LibreOffice (pt-br.libreoffice.org), pesquise o que é o formato ODF e quais são as extensões de arquivo associadas. Escreva um texto de dez linhas explicando a um colega por que gravar documentos em formato aberto reduz o risco de aprisionamento tecnológico.

## Resumo da aula

Esta aula tratou das vantagens e das limitações do software livre, com a preocupação de separar argumento de propaganda. Começamos pelo custo e vimos que o preço da licença é apenas um dos componentes do custo total de propriedade. O software livre elimina o pagamento por cópia e o trabalho de controle de licenças, mas não elimina os gastos com implantação, migração, treinamento e suporte, que precisam entrar na conta.

Em seguida, estudamos a segurança: o acesso ao código permite auditoria independente e correções verificáveis, as distribuições centralizam as atualizações, e o desenho do sistema favorece o trabalho sem privilégios de administrador. Nada disso torna o Linux imune; projetos pouco examinados podem ter falhas antigas, e um sistema mal configurado é inseguro em qualquer plataforma. Vimos também como o software livre e os padrões abertos reduzem o aprisionamento tecnológico, como distribuições leves e versões de suporte prolongado estendem a vida dos equipamentos, e como a abertura favorece a personalização e o aprendizado.

Do outro lado, reconhecemos as limitações: a curva de aprendizagem, a falta de versões para Linux de alguns programas profissionais e de parte dos jogos, a escassez de suporte em certas localidades, os periféricos sem suporte e o excesso de opções. Fechamos com um roteiro de avaliação em seis passos, a estratégia de adoção em degraus e a análise de quatro cenários.

Pontos-chave:

- Compare soluções pelo custo total, e não pelo preço da licença.
- Software livre não é "custo zero": o gasto se desloca de licenças para serviços.
- Auditável não significa auditado; a abertura cria a possibilidade de verificação.
- Segurança depende de atualização e de boa configuração, em qualquer sistema.
- Formatos abertos protegem contra o aprisionamento e preservam documentos no longo prazo.
- Linux pode prolongar a vida útil de computadores, mas não conserta defeitos de hardware.
- Verifique programas, formatos e periféricos essenciais antes de migrar.
- A adoção pode ser parcial e gradual; um piloto reduz riscos.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a empresa citadas não existem.

**A migração apressada da Contábil Horizonte**

A Contábil Horizonte é um escritório de contabilidade com quatorze funcionários, instalado no centro de Goiânia. Atende cerca de cento e oitenta clientes, na maioria microempresas e microempreendedores individuais. Tem dezesseis computadores, um servidor de arquivos, três impressoras multifuncionais e usa certificados digitais em *token* para acessar portais de órgãos públicos em nome dos clientes.

No fim de um ano difícil, o sócio-administrador, Heitor, recebeu duas contas no mesmo mês: a renovação anual das assinaturas do pacote de escritório para todos os funcionários e o orçamento para a troca de seis computadores que, segundo o fornecedor, não suportariam a versão seguinte do sistema operacional. Um sobrinho, estudante de computação, comentou no almoço de domingo que "com Linux não se paga nada e computador velho fica rápido". Heitor decidiu no mesmo dia: o escritório inteiro migraria nas férias coletivas de janeiro.

O sobrinho, Caíque, trabalhou sozinho durante dez dias. Instalou uma distribuição recente em todas as máquinas, inclusive no servidor, configurou o pacote de escritório livre e copiou os arquivos. Não houve levantamento prévio nem teste. Os funcionários souberam da mudança ao voltar das férias.

A primeira semana foi tumultuada. O sistema de escrituração contábil, usado por dez dos quatorze funcionários, só tinha versão para o sistema operacional anterior, e o suporte do fabricante informou que não atendia outra plataforma. Caíque tentou executá-lo por uma camada de compatibilidade; o programa abria, mas a emissão de alguns relatórios falhava. Dois dos três modelos de impressora funcionaram de imediato; o terceiro imprimia, mas não digitalizava. O programa de um dos órgãos públicos, usado para transmitir declarações, tinha versão para Linux e funcionou; o leitor de certificado digital exigiu a instalação de um componente adicional, que Caíque levou três dias para acertar. As planilhas de cálculo de folha de pagamento, cheias de automações criadas ao longo dos anos pela funcionária mais antiga, Dalva, abriam com erros.

Nem tudo deu errado. O servidor de arquivos ficou mais estável do que antes. Os seis computadores antigos, de fato, tornaram-se utilizáveis. Os quatro funcionários do atendimento e do setor administrativo, que usam basicamente navegador, correio eletrônico e textos simples, adaptaram-se em poucos dias e alguns disseram preferir o sistema novo.

Na terceira semana, com obrigações fiscais vencendo e a equipe contábil trabalhando em duas máquinas reinstaladas às pressas com o sistema antigo, Heitor convocou uma reunião. Dalva afirmou que "esse Linux não presta" e pediu a volta imediata de tudo como era. Caíque defendeu que o problema não era o sistema, e sim os fornecedores que não o suportavam. A gerente, Simone, propôs um meio-termo: manter no sistema novo o servidor e as estações do atendimento, voltar as estações da equipe contábil ao sistema anterior enquanto o programa de escrituração não tivesse alternativa, e adotar o pacote de escritório livre em todas as máquinas, com um treinamento e com a conversão assistida das planilhas de Dalva. Heitor quis saber quanto custaria cada caminho e percebeu que não tinha número algum para comparar.

**Questões para reflexão**

1. Quais passos do roteiro de avaliação foram ignorados na migração da Contábil Horizonte? Para cada um, indique que problema ele teria revelado antes da mudança.
2. A frase "com Linux não se paga nada e computador velho fica rápido" contém uma parte verdadeira e uma parte enganosa. Separe as duas.
3. Dalva conclui que "esse Linux não presta"; Caíque culpa os fornecedores. Com base nos fatos do caso, qual é a causa principal do fracasso inicial?
4. A proposta de Simone corresponde a qual estratégia estudada nesta aula? Que vantagens e que custos ela tem em relação a "voltar tudo como era"?
5. Monte a lista de componentes de custo que Heitor deveria ter levantado para comparar os três caminhos (manter tudo como era, migrar tudo, adotar a proposta de Simone).
