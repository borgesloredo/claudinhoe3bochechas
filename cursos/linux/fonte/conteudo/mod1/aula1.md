# O que é software livre

## Objetivos de aprendizagem

- Diferenciar *hardware* de *software* e explicar o que são código-fonte e código binário.
- Enunciar as quatro liberdades essenciais que definem um software livre e reconhecer as condições práticas para exercê-las.
- Distinguir "livre" de "gratuito", separando a questão da liberdade da questão do preço.
- Comparar software livre, código aberto, software proprietário, *freeware*, *shareware* e domínio público.
- Explicar, em linhas gerais, a ideia de *copyleft* e a função que ela cumpre.
- Identificar a presença de software livre em situações do cotidiano e desfazer mitos comuns sobre o tema.

## Introdução

Você provavelmente já usou software livre hoje, mesmo sem saber. Se abriu um site, é bem possível que a página tenha sido entregue por um servidor rodando Linux. Se pegou o celular e ele usa Android, o núcleo do sistema que controla o aparelho é o mesmo núcleo que você vai estudar neste curso. Se votou em uma eleição brasileira recente, digitou os números em um equipamento cujo sistema operacional é construído sobre Linux. O software livre está por toda parte, mas costuma trabalhar em silêncio, e por isso muita gente imagina que ele seja coisa de especialista ou de quem "não pode pagar por um programa de verdade".

Esta primeira aula serve para arrumar as ideias antes de tocar no teclado. Ao longo do curso, você vai instalar um sistema, usar o terminal, administrar usuários e instalar programas. Tudo isso fica mais fácil, e faz muito mais sentido, quando você entende o que diferencia o Linux dos sistemas com que talvez esteja acostumado. Essa diferença não é, em primeiro lugar, técnica. Ela é uma diferença de regras: quem pode usar o programa, quem pode ver como ele funciona, quem pode consertá-lo e quem pode passá-lo adiante.

Vamos começar pelo começo, sem supor conhecimento prévio: o que é um programa de computador, o que é o tal do código-fonte e por que ter ou não ter acesso a ele muda tanta coisa. Depois, vamos conhecer a definição de software livre, formulada pela *Free Software Foundation* (FSF), e compará-la com outros termos que você vai encontrar pelo caminho, como código aberto, software proprietário e *freeware*. Por fim, vamos desmontar alguns mitos e fazer um passeio pelos lugares em que o software livre aparece no dia a dia.

Uma observação sobre o modo de estudar: nesta aula você ainda não precisa ter o Linux instalado. Os trechos de terminal que aparecem servem para ilustrar ideias; a instalação será feita com calma no Módulo 3. O que você precisa agora é de atenção aos conceitos, porque eles serão usados em todas as aulas seguintes.

## Programa, código-fonte e código binário

### Hardware e software

Todo computador é formado por duas partes que dependem uma da outra. O *hardware* é a parte física: processador, memória, disco, tela, teclado, placa de rede. O *software* é a parte lógica: o conjunto de instruções que diz ao hardware o que fazer. Um notebook sem software é um objeto que liga e não faz nada de útil. Um software sem hardware é apenas um texto guardado em algum lugar.

Dentro do software, existe uma divisão que vai acompanhar você pelo curso inteiro. De um lado ficam os **aplicativos**, que são os programas usados diretamente pelas pessoas: navegador, editor de textos, planilha, reprodutor de vídeo. De outro fica o **sistema operacional**, o programa que administra os recursos da máquina e serve de base para todos os aplicativos. É o sistema operacional que decide qual programa usa o processador em cada instante, que organiza os arquivos no disco e que conversa com os dispositivos conectados [@tanenbaum2016]. Windows, macOS, Android e as várias distribuições Linux são exemplos de sistemas operacionais. Na próxima aula vamos detalhar essa definição e separar com cuidado três palavras que costumam ser misturadas: *kernel*, sistema operacional e distribuição.

### O que é código-fonte

Programas são escritos por pessoas. Quem programa escreve um texto, em uma linguagem de programação, descrevendo passo a passo o que o computador deve fazer. Esse texto é o **código-fonte**. Ele é feito para ser lido e modificado por seres humanos: tem palavras, nomes escolhidos pelo programador, comentários explicando as decisões tomadas.

Veja um exemplo mínimo, escrito na linguagem C, a mesma em que boa parte do Linux é escrita. Ele apenas mostra uma frase na tela:

```
#include <stdio.h>

int main(void)
{
    /* mostra uma saudacao na tela */
    printf("Ola, mundo livre!\n");
    return 0;
}
```

Mesmo sem saber programar, você consegue adivinhar o que esse texto faz. Há uma palavra parecida com "imprimir" (`printf`), há uma frase entre aspas e há um comentário, entre `/*` e `*/`, que explica a intenção. Se você quisesse trocar a frase por "Bom dia, Brasil!", saberia exatamente onde mexer. Essa é a característica central do código-fonte: ele é a forma do programa que permite **entender** e **alterar**.

### O que é código binário

O processador do computador não entende C nem nenhuma outra linguagem de programação. Ele só executa instruções muito simples, representadas por números. Para que o programa funcione, o código-fonte precisa ser traduzido para essa forma numérica. O resultado da tradução é o **código binário**, também chamado de código de máquina, executável ou simplesmente binário. O programa que faz a tradução chama-se **compilador**, e o ato de traduzir chama-se compilar.

A figura a seguir mostra o que acontece quando a usuária `maria` compila o pequeno programa do exemplo e depois tenta olhar o resultado. Não se preocupe com os comandos em si; eles serão explicados nos Módulos 5 e 6. Repare apenas na diferença entre os dois arquivos.

::: figura tipo=terminal | titulo=Do código-fonte ao binário: compilando um programa mínimo
$ ls
ola.c
$ gcc ola.c -o ola
$ ls
ola  ola.c
$ ./ola
Ola, mundo livre!
$ file ola.c
ola.c: C source, ASCII text
$ file ola
ola: ELF 64-bit LSB pie executable, x86-64, dynamically linked
$ head -c 64 ola | od -An -tx1 | head -n 2
 7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00
 03 00 3e 00 01 00 00 00 60 10 00 00 00 00 00 00
:::

O arquivo `ola.c` é o código-fonte: um texto que qualquer pessoa abre e lê. O comando `gcc` é o compilador do Projeto GNU; ele leu o texto e produziu o arquivo `ola`, que é o binário. Quando `maria` executa `./ola`, a frase aparece na tela. O comando `file` confirma a natureza de cada arquivo: um é texto, o outro é um executável. As duas últimas linhas mostram o começo do binário em notação hexadecimal: uma sequência de números que não diz nada a um leitor humano.

É possível descobrir o que um binário faz olhando apenas para esses números? Em teoria, sim, com ferramentas e técnicas de engenharia reversa. Na prática, para um programa de verdade, com milhões de instruções, isso é trabalhoso, lento e incompleto. Os nomes escolhidos pelo programador e os comentários desaparecem na compilação. Alterar o comportamento de um programa tendo apenas o binário é como tentar mudar o sabor de um bolo pronto: você pode até pôr uma cobertura, mas não consegue tirar o açúcar da massa.

::: saiba A analogia da receita
Uma comparação clássica ajuda a fixar a diferença. O código-fonte é como a receita de um bolo: lista os ingredientes e o modo de preparo. O binário é o bolo pronto. Quem recebe só o bolo pode comê-lo, mas não sabe ao certo o que há dentro, não consegue adaptá-lo para alguém com alergia a leite e não consegue fazer outro igual. Quem recebe a receita pode conferir os ingredientes, trocar o que quiser, dobrar a quantidade e ensinar a vizinha. Toda a discussão sobre software livre gira em torno de uma pergunta simples: você recebe só o bolo ou recebe também a receita, com permissão para usá-la?
:::

### Programas compilados e programas interpretados

Nem todo programa passa por um compilador antes de ser distribuído. Em linguagens como Python, PHP, JavaScript e na linguagem do *shell* (que você vai aprender no Módulo 8), o texto escrito pelo programador é lido e executado, linha a linha, por outro programa chamado **interpretador**. Nesse caso, o arquivo que você recebe já é o próprio código-fonte.

Isso significa que todo programa interpretado é livre? Não. Ver o código não é o mesmo que ter permissão para modificá-lo e redistribuí-lo. Como veremos adiante, o que torna um software livre é o conjunto de permissões que o autor concede, e não apenas a possibilidade técnica de ler o texto. Essa confusão é um dos erros mais comuns de quem está começando, e vale guardar desde já: **acesso ao código é condição necessária, mas não suficiente**.

::: atencao
Baixar um programa "com o código junto" não autoriza ninguém a copiá-lo, alterá-lo ou vendê-lo. No Brasil, o programa de computador é protegido por lei da mesma forma que uma obra intelectual, e o que você pode ou não fazer com ele depende da licença concedida pelo titular dos direitos [@brasil1998a]. A Aula 4 deste módulo trata desse assunto em detalhe. Por enquanto, guarde a regra prática: sem licença que permita, não se presume permissão.
:::

## As quatro liberdades essenciais

### A definição da Free Software Foundation

A expressão **software livre** tem uma definição precisa, mantida pela *Free Software Foundation*, organização fundada por Richard Stallman, cuja história veremos na próxima aula. Segundo essa definição, um programa é software livre quando os usuários têm quatro liberdades essenciais [@fsf_freesw]:

- **Liberdade 0**: executar o programa como quiser, para qualquer finalidade.
- **Liberdade 1**: estudar como o programa funciona e adaptá-lo às suas necessidades. O acesso ao código-fonte é pré-requisito.
- **Liberdade 2**: redistribuir cópias, de modo que você possa ajudar outras pessoas.
- **Liberdade 3**: distribuir cópias de suas versões modificadas, dando a toda a comunidade a chance de se beneficiar das suas mudanças. O acesso ao código-fonte também é pré-requisito aqui.

Um programa é livre se oferece **as quatro** ao mesmo tempo. Se faltar uma, não é software livre, por melhor ou mais barato que seja. A figura a seguir resume cada liberdade com uma palavra-chave.

::: figura tipo=comparativo | titulo=As quatro liberdades essenciais do software livre | fonte=@fsf_freesw
Liberdade 0 Usar | Executar o programa; Para qualquer finalidade; Em quantas máquinas quiser; Sem pedir autorização
Liberdade 1 Estudar | Ler o código-fonte; Entender o funcionamento; Adaptar para si; Corrigir falhas
Liberdade 2 Compartilhar | Copiar o programa; Entregar a outras pessoas; De graça ou cobrando; Sem avisar o autor
Liberdade 3 Melhorar | Publicar versões modificadas; Devolver melhorias; Beneficiar a comunidade; Com o código-fonte
:::

::: saiba Por que a contagem começa no zero?
Programadores costumam contar a partir do zero, e a lista original tinha apenas três liberdades, numeradas de 1 a 3. Mais tarde, percebeu-se que a liberdade de executar o programa, por ser a mais básica de todas, precisava estar escrita de forma explícita e vir antes das outras. Em vez de renumerar tudo, ela foi acrescentada como liberdade 0. O detalhe virou uma espécie de marca registrada da definição.
:::

### Liberdade 0: usar para qualquer finalidade

A primeira liberdade parece óbvia, mas não é. Muitos programas vêm com restrições de uso escritas na licença: "apenas para uso doméstico", "proibido o uso comercial", "válido para um único computador", "somente para fins educacionais", "não pode ser usado em tal país". Um software livre não pode impor nenhuma dessas restrições. Quem recebe uma cópia pode usá-la em casa, na empresa, na escola, na prefeitura, em um computador ou em mil, sem comunicar nada a ninguém.

Repare que a liberdade é de quem **usa**, e não de quem escreveu. O autor não pode dizer "meu programa é livre, mas não quero que seja usado por bancos" ou "livre, exceto para concorrentes". Isso incomoda algumas pessoas, e é justamente o ponto: uma liberdade que depende da simpatia do autor pela sua finalidade não é liberdade, é favor.

### Liberdade 1: estudar e adaptar

A segunda liberdade é a de abrir o capô. Ter o código-fonte permite verificar o que o programa realmente faz: para onde ele manda seus dados, como guarda suas senhas, por que trava naquele arquivo específico. Permite também adaptá-lo: traduzir para o português, mudar um relatório, corrigir um erro que o autor original nunca teve tempo de resolver.

"Mas eu não sei programar. De que me serve essa liberdade?" Essa é a objeção mais frequente, e a resposta é importante. Você também não sabe consertar o motor de um carro e, ainda assim, se beneficia do fato de qualquer oficina poder abri-lo. Se o capô fosse soldado e só a fábrica pudesse mexer, você pagaria o preço que ela quisesse e esperaria o prazo que ela determinasse. Com o software é igual: a liberdade 1 garante que você, sua empresa ou a prefeitura da sua cidade possam contratar **qualquer** profissional para estudar e adaptar o programa, e não apenas o fornecedor original. Além disso, mesmo quem nunca vai ler uma linha de código se beneficia do fato de milhares de outras pessoas poderem ler.

A definição faz uma exigência prática: o código-fonte deve ser fornecido na forma preferida para fazer modificações. Entregar um código propositalmente embaralhado, ilegível, não cumpre o requisito.

### Liberdade 2: redistribuir cópias

A terceira liberdade é a de compartilhar. Se um programa livre resolveu seu problema, você pode copiá-lo para o computador da sua colega, publicá-lo em um site, gravá-lo em um *pendrive* e distribuí-lo na escola. Pode fazer isso gratuitamente ou cobrando pelo serviço. Não precisa pedir autorização nem avisar que fez.

Com software que não é livre, o gesto de passar uma cópia para um amigo costuma ser proibido pela licença e, portanto, uma violação de direitos autorais. O software livre transforma esse gesto de solidariedade em algo expressamente permitido. Essa preocupação com a cooperação entre as pessoas é um dos temas centrais dos ensaios de [@!stallman2015], que insiste em que impedir alguém de ajudar o vizinho é um problema ético, e não apenas técnico.

### Liberdade 3: distribuir versões modificadas

A quarta liberdade junta as duas anteriores: você pode publicar a sua versão melhorada. É ela que faz o software livre evoluir de forma coletiva. Alguém corrige um erro, outra pessoa traduz a interface, uma universidade acrescenta uma função para pesquisa, uma empresa adapta o programa para um novo equipamento. Quando essas mudanças voltam a circular, todos ganham.

A liberdade 3 é uma permissão, não uma obrigação geral. Você pode modificar um programa livre e usar a modificação só para si ou só dentro da sua empresa, sem publicar nada. O que as regras de cada licença tratam é da situação em que você **distribui** o programa modificado a terceiros. Esse detalhe será decisivo quando estudarmos a GPL na Aula 4.

::: exemplo As quatro liberdades em uma papelaria
Imagine a papelaria fictícia de dona Lúcia, em Feira de Santana, na Bahia. Ela usa um programa livre de controle de estoque.

- **Liberdade 0**: ela instala o programa no computador do caixa, no do depósito e no notebook de casa, sem comprar três licenças e sem cadastrar nada.
- **Liberdade 1**: o programa não tem o campo "fornecedor local", de que ela precisa. O sobrinho, estudante de informática, abre o código-fonte, entende como o cadastro funciona e acrescenta o campo.
- **Liberdade 2**: a amiga que tem uma loja de material de construção gosta do sistema. Dona Lúcia entrega uma cópia a ela em um *pendrive*.
- **Liberdade 3**: o sobrinho publica a versão com o campo novo na página do projeto. Os mantenedores aprovam a mudança e, na versão seguinte, outras lojas do país recebem a melhoria.

Nenhuma dessas quatro ações exigiu pedir permissão, pagar taxa adicional ou assinar contrato. Com um programa não livre, pelo menos três delas seriam proibidas.
:::

### O que a definição não exige

Tão importante quanto saber o que a definição exige é saber o que ela **não** exige. Software livre não precisa ser gratuito. Não precisa ser feito por voluntários. Não proíbe o uso comercial; ao contrário, garante-o. Não obriga ninguém a publicar as modificações que faz para uso próprio. Não significa "sem dono": o autor continua sendo o titular dos direitos autorais e é justamente por ser titular que pode conceder as liberdades por meio de uma licença.

Também é útil saber que a definição aceita certas regras sobre **como** distribuir, desde que elas não anulem as liberdades. Exigir que os créditos dos autores sejam mantidos, por exemplo, é aceitável. Exigir que as versões modificadas continuem livres também é aceitável; é o que veremos adiante com o nome de *copyleft*.

## Livre não é sinônimo de gratuito

### Uma ambiguidade herdada do inglês

Em inglês, a palavra *free* tem dois sentidos: "livre" e "grátis". A expressão *free software* nasceu com o primeiro sentido, mas muita gente a lê com o segundo. Para desfazer a confusão, a FSF repete uma frase que ficou famosa: deve-se pensar em liberdade de expressão, e não em cerveja grátis [@fsf_freesw]. Em português temos a sorte de contar com duas palavras diferentes. Por isso dizemos **software livre**, e não "software grátis".

A distinção importa porque preço e liberdade são dimensões independentes. Existem quatro combinações possíveis, e todas ocorrem na prática, como mostra o quadro a seguir.

::: quadro titulo=Preço e liberdade são dimensões independentes
| Situação | É livre? | É gratuito? | Como acontece |
|---|---|---|---|
| Livre e gratuito | Sim | Sim | Programa livre baixado do site do projeto |
| Livre e pago | Sim | Não | Empresa cobra para entregar, instalar ou dar suporte |
| Não livre e gratuito | Não | Sim | *Freeware*: usa-se sem pagar, mas sem acesso ao código |
| Não livre e pago | Não | Não | Programa proprietário vendido por licença ou assinatura |
:::

### É permitido vender software livre

Pode parecer contraditório, mas vender software livre é perfeitamente legítimo. A definição diz, de forma expressa, que a liberdade de redistribuir cópias vale tanto para a distribuição gratuita quanto para a cobrada. O que não se pode fazer é vender **retirando as liberdades** de quem compra. Quem paga por uma cópia de um programa livre recebe as mesmas quatro liberdades, inclusive a de redistribuir.

Na prática, como quem compra pode repassar o programa, cobrar caro pela cópia em si não se sustenta por muito tempo. As empresas que vivem de software livre costumam cobrar por outra coisa: suporte técnico, garantia de correções, treinamento, instalação, adaptação sob medida, hospedagem. Os modelos de negócio serão estudados na Aula 5.

### Gratuito, mas não livre

O caminho inverso é ainda mais comum. Muitos programas e serviços são oferecidos sem cobrança e não são livres: o leitor de PDF que veio no computador, o aplicativo de mensagens do celular, o antivírus em versão "básica", os jogos "grátis para jogar". Você não paga em dinheiro, mas também não pode estudar o funcionamento, não pode adaptar, muitas vezes não pode redistribuir e precisa aceitar condições de uso definidas unilateralmente pelo fornecedor.

::: atencao
"De graça" não significa "sem custo". Programas gratuitos e fechados podem ser sustentados por publicidade, pela coleta de dados de uso ou pela venda de recursos adicionais. Nada disso é necessariamente ilegal ou ruim, mas é um modelo diferente do software livre. Antes de instalar, leia os termos de uso e pergunte-se: como este produto se sustenta, e o que eu entrego em troca?
:::

::: exemplo Três programas, três situações
Considere três programas que alguém pode ter no mesmo computador.

1. O **LibreOffice**, pacote de escritório. É livre e gratuito: pode ser baixado, instalado em quantas máquinas a pessoa quiser, estudado, modificado e redistribuído.
2. Um **leitor de PDF gratuito e fechado**. É gratuito, mas não é livre: a licença permite o uso, mas não dá acesso ao código nem permite modificar ou redistribuir versões alteradas.
3. Uma **distribuição Linux empresarial vendida por assinatura**. O software que a compõe é, em sua maior parte, livre; o que a empresa cobra é o suporte, as atualizações certificadas e a garantia de atendimento.

O primeiro e o terceiro são software livre, embora um seja gratuito e o outro envolva pagamento. O segundo custa zero e não é livre. O preço, sozinho, não diz nada sobre a liberdade.
:::

## Livre, aberto, proprietário e outras categorias

### Software proprietário

Chama-se **software proprietário**, ou privativo, aquele cujo uso, estudo, modificação ou redistribuição é restringido pelo titular dos direitos. Em geral, ele é entregue apenas em forma binária e acompanhado de um contrato, o chamado contrato de licença de usuário final, que lista o que o usuário pode e não pode fazer. A palavra "proprietário" não quer dizer que o programa tem dono (todo programa protegido por direito autoral tem um titular, inclusive o software livre). Quer dizer que o titular reserva para si o controle sobre o programa. Alguns autores preferem "privativo", justamente porque o programa priva o usuário de liberdades.

Software proprietário pode ser excelente do ponto de vista técnico. A crítica do movimento do software livre não é à qualidade, e sim à relação de dependência que se cria: o usuário não controla a ferramenta de que depende.

### Código aberto

Em 1998, um grupo de pessoas ligadas à comunidade de software livre criou a *Open Source Initiative* (OSI) e passou a promover a expressão **código aberto** (*open source*). A intenção era apresentar o mesmo tipo de software ao mundo empresarial com um vocabulário que evitasse a ambiguidade de *free* e que destacasse vantagens práticas: qualidade, confiabilidade, velocidade de desenvolvimento, redução de custos [@raymond2001 @weber2004].

A OSI mantém a Definição de Código Aberto, um conjunto de dez critérios que uma licença deve atender para ser considerada aberta. Entre eles estão a livre redistribuição, a disponibilidade do código-fonte, a permissão para obras derivadas, a não discriminação contra pessoas ou grupos e a não discriminação contra áreas de atuação [@osi_osd]. Se você comparar esses critérios com as quatro liberdades, verá que eles chegam, por caminhos diferentes, quase ao mesmo lugar.

### Software livre e código aberto são a mesma coisa?

Do ponto de vista prático, quase sempre sim: a esmagadora maioria dos programas que são software livre também é de código aberto, e vice-versa. As licenças mais usadas são aceitas pelas duas organizações. Existem poucas exceções, em geral licenças pouco comuns que uma entidade aceita e a outra rejeita.

A diferença está na **ênfase**. Para o movimento do software livre, a questão central é ética e social: os usuários merecem controlar os programas que usam, e negar isso é uma injustiça. Para o movimento do código aberto, a questão central é metodológica e prática: abrir o código produz software melhor. Quem defende a primeira visão diz que um programa proprietário é um problema social, ainda que funcione bem. Quem defende a segunda diz que ele é, quando muito, uma solução inferior [@stallman2015].

No dia a dia, você vai encontrar as duas expressões usadas como equivalentes, além de siglas que tentam abraçar ambas: **FOSS** (*free and open source software*) e **FLOSS** (*free/libre and open source software*). Nesta apostila, usaremos principalmente "software livre", que é a expressão consagrada no Brasil, e recorreremos a "código aberto" quando o contexto pedir.

::: atencao
Cuidado com a expressão "código disponível" (*source available*). Alguns fornecedores publicam o código-fonte de seus produtos, mas com licenças que proíbem o uso comercial, a redistribuição ou a oferta do programa como serviço. Nesses casos, você pode **ler** o código, mas não tem as quatro liberdades. Não é software livre nem código aberto, embora a propaganda às vezes sugira o contrário. O critério é sempre a licença, nunca o anúncio.
:::

### Freeware, shareware e versões de demonstração

**Freeware** é o programa proprietário distribuído gratuitamente. Você pode usá-lo sem pagar, mas não recebe o código-fonte e normalmente não pode modificá-lo. O nome engana, porque contém *free*, mas aqui o sentido é apenas o de preço.

**Shareware** é o programa proprietário distribuído para experimentação. Pode-se copiar e testar, mas a licença pede pagamento para o uso continuado, ou limita o tempo de uso, ou bloqueia funções até que se compre a versão completa. Variações desse modelo aparecem com outros nomes: versão de avaliação (*trial*), versão de demonstração (*demo*) e o modelo *freemium*, em que o básico é gratuito e os recursos avançados são pagos.

Nenhum desses é software livre. Todos têm em comum o fato de o fornecedor manter o controle completo sobre o código.

### Domínio público

Uma obra em **domínio público** é aquela sobre a qual não incidem mais direitos patrimoniais de autor, de modo que qualquer pessoa pode usá-la sem pedir licença. É comum ouvir "esse programa é de domínio público" como sinônimo de "é gratuito" ou "está na internet". Isso está errado. Estar disponível para baixar não coloca nada em domínio público, e a legislação de cada país define como e quando uma obra chega a essa condição.

Um programa em domínio público, se vier acompanhado do código-fonte, oferece as quatro liberdades. Mas há uma diferença importante em relação ao software livre com *copyleft*, que veremos na próxima seção: nada impede que alguém pegue um programa em domínio público, modifique-o e distribua o resultado como software proprietário.

### Quadro comparativo

O quadro a seguir reúne as categorias estudadas. Use-o como referência sempre que encontrar um programa novo e quiser saber onde ele se encaixa.

::: quadro titulo=Categorias de software quanto às permissões concedidas ao usuário | fonte=@fsf_licencas
| Categoria | Código-fonte | Modificar | Redistribuir | Custo usual |
|---|---|---|---|---|
| Software livre | Disponível | Permitido | Permitido | Gratuito ou pago |
| Código aberto | Disponível | Permitido | Permitido | Gratuito ou pago |
| Proprietário | Em geral fechado | Proibido | Proibido | Pago |
| *Freeware* | Fechado | Proibido | Às vezes | Gratuito |
| *Shareware* | Fechado | Proibido | Para teste | Pago após teste |
:::

## Copyleft: a liberdade que se mantém

### O problema que o copyleft resolve

Imagine que você escreve um programa e decide torná-lo livre. Publica o código com uma licença que permite tudo: usar, estudar, copiar, modificar. Uma empresa baixa o seu programa, acrescenta algumas funções e passa a vender a versão dela **fechada**, sem código-fonte. Os clientes dessa empresa usam um programa que nasceu livre e chegou a eles sem nenhuma das liberdades. O seu trabalho serviu de base para um produto proprietário.

Para alguns autores, isso não é problema: eles querem que o código seja aproveitado da forma mais ampla possível, inclusive em produtos fechados. Para outros, é exatamente o que se quer evitar. Foi para esses que se criou o **copyleft**.

### Como funciona, em linhas gerais

O *copyleft* é uma técnica jurídica que usa o próprio direito autoral para garantir que o programa e todas as suas versões modificadas permaneçam livres. A licença diz, em resumo: "você pode usar, estudar, copiar e modificar este programa; mas, se distribuir o programa ou uma versão modificada dele, deve fazê-lo sob esta mesma licença, entregando também o código-fonte". Quem recebe a liberdade fica obrigado a repassá-la [@stallman_projeto].

O nome é um trocadilho. *Copyright* é o termo em inglês para direito autoral, e *right*, além de "direito", significa "direita". *Copyleft* inverte o sinal: usa o mesmo mecanismo legal, mas para garantir liberdades em vez de restringi-las. A figura a seguir mostra o efeito ao longo de uma cadeia de distribuição.

::: figura tipo=fluxo | titulo=Efeito do copyleft ao longo de uma cadeia de distribuição
Autora original: publica o programa com licença livre do tipo copyleft
Empresa A: baixa, modifica e distribui a versão dela aos clientes
Obrigação: a versão da empresa A sai sob a mesma licença, com código-fonte
Cliente B: recebe as quatro liberdades e pode também modificar e distribuir
Resultado: todas as versões em circulação continuam livres
:::

### Licenças com e sem copyleft

Nem todo software livre usa *copyleft*. As licenças livres costumam ser separadas em dois grandes grupos. As **licenças recíprocas**, ou com *copyleft*, exigem que as versões redistribuídas mantenham as mesmas liberdades; a mais conhecida é a GNU GPL, usada pelo *kernel* Linux. As **licenças permissivas**, sem *copyleft*, permitem quase tudo, inclusive incorporar o código a produtos proprietários; exemplos são as licenças MIT, BSD e Apache.

As duas famílias produzem software livre. A diferença está no que acontece **depois**, com as versões derivadas. A Aula 4 é dedicada inteiramente a esse assunto: lá você vai aprender a ler uma licença, a identificar as obrigações de cada tipo e a evitar os erros de cumprimento mais comuns. Por ora, basta fixar a ideia geral: *copyleft* é o mecanismo pelo qual a liberdade acompanha o programa aonde quer que ele vá.

::: saiba O copyleft e o crescimento do Linux
O *kernel* Linux é distribuído sob uma licença com *copyleft*. Isso significa que os fabricantes que o adaptam e distribuem em seus produtos, de roteadores a celulares, devem oferecer o código-fonte do *kernel* modificado. Vários estudiosos do fenômeno apontam essa regra como um dos fatores que mantiveram o projeto unido, pois ela desestimula que cada empresa siga com uma versão fechada só sua e incentiva a devolução das melhorias ao projeto comum [@weber2004].
:::

## Mitos comuns sobre o software livre

Quem começa a estudar Linux costuma trazer na bagagem algumas ideias ouvidas de terceiros. Parte delas já foi verdade há muitos anos; parte nunca foi. Vamos examinar as mais frequentes, uma a uma, com a mesma pergunta em mente: o que a definição realmente diz?

### "Software livre é software grátis"

Já vimos que preço e liberdade são coisas separadas. Vale acrescentar um argumento prático: quando uma escola ou empresa decide adotar software livre pensando apenas em "não pagar licença", costuma se frustrar, porque implantar qualquer sistema tem custos de instalação, migração de dados, treinamento e manutenção. O ganho real do software livre está no controle e na independência, e a economia é consequência possível, não garantia. A Aula 3 mostra como fazer essa conta de forma honesta.

### "Se o código é aberto, qualquer um pode invadir"

Esse mito parte da ideia de que esconder o funcionamento de um sistema o torna seguro. Em segurança da informação, essa aposta tem nome, segurança por obscuridade, e é considerada frágil: um sistema bem projetado deve continuar seguro mesmo que seu funcionamento seja conhecido, dependendo apenas do sigilo das chaves e das senhas. Código fechado também tem falhas, e elas também são descobertas, só que por um grupo menor de pessoas e sem que os usuários possam verificar a correção.

Código aberto não é garantia automática de segurança. Falhas graves já passaram anos despercebidas em projetos livres muito usados. O que a abertura oferece é a **possibilidade** de auditoria independente: pesquisadores, empresas, universidades e governos podem examinar o código, e as correções podem ser conferidas por qualquer interessado. A Aula 3 volta a esse ponto com mais cuidado.

### "Software livre não tem dono nem responsável"

Todo software livre tem autores, e os autores são titulares de direitos autorais. As liberdades são concedidas por eles, por meio da licença. Além disso, os projetos relevantes têm estrutura: mantenedores que decidem o que entra no código, equipes de segurança, fundações que cuidam da parte jurídica e financeira, empresas que empregam desenvolvedores em tempo integral. O Projeto Debian, por exemplo, tem um documento público em que assume compromissos formais com seus usuários e com a comunidade [@debian_contrato].

Quanto à responsabilidade por defeitos, é verdade que as licenças livres costumam declarar que o programa é fornecido sem garantias. As licenças de software proprietário de uso geral fazem declarações muito parecidas. Quem precisa de garantia contratual, com prazos de atendimento, contrata suporte, e isso existe tanto no mundo proprietário quanto no livre.

### "É coisa de amador, feita por voluntários nas horas vagas"

Há muito trabalho voluntário em software livre, e ele é valioso. Mas os grandes projetos são, hoje, desenvolvidos majoritariamente por profissionais pagos por empresas que dependem deles. O *kernel* Linux recebe contribuições de desenvolvedores empregados por fabricantes de processadores, de equipamentos de rede, de celulares e por provedores de serviços na internet, entre outros, e seu desenvolvimento é coordenado de forma pública [@kernel_org]. O motivo é econômico: para essas empresas, sai mais barato colaborar em uma base comum do que cada uma manter um sistema próprio.

### "Linux é só para programadores e só funciona em tela preta"

Esse mito tem raízes históricas. Nos primeiros anos, instalar e configurar um sistema GNU/Linux exigia conhecimento técnico considerável. Hoje, as distribuições voltadas ao usuário comum têm instalador gráfico, ambiente de trabalho com janelas e menus, central de aplicativos e configuração por cliques. Você vai conhecer esses ambientes no Módulo 4.

O terminal, a famosa "tela preta", continua existindo e é uma ferramenta poderosa, razão pela qual dedicaremos módulos inteiros a ele. Mas é uma opção a mais, e não uma imposição. Uma pessoa pode navegar na internet, editar documentos, assistir a vídeos e imprimir em um computador com Linux sem nunca abrir um terminal.

### "Não posso usar software livre na empresa" ou "sou obrigado a abrir tudo o que fizer"

A liberdade 0 garante o uso para qualquer finalidade, inclusive comercial. Uma empresa pode usar Linux nos seus servidores, LibreOffice no escritório e um banco de dados livre no sistema de vendas sem publicar uma linha sequer do seu próprio código. As obrigações das licenças com *copyleft* dizem respeito a quem **distribui** o software livre ou versões modificadas dele, e não a quem simplesmente o utiliza. Os detalhes, com as situações que exigem cuidado, estão na Aula 4.

### "Não existem programas para Linux" e "ninguém usa"

Existem dezenas de milhares de programas livres disponíveis nos repositórios das distribuições, cobrindo de edição de texto a edição de vídeo, de programação a contabilidade. É verdade que **alguns programas específicos**, muito usados em certas profissões, e parte dos jogos comerciais não têm versão para Linux; essa é uma limitação real, que discutiremos sem enfeites na Aula 3. Quanto a "ninguém usa", a próxima seção mostra que a afirmação só parece verdadeira quando se olha apenas para o computador de mesa.

O quadro a seguir resume os mitos examinados e o que de fato ocorre em cada caso.

::: quadro titulo=Mitos e fatos sobre o software livre
| Mito | O que de fato ocorre |
|---|---|
| É sempre grátis | Pode ser gratuito ou pago; o critério é a liberdade |
| Código aberto é inseguro | A abertura permite auditoria independente |
| Não tem dono | Tem autores, licença e, muitas vezes, fundações |
| É feito só por amadores | Grandes projetos têm profissionais contratados |
| Só funciona em tela preta | Há ambientes gráficos completos |
| Não pode ser usado em empresa | O uso comercial é garantido pela liberdade 0 |
:::

## Onde o software livre está no dia a dia

### Na internet e nos centros de dados

Quando você acessa um site, seu navegador conversa com um programa chamado servidor *web*, que roda em um computador mantido por quem publica o site. Os servidores *web* mais usados no mundo, como o Apache HTTP Server e o Nginx, são software livre, e é muito comum que rodem sobre Linux. O mesmo vale para boa parte da infraestrutura invisível da rede: servidores de nomes, de correio eletrônico, bancos de dados, sistemas de armazenamento.

A computação em nuvem, que nada mais é do que o aluguel de capacidade de processamento em grandes centros de dados, foi construída em larga medida sobre Linux e sobre ferramentas livres de virtualização e de contêineres. Não vamos citar percentuais, porque eles variam conforme a fonte e o método de medição, mas o quadro geral é consenso entre os manuais de administração de sistemas: nos servidores, o Linux é a plataforma predominante [@nemeth2018].

### No bolso: Android

O sistema Android, presente na maioria dos celulares vendidos no Brasil, usa o *kernel* Linux como núcleo. Sobre ele, há uma base de código aberto mantida publicamente e, na maior parte dos aparelhos vendidos, uma camada de aplicativos e serviços proprietários do fabricante e de outras empresas. Ou seja: o celular Android típico não é um sistema inteiramente livre, mas tem software livre em seu alicerce. Esse caso mostra bem como as categorias que estudamos convivem no mesmo produto.

### Em equipamentos que não parecem computadores

Roteadores de internet doméstica, *smart TVs*, receptores de TV, câmeras de segurança, centrais multimídia de automóveis, leitores de livros digitais, impressoras, relógios inteligentes: muitos desses aparelhos são pequenos computadores com um sistema embarcado, e é frequente que esse sistema seja baseado em Linux. Fabricantes o escolhem porque podem adaptá-lo livremente ao seu hardware, sem pagar licença por unidade vendida e sem depender de um único fornecedor. Terminais de autoatendimento e equipamentos de ponto de venda também podem usar sistemas embarcados desse tipo.

Se você tiver curiosidade, procure no menu de configurações da sua TV ou do seu roteador uma opção chamada "licenças de código aberto" ou "informações legais". É comum encontrar ali uma longa lista de programas livres usados pelo fabricante, exibida justamente porque as licenças exigem esse aviso.

### Na urna eletrônica brasileira

Um exemplo bem próximo de nós: desde as eleições de 2008, as urnas eletrônicas brasileiras utilizam um sistema operacional baseado em Linux, desenvolvido e adaptado pela própria Justiça Eleitoral [@m1_tse2019]. A escolha permitiu que o tribunal tivesse controle sobre todo o sistema, em vez de depender de sistemas operacionais de terceiros. É um caso em que a liberdade 1, a de estudar e adaptar, foi exercida por um órgão público em benefício de um serviço usado por dezenas de milhões de pessoas.

### Na ciência e na supercomputação

Os supercomputadores, máquinas usadas para previsão do tempo, simulações de engenharia, pesquisas em saúde e outras tarefas de cálculo intensivo, utilizam sistemas da família Linux. A razão é a mesma dos fabricantes de aparelhos: quem constrói uma máquina única precisa de um sistema que possa ser ajustado em cada detalhe, e só é possível ajustar o que se pode abrir. Nas universidades e institutos de pesquisa, linguagens e ferramentas livres de análise de dados tornaram-se padrão de trabalho, o que facilita reproduzir e conferir resultados.

### No seu computador, mesmo que ele não use Linux

Software livre não é exclusividade do Linux. Vários programas livres muito conhecidos têm versões para Windows e macOS: o navegador Firefox, o pacote de escritório LibreOffice, o reprodutor de mídia VLC, o editor de imagens GIMP, o compactador 7-Zip, o editor de áudio Audacity. Se você usa algum deles, já é usuário de software livre. Experimentar esses programas no sistema que você já tem é, aliás, uma ótima maneira de preparar uma futura migração: quando chegar ao Linux, os aplicativos serão velhos conhecidos.

A figura a seguir organiza esses exemplos em camadas, das mais visíveis para as menos visíveis ao usuário comum.

::: figura tipo=camadas | titulo=Presença do software livre, do mais visível ao menos visível
Aplicativos no computador pessoal: Firefox, LibreOffice, VLC, GIMP
Sistemas de desktop: distribuições Linux em casas, escolas e escritórios
Dispositivos móveis: kernel Linux na base do Android
Equipamentos embarcados: roteadores, TVs, câmeras, terminais
Servidores e nuvem: sites, bancos de dados, correio eletrônico
Supercomputação e pesquisa: simulações e análise de dados
:::

::: exemplo Um dia comum, visto por dentro
Acompanhe a manhã de Rafael, técnico em enfermagem em Manaus (personagem fictício). Ele acorda com o despertador do celular Android, cujo núcleo é o *kernel* Linux. Liga a TV, cujo sistema interno é um Linux embarcado, e a TV se conecta ao roteador, que também roda um sistema desse tipo. No ônibus, abre um aplicativo de mensagens; as mensagens passam por servidores em centros de dados, onde o Linux é a plataforma usual. No hospital, consulta um sistema acessado pelo navegador; do outro lado, um servidor *web* livre entrega as páginas. No intervalo, lê as notícias em um portal hospedado em infraestrutura de nuvem.

Rafael nunca "instalou o Linux" e, se perguntarem, dirá que não usa. No entanto, em poucas horas, dependeu de software livre em pelo menos cinco pontos. É por isso que conhecer Linux deixou de ser um interesse de nicho e passou a ser uma habilidade básica para quem trabalha com tecnologia.
:::

## Como verificar se um programa é livre

Depois de tanta teoria, uma pergunta prática: diante de um programa qualquer, como saber em que categoria ele está? O caminho é sempre o mesmo e não depende de opinião.

1. **Procure a licença.** Todo programa sério informa sob qual licença é distribuído. No site oficial, procure seções chamadas "Licença", "Sobre" ou "Legal". Dentro do programa, veja o menu "Ajuda" e a opção "Sobre". No código-fonte, procure arquivos chamados `LICENSE`, `COPYING` ou `COPYRIGHT`.
2. **Identifique o nome exato da licença.** Não basta "é aberto" ou "é grátis". Anote o nome e a versão: GNU GPL versão 3, licença MIT, Apache 2.0, e assim por diante.
3. **Consulte as listas oficiais.** A FSF mantém uma lista comentada de licenças, indicando quais são livres e quais não são [@fsf_licencas]. A OSI mantém a lista das licenças que aprovou segundo a sua definição.
4. **Confirme se o código-fonte está de fato disponível.** Deve haver um endereço público de onde baixá-lo, ou ele deve acompanhar o programa.

Nas distribuições Linux, parte desse trabalho já vem feita. O Debian, por exemplo, separa em áreas distintas do seu repositório os programas que atendem às suas diretrizes de software livre e os que não atendem, e registra a licença de cada pacote instalado em um arquivo de texto dentro do diretório `/usr/share/doc`. Quando você tiver seu sistema instalado, poderá conferir a licença de qualquer programa com um comando simples, como neste exemplo com o interpretador de comandos Bash:

```
$ head -n 12 /usr/share/doc/bash/copyright
```

O comando `head` mostra as primeiras linhas de um arquivo; aqui, as doze primeiras do arquivo `copyright` do pacote `bash`, onde aparecem os titulares dos direitos e a licença aplicada. Você vai aprender a usar `head` no Módulo 5 e a entender a organização dos repositórios no Módulo 7. O que importa agora é a ideia: em um sistema livre, a licença de cada componente é uma informação pública e fácil de consultar.

::: exemplo Classificando um programa passo a passo
Suponha que você queira classificar o reprodutor de mídia VLC.

1. No site oficial do projeto, a página de informações legais indica que o programa é distribuído sob a licença GNU GPL, e que parte das bibliotecas usa a GNU LGPL.
2. Você anota: "GNU GPL, versão 2 ou posterior".
3. Na lista de licenças da FSF, a GNU GPL aparece como licença de software livre com *copyleft*.
4. O site oferece o código-fonte para baixar.

Conclusão: o VLC é software livre, com *copyleft*, e também é gratuito. Agora compare com um aplicativo de mensagens popular instalado no celular: a loja de aplicativos informa "gratuito", os termos de uso proíbem modificar e fazer engenharia reversa, e o código-fonte do aplicativo não é publicado. Conclusão: *freeware*, isto é, proprietário e gratuito.
:::

Esse hábito de "ler o rótulo" antes de adotar um programa é uma das atitudes profissionais mais úteis que você pode levar deste curso. Ele evita problemas legais, ajuda a prever custos e revela, logo de saída, o grau de controle que você terá sobre a ferramenta.

## Atividades de aprendizagem

### Atividade prática

**Inventário de software: o que há no meu computador e no meu celular?**

Nesta atividade você vai aplicar o roteiro de verificação a programas que já usa. Reserve cerca de uma hora e meia. Você precisará de um computador ou celular com acesso à internet e de um editor de textos ou caderno para registrar os resultados. Não é necessário ter Linux instalado.

1. Abra um documento novo e monte um quadro com seis colunas: nome do programa, para que eu uso, licença (nome exato), tem código-fonte disponível?, é gratuito?, categoria.
2. Liste dez programas ou aplicativos que você usa com frequência. Inclua obrigatoriamente: o sistema operacional do seu computador, o sistema do seu celular, o navegador que você mais usa, um programa de escritório (editor de textos ou planilha), um aplicativo de mensagens e um reprodutor de música ou vídeo. Complete com outros quatro de sua escolha.
3. Para cada item, localize a licença. Comece pelo próprio programa: menu "Ajuda", opção "Sobre", ou, no celular, "Configurações", "Sobre o telefone", "Informações legais". Se não encontrar, vá ao site oficial do desenvolvedor e procure as seções "Licença", "Termos de uso" ou "Legal". Anote o nome exato da licença ou, se for um contrato próprio do fornecedor, escreva "contrato de licença do fornecedor".
4. Verifique se existe código-fonte público. No site oficial, procure por "código-fonte", "*source code*" ou "repositório". Registre "sim", "não" ou "parcial" (quando apenas uma parte do produto é aberta).
5. Para as licenças que tiverem nome próprio (GPL, MPL, MIT, Apache etc.), consulte a página "Várias licenças e comentários sobre elas", no site do Projeto GNU, e confira se a licença consta como livre.
6. Preencha a coluna "categoria" usando as definições desta aula: software livre, proprietário pago, *freeware*, *shareware* ou "misto" (produto que combina partes livres e partes proprietárias). Para cada classificação, escreva uma frase de justificativa.
7. No seu celular ou na sua TV, localize a tela de "licenças de código aberto" ou "licenças de terceiros". Anote o nome de três programas livres citados ali e as respectivas licenças.
8. Para dois programas proprietários da sua lista, pesquise se existe um equivalente livre com versão para o sistema que você usa hoje. Registre o nome do equivalente e a licença dele.
9. Escolha um desses equivalentes livres, instale-o a partir do site oficial do projeto e use-o por alguns minutos em uma tarefa real, como abrir um documento que você já tem.
10. Escreva um parágrafo de conclusão, de oito a dez linhas, respondendo: que proporção da sua lista é software livre? Algum resultado surpreendeu você? Em qual dos programas proprietários você mais sentiria falta das liberdades 1 e 2, e por quê?

Guarde o documento. Ele será retomado na Aula 3, quando discutirmos como avaliar uma migração, e no Módulo 4, quando estudarmos os aplicativos equivalentes.

### Exercícios de fixação

**Questão 1.** Sobre código-fonte e código binário, assinale a alternativa correta.
a) O código binário é a forma do programa preferida para fazer modificações.
b) O código-fonte é o texto escrito em linguagem de programação, legível por pessoas, a partir do qual se gera o executável.
c) Código-fonte e código binário são dois nomes para o mesmo arquivo.
d) Programas interpretados não possuem código-fonte.
e) O compilador transforma o código binário em código-fonte para que o processador o execute.

**Questão 2.** Um programa é distribuído gratuitamente, com o código-fonte, mas a licença proíbe o uso por empresas. Esse programa é software livre? Justifique indicando qual liberdade está em jogo.

**Questão 3.** Relacione cada situação à liberdade essencial correspondente (0, 1, 2 ou 3): I) copiar o programa para o computador de um colega; II) instalar o programa em todos os computadores de uma escola; III) publicar uma versão traduzida para o português; IV) ler o código para descobrir como as senhas são armazenadas.

**Questão 4.** Assinale a alternativa que descreve corretamente um *freeware*.
a) Programa livre que pode ser vendido.
b) Programa em domínio público, sem autor conhecido.
c) Programa proprietário distribuído sem cobrança, em geral sem acesso ao código-fonte.
d) Programa de código aberto aprovado pela OSI.
e) Programa livre com *copyleft*.

**Questão 5.** Explique, com suas palavras, por que é permitido vender software livre e por que, ainda assim, as empresas do setor costumam cobrar por serviços, e não pela cópia.

**Questão 6.** Qual é a principal diferença de ênfase entre o movimento do software livre e o movimento do código aberto?

**Questão 7.** O que o *copyleft* exige de quem redistribui um programa modificado? O que aconteceria, em uma situação semelhante, com um programa em domínio público?

**Questão 8.** Um colega afirma: "Nunca usei Linux nem software livre na vida". Com base no que você estudou, apresente três argumentos que mostram que essa afirmação provavelmente está errada.

### Pesquisa complementar orientada

1. Acesse a página "O que é o software livre?", no site do Projeto GNU (gnu.org), em português. Leia a seção que explica as quatro liberdades e a seção que trata da diferença entre livre e gratuito. Produza um resumo de até quinze linhas, com suas palavras, destacando um ponto da definição que não foi abordado nesta aula.
2. Acesse o site da *Open Source Initiative* (opensource.org) e localize a Definição de Código Aberto. Liste os dez critérios e, ao lado de cada um, indique a qual das quatro liberdades ele mais se aproxima. Aponte um critério que não tenha correspondência direta.
3. No site do Tribunal Superior Eleitoral (tse.jus.br), pesquise as páginas que explicam o funcionamento da urna eletrônica e o sistema operacional utilizado. Escreva um texto de dez linhas explicando, para um leigo, que sistema é esse e que vantagem o tribunal aponta em utilizá-lo.

## Resumo da aula

Nesta aula, construímos o vocabulário básico do curso. Vimos que todo programa existe em duas formas: o código-fonte, texto legível que permite entender e modificar, e o código binário, forma numérica que o processador executa. Ter apenas o binário permite usar o programa, mas não permite conferir o que ele faz nem adaptá-lo.

A partir daí, conhecemos a definição de software livre da *Free Software Foundation*: é livre o programa que garante a seus usuários as quatro liberdades essenciais de usar, estudar, compartilhar e melhorar. Vimos que essa definição trata de liberdade, e não de preço, e que o software livre pode ser vendido, enquanto muito software gratuito não é livre. Comparamos o software livre com o código aberto, que chega a resultados práticos quase idênticos partindo de uma ênfase diferente, e com as categorias proprietárias: software proprietário pago, *freeware* e *shareware*.

Estudamos ainda a ideia geral do *copyleft*, mecanismo que usa o direito autoral para manter livres as versões derivadas de um programa, e desfizemos mitos frequentes sobre segurança, autoria, profissionalismo e uso comercial. Por fim, percorremos os lugares em que o software livre está presente, da infraestrutura da internet ao celular, da urna eletrônica aos aplicativos que rodam em qualquer sistema.

Pontos-chave:

- Código-fonte é a "receita" do programa; binário é o "bolo pronto".
- Software livre é o que garante as liberdades 0 (usar), 1 (estudar e adaptar), 2 (redistribuir) e 3 (distribuir versões modificadas).
- As liberdades 1 e 3 dependem de acesso ao código-fonte.
- Livre não significa gratuito; gratuito não significa livre.
- Software livre e código aberto designam, na prática, quase o mesmo conjunto de programas, com ênfases diferentes.
- *Freeware* e *shareware* são software proprietário.
- *Copyleft* obriga que as versões redistribuídas continuem livres.
- Para saber se um programa é livre, lê-se a licença, e não a propaganda.

## Estudo de caso

Caso fictício elaborado para fins didáticos. As pessoas e a instituição citadas não existem.

**A sala de informática da Escola Municipal Professora Odete Lima**

A Escola Municipal Professora Odete Lima, em uma cidade de porte médio do interior de Minas Gerais, tem uma sala de informática com dezoito computadores, usados por turmas do sexto ao nono ano. As máquinas foram recebidas em duas remessas, com cinco anos de diferença entre elas, e nenhuma é nova. Quem cuida da sala é o professor Anselmo, de Matemática, que assumiu a função por gostar de tecnologia.

No início do ano letivo, Anselmo recebeu três notícias. A primeira: o pacote de escritório instalado nas máquinas mais novas era uma versão de avaliação e passou a exibir um aviso de que as funções de edição seriam bloqueadas. A segunda: em seis computadores havia um editor de imagens instalado, anos antes, por um ex-monitor, a partir de um "ativador" baixado da internet; ninguém sabia dizer se existia licença. A terceira: a secretaria de educação informou que não havia verba para compra de programas naquele ano, mas que a escola receberia a visita de uma equipe de auditoria patrimonial e de conformidade.

A coordenadora pedagógica, Jussara, sugeriu o caminho que lhe pareceu óbvio: "Procure na internet as versões grátis e instale. Se é grátis, não tem problema". A professora de Artes, Denise, lembrou que os alunos tinham aprendido a usar o editor de imagens e que seria uma pena perder isso. Um pai de aluno, que trabalha com manutenção de computadores, ofereceu-se para "resolver tudo em uma tarde" com cópias dos programas que usa na loja.

Anselmo resolveu, antes de decidir, fazer um levantamento. Listou todos os programas instalados nas dezoito máquinas e, para cada um, procurou a licença. Encontrou quatro situações diferentes. Havia programas proprietários com licença regular, que vieram com os computadores, como o sistema operacional. Havia o pacote de escritório em versão de avaliação, que é um *shareware*: o uso depois do prazo dependia de compra. Havia vários programas gratuitos e fechados, baixados por diferentes pessoas ao longo dos anos, alguns com termos de uso que restringiam a gratuidade ao "uso pessoal e não comercial", sem deixar claro se uma escola pública se enquadrava. E havia o editor de imagens sem licença, cuja situação era simplesmente irregular.

Em seguida, ele procurou alternativas. Descobriu que existia um pacote de escritório livre, com editor de textos, planilha e apresentações, capaz de abrir os arquivos que os professores já tinham. Descobriu também um editor de imagens livre e um programa livre de desenho vetorial, ambos com versão para o sistema instalado nas máquinas. Leu as licenças e confirmou, na lista do Projeto GNU, que eram licenças de software livre. Isso significava que ele poderia instalar os programas nos dezoito computadores, que os alunos poderiam levar cópias para casa e que a escola não dependeria de verba futura para continuar usando.

Na reunião com a direção, Anselmo apresentou o quadro e uma proposta: remover os programas irregulares e as versões de avaliação, instalar os equivalentes livres, e reservar duas aulas para que Denise e os alunos se adaptassem ao novo editor de imagens. Jussara perguntou por que não usar as "versões grátis" de sempre. Anselmo respondeu que alguns programas gratuitos tinham restrições de uso que a escola não tinha como garantir que cumpria, e que, com os programas livres, a permissão de uso para qualquer finalidade estava escrita na licença. Denise ponderou que o editor novo tinha menus diferentes e que parte do material de aula teria de ser refeito. O pai de aluno insistiu que "todo mundo faz" cópias e que ninguém fiscaliza.

A diretora pediu que a decisão fosse registrada em ata, com os prós e os contras de cada caminho.

**Questões para reflexão**

1. Classifique cada um dos quatro grupos de programas encontrados por Anselmo segundo as categorias estudadas nesta aula. Em qual deles o risco para a escola era maior, e por quê?
2. A frase de Jussara, "se é grátis, não tem problema", confunde quais conceitos? Reescreva-a de forma correta.
3. Quais das quatro liberdades são mais relevantes para a situação da escola? Dê um exemplo concreto de como cada uma seria exercida ali.
4. A preocupação da professora Denise é legítima. Que custos, além do preço de licenças, a escola terá ao trocar de programa? Como eles poderiam ser reduzidos?
5. Como você responderia ao argumento "todo mundo faz e ninguém fiscaliza", considerando que se trata de uma instituição pública de ensino?
