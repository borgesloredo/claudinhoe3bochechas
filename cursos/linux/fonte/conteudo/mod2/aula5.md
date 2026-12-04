# Como escolher a distribuição adequada

## Objetivos de aprendizagem

- Aplicar um método de escolha de distribuição baseado em critérios explícitos, em vez de preferências ou modismos.
- Analisar finalidade, hardware, experiência do usuário, ciclo de suporte, disponibilidade de software, documentação e exigências do trabalho em um cenário dado.
- Construir e interpretar uma matriz de decisão com pesos para comparar distribuições candidatas.
- Relacionar perfis típicos de uso a tipos de distribuição adequados, justificando a recomendação.
- Planejar o teste de uma distribuição em modo *live* ou em máquina virtual antes de instalá-la.
- Reconhecer os custos do *distro hopping* e os cuidados para obter imagens de instalação com segurança.

## Introdução

Chegamos à última aula do módulo com um repertório considerável. Você sabe o que é uma distribuição e de que peças ela é feita; conhece as famílias, os modelos de lançamento e o conceito de ciclo de vida; visitou Debian e Ubuntu, a família Red Hat e um conjunto variado de distribuições de uso geral e especializadas. Falta transformar esse conhecimento em decisão. Qual delas instalar no seu computador? E no computador da sua mãe, no caixa da padaria do bairro, no laboratório da escola, no servidor do escritório onde você presta serviço?

Se você fizer essa pergunta em um fórum ou em uma rede social, receberá dezenas de respostas, cada uma defendendo com paixão uma distribuição diferente. Quase todas terão algo em comum: dirão mais sobre quem responde do que sobre a sua necessidade. É como perguntar "qual é o melhor carro?". Para o taxista, para a família com três crianças, para o agricultor e para o entregador, as respostas certas são diferentes, e nenhuma delas é o carro preferido do vizinho que entende de mecânica.

Escolher bem é uma habilidade profissional. Em tecnologia da informação, grande parte do trabalho consiste em decidir entre alternativas — sistemas, programas, equipamentos, fornecedores — e justificar a decisão para quem paga por ela ou vai conviver com ela. Uma escolha defendida com "eu gosto" não se sustenta diante de um gestor. Uma escolha apoiada em critérios, pesos e testes pode ser explicada, discutida, revista e, se for o caso, corrigida.

Nesta aula você vai aprender um método. Primeiro, examinaremos os critérios que importam. Depois, organizaremos esses critérios em uma matriz de decisão com pesos e resolveremos um exemplo completo. Em seguida, veremos perfis típicos, que funcionam como atalhos para casos comuns; como testar antes de se comprometer; por que trocar de distribuição a todo momento custa caro; e como baixar a imagem de instalação sem cair em armadilhas. Os procedimentos de criação de pendrive, modo *live*, máquina virtual e verificação de integridade serão executados passo a passo no Módulo 3; aqui, eles entram como parte do processo de decisão.

## Escolher com método

### Não existe a melhor distribuição

O primeiro passo é abandonar a pergunta errada. Não existe "a melhor distribuição", assim como não existe o melhor sapato. Existe a distribuição mais adequada a um conjunto de condições: quem vai usar, para quê, em que máquina, por quanto tempo e com que apoio. Mudando qualquer uma dessas condições, a resposta pode mudar.

Isso explica por que pessoas competentes dão recomendações opostas. O administrador de servidores valoriza o que não muda; o desenvolvedor valoriza a versão mais recente das ferramentas; o técnico de suporte valoriza o que gera menos chamados; o entusiasta valoriza o que lhe ensina mais. Todos têm razão dentro de seu contexto. O erro está em transplantar a resposta de um contexto para outro.

Explica também por que a escolha deve começar pelo problema, e não pelo catálogo. [@!nemeth2018], ao tratarem da seleção de distribuição em ambientes profissionais, sugerem perguntas sobre continuidade do projeto, política de correções de segurança, facilidade de obter ajuda e compatibilidade com o que a organização já usa — nenhuma delas diz respeito à aparência ou à popularidade do momento.

### As etapas do método

O método que propomos tem seis etapas e pode ser aplicado em vinte minutos, para um computador doméstico, ou em algumas semanas, para a rede de uma organização. O rigor muda; a sequência é a mesma.

1. **Descrever o cenário**: quem usa, para quê, em que máquina, com que apoio técnico e por quanto tempo se espera manter a instalação.
2. **Listar exigências eliminatórias**: condições que, se não forem atendidas, descartam a candidata — por exemplo, um programa obrigatório que só funciona em determinada distribuição, ou um processador que não é atendido.
3. **Selecionar de três a cinco candidatas** entre as que passam pelas exigências.
4. **Definir critérios e pesos** e pontuar cada candidata.
5. **Testar** as duas mais bem colocadas, em modo *live* ou em máquina virtual, com as tarefas reais do usuário.
6. **Decidir, registrar e marcar a revisão**: anotar a escolha, os motivos, a versão e a data de fim de manutenção.

A figura a seguir representa o percurso.

::: figura tipo=fluxo | titulo=Método de escolha de uma distribuição
Cenário: quem usa, para quê, em que máquina e com que apoio
Exigências: condições que eliminam candidatas
Candidatas: três a cinco distribuições que passam no filtro
Matriz: critérios, pesos e notas para cada candidata
Teste: uso real em modo live ou em máquina virtual
Decisão: escolha registrada, com data de revisão
:::

::: saiba Decisão documentada vale mais do que decisão perfeita
Em ambiente profissional, uma decisão razoável e bem documentada é preferível a uma decisão ótima que ninguém sabe explicar. O registro permite que outra pessoa entenda por que o sistema é o que é, evita que a discussão recomece do zero a cada troca de equipe e facilita a revisão quando as condições mudarem. Adquira o hábito desde já, mesmo nas escolhas para o seu próprio computador.
:::

## Os critérios de escolha

Vamos examinar os sete critérios que mais pesam. Para cada um, indicamos a pergunta a fazer e onde encontrar a resposta.

### Finalidade

A primeira pergunta é para que a máquina servirá. Um computador pessoal de uso geral precisa de ambiente gráfico confortável, aplicativos de escritório e multimídia e funcionamento imediato de periféricos. Um servidor precisa de sistema mínimo, manutenção longa e administração remota. Uma máquina de desenvolvimento precisa de versões recentes de linguagens e ferramentas. Um computador de uso compartilhado, como o de um laboratório ou de um balcão de atendimento, precisa ser uniforme e resistente a alterações.

A finalidade define o tipo de distribuição antes de definir o nome. Para servidor, a busca se restringe a versões de longo prazo; para desenvolvimento, admitem-se ciclos curtos ou atualização contínua; para finalidades especiais — segurança, contêineres, placas ARM —, valem as distribuições específicas vistas na Aula 4.

### Hardware disponível

A segunda pergunta é em que máquina o sistema vai rodar. Importam a arquitetura do processador, a quantidade de memória, o tipo e o tamanho do disco e a presença de componentes que costumam exigir atenção, como certas placas de vídeo e de rede sem fio. Hardware muito recente pede kernel recente; hardware antigo pede ambiente leve e, no caso de processadores de 32 bits, restringe muito as opções.

Os requisitos mínimos e recomendados de cada distribuição constam de sua documentação oficial e variam a cada versão [@debian_install @ubuntu_docs]. O Módulo 3 começa exatamente por esse assunto: como inventariar o hardware e verificar a compatibilidade antes de instalar. Na fase de escolha, o mais seguro é o teste em modo *live*, que mostra na prática se vídeo, som, rede e demais dispositivos funcionam.

### Experiência do usuário

A terceira pergunta é quem vai usar e quem vai dar manutenção — duas pessoas que nem sempre coincidem. Para alguém que nunca usou Linux, pesam a simplicidade do instalador, a existência de ferramentas gráficas para as tarefas comuns e a semelhança da interface com o que a pessoa já conhece. Para quem tem experiência, esses pontos pesam menos, e outros, como flexibilidade, pesam mais.

Um erro frequente é escolher a distribuição pensando na experiência de quem instala, e não na de quem usa. O técnico instala o que domina, vai embora, e o usuário fica com um sistema que não consegue operar. A pergunta correta é: no dia em que eu não estiver aqui, essa pessoa consegue fazer o que precisa? E, se algo falhar, outro técnico da região consegue atender?

### Ciclo de suporte

A quarta pergunta você já sabe formular: até quando a versão recebe correções, e com que frequência será preciso migrar? Para máquinas de uso real que não tenham alguém dedicado à manutenção, a regra prática é preferir versões de suporte de longo prazo. Reveja, se necessário, os prazos discutidos nas aulas anteriores: cerca de cinco anos no total para o Debian estável [@debian_releases]; cinco anos de manutenção padrão para o Ubuntu LTS e nove meses para as versões intermediárias [@ubuntu_ciclo]; cerca de treze meses para cada versão do Fedora [@fedora_ciclo].

Considere também o tempo que resta. Uma versão de longo prazo instalada no último ano de seu ciclo oferece pouco. Ao escolher, prefira a versão de longo prazo mais recente, salvo exigência de compatibilidade em contrário.

### Disponibilidade de software

A quinta pergunta é se os programas de que o usuário precisa existem para a distribuição e como são instalados. Comece listando os programas indispensáveis. Para cada um, verifique: está no repositório oficial? Em que versão? Se não está, o fabricante oferece pacote para a distribuição, em que formato? Há alternativa equivalente?

Programas comerciais distribuídos fora dos repositórios costumam ser oferecidos em pacotes `.deb` e `.rpm`, e os fabricantes tendem a testar em poucas distribuições, quase sempre as mais populares de cada família. Escolher uma distribuição muito diferente das homologadas é assumir o risco de ter de adaptar por conta própria. Os formatos de pacotes universais, que você estudará no Módulo 7, reduzem essa dependência, mas não a eliminam.

Fique atento aos programas que só existem para outro sistema operacional. Se o usuário depende de um deles e não há equivalente nem versão web, a questão deixa de ser "qual distribuição" e passa a ser "o Linux atende este caso?" — e uma resposta honesta pode ser "ainda não" ou "em convivência com o outro sistema", solução tratada no Módulo 3.

### Comunidade e documentação em português

A sexta pergunta é a quem recorrer na hora da dúvida. Todo usuário, do iniciante ao experiente, pesquisa soluções na internet o tempo todo. Uma distribuição com comunidade grande tem mais perguntas já respondidas, mais tutoriais e mais gente disposta a ajudar. Para quem ainda não lê inglês com conforto, a existência de documentação, fóruns e material didático em português é critério de primeira ordem, e não detalhe.

Verifique o que o próprio projeto oferece no seu idioma. O Debian, por exemplo, mantém tradução para o português de seu site, do guia de instalação e de manuais de referência [@debian_install @debian_reference]. Observe também a qualidade, e não só a quantidade: um tutorial de cinco anos atrás pode descrever ferramentas que já mudaram, como vimos no caso do openSUSE.

### Exigências do trabalho

A sétima pergunta é o que o ambiente profissional ou de estudo exige. Se a empresa em que você trabalha usa determinada família nos servidores, praticar nela tem valor direto. Se você pretende prestar uma certificação voltada a uma família, o laboratório deve acompanhar. Se o cliente tem contrato de suporte com um fornecedor, a escolha já está feita. Certificações de entrada independentes de distribuição, como a Linux Essentials, cobrem conhecimentos comuns a todas [@lpi_essentials], o que dá liberdade nessa fase; mais adiante, a especialização costuma pedir uma família.

O quadro a seguir resume os critérios, as perguntas e as fontes de resposta.

::: quadro titulo=Critérios de escolha, perguntas e onde encontrar as respostas
| Critério | Pergunta central | Onde verificar |
|---|---|---|
| Finalidade | Para que a máquina servirá? | Conversa com quem vai usar |
| Hardware | O equipamento é atendido? | Documentação e teste *live* |
| Experiência | Quem usa e quem mantém conseguem operar? | Teste com o próprio usuário |
| Ciclo de suporte | Até quando há correções? | Página oficial de versões |
| Software | Os programas necessários existem? | Repositório e site do fabricante |
| Comunidade | Há ajuda em português? | Site, fóruns e documentação do projeto |
| Trabalho | O que o ambiente profissional exige? | Empresa, cliente, edital, certificação |
:::

::: atencao
Popularidade em listas e classificações da internet não é critério técnico. Essas listas medem, em geral, o interesse de quem visita determinado site, e não a quantidade de usuários nem a adequação ao seu caso. Uma distribuição no topo de uma classificação pode ser um projeto recente, mantido por poucas pessoas, sem compromisso de manutenção de longo prazo. Use os critérios; ignore o pódio.
:::

## A matriz de decisão com pesos

### O que é e por que usar

Quando há vários critérios e várias candidatas, é difícil manter tudo na cabeça, e a tendência é decidir pelo último argumento ouvido. A **matriz de decisão com pesos** é uma ferramenta simples para organizar a comparação. Funciona assim: listam-se os critérios; atribui-se a cada um um peso, que expressa sua importância naquele cenário; dá-se a cada candidata uma nota em cada critério; multiplica-se cada nota pelo peso do critério; e somam-se os resultados. A candidata com maior soma é a mais adequada segundo os critérios e pesos adotados.

A matriz não transforma opinião em verdade matemática. Os pesos e as notas continuam sendo julgamentos. O que ela faz é tornar esses julgamentos **explícitos**: qualquer pessoa pode olhar a matriz, discordar de um peso ou de uma nota e refazer a conta. A discussão sai do campo do "eu acho" e vai para o campo do "por que você deu peso 3 a este critério?", que é muito mais produtivo.

### Regras de construção

Algumas regras simples evitam distorções.

- **Poucos critérios**: de quatro a sete. Com muitos, os pesos se diluem e a matriz perde poder de distinção.
- **Pesos que somam um total fixo**: usar pesos que somem 10 facilita a leitura e obriga a fazer escolhas. Dar peso alto a tudo é o mesmo que não dar peso a nada.
- **Pesos definidos antes das notas**: decida a importância dos critérios olhando para o cenário, antes de pensar nas candidatas, para não ajustar os pesos de modo a favorecer a preferida.
- **Escala de notas curta e definida**: de 1 a 5, com significado combinado — 1 para "não atende", 3 para "atende com ressalvas", 5 para "atende plenamente".
- **Notas com justificativa**: ao lado de cada nota, uma frase dizendo de onde ela veio — página oficial, teste, experiência anterior.
- **Exigências eliminatórias ficam fora da matriz**: se uma candidata não roda no hardware ou não tem o programa obrigatório, ela é excluída antes; não se compensa uma impossibilidade com notas altas em outros critérios.

### Exemplo resolvido

Vamos acompanhar um caso completo. Maria vai instalar Linux no próprio notebook, que usará durante este curso e para as tarefas do dia a dia.

**Etapa 1 — cenário.** Notebook de 64 bits, com dois anos de uso, 8 GB de memória e unidade de estado sólido. Maria é iniciante em Linux, tem conhecimentos de informática básica e lê inglês com alguma dificuldade. Usa navegador, suíte de escritório, videoconferência e precisa imprimir. Pretende manter a instalação por pelo menos dois anos e não quer reinstalar o sistema durante o curso. Não tem quem a ajude presencialmente.

**Etapa 2 — exigências eliminatórias.** O sistema precisa funcionar na arquitetura amd64; precisa ter ambiente gráfico e instalador gráfico; e, como os exemplos da apostila usam o APT, ela prefere a família Debian, mas decide não tratar isso como eliminatório, para avaliar ao menos uma alternativa de outra família.

**Etapa 3 — candidatas.** Depois de consultar as fichas que montou na atividade da Aula 1, Maria seleciona três: Ubuntu, na versão LTS vigente; Linux Mint, na edição principal; e Fedora Workstation.

**Etapa 4 — critérios e pesos.** Olhando para o cenário, ela define cinco critérios e distribui dez pontos de peso:

- Facilidade para iniciante: peso 3, porque não terá ajuda presencial.
- Ciclo de suporte: peso 2, porque não quer migrar de versão durante o curso.
- Documentação em português: peso 2, pela dificuldade com o inglês.
- Compatibilidade com o curso: peso 2, porque quer reproduzir os comandos da apostila sem adaptação.
- Programas recentes: peso 1, porque suas necessidades são básicas.

Em seguida, atribui as notas de 1 a 5, com base nas páginas oficiais e no que estudou neste módulo. A tabela a seguir mostra o resultado.

::: tabela titulo=Matriz de decisão de Maria com pesos e notas de 1 a 5
| Critério | Peso | Ubuntu LTS | Linux Mint | Fedora |
|---|---|---|---|---|
| Facilidade para iniciante | 3 | 4 | 5 | 4 |
| Ciclo de suporte | 2 | 5 | 4 | 2 |
| Documentação em português | 2 | 5 | 4 | 3 |
| Compatibilidade com o curso | 2 | 5 | 5 | 2 |
| Programas recentes | 1 | 3 | 3 | 5 |
:::

As justificativas que ela anotou: o Mint recebe 5 em facilidade pela interface tradicional e pelas ferramentas gráficas próprias; Ubuntu e Fedora recebem 4, por terem instalação simples, mas interface menos familiar a ela. Em ciclo de suporte, o Ubuntu LTS recebe 5 pelos cinco anos de manutenção padrão; o Mint recebe 4 por herdar a base de longo prazo, com a ressalva de depender de uma equipe menor para os pacotes próprios; o Fedora recebe 2, pelos cerca de treze meses por versão, que a obrigariam a migrar durante o curso. Em documentação, o Ubuntu recebe 5 pela quantidade de material em português; o Mint, 4; o Fedora, 3. Em compatibilidade com o curso, as duas da família Debian recebem 5; o Fedora recebe 2, pois ela teria de traduzir os comandos de gerenciamento de pacotes. Em programas recentes, o Fedora recebe 5, e as outras, 3.

**Cálculo.** Para cada candidata, multiplica-se a nota pelo peso em cada linha e soma-se:

- Ubuntu LTS: (3 × 4) + (2 × 5) + (2 × 5) + (2 × 5) + (1 × 3) = 12 + 10 + 10 + 10 + 3 = 45.
- Linux Mint: (3 × 5) + (2 × 4) + (2 × 4) + (2 × 5) + (1 × 3) = 15 + 8 + 8 + 10 + 3 = 44.
- Fedora: (3 × 4) + (2 × 2) + (2 × 3) + (2 × 2) + (1 × 5) = 12 + 4 + 6 + 4 + 5 = 31.

A pontuação máxima possível é 50, que corresponderia a nota 5 em todos os critérios. A tabela a seguir apresenta os pontos ponderados.

::: tabela titulo=Pontos ponderados e total de cada candidata
| Critério | Ubuntu LTS | Linux Mint | Fedora |
|---|---|---|---|
| Facilidade para iniciante | 12 | 15 | 12 |
| Ciclo de suporte | 10 | 8 | 4 |
| Documentação em português | 10 | 8 | 6 |
| Compatibilidade com o curso | 10 | 10 | 4 |
| Programas recentes | 3 | 3 | 5 |
| Total | 45 | 44 | 31 |
:::

### Interpretando o resultado

A leitura da matriz exige tanto cuidado quanto a construção. Três observações.

Primeira: o Fedora ficou claramente atrás, e a razão é visível — os critérios de maior peso no cenário de Maria são justamente os pontos em que ele não é a opção natural. Isso não diz que o Fedora é ruim; diz que ele não é a escolha adequada para este cenário. Com outros pesos, como veremos, o quadro mudaria.

Segunda: Ubuntu e Mint estão praticamente empatados, com um ponto de diferença. Uma diferença tão pequena está dentro da margem de imprecisão das notas; bastaria Maria rever uma nota para inverter a ordem. A matriz, aqui, cumpriu sua função de reduzir três candidatas a duas, mas não decidiu entre elas. É exatamente para isso que existe a etapa seguinte: o teste.

Terceira: vale fazer uma **análise de sensibilidade**, isto é, perguntar o que aconteceria se os pesos fossem outros. Suponha que Maria fosse desenvolvedora e desse peso 4 a "programas recentes", reduzindo "facilidade" para 2, "ciclo de suporte" para 1, "documentação" para 1 e mantendo "compatibilidade com o curso" em 2. Os totais passariam a ser: Ubuntu, 8 + 5 + 5 + 10 + 12 = 40; Mint, 10 + 4 + 4 + 10 + 12 = 40; Fedora, 8 + 2 + 3 + 4 + 20 = 37. O Fedora, antes distante, encosta nas outras duas. A mesma tabela de notas, com pesos de outro cenário, conta outra história — o que confirma, com números, a tese desta aula: a adequação depende do contexto.

::: exemplo A etapa de teste que desempatou
Com Ubuntu e Mint empatados, Maria preparou, com a ajuda de um colega, dois pendrives e iniciou cada distribuição em modo *live* no notebook, sem instalar nada. Em cada uma, percorreu a mesma lista: conectou-se ao Wi-Fi de casa; abriu um vídeo no navegador para testar som e imagem; fez uma chamada de vídeo de teste para conferir câmera e microfone; ligou a impressora e imprimiu uma página; fechou a tampa do notebook e reabriu, para ver se o sistema voltava da suspensão; e abriu um documento de trabalho na suíte de escritório.

As duas passaram em todos os itens, exceto um: em uma delas, a impressora foi reconhecida de imediato; na outra, exigiu a instalação de um componente adicional. Além disso, Maria achou a organização da tela de uma delas mais confortável. Somando o resultado da matriz, o teste de hardware e a impressão de uso, ela decidiu — e anotou no caderno a distribuição, a versão, a data de fim de manutenção e os dois motivos do desempate. Note que qualquer das duas teria sido boa escolha; o método serviu para que a decisão fosse consciente.
:::

::: atencao
Não use a matriz para dar aparência técnica a uma decisão já tomada. Se você define os pesos e as notas olhando para a candidata preferida e ajustando até que ela vença, a ferramenta perde o sentido. O teste de honestidade é simples: mostre a matriz a outra pessoa e veja se ela considera os pesos coerentes com o cenário descrito.
:::

## Perfis típicos e recomendações

A matriz é a ferramenta completa. No dia a dia, porém, muitos casos se repetem, e é útil ter em mente alguns perfis típicos, com o tipo de distribuição que costuma atendê-los. Trate o que segue como ponto de partida a ser confirmado com as perguntas do cenário, e não como receita.

### Iniciante doméstico

Quem está chegando ao Linux para uso pessoal — navegar, estudar, editar documentos, assistir a vídeos — precisa de três coisas: instalação simples, hardware funcionando sem intervenção e muita documentação acessível. O tipo adequado é uma distribuição de versão LTS voltada ao desktop, de família consolidada e com comunidade grande em português. Ubuntu LTS e Linux Mint são as indicações mais frequentes, pelos motivos discutidos nas Aulas 2 e 4. Para quem vem do Windows e estranha interfaces diferentes, edições com área de trabalho de organização tradicional reduzem o atrito inicial.

O erro a evitar nesse perfil é começar por uma distribuição que exige conhecimento prévio, por indicação de alguém experiente. A frustração das primeiras semanas é a principal causa de desistência.

### Estudante de tecnologia da informação

Quem estuda para trabalhar na área tem objetivo duplo: usar o computador e aprender com ele. A recomendação é uma base estável para o dia a dia — Ubuntu LTS ou Debian estável, para acompanhar a maior parte dos materiais didáticos — combinada com experimentação em máquinas virtuais. Nelas, o estudante pode instalar uma distribuição da família Red Hat para conhecer DNF e SELinux, um Arch para entender a instalação peça por peça, um servidor sem interface gráfica para treinar administração. O computador principal continua funcionando para entregar os trabalhos, e o laboratório pode quebrar à vontade.

Essa combinação é melhor do que trocar a distribuição principal a cada mês. [@!shotts2019] insiste, em sua introdução à linha de comando, que o aprendizado vem da prática continuada; um ambiente que muda o tempo todo interrompe essa continuidade.

### Escritório

Em um escritório de contabilidade, advocacia ou arquitetura, o computador é ferramenta de trabalho de pessoas que não são da área de informática. Pesam a uniformidade entre as estações, a estabilidade por anos, a compatibilidade com os programas e serviços exigidos pela atividade — sistemas acessados pelo navegador, certificados digitais, programas de órgãos públicos, impressoras multifuncionais — e a facilidade de encontrar suporte técnico local. O tipo adequado é uma versão LTS de desktop, instalada de forma idêntica em todas as máquinas, com atualizações automáticas de segurança.

Nesse perfil, a etapa de exigências eliminatórias é decisiva. Antes de qualquer coisa, liste os programas e equipamentos obrigatórios e verifique, um a um, se funcionam. Um único programa indispensável sem versão para Linux pode definir que parte das estações permaneça em outro sistema. Lembre-se também de que o escritório guarda dados pessoais de clientes: quem administra as máquinas responde pela adoção de medidas de segurança para protegê-los, entre elas manter os sistemas dentro do período de manutenção [@brasil2018].

### Servidor de pequena empresa

Para o servidor de arquivos, de cópias de segurança ou de um sistema interno em uma pequena empresa, os critérios dominantes são ciclo longo, sistema mínimo, correções de segurança confiáveis e existência de profissionais na região que saibam mantê-lo. As candidatas naturais são Debian estável e Ubuntu Server LTS; se houver programa que exija homologação, entra a família Red Hat, com o produto por assinatura ou uma distribuição compatível, como vimos na Aula 3.

Aqui a regra é a sobriedade: sem ambiente gráfico, sem versões intermediárias, sem distribuições de atualização contínua, sem derivadas pequenas. E com registro por escrito da versão e do fim de manutenção, para que o servidor não se torne o próximo caso de sistema esquecido.

### Computador antigo

Para máquinas modestas, valem as orientações da Aula 4: confirmar se o processador é de 64 bits; preferir edições com ambiente gráfico leve de distribuições consolidadas; medir a memória disponível em modo *live* antes de decidir; considerar a troca do disco mecânico por unidade de estado sólido; e alinhar a expectativa do usuário quanto ao navegador. O tipo adequado é uma versão LTS com ambiente Xfce ou LXQt.

### Laboratório escolar

Em um laboratório usado por muitas turmas, os critérios são uniformidade, robustez diante do uso por muitas pessoas, facilidade de reinstalar uma máquina rapidamente, programas educacionais disponíveis no repositório e manutenção viável por uma equipe pequena, muitas vezes formada por um professor e alguns alunos. O tipo adequado é uma versão LTS com ambiente leve o bastante para a máquina mais fraca do conjunto, instalada de forma idêntica em todas. Distribuições educacionais específicas podem ser consideradas, desde que passem pelo critério do ciclo de vida.

O quadro a seguir consolida os perfis.

::: quadro titulo=Perfis típicos e tipo de distribuição indicado
| Perfil | Critérios dominantes | Tipo indicado | O que evitar |
|---|---|---|---|
| Iniciante doméstico | Facilidade, documentação | LTS de desktop popular | Distribuições para avançados |
| Estudante de TI | Estabilidade e aprendizado | LTS no dia a dia e máquinas virtuais | Trocar a principal a todo momento |
| Escritório | Uniformidade, compatibilidade | LTS idêntica em todas as estações | Ignorar programas obrigatórios |
| Servidor pequeno | Ciclo longo, sistema mínimo | Debian estável ou Server LTS | Versões intermediárias |
| Computador antigo | Baixo consumo | LTS com Xfce ou LXQt | Prometer desempenho de máquina nova |
:::

::: exemplo Um cenário que não cabe nos perfis
Uma pequena produtora de vídeo de Recife quer migrar duas estações de edição. O programa de edição que a equipe usa tem versão para Linux, mas o fabricante declara suporte apenas a determinadas distribuições e versões, e as estações têm placas de vídeo que dependem de *driver* proprietário.

Nenhum dos perfis acima descreve o caso, e é aqui que o método mostra seu valor. As exigências eliminatórias — distribuições homologadas pelo fabricante do programa e disponibilidade do *driver* — reduzem a lista a duas candidatas antes de qualquer matriz. Entre as duas, os critérios com maior peso passam a ser a facilidade de manter o *driver* de vídeo atualizado e a experiência da equipe. O teste em uma das estações, com um projeto real, decide. Quando o cenário foge do comum, volte às seis etapas.
:::

## Como testar antes de decidir

### Três formas de experimentar

Uma das grandes vantagens do Linux em relação a sistemas proprietários é a possibilidade de experimentar sem compromisso. Há três formas principais, cujos procedimentos detalhados você executará no Módulo 3.

O **modo *live*** inicia a distribuição a partir de um pendrive, carregando o sistema na memória, sem alterar o disco do computador. É a melhor forma de verificar a compatibilidade do hardware, porque o sistema roda diretamente na máquina real: se o Wi-Fi, o som, o vídeo e a impressora funcionam no modo *live*, funcionarão depois de instalar. A limitação é que o sistema fica mais lento do que ficaria instalado e, em regra, nada do que você faz é guardado ao desligar.

A **máquina virtual** é um computador simulado por um programa, dentro do sistema que você já usa. Nela é possível instalar uma distribuição por completo, usá-la por dias, guardar o estado, desfazer alterações e apagar tudo sem consequência para o computador real [@virtualbox_manual]. É a melhor forma de conhecer o instalador, o gerenciador de pacotes e o dia a dia de uma distribuição. A limitação é que o hardware visto pelo sistema convidado é o simulado, e não o real; a máquina virtual não informa se a sua placa de rede sem fio será reconhecida, e o desempenho gráfico é inferior. [@!portnoy2016] descreve a virtualização justamente como meio de executar vários sistemas isolados sobre o mesmo equipamento, o que a torna ideal para laboratório.

A terceira forma é a **instalação em um equipamento secundário**: um computador antigo, um disco externo, uma placa como o Raspberry Pi. Dá a experiência completa, com hardware real, e exige ter o equipamento.

A figura a seguir compara as duas formas mais usadas.

::: figura tipo=comparativo | titulo=Modo live e máquina virtual como formas de teste
Modo live | Roda no hardware real; Não altera o disco; Testa vídeo, som, rede e impressora; Mais lento e sem guardar alterações
Máquina virtual | Roda dentro do sistema atual; Permite instalar e usar por dias; Testa instalador e pacotes; Não testa o hardware real
:::

As duas se complementam. A sequência recomendada para uma escolha cuidadosa é: máquina virtual para conhecer a distribuição com calma; modo *live* para confirmar o hardware; instalação definitiva depois.

### Um roteiro de teste

Testar não é "dar uma olhada". Um teste útil reproduz as tarefas reais do usuário e registra o resultado. Prepare uma lista antes de iniciar e aplique a mesma lista a todas as candidatas, para que a comparação seja justa. Um roteiro básico:

1. **Inicialização**: o sistema inicia sem erros? Em quanto tempo?
2. **Vídeo**: a resolução da tela está correta? Um vídeo em tela cheia é reproduzido sem travar?
3. **Rede**: a rede cabeada e a rede sem fio são reconhecidas e conectam?
4. **Som e câmera**: alto-falantes, fone, microfone e câmera funcionam em uma chamada de teste?
5. **Periféricos**: impressora, leitor de cartões, monitor externo e outros dispositivos do usuário são reconhecidos?
6. **Energia**: em notebooks, o sistema suspende ao fechar a tampa e retorna ao abrir? O brilho e as teclas de função respondem?
7. **Idioma e teclado**: o português do Brasil e o teclado correto estão disponíveis e funcionam, inclusive acentos e cedilha?
8. **Programas**: os programas indispensáveis estão no repositório? Abrem os arquivos de trabalho do usuário sem desfigurá-los?
9. **Conforto**: o usuário final encontra o que procura sem ajuda? Peça que ele mesmo faça três tarefas habituais e observe.
10. **Memória**: quanto resta de memória disponível com os programas habituais abertos?

Anote "sim", "não" ou "com ressalva" em cada item. Um "não" em item essencial pode eliminar a candidata; ressalvas viram tarefas de pós-instalação.

::: saiba O teste com o usuário final
O item mais negligenciado do roteiro é o nono. Técnicos tendem a testar sozinhos e a concluir que "está tudo funcionando". Sentar o usuário real diante do sistema por dez minutos, sem orientá-lo, revela dificuldades que nenhum teste técnico mostra: o ícone que ele não encontra, o nome de programa que não reconhece, o atalho que não funciona como ele espera. Essas observações orientam tanto a escolha quanto a configuração e o treinamento posteriores.
:::

## Distro hopping e seus custos

### O que é e por que acontece

***Distro hopping*** é a expressão usada para o hábito de trocar de distribuição com frequência: instalar uma, usar por dias ou semanas, formatar, instalar outra, e assim sucessivamente. É um comportamento muito comum entre iniciantes entusiasmados, e tem causas compreensíveis. A oferta é enorme e gratuita. Sempre há um vídeo anunciando que determinada distribuição é mais rápida, mais bonita ou mais moderna. E, diante de uma dificuldade, é tentador acreditar que o problema está na distribuição e que a próxima não o terá.

Experimentar várias distribuições não é, em si, um problema; é parte saudável do aprendizado, e este módulo inteiro convida você a conhecê-las. O problema é fazê-lo no computador principal, de forma repetida, como substituto do estudo.

### Os custos

Cada troca tem custos que raramente são contabilizados.

- **Tempo**: fazer cópia de segurança, instalar, atualizar, reinstalar programas, reconfigurar impressora, contas e preferências consome horas a cada ciclo.
- **Risco para os dados**: cada formatação é uma oportunidade de perder arquivos por uma cópia incompleta ou por escolher a partição errada.
- **Aprendizado superficial**: quem troca antes de enfrentar as dificuldades conhece a tela de instalação de dez distribuições e não domina nenhuma. Os problemas que levaram à troca — uma permissão negada, um pacote que não instala, uma rede que não conecta — são, quase sempre, questões de conceito que reaparecerão na distribuição seguinte.
- **Falta de continuidade**: configurações, scripts e anotações feitos em um sistema se perdem ou precisam ser adaptados no outro.
- **Desgaste**: a sensação de nunca ter um sistema "pronto" desanima e pode levar ao abandono.

A figura a seguir mostra o ciclo em que muitos iniciantes ficam presos.

::: figura tipo=ciclo | titulo=O ciclo do distro hopping
Instala: nova distribuição, grande expectativa
Explora: novidade e personalização
Tropeça: surge uma dificuldade real
Culpa: atribui o problema à distribuição
Pesquisa: procura outra distribuição
Formata: perde configurações e recomeça
:::

O ponto de ruptura do ciclo é a terceira etapa. Ao tropeçar, em vez de procurar outra distribuição, procure entender o problema: leia a mensagem de erro, consulte a documentação, pergunte à comunidade. É nesse momento que o aprendizado acontece.

### Como experimentar sem pagar esse preço

A solução não é reprimir a curiosidade, e sim canalizá-la. Mantenha no computador principal uma distribuição estável, escolhida com método, e assuma o compromisso de permanecer nela por um período definido — seis meses é um bom prazo para quem está estudando. Para experimentar, use máquinas virtuais ou pendrives em modo *live*. Guarde seus arquivos pessoais de forma que não dependam do sistema: em uma partição separada, em disco externo ou em serviço de sincronização, de modo que uma eventual reinstalação não os atinja; o Módulo 3 mostrará como planejar isso no particionamento.

E estabeleça para si um critério de troca: só mudar a distribuição principal quando houver um motivo que você consiga escrever em uma frase objetiva — "meu hardware novo não é reconhecido pelo kernel desta versão", "o programa de que preciso para o trabalho só tem pacote para outra família", "a versão que uso chegou ao fim da manutenção". "Vi um vídeo" não é motivo.

::: exemplo Seis meses depois
Dois colegas de curso, Davi e Érica, começaram a usar Linux na mesma semana. Davi trocou de distribuição nove vezes em seis meses; conhece o instalador de todas e tem opinião sobre o papel de parede de cada uma. Quando o Wi-Fi falhou em uma delas, instalou outra; quando um programa não abriu, instalou outra.

Érica escolheu uma versão LTS e ficou nela. Quando o Wi-Fi falhou, passou uma tarde lendo a documentação, descobriu que precisava de um *firmware*, aprendeu o que é *firmware* e como instalá-lo. Quando um programa não abriu, executou-o pelo terminal, leu a mensagem de erro, descobriu que faltava uma biblioteca e instalou. Para matar a curiosidade, criou três máquinas virtuais com distribuições de outras famílias e anotou as diferenças em um caderno.

Ao fim do semestre, é Érica quem os colegas procuram quando algo não funciona. A diferença entre os dois não está no talento, e sim no modo de reagir à dificuldade.
:::

## Onde baixar com segurança

### O site oficial e nada mais

Escolhida a distribuição, resta obtê-la, e este é um ponto em que a pressa cria riscos reais. A imagem de instalação é o sistema operacional inteiro: quem controla esse arquivo controla tudo o que for instalado a partir dele. Uma imagem adulterada pode conter programas espiões desde o primeiro minuto de uso, sem que nenhum antivírus posterior perceba.

A regra é simples: **baixe a imagem exclusivamente a partir do site oficial do projeto**. Chegue ao site digitando o endereço que consta na documentação do projeto ou em material confiável, e não clicando no primeiro resultado de um buscador, que pode ser um anúncio ou um site de imitação. Sites que "reúnem downloads", encurtadores de endereço, arquivos compartilhados por desconhecidos e pendrives de origem incerta não são fontes aceitáveis. A Cartilha de Segurança para Internet recomenda, de modo geral, obter programas apenas de fontes confiáveis e desconfiar de arquivos recebidos por outros meios [@certbr]; para o sistema operacional, a recomendação vale em dobro.

Os projetos distribuem as imagens por meio de **espelhos** (*mirrors*): servidores de universidades, provedores e empresas que mantêm cópias dos arquivos para acelerar o download. Usar um espelho indicado na página oficial é seguro e normal — muitas vezes o site oficial escolhe automaticamente um espelho próximo, e há espelhos em instituições brasileiras. Vários projetos oferecem também o download por *torrent*, com o arquivo de referência publicado no site oficial; é um meio legítimo e costuma ser rápido.

### Verificação de integridade e de autenticidade

Como o arquivo pode vir de um espelho, e como downloads grandes podem se corromper no caminho, os projetos publicam meios de conferir se o arquivo recebido é exatamente o que eles produziram [@debian_install @ubuntu_docs]. São dois níveis de verificação.

A verificação de **integridade** usa uma soma de verificação (*checksum*): um programa calcula, a partir do conteúdo do arquivo, uma sequência de letras e números que funciona como impressão digital. Qualquer alteração no arquivo, por menor que seja, produz uma sequência diferente. O projeto publica a sequência correta de cada imagem; você calcula a do arquivo que baixou e compara. Na linha de comando, o programa `sha256sum`, do conjunto de utilitários básicos do sistema, faz o cálculo e a comparação [@coreutils_manual]:

```
$ sha256sum -c SHA256SUMS --ignore-missing
debian-13.2.0-amd64-netinst.iso: OK
```

Neste exemplo, o arquivo `SHA256SUMS`, baixado da mesma página que a imagem, contém as sequências corretas. A opção `-c` manda conferir os arquivos listados, e `--ignore-missing` evita avisos sobre imagens que você não baixou. A resposta `OK` indica que o arquivo está íntegro; qualquer outra resposta significa que ele deve ser descartado e baixado novamente.

A verificação de **autenticidade** vai um passo além: confirma, por meio de assinatura digital, que o arquivo com as somas de verificação foi realmente publicado pelo projeto, e não trocado por alguém que tenha invadido o espelho. O conceito de assinatura digital e o passo a passo das duas verificações, no Linux e no Windows, estão no Módulo 3. Por ora, registre o princípio: baixar do site oficial e conferir a integridade são duas etapas, e uma não dispensa a outra.

A figura a seguir resume o procedimento em uma sessão de terminal.

::: figura tipo=terminal | titulo=Conferindo a integridade de uma imagem baixada
maria@notebook:~/Downloads$ ls
debian-13.2.0-amd64-netinst.iso  SHA256SUMS
maria@notebook:~/Downloads$ sha256sum -c SHA256SUMS --ignore-missing
debian-13.2.0-amd64-netinst.iso: OK
:::

::: atencao
Desconfie de imagens "modificadas", "otimizadas" ou "já ativadas" oferecidas em vídeos e fóruns, mesmo quando levam o nome de uma distribuição conhecida. Nada precisa ser ativado em uma distribuição livre, e uma imagem alterada por terceiros não tem nenhuma das garantias do projeto original. Se quiser um sistema personalizado, instale a imagem oficial e personalize você mesmo.
:::

### Qual arquivo escolher na página de download

Um último cuidado, que retoma a Aula 1. Na página de download, confira três coisas antes de clicar: a **versão** — prefira a de suporte de longo prazo vigente, e não uma versão antiga nem uma de desenvolvimento; a **arquitetura** — amd64 para a quase totalidade dos computadores, arm64 apenas para equipamentos com processador ARM; e a **edição** — desktop ou servidor, com o ambiente gráfico desejado. Uma parte considerável dos pedidos de ajuda de iniciantes em fóruns decorre de ter baixado o arquivo errado: a edição de servidor, sem interface gráfica, quando se queria a de desktop; ou a imagem para ARM em um computador comum.

### Registrar a decisão

Fechamos a aula voltando à sexta etapa do método. Feita a escolha e baixada a imagem, registre em um documento simples: o cenário; as candidatas consideradas; a matriz; o resultado dos testes; a distribuição, a edição e a versão escolhidas; o endereço de onde a imagem foi baixada e a data; a data de fim de manutenção; e a data em que a escolha deve ser revista — por exemplo, seis meses antes do fim da manutenção. Para o seu computador pessoal, meia página basta. Para um cliente, esse documento é parte da entrega e demonstra profissionalismo. [@!hertzog2022] observam que a administração de sistemas se apoia em documentação tanto quanto em comandos; a escolha da distribuição é a primeira página dessa documentação.

## Atividades de aprendizagem

### Atividade prática

**Objetivo**: aplicar o método completo de escolha a um cenário real — o seu — e produzir o documento de decisão que orientará a instalação no Módulo 3. Tempo estimado: 1 hora e 30 minutos. Use as fichas e os catálogos que você montou nas Aulas 1, 2 e 4.

1. **Cenário.** Escreva um parágrafo descrevendo o computador em que você pretende instalar o Linux durante o curso: processador e arquitetura, memória, tipo de disco, idade aproximada. Descreva também o uso pretendido, sua experiência atual e com que ajuda pode contar. Se ainda não souber os dados do hardware, anote o que conseguir verificar nas configurações do sistema atual.
2. **Exigências eliminatórias.** Liste os programas e dispositivos de que você não pode abrir mão. Para cada programa, verifique no site do fabricante se há versão para Linux e em que formato, ou se há alternativa. Para cada dispositivo importante, como impressora, pesquise no site do fabricante se há suporte.
3. **Candidatas.** Selecione três distribuições que passem pelas exigências. Pelo menos duas devem ser de suporte de longo prazo.
4. **Critérios e pesos.** Escolha de quatro a seis critérios e distribua dez pontos de peso entre eles. Escreva uma frase justificando cada peso, antes de pensar nas notas.
5. **Notas.** Monte a matriz e atribua notas de 1 a 5, com uma justificativa curta para cada nota, citando a página oficial consultada quando for o caso.
6. **Cálculo.** Calcule os pontos ponderados e os totais. Confira as contas.
7. **Sensibilidade.** Altere os pesos imaginando outro usuário — por exemplo, um familiar com menos experiência — e recalcule. Registre se a ordem das candidatas mudou.
8. **Plano de teste.** Com base no roteiro de dez itens desta aula, escreva a sua lista de teste, adaptada aos seus dispositivos e programas. Você a executará no Módulo 3, em modo *live*.
9. **Download.** Localize, no site oficial da candidata mais bem colocada, a página de download. Anote o nome exato do arquivo que você deverá baixar, identificando versão, arquitetura e edição, e o local onde o projeto publica as somas de verificação. Não é necessário baixar agora.
10. **Decisão provisória.** Redija a conclusão em cinco linhas: qual distribuição lidera, por quê, o que o teste precisa confirmar e qual é a data de fim de manutenção da versão.

Critério de autoavaliação: outra pessoa, lendo apenas o seu documento, deve conseguir entender por que você chegou àquela escolha e apontar com qual peso ou nota discorda.

### Exercícios de fixação

**Questão 1.** Por que a pergunta "qual é a melhor distribuição Linux?" não tem resposta única? Reformule-a de modo que possa ser respondida.

**Questão 2.** No método apresentado, as exigências eliminatórias devem ser tratadas:
a) como critérios de maior peso dentro da matriz.
b) depois do teste em modo *live*.
c) antes da matriz, excluindo as candidatas que não as atendem.
d) apenas quando houver empate entre candidatas.
e) como critérios de desempate, com peso 1.

**Questão 3.** Em uma matriz com pesos, a candidata A obteve as notas 5, 3 e 4, e a candidata B obteve 4, 5 e 3, nos critérios de pesos 5, 3 e 2, respectivamente. Calcule os totais e indique a mais bem colocada.

**Questão 4.** Explique por que os pesos devem ser definidos antes das notas e o que é uma análise de sensibilidade.

**Questão 5.** Compare o modo *live* e a máquina virtual como formas de teste: o que cada um permite verificar e qual é a limitação de cada um?

**Questão 6.** Sobre a obtenção da imagem de instalação, assinale a alternativa correta.
a) Qualquer site que ofereça o arquivo com o nome correto é fonte confiável.
b) Espelhos indicados na página oficial do projeto são fontes legítimas, e a integridade do arquivo deve ser conferida.
c) A soma de verificação é dispensável quando o download é feito por conexão rápida.
d) Imagens "otimizadas" por terceiros são preferíveis às oficiais.
e) A verificação de integridade só existe para distribuições corporativas.

**Questão 7.** O que é *distro hopping*? Cite três custos desse hábito e uma forma de experimentar distribuições sem incorrer neles.

**Questão 8.** Para cada perfil, indique o tipo de distribuição adequado e um erro a evitar: (a) servidor de arquivos de uma pequena empresa; (b) laboratório escolar com máquinas modestas.

### Pesquisa complementar orientada

1. Nas páginas oficiais de download do Debian e do Ubuntu, localize as instruções de verificação das imagens. Produza um roteiro em tópicos, com suas palavras, descrevendo o que cada projeto publica para a conferência de integridade e de autenticidade e onde esses arquivos ficam. Você usará esse roteiro no Módulo 3.
2. Na Cartilha de Segurança para Internet, do CERT.br, localize as orientações sobre instalação de programas e sobre atualização de sistemas. Produza uma lista com cinco recomendações que se aplicam à escolha e à obtenção de uma distribuição Linux, explicando a relação de cada uma com o conteúdo desta aula.
3. No site do Linux Professional Institute, consulte os objetivos da certificação Linux Essentials. Identifique os tópicos que tratam de distribuições e de escolha de sistema operacional e produza um quadro relacionando cada tópico à aula deste módulo em que ele foi estudado.

## Resumo da aula

Nesta aula você aprendeu que escolher uma distribuição é resolver um problema de adequação, e não eleger uma campeã. O método proposto tem seis etapas: descrever o cenário, listar exigências eliminatórias, selecionar poucas candidatas, pontuá-las em uma matriz com critérios e pesos, testar as mais bem colocadas e registrar a decisão com data de revisão. Os critérios centrais são finalidade, hardware, experiência de quem usa e de quem mantém, ciclo de suporte, disponibilidade de software, comunidade e documentação em português e exigências do trabalho.

A matriz de decisão torna explícitos os julgamentos: os pesos somam um total fixo e são definidos antes das notas; diferenças pequenas entre totais indicam empate técnico, a ser resolvido pelo teste; e a análise de sensibilidade mostra como o resultado depende do cenário. Vimos perfis típicos — iniciante doméstico, estudante, escritório, servidor pequeno, computador antigo e laboratório escolar — como atalhos a confirmar. Comparamos modo *live* e máquina virtual, propusemos um roteiro de teste, discutimos os custos de trocar de distribuição repetidamente e estabelecemos as regras para baixar imagens com segurança.

Com esta aula, o módulo se encerra. Você tem agora o mapa das distribuições e um método para escolher. No Módulo 3, a escolha sai do papel: inventário de hardware, preparação da mídia, teste em modo *live*, instalação e virtualização.

Pontos-chave:

- A distribuição adequada depende de quem usa, para quê, em que máquina, por quanto tempo e com que apoio.
- Exigências eliminatórias vêm antes da matriz; não se compensa uma impossibilidade com notas altas.
- Na matriz, defina primeiro os pesos, depois as notas, e justifique ambos.
- Totais próximos significam empate; o desempate se faz testando com as tarefas reais do usuário.
- Modo *live* testa o hardware; máquina virtual testa o uso continuado; os dois se complementam.
- Trocar de distribuição a cada dificuldade custa tempo e aprendizado; experimente em máquinas virtuais e mantenha estável o sistema principal.
- Baixe imagens apenas do site oficial ou de espelhos por ele indicados e confira a integridade.
- Registre a escolha, a versão e a data de fim de manutenção, e marque a revisão.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a empresa citadas não existem.

O escritório Almeida & Prado Contabilidade, em Londrina, tem sete estações de trabalho e um servidor de arquivos. As licenças do sistema operacional das estações são antigas, a versão instalada deixou de receber correções, e as máquinas, compradas há seis anos, não atendem aos requisitos da versão mais nova do sistema proprietário. Trocar os sete computadores não cabe no orçamento do ano. A sócia Regina Prado ouviu de um cliente que "dá para usar Linux" e chamou o técnico Fábio, que atende o escritório, para avaliar.

Fábio é entusiasta de uma distribuição de atualização contínua e, por reflexo, pensou em instalá-la. Antes de propor, porém, decidiu seguir um método. Passou uma manhã no escritório observando o trabalho e fazendo perguntas, e descreveu o cenário: sete usuárias sem formação em informática; uso intenso de navegador, planilhas, leitor de PDF e de um sistema contábil acessado pela web; emissão de documentos com certificado digital em cartão; duas impressoras multifuncionais em rede; visitas técnicas mensais; expectativa de manter as máquinas por mais quatro anos.

Na etapa de exigências eliminatórias, ele encontrou os pontos críticos. O leitor de cartão do certificado digital precisava de programa fornecido pela autoridade certificadora; no site dela, havia pacotes para duas distribuições de famílias conhecidas, em versões de longo prazo. Um programa de transmissão de declarações exigido por um órgão público tinha versão para Linux. E uma das sócias usava, uma vez por mês, um programa antigo de folha de pagamento que só existe para o sistema proprietário.

Com isso, a lista de candidatas ficou restrita às distribuições para as quais a autoridade certificadora oferecia pacote. A distribuição preferida de Fábio foi eliminada antes mesmo da matriz. Entre as duas restantes, ele definiu com Regina os pesos: uniformidade e estabilidade por quatro anos, peso 3; compatibilidade com certificado e impressoras, peso 3; facilidade para as usuárias, peso 2; facilidade de suporte por outro técnico da cidade, peso 2. As duas ficaram próximas na pontuação.

O teste desempatou. Fábio preparou pendrives e, em uma tarde, iniciou cada candidata em modo *live* em uma das estações, com uma das funcionárias, Dona Neusa, executando tarefas reais: abrir a planilha de um cliente, acessar o sistema contábil, digitalizar um documento na multifuncional, assinar um arquivo com o certificado. Em uma das candidatas, a digitalização funcionou de imediato; na outra, não. Dona Neusa também se adaptou melhor à área de trabalho de uma delas.

A proposta entregue a Regina tinha duas páginas. Recomendava a distribuição vencedora, em versão de longo prazo, com instalação idêntica em seis estações; mantinha a sétima estação, a da folha de pagamento, com o sistema atual, fora da rede de internet, até que o programa antigo fosse substituído por um serviço web já oferecido pelo mesmo fornecedor; informava a data de fim de manutenção da versão escolhida; previa uma estação-piloto por duas semanas antes da migração das demais; e listava o que seria feito em cada visita mensal. Como o escritório guarda dados pessoais e fiscais de clientes, a proposta registrava também que manter os sistemas dentro do período de manutenção faz parte das medidas de segurança esperadas de quem trata esses dados.

Questões para reflexão:

1. Em que etapa do método a distribuição preferida de Fábio foi descartada, e por quê? O que teria acontecido se ele a tivesse instalado sem seguir o método?
2. Por que a participação de Dona Neusa no teste foi importante? Que informação ela forneceu que a matriz não continha?
3. A solução adotada para a estação da folha de pagamento é aceitável? Que riscos permanecem e como poderiam ser reduzidos?
4. Qual é a função da estação-piloto prevista na proposta?
5. Reescreva os pesos como se o escritório tivesse um técnico interno em tempo integral. O resultado poderia mudar? Justifique.
