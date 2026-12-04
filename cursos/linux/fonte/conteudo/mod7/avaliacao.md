Esta avaliação verifica a sua compreensão do Módulo 7. São 20 questões objetivas, quatro para cada aula, com cinco alternativas e apenas uma correta. Cada questão vale 0,5 ponto, totalizando 10 pontos; para ser aprovado, você precisa acertar pelo menos 70% da prova, isto é, 14 questões. O tempo sugerido é de 60 minutos. Responda sem consultar a apostila nem o terminal e só depois confira as suas respostas no gabarito comentado, relendo as seções correspondentes às questões que errar.

**Questão 1.** Um arquivo `.deb` é composto por três partes. Qual alternativa as identifica corretamente?
a) Código-fonte, compilador e executável.
b) Índice do repositório, chave pública e assinatura.
c) Arquivos do programa, metadados e scripts de manutenção.
d) Núcleo, bibliotecas e ambiente gráfico.
e) Cache, lista de espelhos e arquivo de fontes.

**Questão 2.** Sobre a divisão de trabalho entre o APT e o `dpkg`, é correto afirmar que:
a) o APT consulta repositórios, resolve dependências e baixa os pacotes, enquanto o `dpkg` instala os arquivos `.deb` e mantém o banco de dados local.
b) o `dpkg` consulta repositórios e resolve dependências, enquanto o APT apenas extrai os arquivos.
c) os dois fazem exatamente o mesmo trabalho, sendo o `dpkg` a versão gráfica do APT.
d) o APT só funciona em servidores, e o `dpkg`, apenas em computadores pessoais.
e) o `dpkg` verifica as assinaturas dos repositórios, e o APT executa os scripts de manutenção.

**Questão 3.** No bloco deb822 abaixo, o que indica o campo `Suites`?

```
Types: deb
URIs: http://deb.debian.org/debian
Suites: trixie trixie-updates
Components: main non-free-firmware
```

a) Os espelhos de onde os pacotes serão baixados.
b) As arquiteturas de processador aceitas.
c) As categorias de licença dos pacotes.
d) As chaves usadas para verificar as assinaturas.
e) As versões da distribuição, e suas variantes, das quais os índices serão obtidos.

**Questão 4.** Um usuário teme usar um espelho mantido por uma universidade porque "alguém poderia trocar os pacotes no servidor". A cadeia de confiança do APT responde a essa preocupação porque:
a) os espelhos são auditados diariamente pela distribuição.
b) o arquivo de índice geral é assinado pela distribuição e contém os resumos criptográficos que permitem detectar qualquer alteração nos índices e nos pacotes.
c) os pacotes só podem ser baixados por HTTPS, o que impede alterações no servidor.
d) cada espelho assina os pacotes com a sua própria chave.
e) o `dpkg` compara cada arquivo instalado com uma cópia guardada no cache.

**Questão 5.** O que faz, de fato, o comando `sudo apt update`?
a) Instala as versões mais novas de todos os programas.
b) Atualiza apenas o núcleo do sistema.
c) Remove os pacotes que não são mais necessários.
d) Renova as cópias locais dos índices dos repositórios, sem instalar nem atualizar programas.
e) Apaga os arquivos `.deb` guardados no cache.

**Questão 6.** Maria removeu um programa com `sudo apt remove` e, semanas depois, percebeu que os arquivos de configuração dele continuavam em `/etc`. Para eliminar também esses arquivos, ela deve usar:
a) `sudo apt autoremove`
b) `sudo apt purge NOME`
c) `sudo apt clean`
d) `sudo apt install --reinstall NOME`
e) `sudo dpkg -L NOME`

**Questão 7.** Ao instalar um programa, a tela de confirmação do APT mostra, entre outras informações, uma lista com dezenas de pacotes sob o título de pacotes que serão REMOVIDOS. A conduta adequada é:
a) responder "não", pois a lista indica um conflito de dependências que precisa ser investigado antes de qualquer alteração.
b) responder "sim", pois o APT só remove pacotes desnecessários.
c) repetir o comando com a opção `-y`, para evitar a pergunta.
d) apagar o cache de pacotes e tentar novamente.
e) reiniciar o computador durante a operação.

**Questão 8.** Qual comando informa a que pacote pertence o arquivo `/usr/bin/tree`?
a) `dpkg -L /usr/bin/tree`
b) `apt show /usr/bin/tree`
c) `dpkg -S /usr/bin/tree`
d) `apt list /usr/bin/tree`
e) `dpkg -l /usr/bin/tree`

**Questão 9.** A diferença essencial entre `apt upgrade` e `apt full-upgrade` é que:
a) o primeiro atualiza apenas pacotes de segurança, e o segundo, todos os pacotes.
b) o primeiro exige `sudo`, e o segundo, não.
c) o primeiro renova os índices, e o segundo, não.
d) o primeiro funciona no Debian, e o segundo, apenas no Ubuntu.
e) o primeiro nunca remove pacotes instalados, enquanto o segundo pode removê-los para completar a atualização.

**Questão 10.** Um técnico executou `sudo apt-mark hold cups` para contornar um defeito de impressão e esqueceu o assunto. Qual é a principal consequência dessa retenção esquecida?
a) O pacote será removido na próxima execução de `apt autoremove`.
b) O sistema deixará de inicializar.
c) O APT passará a recusar a instalação de qualquer outro pacote.
d) O pacote deixará de receber atualizações, inclusive as correções de segurança.
e) O cache de pacotes crescerá indefinidamente.

**Questão 11.** Depois de uma atualização que incluiu um novo núcleo, o comando `uname -r` continua mostrando a versão antiga. Isso acontece porque:
a) o núcleo novo só entra em uso depois que o computador é reiniciado.
b) a atualização falhou e precisa ser repetida.
c) o comando `uname -r` mostra a versão do APT, e não a do núcleo.
d) o núcleo antigo precisa ser removido à mão do diretório `/boot`.
e) o pacote do núcleo está marcado como automático.

**Questão 12.** Entre as providências a seguir, qual NÃO faz parte de um bom planejamento para a atualização entre versões da distribuição?
a) Ler as notas de lançamento da versão de destino.
b) Fazer cópia de segurança dos dados e testá-la.
c) Trocar o codinome nos arquivos de fontes e pular diretamente duas versões, para ganhar tempo.
d) Deixar a versão atual totalmente atualizada antes de começar.
e) Desativar os repositórios de terceiros.

**Questão 13.** O comando `apt-key` foi abandonado porque:
a) era lento ao baixar chaves de servidores distantes.
b) as chaves adicionadas por ele valiam para todos os repositórios configurados, permitindo que um repositório de terceiros fosse aceito como fonte de pacotes oficiais.
c) só funcionava no Ubuntu.
d) apagava as chaves da distribuição a cada uso.
e) exigia que os repositórios usassem HTTPS.

**Questão 14.** Após uma queda de energia durante uma instalação, o APT exibe a mensagem de que o `dpkg` foi interrompido. O primeiro comando de reparo a executar é:
a) `sudo rm /var/lib/dpkg/lock-frontend`
b) `sudo apt clean`
c) `sudo apt-mark unhold`
d) `sudo dpkg-reconfigure tzdata`
e) `sudo dpkg --configure -a`

**Questão 15.** Durante o `apt update`, aparece um aviso com o código `NO_PUBKEY` para um repositório de terceiros. A interpretação e a conduta corretas são:
a) o repositório está fora do ar; deve-se trocar de espelho.
b) o disco está cheio; deve-se executar `apt clean`.
c) outro gerenciador está em uso; deve-se aguardar.
d) o APT não dispõe da chave pública para verificar aquele repositório; deve-se obter a chave atual na fonte oficial e conferir o `signed-by`, ou remover o repositório.
e) a assinatura é desnecessária; deve-se marcar o repositório com `trusted=yes`.

**Questão 16.** A partição `/boot` encheu, e a atualização do núcleo falhou. Qual procedimento é adequado?
a) Apagar com `rm` os arquivos mais antigos de `/boot`.
b) Identificar o núcleo em uso com `uname -r` e remover núcleos antigos pelo sistema de pacotes, concluindo com o reparo e com o `autoremove`.
c) Remover o núcleo indicado por `uname -r`, por ser o mais antigo.
d) Desligar a verificação de assinaturas para reduzir o tamanho dos pacotes.
e) Formatar a partição `/boot` e reiniciar.

**Questão 17.** No Snap, a opção `--classic`, exigida na instalação de alguns pacotes, significa que:
a) o snap será instalado em uma versão antiga.
b) o snap não receberá atualizações automáticas.
c) o snap será convertido em pacote `.deb`.
d) o snap rodará sem o confinamento estrito, com acesso ao sistema semelhante ao de um programa tradicional.
e) o snap só poderá ser executado pelo root.

**Questão 18.** No Flatpak, os *runtimes* são:
a) conjuntos padronizados de bibliotecas compartilhados por vários aplicativos.
b) cópias de segurança dos dados dos aplicativos.
c) as permissões de acesso à rede e aos arquivos.
d) os servidores de onde os aplicativos são baixados.
e) os atalhos criados no menu do ambiente gráfico.

**Questão 19.** Considere as tarefas "atualizar o sistema" e "listar os arquivos instalados por um pacote". Os comandos correspondentes na família Fedora são, respectivamente:
a) `zypper update` e `pacman -Ql`
b) `dnf refresh` e `rpm -qa`
c) `pacman -Syu` e `rpm -qf`
d) `apt upgrade` e `dpkg -L`
e) `dnf upgrade` e `rpm -ql`

**Questão 20.** Em um Debian ou Ubuntu atual, a tentativa de instalar uma biblioteca com `pip` fora de um ambiente isolado resulta em erro de ambiente gerenciado externamente. A conduta recomendada é:
a) usar a opção que desliga a proteção, com `sudo`.
b) remover o Python do sistema e instalar outro a partir do código-fonte.
c) instalar o pacote `python3-` correspondente pelo APT ou usar um ambiente virtual no diretório pessoal.
d) converter a biblioteca em pacote `.rpm`.
e) adicionar um PPA qualquer que contenha a biblioteca.
