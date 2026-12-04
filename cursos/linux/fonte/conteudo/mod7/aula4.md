# Repositórios, dpkg e solução de problemas

## Objetivos de aprendizagem

- Avaliar os riscos de adicionar repositórios de terceiros e decidir quando eles se justificam.
- Adicionar e remover um repositório externo usando chave em `/etc/apt/keyrings` e a opção `signed-by`.
- Situar os PPAs do Ubuntu, os *backports* do Debian e o mecanismo de prioridades do APT.
- Aplicar um método de leitura de mensagens de erro para classificar e resolver falhas.
- Resolver os problemas clássicos: trava, pacotes quebrados, dependências, chaves, repositórios e falta de espaço.
- Usar o `dpkg` diretamente para instalar, remover, concluir configurações e reconfigurar pacotes.

## Introdução

Até aqui, tudo correu bem: os repositórios eram os oficiais, os comandos terminavam sem erros e as telas de confirmação mostravam o que se esperava. O dia a dia real é quase sempre assim, mas não sempre. Um dia você vai precisar de um programa que só existe no repositório do fabricante. Em outro, a luz vai cair no meio de uma atualização. Em outro ainda, o `apt update` vai devolver uma parede de avisos em vez da habitual lista de linhas "Atingido".

Esta aula trata desses dias. Ela tem duas metades. Na primeira, você aprende a ampliar as fontes de programas do seu sistema com o cuidado que essa decisão exige, porque repositórios mal escolhidos são a principal causa dos problemas tratados na segunda metade. Na segunda, você aprende a diagnosticar e a consertar: a ler a mensagem de erro, a classificá-la e a aplicar a correção menos invasiva que resolve.

Vale uma palavra sobre atitude. Diante de um erro, o iniciante costuma fazer uma de duas coisas: desistir, ou copiar a mensagem em um buscador e executar o primeiro comando que aparecer. As duas são ruins; a segunda é pior, porque comandos colados sem compreensão, com `sudo`, são capazes de transformar um problema pequeno em uma reinstalação. O que você vai praticar aqui é um terceiro caminho: parar, ler, entender em que peça da engrenagem o erro nasceu (rede, repositório, chave, dependência, trava, disco ou `dpkg`) e só então agir. Todo o mapa construído na Aula 1 foi desenhado para este momento.

Faça os experimentos desta aula em uma máquina virtual, de preferência depois de tirar um instantâneo. Alguns exercícios provocam erros de propósito, e nada ensina tanto quanto quebrar e consertar em ambiente seguro.

## Repositórios de terceiros: quando e por quê

Chamamos de **repositório de terceiros** qualquer fonte de pacotes que não seja mantida pela própria distribuição. Entram nessa categoria os repositórios de fabricantes de programas (navegadores, editores de código, ferramentas de comunicação, bancos de dados), os de projetos de software livre que querem oferecer versões mais novas do que as congeladas nas distribuições estáveis, e os repositórios pessoais, como os PPAs do Ubuntu.

Eles existem por boas razões. A distribuição estável congela versões, e há quem precise da versão mais recente de uma ferramenta. Certos programas proprietários não podem ser redistribuídos pela distribuição. E um repositório, diferentemente de um arquivo `.deb` avulso, entrega atualizações pelo mesmo `apt upgrade` que atualiza o resto do sistema.

O problema está no outro prato da balança. Lembre-se do que você aprendeu na Aula 1: os scripts de manutenção de um pacote rodam como root, e o APT instala atualizações de qualquer repositório configurado. Logo, **adicionar um repositório é dar ao seu mantenedor o poder de executar qualquer coisa na sua máquina, com privilégio máximo, a cada atualização**. A documentação do Debian resume o risco em uma recomendação conhecida entre os usuários da distribuição: não transforme o seu sistema em uma mistura de pacotes de origens incompatíveis, porque o resultado tende a quebrar nas atualizações [@hertzog2022].

Além da segurança, há o risco técnico. Um repositório externo pode oferecer versões mais novas de bibliotecas que também existem na distribuição. Como o APT prefere, em igualdade de prioridade, a versão mais alta, essas bibliotecas substituem as oficiais em silêncio, e programas da distribuição que foram testados com a versão oficial podem deixar de funcionar. Na atualização entre versões da distribuição, como você viu na Aula 3, esses pacotes "estrangeiros" são a principal fonte de conflitos.

A figura a seguir compara as origens quanto à confiança que exigem.

::: figura tipo=comparativo | titulo=Origens de pacotes para o APT e o que cada uma exige
Repositório oficial | Mantido pela distribuição; Testado em conjunto; Correções de segurança; Chave já instalada; Primeira escolha
Repositório do fabricante | Mantido por quem faz o programa; Versões mais novas; Exige adicionar chave; Confiança no fabricante; Usar quando necessário
Repositório pessoal | Mantido por um indivíduo; Sem revisão independente; Pode sumir sem aviso; Pode trocar bibliotecas; Evitar ou usar com cautela
:::

### Um roteiro de decisão

Antes de adicionar qualquer fonte, faça a si mesmo cinco perguntas, nesta ordem:

1. **O programa existe no repositório oficial?** Verifique com `apt search` e `apt policy`. Se existe e a versão atende, a questão está encerrada.
2. **A versão oficial é realmente insuficiente?** "Não é a última" não é o mesmo que "não serve". Identifique o recurso concreto que falta.
3. **Existe alternativa oficial para obter a versão nova?** No Debian, os *backports*; nas duas distribuições, os formatos universais (Snap e Flatpak), que isolam o programa do resto do sistema e serão estudados na Aula 5.
4. **Quem mantém o repositório externo?** O próprio desenvolvedor do programa, com instruções publicadas no site oficial, merece um nível de confiança; um repositório anônimo citado em um fórum merece outro.
5. **O repositório declara suporte à minha distribuição e versão?** Um repositório feito para o Ubuntu não deve ser usado no Debian, nem vice-versa, e um feito para a versão anterior pode não funcionar na atual.

::: atencao
Não adicione um repositório do Ubuntu a um sistema Debian, nem o contrário, ainda que "funcione" à primeira vista. As duas distribuições usam o mesmo formato de pacote, mas têm versões diferentes das bibliotecas de base. Misturá-las produz, cedo ou tarde, conflitos de dependência difíceis de desfazer. A mesma advertência vale para repositórios de versões diferentes da mesma distribuição.
:::

## Adicionando um repositório com segurança

Adicionar um repositório exige sempre duas coisas: a **chave pública** com a qual o APT verificará as assinaturas daquele repositório, e o **arquivo de fontes** que informa o endereço e diz qual chave vale para ele. O modo de fazer isso mudou nos últimos anos, e é importante que você reconheça o método atual e saiba por que o antigo foi abandonado, já que a internet está cheia de tutoriais desatualizados.

### Por que o apt-key foi abandonado

Durante muitos anos, as instruções de instalação de programas de terceiros começavam com uma linha parecida com `wget ... | sudo apt-key add -`. O comando `apt-key` acrescentava a chave baixada a um chaveiro global do APT (o arquivo `/etc/apt/trusted.gpg` ou o diretório `/etc/apt/trusted.gpg.d/`).

O defeito de projeto estava na palavra "global". Uma chave colocada ali era aceita para verificar **qualquer** repositório configurado na máquina, e não apenas aquele ao qual pertencia. Na prática, o dono de um repositório de terceiros, ou alguém que roubasse a chave dele, poderia assinar pacotes com nomes de pacotes oficiais, e o APT os aceitaria como autênticos [@debian_secureapt]. A confiança dada para um programa virava, sem que o usuário percebesse, confiança para substituir o sistema inteiro.

Por isso o `apt-key` foi declarado obsoleto e passou a exibir avisos a cada uso; segundo a documentação do Debian, o comando não está mais presente no Debian 13 [@debian_secureapt]. O método que o substitui é guardar cada chave em um arquivo separado e **amarrar cada repositório à sua chave** com a opção `signed-by`. Assim, a chave do fabricante X só é aceita para o repositório do fabricante X.

Regra prática para o seu dia a dia: se um tutorial mandar usar `apt-key`, ele está desatualizado. Procure a instrução atual no site oficial do programa.

### Onde guardar as chaves

A convenção atual distingue dois diretórios. Em `/usr/share/keyrings/` ficam as chaves instaladas por pacotes, como as da própria distribuição. Em `/etc/apt/keyrings/` ficam as chaves que o administrador adiciona à mão [@m7_debian_sourceslist]. A figura a seguir mostra como ficam os arquivos depois de adicionado um repositório externo.

::: figura tipo=arvore | titulo=Arquivos envolvidos em um repositório de terceiros
etc
  apt
    keyrings
      exemplo.gpg  # chave pública do repositório
    sources.list.d
      debian.sources  # repositórios oficiais
      exemplo.sources  # repositório externo, com Signed-By
usr
  share
    keyrings
      debian-archive-keyring.gpg  # chaves da distribuição
:::

### Passo a passo com um repositório fictício

Para praticar o procedimento sem depender de um fabricante real, usaremos um repositório imaginário, de um editor de diagramas chamado "Traço", publicado no endereço fictício `repo.exemplo.org`. Os nomes e os endereços são inventados e não funcionarão na sua máquina; o que interessa é a sequência, idêntica à que os sites oficiais de programas reais descrevem. A figura a seguir resume as etapas.

::: figura tipo=fluxo | titulo=Etapas para adicionar um repositório de terceiros
Confirmar a fonte: ler as instruções no site oficial do programa
Baixar a chave: obter a chave pública por HTTPS
Conferir a chave: comparar a impressão digital com a publicada
Guardar a chave: gravar em /etc/apt/keyrings
Criar o arquivo de fontes: indicar endereço, suíte e Signed-By
Atualizar os índices: executar apt update e ler a saída
Instalar: pedir o programa pelo nome com apt install
:::

**Primeiro passo: baixar e conferir a chave.** Baixe o arquivo da chave para o seu diretório pessoal, sem `sudo`, e examine-o antes de instalá-lo:

```
$ cd ~/Downloads
$ wget https://repo.exemplo.org/chave-traco.asc
$ gpg --show-keys chave-traco.asc
pub   rsa4096 2024-03-11 [SC] [expira: 2028-03-10]
      7A1C 93F0 55D2 08BE 4C6A  11E9 2B40 D7F3 A9C8 E651
uid           Projeto Traco (chave de assinatura do repositorio)
```

A sequência de quarenta caracteres hexadecimais é a **impressão digital** (*fingerprint*) da chave. Compare-a com a que o projeto publica no site oficial. Se coincidirem, você tem a chave certa. Note também a data de expiração: chaves vencem e precisam ser renovadas, o que explica um dos erros que veremos adiante.

**Segundo passo: guardar a chave.** O diretório `/etc/apt/keyrings` existe por padrão nas versões atuais; se não existir, crie-o com as permissões corretas. Em seguida, converta a chave do formato de texto (`.asc`) para o formato binário (`.gpg`) e grave-a ali:

```
$ sudo install -d -m 0755 /etc/apt/keyrings
$ sudo gpg --dearmor -o /etc/apt/keyrings/traco.gpg chave-traco.asc
$ ls -l /etc/apt/keyrings/
-rw-r--r-- 1 root root 2274 dez  4 14:02 traco.gpg
```

O arquivo precisa ser legível por todos os usuários (permissão `644`, como você aprendeu no Módulo 6), porque o APT faz o *download* e a verificação com um usuário de sistema sem privilégios. Uma chave gravada com permissões restritivas demais provoca um erro de verificação idêntico ao de chave ausente. As versões atuais do APT também aceitam a chave em formato de texto, desde que o arquivo tenha a extensão `.asc`; nesse caso, basta copiá-lo para o diretório.

**Terceiro passo: criar o arquivo de fontes.** Crie um arquivo próprio em `/etc/apt/sources.list.d/`, com um editor de terminal. No formato deb822, que você conheceu na Aula 1:

```
$ sudo nano /etc/apt/sources.list.d/traco.sources
```

```
Types: deb
URIs: https://repo.exemplo.org/apt
Suites: stable
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/traco.gpg
```

O campo `Signed-By` é o coração do método: ele diz que este repositório, e só ele, deve ser verificado com a chave indicada. No formato clássico de uma linha, o equivalente seria um arquivo `traco.list` com o conteúdo:

```
deb [arch=amd64 signed-by=/etc/apt/keyrings/traco.gpg]
 https://repo.exemplo.org/apt stable main
```

No arquivo real, tudo fica em uma única linha; ela foi quebrada aqui apenas para caber na página.

**Quarto passo: atualizar e instalar.** Execute `sudo apt update` e leia a saída inteira. O novo repositório deve aparecer em uma linha "Obter" ou "Atingido", sem avisos. Só então instale o programa:

```
$ sudo apt update
$ apt policy traco
$ sudo apt install traco
```

O `apt policy` antes da instalação confirma que o pacote virá do repositório esperado.

::: saiba Scripts que fazem tudo sozinhos
Muitos sites oferecem um atalho: uma única linha que baixa um script e o executa como root (algo como `curl ... | sudo bash`). O script faz exatamente os passos acima, mas você não vê o que está sendo feito. Se optar por esse caminho com um fornecedor em que confia, baixe o script primeiro, leia-o com `less` e só então execute-o. Você já sabe ler os comandos que ele contém. Quando o site oferece também as instruções manuais, prefira-as: são a oportunidade de saber exatamente o que foi alterado na sua máquina.
:::

### Removendo um repositório

Desfazer é tão importante quanto fazer. Para remover completamente um repositório de terceiros:

```
$ sudo apt remove traco
$ sudo rm /etc/apt/sources.list.d/traco.sources
$ sudo rm /etc/apt/keyrings/traco.gpg
$ sudo apt update
```

A ordem importa: primeiro o programa, depois a fonte e a chave, por fim a renovação dos índices. Se você remover apenas o arquivo de fontes, os pacotes instalados a partir dele continuam no sistema, mas deixam de receber atualizações, e isso inclui as de segurança. Para desativar um repositório temporariamente, sem apagar nada, acrescente a linha `Enabled: no` ao arquivo `.sources` (ou comente a linha com `#` no formato clássico) e execute `sudo apt update`.

::: exemplo Descobrindo quais repositórios externos estão configurados
Em uma máquina que você não instalou, a primeira providência é saber de onde vêm os pacotes. Três comandos dão o retrato:

```
$ ls /etc/apt/sources.list.d/
debian.sources  navegador.list  traco.sources
$ grep -rh '^URIs\|^deb ' /etc/apt/sources.list /etc/apt/sources.list.d/
URIs: http://deb.debian.org/debian
URIs: http://security.debian.org/debian-security
deb [signed-by=/etc/apt/keyrings/navegador.gpg] https://...
URIs: https://repo.exemplo.org/apt
$ apt policy | grep -i 'origin'
```

O primeiro lista os arquivos de fontes; o segundo extrai os endereços dos dois formatos; o terceiro mostra as origens que o APT reconhece. Tudo o que não for da distribuição merece a pergunta: quem adicionou, quando e por quê?
:::

## PPAs, backports e prioridades

Três mecanismos aparecem com frequência em tutoriais e em conversas de suporte. Você precisa saber o que são, para decidir com consciência, mesmo que não os use agora.

### PPAs no Ubuntu

**PPA** é a sigla de *Personal Package Archive* (arquivo pessoal de pacotes). É um repositório hospedado no Launchpad, a plataforma de desenvolvimento mantida pela Canonical, no qual qualquer pessoa cadastrada pode publicar pacotes para o Ubuntu. Um PPA é identificado no formato `ppa:usuario/nome`, e o Ubuntu traz uma ferramenta que automatiza a inclusão, cuidando da chave e do arquivo de fontes:

```
$ sudo add-apt-repository ppa:usuario/nome-do-ppa
$ sudo apt update
$ sudo apt install programa
```

A facilidade é justamente o perigo. O nome "pessoal" deve ser levado ao pé da letra: os pacotes de um PPA são construídos e publicados por um indivíduo ou por um grupo, sem a revisão a que os pacotes oficiais são submetidos [@ubuntu_docs]. Há PPAs excelentes, mantidos pelos próprios desenvolvedores de projetos conhecidos, e há PPAs abandonados, mal construídos ou que substituem bibliotecas do sistema. Antes de adicionar um, verifique na página do PPA no Launchpad quem o mantém, quando foi atualizado pela última vez e para quais versões do Ubuntu publica pacotes.

Para remover um PPA:

```
$ sudo add-apt-repository --remove ppa:usuario/nome-do-ppa
$ sudo apt update
```

Esse comando retira a fonte, mas não desinstala nem rebaixa os pacotes que vieram dela. Para voltar às versões oficiais, existe a ferramenta `ppa-purge`, disponível no repositório do Ubuntu, que desativa o PPA e rebaixa os pacotes para as versões da distribuição. PPAs são um recurso do Ubuntu e de suas derivadas; não devem ser usados no Debian.

### Backports no Debian

O Debian oferece um caminho oficial para obter versões mais novas de alguns programas na versão estável: os ***backports***. São pacotes da versão de testes, recompilados para funcionar com as bibliotecas da versão estável e publicados em uma suíte própria, com o sufixo `-backports` [@debian_releases]. Por serem mantidos dentro do projeto e construídos especificamente para a versão estável, são bem mais seguros do que repositórios externos, embora não recebam o mesmo nível de teste dos pacotes da suíte principal.

Para usá-los, a suíte precisa constar nos arquivos de fontes (por exemplo, acrescentando `trixie-backports` ao campo `Suites` do bloco principal). Feito isso e renovados os índices, nada muda sozinho: os *backports* têm prioridade baixa de propósito, e um pacote só vem de lá quando você pede explicitamente, com a opção `-t` (de *target release*):

```
$ sudo apt install -t trixie-backports libreoffice
```

Depois de instalado dessa forma, o pacote passa a receber as atualizações publicadas nos *backports*. Use o recurso de modo seletivo, para os poucos programas em que a versão nova faz diferença, e não como forma de "modernizar" o sistema inteiro.

### Prioridades e pinning

Como o APT escolhe quando o mesmo pacote existe em mais de uma fonte? Ele atribui a cada versão disponível uma **prioridade** numérica e instala a versão de maior prioridade; em caso de empate, a de número de versão mais alto. Você já viu esses números na saída do `apt policy`, na Aula 1. O quadro a seguir resume os valores mais comuns.

::: quadro titulo=Prioridades do APT e seus efeitos | fonte=@debian_reference
| Prioridade | Quem recebe por padrão | Efeito |
|---|---|---|
| 100 | versão já instalada e *backports* | só instala se for pedido; atualiza o que veio de lá |
| 500 | repositórios configurados em geral | instala e atualiza normalmente |
| 990 | suíte definida como alvo | preferida sobre as demais |
| acima de 1000 | definido pelo administrador | permite até rebaixar a versão |
| negativa | definido pelo administrador | impede a instalação |
:::

O ***pinning*** (fixação) é a técnica de alterar essas prioridades por meio de arquivos em `/etc/apt/preferences.d/`. Com ela, o administrador pode, por exemplo, determinar que de certo repositório externo só venha o programa de interesse, e nenhuma biblioteca. Um arquivo desse tipo tem blocos de três linhas:

```
Package: *
Pin: origin repo.exemplo.org
Pin-Priority: 100
```

Esse bloco rebaixa para 100 a prioridade de tudo o que vem do repositório fictício: os pacotes que só existem lá continuam instaláveis, mas os que também existem na distribuição deixam de ser substituídos pelas versões externas.

O *pinning* é uma ferramenta poderosa e fácil de usar mal; regras mal escritas produzem exatamente os conflitos que pretendiam evitar. Neste curso, basta que você saiba que o mecanismo existe, reconheça um arquivo de preferências quando encontrar um e saiba que, quando o `apt policy` mostrar uma prioridade diferente das habituais, a explicação está em `/etc/apt/preferences` ou em `/etc/apt/preferences.d/` [@hertzog2022].

## Um método para ler mensagens de erro

Antes do catálogo de problemas, o método. As mensagens do APT e do `dpkg` são, em geral, precisas: dizem o que falhou e, muitas vezes, sugerem o comando de correção. O que falta ao iniciante não é informação, é ordem na leitura.

### Os prefixos E, W e N

As mensagens finais do APT vêm marcadas com uma letra:

- `E:` indica **erro**. A operação não foi concluída. É o que precisa ser resolvido.
- `W:` indica **aviso** (*warning*). A operação prosseguiu, mas algo merece atenção, como um repositório que não pôde ser verificado e foi ignorado.
- `N:` indica **nota**. É uma informação complementar, frequentemente a explicação do erro ou do aviso que a acompanha.

Um erro costuma gerar outros em cascata. Por isso, **leia de cima para baixo e trate primeiro o primeiro erro**. As linhas finais, do tipo "alguns arquivos de índice falharam ao baixar", são apenas o resumo da consequência.

### O roteiro de diagnóstico

A figura a seguir apresenta o roteiro que usaremos em todos os problemas desta aula.

::: figura tipo=fluxo | titulo=Roteiro de diagnóstico de problemas com pacotes
Parar: não repetir o comando às cegas nem colar soluções da internet
Ler: localizar a primeira linha com E ou W e ler até o fim
Classificar: rede, repositório, chave, trava, dependência, espaço ou dpkg
Investigar: usar comandos de consulta e os logs para confirmar a hipótese
Corrigir: aplicar a solução menos invasiva que resolve a causa
Verificar: repetir o comando original e conferir o resultado
Registrar: anotar o erro, a causa e a solução
:::

Algumas observações sobre as etapas.

**Classificar** é responder à pergunta "em que fase do fluxo o erro aconteceu?". Se foi durante o `apt update`, o problema está na rede, em um repositório ou em uma chave. Se foi no cálculo do plano, antes de qualquer *download*, é questão de dependências ou de trava. Se foi durante o *download*, é rede, índice velho ou espaço em disco. Se as mensagens são do `dpkg` (desempacotando, configurando), o problema está em um pacote específico, em um script de manutenção ou, novamente, no espaço em disco.

**Investigar** é usar o que você aprendeu nas aulas anteriores: `apt policy` para ver origens e versões, `dpkg -l` para ver estados, `df -h` para ver espaço, e os registros em `/var/log/apt/term.log` e `/var/log/dpkg.log` para ver a mensagem completa de uma falha.

**Corrigir** com a solução menos invasiva significa preferir, nesta ordem: esperar, repetir após `apt update`, desfazer a última alteração, usar os comandos de reparo do próprio APT e, só em último caso, intervenções manuais.

::: exemplo Obtendo a mensagem em inglês para pesquisar
As mensagens traduzidas são mais fáceis de entender, mas a documentação oficial e os sistemas de acompanhamento de falhas das distribuições registram os erros em inglês. Para repetir um comando com as mensagens no idioma original, defina a variável de ambiente `LC_ALL` apenas para aquela execução:

```
$ sudo LC_ALL=C apt update
```

A variável vale só para esse comando e não altera a configuração de idioma do sistema. Copie a linha iniciada por `E:` e pesquise-a entre aspas, de preferência na documentação e nos canais oficiais da sua distribuição. Ao pesquisar, retire da mensagem os trechos que são só seus, como nomes de arquivos pessoais.
:::

::: tabela titulo=Classificação rápida de erros pela fase em que ocorrem
| Fase | Sintoma típico | Onde investigar |
|---|---|---|
| `apt update` | linhas "Err" e avisos de chave | rede, arquivos de fontes, chaves |
| cálculo do plano | dependências desencontradas | `apt policy`, retenções, fontes |
| início de qualquer operação | não foi possível obter trava | outro gerenciador em execução |
| *download* | erro 404 ou falha ao obter | índices velhos, rede, espaço |
| instalação pelo `dpkg` | erro ao processar pacote | `term.log`, espaço, scripts |
:::

## Travas, instalações interrompidas e dependências

Este primeiro grupo de problemas nasce dentro da própria máquina: dois programas disputando o sistema de pacotes, uma operação que não terminou, ou um conjunto de pacotes cujas exigências não fecham.

### "Não foi possível obter trava"

É, de longe, a mensagem que mais assusta os iniciantes, e a mais inofensiva. A figura a seguir mostra a forma típica.

::: figura tipo=terminal | titulo=Mensagem de trava ocupada por outro processo
maria@notebook:~$ sudo apt install tree
E: Não foi possível obter trava /var/lib/dpkg/lock-frontend. Ela está sendo
   mantida pelo processo 2314 (unattended-upgr)
N: Esteja ciente de que remover o arquivo de trava não é uma solução e pode
   quebrar o seu sistema.
E: Não foi possível obter a trava do frontend dpkg
   (/var/lib/dpkg/lock-frontend), outro processo está usando-a?
:::

**Causa.** Você viu na Aula 1 que o sistema de pacotes usa travas para impedir que dois programas alterem o banco de dados ao mesmo tempo. A mensagem diz exatamente quem está com a trava: o número do processo e o início do nome dele. No exemplo, é o `unattended-upgrades`, instalando correções em segundo plano. Outros candidatos frequentes são a loja de aplicativos, o atualizador gráfico e outro terminal em que um `apt` ficou aguardando uma resposta sua.

**Solução.** Esperar. Na maioria dos casos, em poucos minutos a outra operação termina e o seu comando funciona. As versões recentes do APT, aliás, aguardam sozinhas por um tempo, exibindo uma contagem, antes de desistir. Se quiser acompanhar, o número do processo permite consultar o que ele está fazendo e há quanto tempo, com o comando `ps`, que você estudará no Módulo 8:

```
$ ps -p 2314 -o pid,etime,cmd
```

Se for um terminal esquecido com uma pergunta do APT pendente, vá até ele e responda. Se for a loja gráfica, aguarde ou feche-a normalmente.

::: atencao
Não apague os arquivos de trava com `rm`, como sugerem muitos textos antigos, enquanto existir um processo usando o sistema de pacotes. A própria mensagem do APT avisa que isso não é solução. Apagar a trava permite que dois programas escrevam no banco de dados ao mesmo tempo, e o resultado pode ser a corrupção desse banco. A situação em que a trava fica "órfã" (o processo indicado não existe mais, por causa de um desligamento abrupto, por exemplo) resolve-se reiniciando a máquina e executando `sudo dpkg --configure -a`, como veremos a seguir.
:::

### Instalação interrompida

Se a energia cai, a máquina trava ou alguém fecha o terminal durante uma instalação, alguns pacotes ficam desempacotados, mas não configurados. Na próxima vez que você usar o APT, ele se recusa a prosseguir e explica:

```
E: O dpkg foi interrompido, você deve executar manualmente
 'sudo dpkg --configure -a' para corrigir o problema.
```

**Solução.** Fazer exatamente o que a mensagem pede:

```
$ sudo dpkg --configure -a
```

O comando percorre todos os pacotes que ficaram pela metade e conclui a configuração de cada um, executando os scripts de manutenção pendentes. A opção `-a` significa "todos os pendentes". Em seguida, por garantia, execute o reparo de dependências do APT, que completa *downloads* e instalações que tenham ficado faltando:

```
$ sudo apt --fix-broken install
```

Depois dos dois comandos, repita a operação original. Para conferir se restou algum pacote em estado anormal, use `dpkg --audit` (ou `dpkg -C`), que lista pacotes meio instalados ou meio configurados e não exibe nada quando está tudo em ordem.

### Pacotes quebrados e dependências desencontradas

Um pacote está "quebrado" quando está instalado (ou parcialmente instalado) sem que as suas dependências estejam satisfeitas. O caminho mais comum até esse estado é instalar um arquivo `.deb` com `dpkg -i`, que não busca dependências. Na operação seguinte, o APT avisa:

```
Os pacotes a seguir têm dependências desencontradas:
 traco : Depende: libexemplo2 (>= 2.4) mas não está instalado
E: Dependências desencontradas. Tente 'apt --fix-broken install' sem
 nenhum pacote (ou especifique uma solução).
```

**Solução.** O comando sugerido, `sudo apt --fix-broken install` (a forma curta é `sudo apt -f install`), pede ao APT que encontre uma saída: ele tenta baixar e instalar as dependências que faltam e, se isso for impossível, propõe remover o pacote que está causando o problema [@debian_apt]. Como sempre, leia a proposta antes de aceitar. Se a solução oferecida for remover o pacote recém-instalado, isso significa que as dependências dele não existem nos seus repositórios: o pacote não foi feito para a sua distribuição ou versão.

Há uma variação do problema que acontece antes de qualquer instalação, no cálculo do plano:

```
Alguns pacotes não puderam ser instalados. Isso pode significar que
você solicitou uma situação impossível [...]
Os pacotes a seguir têm dependências desencontradas:
 programa : Depende: libexemplo2 (>= 2.4) mas 2.1-3 está para ser instalado
E: Impossível corrigir problemas, você manteve (hold) pacotes quebrados.
```

Aqui o APT está dizendo: o programa exige a biblioteca na versão 2.4 ou mais nova, e a versão que os seus repositórios oferecem é a 2.1. A frase final, apesar de mencionar *hold*, aparece mesmo quando não há pacote algum segurado; é a forma genérica de o APT dizer que não encontrou solução. As causas, em ordem de frequência, são:

1. **Repositório inadequado.** O pacote vem de uma fonte feita para outra distribuição ou outra versão. Confira com `apt policy programa` de onde ele vem.
2. **Índices desatualizados ou atualização parcial.** Execute `sudo apt update` e `sudo apt upgrade` antes de tentar de novo.
3. **Retenção.** Um pacote segurado está impedindo a atualização de uma dependência. Consulte `apt-mark showhold`.
4. **Transição em andamento no repositório.** Em versões de desenvolvimento e em repositórios de terceiros, pode haver momentos em que os pacotes estão temporariamente inconsistentes. Aguardar um dia costuma resolver.

Para investigar, percorra a cadeia com `apt policy`, pacote por pacote: veja a versão exigida, a versão candidata e a origem de cada um. Quase sempre o culpado aparece como um pacote cuja origem não é a distribuição.

::: exemplo Consertando um .deb instalado com dpkg -i
Maria baixou do site do fabricante o pacote de um programa de videoconferência e o instalou com `dpkg`:

```
$ sudo dpkg -i videochamada_5.2_amd64.deb
dpkg: problemas com dependências impedem a configuração de videochamada:
 videochamada depende de libxcb-cursor0; porém:
  Pacote libxcb-cursor0 não está instalado.
dpkg: erro ao processar o pacote videochamada (--install):
 problemas de dependência - deixando desconfigurado
```

O pacote ficou desempacotado e não configurado (`dpkg -l videochamada` mostra o código `iU`). Ela aplica o reparo:

```
$ sudo apt --fix-broken install
Corrigindo dependências... Pronto
Os pacotes adicionais seguintes serão instalados:
  libxcb-cursor0
```

O APT encontrou a biblioteca no repositório oficial, instalou-a e concluiu a configuração do programa. O nome do pacote é fictício. Se ela tivesse usado desde o início `sudo apt install ./videochamada_5.2_amd64.deb`, como você aprendeu na Aula 2, o erro nem teria acontecido.
:::

## Problemas com repositórios e chaves

O segundo grupo de problemas aparece durante o `apt update` e diz respeito à comunicação com os repositórios: chaves que faltam ou venceram, endereços que não existem para a sua versão, servidores inacessíveis.

### Erro de chave: NO_PUBKEY e chave expirada

```
W: Erro GPG: https://repo.exemplo.org/apt stable InRelease: As assinaturas
 a seguir não puderam ser verificadas, pois a chave pública não está
 disponível: NO_PUBKEY 2B40D7F3A9C8E651
E: O repositório 'https://repo.exemplo.org/apt stable InRelease' não está
 assinado.
N: A atualização a partir de tal repositório não pode ser feita de forma
 segura, e portanto está desabilitada por padrão.
```

**Causa.** O APT baixou o índice assinado do repositório, mas não encontrou, entre as chaves que tem autorização para usar com aquele repositório, a chave pública correspondente. O código ao final é o identificador da chave que falta. As situações típicas: o repositório foi adicionado sem a chave; o campo `Signed-By` aponta para um arquivo errado ou inexistente; o arquivo da chave não tem permissão de leitura para todos; ou o fornecedor trocou a chave. Uma variação é o código `EXPKEYSIG`, que indica chave **expirada**: a chave existe na sua máquina, mas passou da data de validade.

**Solução.** Voltar à fonte oficial do repositório e refazer a etapa da chave, exatamente como no passo a passo desta aula: baixar a chave atual, conferir a impressão digital, gravá-la em `/etc/apt/keyrings/` e verificar se o `Signed-By` do arquivo de fontes aponta para ela. Confira também as permissões com `ls -l`. Se o repositório não é mais necessário, a melhor solução é removê-lo.

Repare na proteção em funcionamento: o APT **ignorou** o repositório não verificado e continuou atualizando os demais. O que você não deve fazer, como já foi dito na Aula 1, é contornar o erro desligando a verificação.

Se o erro de chave aparecer para os repositórios **oficiais** da distribuição, o que é raro, as causas prováveis são um sistema muito desatualizado (cujo pacote de chaves da distribuição ficou velho) ou a data do computador incorreta, tema de um dos próximos itens.

### "O repositório não tem um arquivo Release"

```
E: O repositório 'https://ppa.launchpadcontent.net/usuario/nome/ubuntu
 resolute Release' não tem um arquivo Release.
N: A atualização a partir de tal repositório não pode ser feita de forma
 segura, e portanto está desabilitada por padrão.
```

**Causa.** O APT montou o endereço do índice a partir do arquivo de fontes (endereço, mais `dists`, mais o nome da suíte) e não encontrou nada lá. Isso acontece quando:

- o repositório **não publica pacotes para a sua versão** da distribuição. É o caso clássico do PPA que parou de ser mantido e não tem diretório para o codinome da versão nova, e a causa mais comum desse erro depois de uma atualização entre versões;
- há **erro de digitação** no endereço ou no nome da suíte;
- o repositório **foi desativado** pelo mantenedor;
- a versão da distribuição **chegou ao fim da vida** e os seus pacotes foram movidos dos espelhos principais para servidores de arquivo histórico.

**Solução.** Abra o endereço do repositório no navegador e verifique se existe o diretório `dists` com o codinome da sua versão. Se o repositório não suporta a sua versão, desative-o ou remova-o. Se foi erro de digitação, corrija o arquivo. Se a sua versão da distribuição perdeu o suporte, a solução de verdade é planejar a atualização para uma versão mantida, como você viu na Aula 3.

### Espelho fora do ar e falhas de rede

```
Err:1 http://deb.debian.org/debian trixie InRelease
  Falha temporária ao resolver 'deb.debian.org'
W: Falhou ao buscar http://deb.debian.org/debian/dists/trixie/InRelease
W: Falhou o download de alguns arquivos de índice. Eles foram ignorados
 ou os antigos foram usados em seu lugar.
```

**Causa.** A expressão "falha ao resolver" indica problema de DNS: a máquina não conseguiu traduzir o nome do servidor em endereço, o que quase sempre significa que ela está sem acesso à internet. Mensagens como "não foi possível conectar" ou "tempo limite esgotado" apontam para um servidor inacessível ou para um bloqueio no caminho.

**Solução.** Antes de culpar o repositório, teste a rede: o navegador abre páginas? Se a rede está funcionando e apenas um espelho falha, aguarde alguns minutos e tente de novo; espelhos passam por manutenção e por sincronização. Se a falha persistir por horas, troque o endereço do espelho no arquivo de fontes por outro da lista oficial da distribuição, ou pelo endereço genérico que redireciona automaticamente. O diagnóstico de rede em camadas será estudado no Módulo 8.

Um parente desse erro é o **404 durante o *download*** de um pacote: o índice local aponta para um arquivo que já foi substituído no repositório. A solução é a de sempre: `sudo apt update` e repetir o comando.

### Dois erros que confundem: relógio errado e índice corrompido

Dois problemas menos frequentes merecem registro, porque as mensagens não deixam a causa evidente.

O primeiro é o **relógio do sistema incorreto**. As assinaturas e os arquivos de índice têm prazo de validade. Se a data do computador estiver no passado (situação comum em máquinas virtuais que ficaram pausadas e em computadores antigos com a bateria da placa-mãe esgotada), o APT considera que o arquivo `Release` "ainda não é válido" e recusa o repositório. Se estiver muito no futuro, considera que o arquivo expirou. Verifique a data com o comando `date` e, se estiver errada, corrija-a. O comando `timedatectl` mostra se a sincronização automática de horário está ativa.

O segundo é o **índice corrompido**, que se manifesta com mensagens contendo a expressão *Hash Sum mismatch* (os resumos criptográficos não conferem) durante o `apt update`. Costuma ser consequência de um *download* interrompido ou de um intermediário de rede que entregou um arquivo incompleto. Como os índices são apenas cópias locais que podem ser baixadas de novo, a correção é apagá-los e renová-los:

```
$ sudo rm -rf /var/lib/apt/lists/*
$ sudo apt update
```

Este é um dos raros casos em que um `rm -rf` com `sudo` é o procedimento correto, porque o diretório contém somente dados descartáveis. Mesmo assim, confira o caminho duas vezes antes de pressionar Enter, como você aprendeu no Módulo 5.

O quadro a seguir consolida os problemas vistos até aqui.

::: quadro titulo=Problemas clássicos do APT e primeiras providências
| Mensagem (resumo) | Causa provável | Primeira providência |
|---|---|---|
| não foi possível obter trava | outro gerenciador em uso | aguardar e tentar de novo |
| dpkg foi interrompido | instalação não concluída | `sudo dpkg --configure -a` |
| dependências desencontradas | pacote avulso ou fonte inadequada | `sudo apt --fix-broken install` |
| NO_PUBKEY ou EXPKEYSIG | chave ausente ou vencida | reinstalar a chave da fonte oficial |
| não tem um arquivo Release | repositório sem suporte à versão | desativar ou corrigir a fonte |
| falha ao resolver ou conectar | rede ou espelho fora do ar | testar a rede e aguardar |
| erro 404 no *download* | índices desatualizados | `sudo apt update` |
| Release ainda não é válido | data do sistema errada | corrigir o relógio |
| sem espaço no dispositivo | partição cheia | `sudo apt clean` e `autoremove` |
:::

## Falta de espaço em disco

Instalar pacotes exige espaço em três lugares: em `/var/cache/apt/archives`, para os arquivos baixados; nos diretórios de destino (principalmente `/usr`), para os arquivos instalados; e em `/boot`, quando a atualização envolve o núcleo. Quando o particionamento separou `/boot` ou `/var` em partições próprias, como você viu no Módulo 3, cada uma pode encher independentemente das outras.

### Sintomas

O APT verifica o espaço antes de baixar e, se não houver, avisa de modo direto:

```
E: Você não tem espaço suficiente em /var/cache/apt/archives/.
```

Quando o espaço acaba durante a instalação, a mensagem vem do `dpkg` ou das ferramentas chamadas pelos scripts de manutenção, com a expressão "Não há espaço disponível no dispositivo" (*No space left on device*). No caso do `/boot`, o erro costuma surgir na geração da imagem de inicialização do novo núcleo, e o pacote do núcleo fica meio configurado.

### Diagnóstico e solução

O primeiro passo é sempre medir, com os comandos do Módulo 6:

```
$ df -h / /boot /var
$ sudo du -sh /var/cache/apt/archives /var/log /var/lib
```

Com os números em mãos, libere espaço na ordem do menos para o mais invasivo:

1. **Esvaziar o cache de pacotes:** `sudo apt clean`. É seguro e costuma liberar centenas de megabytes.
2. **Remover pacotes sem uso e núcleos antigos:** `sudo apt autoremove --purge`, lendo a lista.
3. **Reduzir os registros do sistema**, se `/var/log` estiver grande. O comando `sudo journalctl --vacuum-size=200M` limita o espaço ocupado pelo diário do systemd, assunto do Módulo 8.
4. **Remover programas que você não usa** e limpar arquivos pessoais, se a partição cheia for a raiz.

O caso do `/boot` cheio tem uma complicação: às vezes o `autoremove` não consegue rodar, porque existe um pacote de núcleo meio instalado e o APT exige que isso seja resolvido primeiro, o que por sua vez exige espaço. Para sair do impasse, remove-se manualmente, com o `dpkg`, um núcleo antigo que **não esteja em uso**:

```
$ uname -r
6.12.48+deb13-amd64
$ dpkg -l 'linux-image-[0-9]*' | grep '^ii'
ii  linux-image-6.12.38+deb13-amd64  ...
ii  linux-image-6.12.43+deb13-amd64  ...
ii  linux-image-6.12.48+deb13-amd64  ...
$ sudo dpkg --purge linux-image-6.12.38+deb13-amd64
$ sudo apt --fix-broken install
$ sudo apt autoremove --purge
```

As versões são ilustrativas. O `uname -r` mostra o núcleo em execução, que não deve ser removido; convém preservar também o mais recente. Remove-se o mais antigo dos demais, com isso abre-se espaço, o reparo conclui a instalação pendente e o `autoremove` termina a limpeza.

::: atencao
Reforçando o aviso da Aula 3: não apague arquivos de `/boot` com `rm`. A remoção deve ser feita pelo sistema de pacotes (`apt` ou, no impasse descrito, `dpkg --purge`), para que os scripts de manutenção atualizem o menu de inicialização. E jamais remova o núcleo indicado por `uname -r`: é o que está sustentando o sistema naquele momento.
:::

::: saiba Prevenir é mais barato
A falta de espaço em `/boot` é quase sempre o resultado de meses de atualizações de núcleo sem `autoremove`. A rotina mensal proposta na Aula 3 previne o problema. Nas instalações atuais, as distribuições também se encarregam de marcar os núcleos antigos como removíveis automaticamente, e o `unattended-upgrades` pode ser configurado para removê-los. Se você estiver planejando uma instalação nova, lembre-se desta aula ao decidir o tamanho das partições.
:::

## Trabalhando diretamente com o dpkg

Na Aula 2 você usou o `dpkg` para consultar. Aqui estão as operações que alteram o sistema. No dia a dia, o `apt` continua sendo o caminho preferível; o `dpkg` direto fica reservado para reparos e para situações em que o APT não consegue agir [@hertzog2022].

### Instalar, remover e expurgar

```
$ sudo dpkg -i pacote_1.0_amd64.deb
$ sudo dpkg -r pacote
$ sudo dpkg -P pacote
```

A opção `-i` (ou `--install`) instala um arquivo `.deb` local. Lembre-se da limitação: se faltarem dependências, o pacote fica desempacotado e não configurado, e será preciso completar com `sudo apt --fix-broken install`. A opção `-r` (`--remove`) remove o pacote mantendo os arquivos de configuração, como o `apt remove`. A opção `-P` (`--purge`) remove também a configuração, como o `apt purge`. Diferentemente do APT, o `dpkg` não remove nada além do que foi pedido e se recusa a remover um pacote do qual outros dependem, a menos que seja forçado.

Sobre forçar: o `dpkg` tem uma família de opções `--force-...` que ignoram verificações de segurança. Elas aparecem em fóruns como solução mágica. Evite-as. Cada uma desliga uma proteção e pode deixar o sistema em um estado que o APT não consegue mais administrar. Se um reparo parece exigir uma opção de força, é sinal de que vale a pena pedir ajuda nos canais oficiais da distribuição antes de prosseguir.

### dpkg-reconfigure: refazendo as perguntas de configuração

Muitos pacotes fazem perguntas no momento da instalação (qual fuso horário, qual idioma, qual disposição de teclado) e guardam as respostas em um sistema chamado `debconf`. O comando `dpkg-reconfigure` reapresenta essas perguntas para um pacote já instalado, permitindo mudar as respostas sem reinstalar [@debian_reference]:

```
$ sudo dpkg-reconfigure tzdata
$ sudo dpkg-reconfigure locales
$ sudo dpkg-reconfigure keyboard-configuration
```

O primeiro reconfigura o fuso horário; o segundo, os idiomas e formatos regionais disponíveis no sistema; o terceiro, o modelo e a disposição do teclado. São três situações comuns no Brasil: máquinas instaladas com fuso errado, sistemas em inglês que precisam passar a exibir mensagens em português e teclados no padrão ABNT2 configurados como internacionais. Você já usou esse comando na Aula 3, para ligar as atualizações automáticas.

::: exemplo Corrigindo o fuso horário de uma máquina
Um computador doado veio configurado com o horário de outro país, e os registros de data dos arquivos saem errados. A correção pelo sistema de pacotes:

```
$ date
qui 04 dez 2026 18:42:10 UTC
$ sudo dpkg-reconfigure tzdata
```

Abre-se uma tela de menus em modo texto. Com as setas e a tecla Enter, escolhe-se a região (América) e a cidade de referência (São Paulo, para o horário de Brasília; há opções específicas para os estados com outros fusos, como Manaus, Cuiabá e Rio Branco). Ao sair, o comando informa o novo horário local, e `date` passa a mostrá-lo. O mesmo resultado pode ser obtido com `timedatectl`, ferramenta do systemd.
:::

O quadro a seguir reúne as operações do `dpkg` usadas em reparos.

::: quadro titulo=Operações do dpkg usadas em manutenção e reparo
| Comando | Função | Equivalente no apt |
|---|---|---|
| `dpkg -i arquivo.deb` | instala arquivo local, sem dependências | `apt install ./arquivo.deb` |
| `dpkg -r pacote` | remove, mantendo a configuração | `apt remove` |
| `dpkg -P pacote` | remove com a configuração | `apt purge` |
| `dpkg --configure -a` | conclui configurações pendentes | não há |
| `dpkg --audit` | lista pacotes em estado anormal | não há |
| `dpkg-reconfigure pacote` | refaz as perguntas de configuração | não há |
:::

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** praticar a inspeção de repositórios, a inclusão e a remoção segura de uma fonte e o diagnóstico de erros provocados de propósito. Tempo estimado: 1 hora e 30 minutos. **Faça esta atividade em uma máquina virtual, depois de tirar um instantâneo.** Registre tudo em `~/curso/mod7/aula4.txt`.

1. Faça o inventário das fontes: `ls -l /etc/apt/sources.list.d/` e leia cada arquivo com `cat`. Liste no seu registro os repositórios configurados e classifique cada um como oficial ou de terceiros.
2. Liste as chaves: `ls -l /usr/share/keyrings/ /etc/apt/keyrings/ /etc/apt/trusted.gpg.d/`. Para uma das chaves da distribuição, execute `gpg --show-keys ARQUIVO` e anote a impressão digital e a data de expiração.
3. Execute `apt policy` (sem argumentos) e anote as prioridades de cada origem.
4. No Debian, pratique com os *backports*, que são oficiais. Faça uma cópia de segurança do arquivo de fontes principal (por exemplo, `sudo cp /etc/apt/sources.list.d/debian.sources ~/curso/mod7/`). Crie o arquivo `/etc/apt/sources.list.d/backports.sources` com um bloco deb822 que use o mesmo endereço e a mesma chave do bloco principal, a suíte formada pelo seu codinome seguido de `-backports` e o componente `main`. No Ubuntu, a suíte de *backports* já vem habilitada: localize-a no arquivo `ubuntu.sources`, faça uma cópia de segurança desse arquivo e, nos passos 7 a 10, faça as alterações nele próprio, restaurando a cópia ao final; pule o passo 11.
5. Execute `sudo apt update` e leia a saída. A nova suíte aparece? Execute `apt policy` de novo e anote a prioridade atribuída a ela.
6. Compare as versões de um programa: `apt list -a libreoffice-writer` (ou outro pacote que exista nos *backports*). Não instale; apenas observe que a versão candidata continua sendo a da suíte principal.
7. Agora provoque um erro de suíte inexistente. Edite o arquivo `backports.sources` e troque o nome da suíte por um nome errado (por exemplo, acrescente uma letra ao codinome). Execute `sudo apt update`.
8. Aplique o roteiro de diagnóstico: copie a primeira linha `E:` para o registro, classifique o erro pela fase em que ocorreu, descreva a causa e repita o comando com `sudo LC_ALL=C apt update` para ver a mensagem em inglês.
9. Corrija o nome da suíte, execute `sudo apt update` e confirme que o erro desapareceu.
10. Provoque um erro de chave. No mesmo arquivo, altere o campo `Signed-By` para um caminho que não existe (por exemplo, `/etc/apt/keyrings/nao-existe.gpg`). Execute `sudo apt update`, copie as linhas `W:` e `E:` e identifique o tipo de erro. Depois, restaure o caminho correto e atualize de novo.
11. Desative o repositório sem apagá-lo: acrescente a linha `Enabled: no` ao bloco, execute `sudo apt update` e confirme, com `apt policy`, que a suíte sumiu da lista. Por fim, remova o arquivo `backports.sources` (ou mantenha-o desativado, se preferir) e atualize os índices.
12. Simule a disputa pela trava. Abra dois terminais. No primeiro, execute `sudo apt install cowsay` (ou `sudo apt remove cowsay`, se já estiver instalado) e **não responda** à pergunta de confirmação; se o comando não perguntar, use um pacote com dependências, como `htop`. No segundo terminal, execute `sudo apt install sl`. Copie a mensagem, identifique o número do processo que detém a trava e confira-o com `ps -p NÚMERO`. Volte ao primeiro terminal, responda `n` e repita o comando no segundo.
13. Provoque e conserte um pacote quebrado. Baixe um pacote que tenha dependências ainda não instaladas na sua máquina: `cd ~/curso/mod7 && apt download gnome-chess` (ou outro programa gráfico que você não tenha). Instale-o com `sudo dpkg -i gnome-chess_*.deb` e copie a mensagem de erro. Verifique o estado com `dpkg -l gnome-chess` e com `dpkg --audit`.
14. Repare com `sudo apt --fix-broken install`, lendo a proposta. Confirme o estado final com `dpkg -l gnome-chess`. Se não quiser manter o programa, remova-o com `sudo apt purge --autoremove gnome-chess`.
15. Experimente o `dpkg-reconfigure` com um pacote inofensivo: `sudo dpkg-reconfigure tzdata`. Navegue pelos menus e confirme o fuso em que você está. Verifique com `date`.
16. Consulte os registros da sessão: `tail -40 /var/log/apt/term.log` e `grep ' status ' /var/log/dpkg.log | tail -20`. Localize as linhas correspondentes ao pacote que ficou quebrado e ao reparo.

Feche o registro com um quadro de três colunas (erro provocado, causa, solução) para os quatro erros da atividade.

### Exercícios de fixação

**Questão 1.** Explique por que adicionar um repositório de terceiros é uma decisão de segurança, e não apenas de conveniência.

**Questão 2.** Qual era o problema de segurança do método baseado em `apt-key`, e como a combinação de `/etc/apt/keyrings` com `signed-by` o resolve?

**Questão 3.** Ao executar `sudo apt install vlc`, você recebe a mensagem de que não foi possível obter a trava, mantida pelo processo 1873. Qual é a providência correta?
a) Apagar imediatamente o arquivo `/var/lib/dpkg/lock-frontend` com `sudo rm`.
b) Reinstalar o sistema, pois o banco de dados de pacotes foi corrompido.
c) Aguardar a outra operação terminar, verificando qual programa está usando o sistema de pacotes.
d) Executar o comando novamente com a opção `--allow-unauthenticated`.
e) Trocar o espelho no arquivo de fontes.

**Questão 4.** Depois de uma queda de energia durante uma atualização, o APT informa que o `dpkg` foi interrompido. Que comandos você executa, e em que ordem?

**Questão 5.** O que significa o erro `NO_PUBKEY` durante o `apt update`? Cite duas causas possíveis e explique por que não se deve contorná-lo desligando a verificação de assinaturas.

**Questão 6.** Após atualizar o Ubuntu para uma nova versão, o `apt update` passa a informar que o repositório de um PPA "não tem um arquivo Release". Qual é a causa mais provável?
a) A chave do PPA expirou.
b) O PPA não publica pacotes para a nova versão da distribuição.
c) O disco está cheio.
d) Há outro gerenciador de pacotes em execução.
e) O relógio do sistema está adiantado.

**Questão 7.** Explique a diferença entre instalar um arquivo local com `sudo dpkg -i arquivo.deb` e com `sudo apt install ./arquivo.deb`.

**Questão 8.** A partição `/boot` está cheia e a atualização do núcleo falhou. Descreva o procedimento seguro para liberar espaço e o que não se deve fazer.

### Pesquisa complementar orientada

1. Leia a página "SourcesList" do Wiki do Debian (wiki.debian.org) e identifique as orientações sobre o formato deb822, o uso do campo `Signed-By` e o local recomendado para chaves adicionadas pelo administrador. Produza um modelo comentado de arquivo `.sources` para um repositório de terceiros fictício.
2. Na documentação oficial do Ubuntu (help.ubuntu.com), pesquise a página sobre repositórios e PPAs. Liste os cuidados recomendados antes de adicionar um PPA e descreva, com suas palavras, o procedimento de remoção.
3. Consulte, no *The Debian Administrator's Handbook* (debian-handbook.info), a parte que trata das prioridades de pacotes e do arquivo de preferências do APT. Explique, em um parágrafo, o que acontece quando duas fontes oferecem o mesmo pacote com a mesma prioridade e com prioridades diferentes.

## Resumo da aula

A primeira metade da aula tratou de ampliar as fontes de programas com responsabilidade. Repositórios de terceiros resolvem necessidades reais, mas cada um deles recebe o poder de instalar pacotes com privilégio de root, e pode substituir bibliotecas da distribuição. Por isso a decisão começa por verificar se o repositório oficial, os *backports* ou um formato isolado já resolvem. Quando o repositório externo se justifica, o método atual é guardar a chave em `/etc/apt/keyrings` e amarrá-la ao repositório com `signed-by`, em um arquivo próprio em `/etc/apt/sources.list.d/`. O antigo `apt-key`, que tornava a chave válida para todos os repositórios, foi abandonado.

A segunda metade tratou de diagnóstico. O método é sempre o mesmo: parar, ler a primeira linha de erro, classificar o problema pela fase em que ocorreu, investigar com comandos de consulta e com os registros, aplicar a correção menos invasiva e verificar. Com esse método, os problemas clássicos deixam de assustar: a trava se resolve esperando; a instalação interrompida, com `dpkg --configure -a`; as dependências desencontradas, com `apt --fix-broken install` e com a revisão das fontes; os erros de chave, reinstalando a chave correta; a falta de espaço, com os comandos de limpeza.

Você também passou a usar o `dpkg` como ferramenta de reparo e conheceu o `dpkg-reconfigure`, que refaz as perguntas de configuração de um pacote.

Pontos-chave:

- Cada repositório adicionado é um voto de confiança total no seu mantenedor; adicione poucos e saiba removê-los.
- Método atual: chave em `/etc/apt/keyrings`, repositório em arquivo próprio, com `signed-by`. Tutoriais com `apt-key` estão desatualizados.
- PPAs são pessoais e só para o Ubuntu; *backports* são o caminho oficial do Debian para versões mais novas; *pinning* altera prioridades e exige cuidado.
- Leia o primeiro `E:`; os demais costumam ser consequência.
- Trava: aguarde, não apague. Interrupção: `sudo dpkg --configure -a`. Dependências: `sudo apt --fix-broken install`.
- `NO_PUBKEY`: reinstale a chave pela fonte oficial; nunca desligue a verificação.
- Sem arquivo Release: o repositório não atende a sua versão; desative-o.
- Espaço: `apt clean`, `apt autoremove --purge` e, em `/boot`, remoção de núcleo antigo pelo sistema de pacotes, nunca com `rm`.

## Estudo de caso

*Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de órgãos são inventados.*

**Contexto.** A Secretaria de Assistência Social do município de Pedra Clara, no interior da Bahia, mantém cinco computadores com Ubuntu no setor de cadastro, onde os atendentes registram famílias em programas sociais por meio de um sistema acessado pelo navegador. As máquinas foram instaladas três anos antes por uma empresa contratada, que não presta mais serviço à prefeitura. Desde então, o servidor público Anselmo Tavares, técnico administrativo com gosto por informática, responde informalmente pelo suporte.

**Problema.** Em uma manhã de grande movimento, a atendente Marlene Dourado avisou que o seu computador exibia uma notificação insistente de erro ao verificar atualizações. Anselmo abriu o terminal e executou `sudo apt update`. A saída trouxe três blocos de mensagens: um aviso de `NO_PUBKEY` para o repositório de um programa de acesso remoto que a antiga empresa usava; um erro de "não tem um arquivo Release" para um PPA de *drivers* de impressora; e, ao tentar `sudo apt upgrade`, um erro de falta de espaço na partição `/boot`. Um colega sugeriu um comando encontrado em um fórum, com `rm -rf` em `/boot` e a opção `--allow-unauthenticated`. Anselmo preferiu não executar o que não entendia e telefonou para Noemi Sardinha, analista do consórcio intermunicipal de tecnologia.

**Análise.** Noemi orientou o trabalho por telefone, seguindo um roteiro. Primeiro, separar os problemas: eram três, independentes, que apenas apareciam juntos. Depois, tratar cada um na ordem em que impedia o seguinte.

O espaço vinha primeiro, porque sem ele nenhuma atualização terminaria. O comando `df -h /boot` mostrou a partição com 100% de uso, e `dpkg -l 'linux-image*'` listou onze núcleos instalados; o `uname -r` indicou que a máquina rodava o penúltimo. O `autoremove` recusava-se a funcionar, porque o núcleo mais novo estava meio configurado. Noemi ditou a remoção de dois dos núcleos mais antigos com `dpkg --purge`, conferindo antes, um a um, que nenhum deles era o que estava em uso. Com o espaço aberto, `sudo apt --fix-broken install` concluiu a configuração pendente e `sudo apt autoremove --purge` eliminou os demais núcleos velhos.

O segundo problema era o PPA. Na página do repositório, viram que ele não publicava pacotes havia mais de dois anos e não tinha diretório para a versão do Ubuntu em uso. A impressora do setor, verificou-se, já funcionava com o *driver* do repositório oficial. O PPA foi removido com `add-apt-repository --remove`.

O terceiro era o repositório do programa de acesso remoto. Ninguém na secretaria usava aquele programa; ele permitia que a antiga empresa acessasse as máquinas à distância. Noemi chamou a atenção para o que isso significava: havia três anos, um repositório de um fornecedor sem contrato vigente tinha a capacidade de instalar pacotes como root em computadores que tratam dados pessoais de famílias em situação de vulnerabilidade, dados protegidos pela Lei Geral de Proteção de Dados Pessoais [@brasil2018]. A chave expirada era, ironicamente, o que vinha impedindo que qualquer coisa chegasse por aquele caminho. O programa foi desinstalado com `purge`, e o arquivo de fontes e a chave foram apagados.

Depois disso, `sudo apt update` terminou sem avisos, e a atualização foi aplicada. Anselmo repetiu o procedimento nas outras quatro máquinas ao longo da semana, com o roteiro anotado.

**Desfecho.** A secretaria formalizou a função de Anselmo e adotou um registro de repositórios por máquina, com o nome de quem autorizou cada um. O caso foi levado ao encarregado de dados da prefeitura, que incluiu a revisão de acessos de ex-fornecedores na rotina do município.

**Questões para reflexão**

1. Por que Noemi insistiu em separar os três problemas antes de resolver qualquer um? O que poderia ter acontecido se Anselmo tivesse executado o comando do fórum?
2. Na remoção manual dos núcleos antigos, que verificação foi feita antes de cada remoção, e por que ela é indispensável?
3. O repositório do programa de acesso remoto estava "quebrado" havia tempo, e ninguém tinha notado. Que rotina teria revelado o problema mais cedo?
4. Que relação existe entre a gestão de repositórios de uma máquina e a proteção dos dados pessoais tratados nela? Que responsabilidades tem um órgão público nesse aspecto?
5. Redija três regras para a contratação de serviços de informática por um órgão pequeno, de modo que a saída de um fornecedor não deixe acessos e repositórios esquecidos.
