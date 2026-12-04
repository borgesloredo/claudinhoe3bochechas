# Gabarito da avaliação do módulo

O quadro a seguir traz a resposta de cada questão e a aula em que o assunto é tratado. Depois dele, cada resposta é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 7
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | c | Aula 1 |
| 2 | a | Aula 1 |
| 3 | e | Aula 1 |
| 4 | b | Aula 1 |
| 5 | d | Aula 2 |
| 6 | b | Aula 2 |
| 7 | a | Aula 2 |
| 8 | c | Aula 2 |
| 9 | e | Aula 3 |
| 10 | d | Aula 3 |
| 11 | a | Aula 3 |
| 12 | c | Aula 3 |
| 13 | b | Aula 4 |
| 14 | e | Aula 4 |
| 15 | d | Aula 4 |
| 16 | b | Aula 4 |
| 17 | d | Aula 5 |
| 18 | a | Aula 5 |
| 19 | e | Aula 5 |
| 20 | c | Aula 5 |
:::

**Questão 1 – alternativa c.** O pacote `.deb` reúne os arquivos do programa (já com os caminhos de destino), os metadados que o descrevem (arquivo `control`, com nome, versão, arquitetura e relações com outros pacotes) e os scripts de manutenção executados antes e depois da instalação e da remoção. As demais alternativas misturam elementos do repositório, do sistema ou do processo de compilação, que não fazem parte do arquivo.

**Questão 2 – alternativa a.** O APT é a ferramenta de alto nível: conhece os repositórios, calcula as dependências, baixa e verifica os arquivos. O `dpkg` é a de baixo nível: instala os arquivos `.deb` que já estão no disco, executa os scripts de manutenção e registra tudo no banco de dados em `/var/lib/dpkg`. A alternativa b inverte os papéis, e as demais atribuem às ferramentas características que elas não têm.

**Questão 3 – alternativa e.** O campo `Suites` lista as suítes, isto é, os nomes que identificam uma versão da distribuição e suas variantes (como `-updates` e `-security`). Os endereços ficam em `URIs`, as categorias de licença em `Components`, e a chave, quando indicada, em `Signed-By`.

**Questão 4 – alternativa b.** A confiança não está no servidor, e sim na assinatura. A distribuição assina o arquivo `Release` (ou `InRelease`); esse arquivo traz os resumos criptográficos dos índices de pacotes; os índices trazem os resumos de cada `.deb`. Qualquer alteração feita por um espelho quebra um dos elos e é detectada. O HTTPS acrescenta privacidade, mas não é o que garante a autenticidade dos pacotes.

**Questão 5 – alternativa d.** O `apt update` baixa os índices dos repositórios e atualiza as cópias locais em `/var/lib/apt/lists/`. Nenhum programa é instalado ou atualizado por ele; isso é feito por `apt upgrade` ou por `apt install`.

**Questão 6 – alternativa b.** O `apt purge` remove o pacote e também os seus arquivos de configuração de sistema, e pode ser aplicado a um pacote que já foi removido com `remove`. O `autoremove` trata de dependências sem uso, e o `clean`, do cache de arquivos baixados.

**Questão 7 – alternativa a.** Uma lista longa de remoções em uma simples instalação é o sinal clássico de conflito de dependências, quase sempre causado por repositório inadequado ou por pacote de origem externa. A conduta segura é recusar, simular com `-s` e investigar. A opção `-y` eliminaria exatamente a oportunidade de perceber o problema.

**Questão 8 – alternativa c.** A opção `-S` do `dpkg` procura, no banco de dados local, o pacote que instalou determinado arquivo. A opção `-L` faz o inverso (lista os arquivos de um pacote), e `-l` lista pacotes e estados.

**Questão 9 – alternativa e.** O `apt upgrade` atualiza o que for possível sem remover nenhum pacote instalado; quando uma atualização exigiria uma remoção, o pacote é mantido na versão atual. O `apt full-upgrade` pode remover pacotes para completar a atualização, e por isso exige leitura ainda mais atenta da tela de confirmação.

**Questão 10 – alternativa d.** Um pacote segurado é ignorado por `upgrade` e por `full-upgrade`, e portanto não recebe nenhuma atualização, nem mesmo as de segurança. Por isso a retenção deve ser temporária, registrada e revisada periodicamente com `apt-mark showhold`.

**Questão 11 – alternativa a.** O núcleo é carregado na inicialização e permanece na memória enquanto o sistema está ligado. A atualização instala o novo núcleo no disco, ao lado do antigo, mas ele só passa a ser usado no próximo *boot*. O arquivo `/var/run/reboot-required`, quando presente, sinaliza essa necessidade.

**Questão 12 – alternativa c.** Não se pula versão em uma atualização entre versões: o caminho suportado é sempre de uma versão para a seguinte, pelo procedimento oficial da distribuição. As demais alternativas são etapas recomendadas do planejamento.

**Questão 13 – alternativa b.** O `apt-key` colocava as chaves em um chaveiro global, aceito para verificar qualquer repositório da máquina. Assim, a chave de um terceiro poderia validar pacotes que se passassem por oficiais. O método atual guarda cada chave em arquivo próprio, em `/etc/apt/keyrings`, e a vincula a um único repositório com `signed-by`.

**Questão 14 – alternativa e.** O comando `sudo dpkg --configure -a` conclui a configuração de todos os pacotes que ficaram desempacotados e não configurados. Em seguida, convém executar `sudo apt --fix-broken install`. Apagar arquivos de trava não repara nada e pode corromper o banco de dados.

**Questão 15 – alternativa d.** O código `NO_PUBKEY` informa que o APT não encontrou a chave pública necessária para verificar a assinatura daquele repositório. A correção é reinstalar a chave a partir da fonte oficial, conferindo o caminho indicado em `signed-by` e as permissões do arquivo, ou remover o repositório se ele não for mais necessário. Desligar a verificação anula a proteção.

**Questão 16 – alternativa b.** O espaço em `/boot` é liberado removendo núcleos antigos pelo sistema de pacotes, para que os scripts de manutenção atualizem o menu de inicialização. Antes, identifica-se com `uname -r` o núcleo em uso, que não pode ser removido. Apagar arquivos com `rm` deixa o banco de dados em desacordo com o disco.

**Questão 17 – alternativa d.** No confinamento clássico, o snap não fica isolado: tem acesso ao sistema como um programa instalado por meios tradicionais. Por isso a instalação exige a opção explícita `--classic`, e convém conferir o editor do pacote antes de aceitá-la.

**Questão 18 – alternativa a.** Os *runtimes* são bases padronizadas de bibliotecas sobre as quais os aplicativos Flatpak rodam. Como vários aplicativos compartilham o mesmo *runtime*, a duplicação é reduzida. Os servidores são os remotos, e os dados dos aplicativos ficam em `~/.var/app`.

**Questão 19 – alternativa e.** Na família Fedora, `dnf upgrade` renova os metadados e atualiza o sistema, e `rpm -ql` lista os arquivos de um pacote instalado, como faz o `dpkg -L` no Debian. As outras alternativas misturam comandos do Zypper, do Pacman e do próprio APT.

**Questão 20 – alternativa c.** A proteção existe para impedir que o `pip` grave bibliotecas nos diretórios administrados pelo APT. As saídas adequadas são instalar o pacote da distribuição com prefixo `python3-`, criar um ambiente virtual no diretório pessoal ou, para aplicativos de linha de comando, usar o `pipx`.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** Os arquivos do programa são o conteúdo que será copiado para o sistema (executáveis, bibliotecas, documentação, configurações), já organizados com os caminhos de destino. Os metadados, no arquivo `control`, descrevem o pacote: nome, versão, arquitetura, descrição e relações com outros pacotes. Os scripts de manutenção (`preinst`, `postinst`, `prerm`, `postrm`) são executados pelo sistema, como root, antes e depois da instalação e da remoção, para tarefas como criar usuários de sistema ou iniciar serviços.

**Questão 2.** `nano` é o nome do pacote; `8.4-1` é a versão, composta pela versão do programa original (8.4) e pela revisão do empacotamento na distribuição (1); `amd64` é a arquitetura de processador para a qual o pacote foi compilado.

**Questão 3.** Alternativa c. Recomendações são instaladas por padrão e podem ser dispensadas com `--no-install-recommends`. Sugestões são apenas informadas; dependências são obrigatórias; `Conflicts` indica pacotes que não podem coexistir; `Provides` indica que o pacote oferece a função associada a outro nome.

**Questão 4.** O APT trabalha com repositórios: mantém os índices, resolve dependências, baixa os pacotes e verifica assinaturas. O `dpkg` trabalha com arquivos `.deb` locais: extrai os arquivos, executa os scripts de manutenção e mantém o banco de dados de pacotes instalados. Exemplo de tarefa exclusiva do APT: calcular e baixar as dependências. Exemplo de tarefa executada pelo `dpkg`: desempacotar e configurar o pacote.

**Questão 5.** Tipo: `deb` (pacotes binários). Endereço: `http://deb.debian.org/debian`. Suíte: `trixie-updates` (atualizações da versão estável de codinome trixie). Componentes: `main` e `contrib`.

**Questão 6.** O `apt` foi projetado para uso interativo: tem saída mais amigável, barra de progresso e padrões convenientes, mas o seu comportamento e o formato da sua saída podem mudar entre versões. O `apt-get` mantém uma interface estável ao longo do tempo, o que é necessário para scripts, que dependem de comportamento previsível.

**Questão 7.** A autenticidade não depende do servidor. O arquivo `Release` de cada suíte é assinado com a chave privada da distribuição e contém os resumos criptográficos dos índices; os índices contêm os resumos de cada pacote. Um espelho que alterasse um pacote faria o resumo divergir do índice; se alterasse o índice, este divergiria do `Release`; e o `Release` não pode ser alterado sem invalidar a assinatura, que o espelho não consegue refazer por não ter a chave privada.

**Questão 8.** Alternativa b. Os índices ficam em `/var/lib/apt/lists/`. O diretório `/var/cache/apt/archives/` guarda os arquivos `.deb` baixados, e `/etc/apt/`, a configuração.

## Aula 2

**Questão 1.** O `apt update` apenas renova a lista de pacotes disponíveis nos repositórios. Para que os programas instalados sejam atualizados, é preciso executar em seguida `sudo apt upgrade`. Depois do `update`, o sistema apenas sabe que há versões novas.

**Questão 2.** Alternativa b. O `apt show` exibe a ficha do pacote, com versão, tamanho, dependências, descrição longa e o campo `APT-Sources`, que indica o repositório de origem.

**Questão 3.** O `apt remove` desinstala o pacote, mas mantém os arquivos de configuração de sistema em `/etc`; o `apt purge` remove também esses arquivos. Nenhum dos dois apaga os arquivos e as preferências que o programa gravou no diretório pessoal dos usuários, nem as dependências automáticas que ficaram sem uso (para estas, usa-se `apt autoremove`).

**Questão 4.** Indica, muito provavelmente, um conflito de dependências: o programa pedido é incompatível com pacotes instalados, em geral por vir de um repositório inadequado. A resposta deve ser "não". Em seguida, convém simular com `-s`, verificar a origem do pacote com `apt policy` e revisar os arquivos de fontes.

**Questão 5.** Sem um caminho, o APT interpreta o argumento como nome de pacote e o procura nos índices dos repositórios, onde não existe. Para indicar um arquivo local, é preciso informar o caminho: `sudo apt install ./programa.deb` (ou o caminho absoluto).

**Questão 6.** Alternativa c. `dpkg -L` lista os arquivos de um pacote; `dpkg -S` informa o pacote dono de um arquivo; `dpkg -l` mostra se o pacote está instalado e em que estado.

**Questão 7.** É um pacote que não foi pedido pelo usuário e entrou no sistema apenas para satisfazer a dependência de outro. Quando nenhum pacote instalado depende mais dele, pode ser removido com `sudo apt autoremove`, que deve ser confirmado depois da leitura da lista.

**Questão 8.** No arquivo `/var/log/apt/history.log` (e nas versões rotacionadas e compactadas, `history.log.N.gz`, pesquisáveis com `zgrep`). Cada bloco traz a data, a linha de comando, o usuário solicitante e os pacotes instalados, atualizados ou removidos.

## Aula 3

**Questão 1.** Porque as distribuições estáveis congelam as versões dos programas no lançamento. As atualizações posteriores trazem apenas correções de segurança e de defeitos importantes, adaptadas pela equipe da distribuição para a versão congelada. Como a versão do programa não muda, o comportamento, os arquivos de configuração e os formatos de dados permanecem os mesmos.

**Questão 2.** Alternativa b. O `upgrade` nunca remove pacotes instalados; o `full-upgrade` pode removê-los quando isso é necessário para concluir a atualização.

**Questão 3.** O recomendado é pressionar `D` para ver as diferenças entre a versão local e a nova e decidir com base nelas: manter a versão local (`N`) quando as diferenças são alterações feitas de propósito, ou instalar a do pacote (`Y`) quando a versão nova é necessária ou a local não tem alterações relevantes. A versão não escolhida não é perdida: fica salva ao lado, com o sufixo `.dpkg-dist` (a nova, quando se mantém a local) ou `.dpkg-old` (a antiga, quando se instala a nova).

**Questão 4.** Situações: uma versão nova com defeito que atrapalha o trabalho, depois de se voltar à versão anterior; um equipamento ou sistema homologado com uma versão específica de um componente. Riscos: o pacote deixa de receber correções de segurança; outros pacotes que dependem de versões mais novas dele também ficam parados; a retenção pode ser esquecida e tornar-se permanente.

**Questão 5.** Porque o núcleo é carregado na memória durante a inicialização e não é substituído com o sistema em funcionamento; o novo núcleo é instalado no disco e só é carregado no próximo *boot*. O comando `uname -r` mostra a versão do núcleo em uso, que pode ser comparada com os pacotes `linux-image` instalados.

**Questão 6.** Alternativa c. O `apt clean` esvazia o diretório `/var/cache/apt/archives/` sem afetar os programas instalados.

**Questão 7.** Argumentos possíveis: por padrão, as atualizações automáticas cobrem as correções de segurança, e as demais continuam dependendo do `apt upgrade` manual; elas não respondem a perguntas nem tomam decisões, de modo que algumas pendências precisam de intervenção; dependem de a máquina estar ligada e conectada; não reiniciam o sistema por padrão, e o núcleo novo só vale após a reinicialização; não cuidam de formatos fora do APT, da revisão de retenções, do espaço em disco nem do fim do suporte da versão.

**Questão 8.** Uma sequência adequada: ler as notas de lançamento da versão de destino; fazer cópia de segurança dos dados e das configurações e testar a restauração; atualizar completamente a versão atual e reiniciar; remover retenções e desativar repositórios de terceiros; verificar espaço em disco e garantir energia e conexão estáveis. Só então se executa o procedimento oficial da distribuição, uma versão de cada vez.

## Aula 4

**Questão 1.** Porque os pacotes de um repositório configurado são instalados e atualizados pelo APT com privilégio de root, e os seus scripts de manutenção executam com esse privilégio. Quem controla o repositório pode, portanto, executar qualquer coisa na máquina a cada atualização. Além disso, o repositório pode substituir bibliotecas da distribuição por versões próprias, afetando outros programas.

**Questão 2.** O `apt-key` adicionava a chave a um chaveiro global, válido para todos os repositórios; a chave de um terceiro podia validar pacotes com nomes de pacotes oficiais. No método atual, cada chave fica em um arquivo próprio em `/etc/apt/keyrings`, e o arquivo de fontes do repositório indica, com `signed-by`, que apenas aquela chave vale para ele. A confiança fica restrita ao repositório correspondente.

**Questão 3.** Alternativa c. A trava indica que outro programa está usando o sistema de pacotes. Deve-se aguardar e, se necessário, identificar o processo (loja gráfica, atualizações automáticas, outro terminal). Apagar a trava pode corromper o banco de dados.

**Questão 4.** Primeiro, `sudo dpkg --configure -a`, que conclui a configuração dos pacotes que ficaram pela metade. Depois, `sudo apt --fix-broken install`, que completa dependências e instalações pendentes. Por fim, repete-se a atualização (`sudo apt update && sudo apt upgrade`) e, opcionalmente, confere-se com `dpkg --audit`.

**Questão 5.** Significa que o APT não dispõe da chave pública necessária para verificar a assinatura do repositório indicado. Causas possíveis: o repositório foi adicionado sem a chave; o campo `signed-by` aponta para um arquivo errado, inexistente ou sem permissão de leitura; o fornecedor trocou a chave. Não se deve desligar a verificação porque é ela que garante que os pacotes vêm de quem dizem vir e não foram alterados; sem ela, qualquer arquivo colocado no caminho seria aceito e instalado como root.

**Questão 6.** Alternativa b. O PPA não tem diretório para o codinome da nova versão, de modo que o APT não encontra o arquivo `Release` no endereço montado. A solução é remover ou desativar o PPA, ou aguardar que o mantenedor publique pacotes para a nova versão.

**Questão 7.** O `dpkg -i` instala apenas o arquivo indicado e não busca dependências; se faltarem, o pacote fica desempacotado e não configurado, e é preciso reparar com `sudo apt --fix-broken install`. O `apt install ./arquivo.deb` lê as dependências do arquivo, busca-as nos repositórios, apresenta o plano completo para confirmação e instala tudo na ordem correta.

**Questão 8.** Procedimento: medir com `df -h /boot`; identificar o núcleo em uso com `uname -r` e listar os instalados com `dpkg -l 'linux-image*'`; tentar `sudo apt autoremove --purge`; se o APT estiver impedido por um pacote meio instalado, remover com `sudo dpkg --purge` um núcleo antigo que não esteja em uso, executar `sudo apt --fix-broken install` e, então, o `autoremove`. O que não se deve fazer: apagar arquivos de `/boot` com `rm` e remover o núcleo em execução.

## Aula 5

**Questão 1.** Problemas possíveis: a necessidade de empacotar o mesmo programa para cada distribuição e versão; o congelamento de versões nas distribuições estáveis, que impede o acesso a recursos recentes dos aplicativos; a ausência de isolamento, que dá ao aplicativo acesso a tudo o que o usuário acessa. O empacotamento com dependências faz o mesmo pacote funcionar em várias distribuições e em versão atual, sem depender das bibliotecas do sistema; o isolamento (*sandbox*) restringe o que o aplicativo pode ver e fazer.

**Questão 2.** Alternativa b. O canal combina uma trilha e um nível de risco (`stable`, `candidate`, `beta`, `edge`); para o uso cotidiano, indica-se o `stable`.

**Questão 3.** Significa aceitar que o snap rode em confinamento clássico, isto é, sem isolamento, com o mesmo acesso de um programa tradicional. Antes de aceitar, deve-se verificar com `snap info` quem é o editor do pacote e se a conta é verificada ou pertence ao próprio desenvolvedor do programa.

**Questão 4.** Os *runtimes* são bases padronizadas de bibliotecas sobre as quais os aplicativos rodam; são baixados uma vez e compartilhados por todos os aplicativos que os utilizam, o que torna o formato independente da distribuição e reduz a duplicação. O comando `flatpak uninstall --unused` remove os *runtimes* que não são mais usados por nenhum aplicativo instalado.

**Questão 5.** Erros: baixar o arquivo de um site de *downloads*, e não do site oficial do projeto, sem possibilidade de conferir a procedência; e executá-lo com `sudo`, dando privilégio de administrador a um executável que não precisa dele. Procedimento correto: baixar do site oficial, conferir o resumo SHA-256 quando publicado, dar permissão de execução com `chmod +x`, executar como usuário comum e acompanhar manualmente as atualizações.

**Questão 6.** Alternativa c. O `dnf upgrade` verifica e renova os metadados dos repositórios automaticamente e, em seguida, atualiza os pacotes.

**Questão 7.** Porque o `pip` gravaria bibliotecas nos diretórios do sistema, administrados pelo APT, sobrepondo versões testadas pela distribuição sem que o banco de dados do `dpkg` registre a alteração; ferramentas do sistema escritas em Python podem deixar de funcionar. Alternativas: instalar o pacote `python3-nome` pelo APT; criar um ambiente virtual com `python3 -m venv` no diretório pessoal; usar o `pipx` para aplicativos de linha de comando.

**Questão 8.** Ordem sugerida: (II) repositório oficial, por ser integrado, verificado e atualizado junto com o sistema; (III) Flatpak verificado, quando a versão recente é necessária, por ter verificação de editor, atualização por comando e isolamento; (I) AppImage do site oficial, que funciona, mas depende de conferência e de atualização manuais e não tem isolamento; (IV) código-fonte compilado, como último recurso, por não ter registro, atualização nem remoção automatizados.
