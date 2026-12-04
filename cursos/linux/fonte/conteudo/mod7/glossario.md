**AppImage**: formato universal em que um único arquivo executável contém o aplicativo e as bibliotecas de que ele precisa. Dispensa instalação, mas não oferece atualização automática nem isolamento por padrão.

**APT**: sigla de *Advanced Package Tool*, o sistema de gerenciamento de pacotes de alto nível da família Debian. Consulta repositórios, resolve dependências, baixa e verifica pacotes e aciona o `dpkg` para instalá-los.

**Arquitetura**: família de processadores para a qual um pacote binário foi compilado, como `amd64` ou `arm64`. Pacotes marcados como `all` servem a qualquer arquitetura.

**Assinatura digital**: marca criptográfica produzida com uma chave privada, que permite a qualquer pessoa, com a chave pública correspondente, confirmar a origem e a integridade de um arquivo.

**Backports**: suíte oficial do Debian com versões mais novas de alguns programas, recompiladas para a versão estável. Os pacotes só são instalados de lá quando pedidos explicitamente.

**Cache de pacotes**: diretório `/var/cache/apt/archives/`, em que o APT guarda os arquivos `.deb` baixados. Pode ser esvaziado com `apt clean` sem afetar os programas instalados.

**Canal**: no Snap, combinação de trilha e nível de risco (`stable`, `candidate`, `beta` ou `edge`) que determina qual versão de um snap o sistema acompanha.

**Chave pública**: parte divulgável de um par de chaves criptográficas, usada pelo APT para verificar as assinaturas de um repositório. As chaves adicionadas pelo administrador ficam em `/etc/apt/keyrings/`.

**Codinome**: nome que identifica uma versão da distribuição, como `trixie` no Debian 13. É usado nos arquivos de fontes para indicar a suíte.

**Componente**: subdivisão de um repositório conforme a licença e o suporte dos pacotes, como `main`, `contrib` e `non-free` no Debian ou `main`, `restricted`, `universe` e `multiverse` no Ubuntu.

**Confinamento**: no Snap, o nível de isolamento de um aplicativo. No modo estrito, o acesso ao sistema ocorre apenas por interfaces autorizadas; no modo clássico, não há isolamento.

**deb822**: formato de arquivo de fontes do APT, com extensão `.sources`, em que cada repositório é descrito por um bloco de campos como `Types`, `URIs`, `Suites`, `Components` e `Signed-By`.

**Dependência**: relação em que um pacote exige a presença de outro para funcionar. É declarada no campo `Depends` dos metadados e resolvida automaticamente pelo APT.

**DNF**: gerenciador de pacotes de alto nível da família Red Hat (Fedora, RHEL e derivadas), com papel equivalente ao do APT.

**dpkg**: ferramenta de baixo nível da família Debian, que instala, configura e remove arquivos `.deb` e mantém o banco de dados de pacotes instalados em `/var/lib/dpkg`.

**Espelho**: servidor que mantém uma cópia sincronizada de um repositório, para distribuir a carga e aproximar os arquivos dos usuários. Em inglês, *mirror*.

**Flathub**: principal repositório (remoto) de aplicativos no formato Flatpak, mantido pela comunidade.

**Flatpak**: formato universal de pacotes voltado a aplicativos gráficos, baseado em remotos, *runtimes* compartilhados e execução em *sandbox* com permissões declaradas.

**Full-upgrade**: operação do APT que atualiza todos os pacotes e, se necessário, remove pacotes instalados para completar a atualização. Na interface antiga, chama-se `dist-upgrade`.

**Hold**: marca de retenção aplicada com `apt-mark hold`, que impede a atualização de um pacote até ser retirada com `apt-mark unhold`.

**Índice de pacotes**: arquivo que descreve os pacotes disponíveis em um repositório. As cópias locais ficam em `/var/lib/apt/lists/` e são renovadas com `apt update`.

**Metadados**: informações que descrevem um pacote, como nome, versão, arquitetura, descrição e relações com outros pacotes, guardadas no arquivo `control`.

**Metapacote**: pacote quase sem arquivos próprios, cuja função é puxar, por dependência, um conjunto de outros pacotes, como um ambiente gráfico completo.

**Pacman**: gerenciador de pacotes do Arch Linux e de suas derivadas, conhecido pela sintaxe baseada em letras, como `-S`, `-R` e `-Q`.

**Pacote**: arquivo que reúne os arquivos de um programa, os metadados que o descrevem e os scripts de manutenção. Na família Debian, tem a extensão `.deb`.

**Pacote automático**: pacote instalado apenas para satisfazer a dependência de outro. Quando fica sem uso, pode ser removido com `apt autoremove`.

**Pacote quebrado**: pacote instalado ou desempacotado sem que as suas dependências estejam satisfeitas ou sem que a configuração tenha sido concluída.

**Pinning**: técnica de alterar as prioridades que o APT atribui às versões e às origens dos pacotes, por meio de arquivos em `/etc/apt/preferences.d/`.

**PPA**: sigla de *Personal Package Archive*, repositório pessoal hospedado no Launchpad e destinado ao Ubuntu, mantido por indivíduos ou grupos sem a revisão dos repositórios oficiais.

**Purge**: remoção de um pacote junto com os seus arquivos de configuração de sistema, feita com `apt purge` ou `dpkg -P`.

**Release (arquivo)**: índice geral de uma suíte, assinado pela distribuição, que contém os resumos criptográficos dos demais índices. Quando a assinatura vem embutida, chama-se `InRelease`.

**Repositório**: servidor ou diretório que armazena pacotes de forma organizada, com índices e assinaturas, de onde o gerenciador de pacotes os obtém.

**Resumo criptográfico**: sequência de caracteres calculada a partir do conteúdo de um arquivo, que muda completamente diante de qualquer alteração. Também chamado de *hash*.

**RPM**: formato de pacote da família Red Hat e do openSUSE, e nome da ferramenta de baixo nível correspondente, com papel equivalente ao do `dpkg`.

**Runtime**: no Flatpak, conjunto padronizado de bibliotecas sobre o qual os aplicativos rodam, compartilhado entre vários aplicativos.

**Sandbox**: ambiente de execução restrito, em que um aplicativo enxerga apenas os recursos do sistema que lhe foram autorizados.

**Scripts de manutenção**: programas incluídos no pacote (`preinst`, `postinst`, `prerm` e `postrm`) e executados como root antes e depois da instalação e da remoção.

**SecureApt**: nome dado, na documentação do Debian, ao mecanismo de verificação de assinaturas do APT, que garante a origem e a integridade dos pacotes.

**Signed-By**: campo do arquivo de fontes (ou opção `signed-by`, no formato de uma linha) que vincula um repositório ao arquivo de chave usado para verificá-lo.

**Snap**: formato universal de pacotes desenvolvido pela Canonical, gerenciado pelo serviço snapd, com loja central, canais, atualização automática e confinamento.

**sources.list**: arquivo clássico, em `/etc/apt/`, que lista os repositórios no formato de uma linha por fonte. Arquivos adicionais ficam em `/etc/apt/sources.list.d/`.

**Suíte**: nome que identifica, no repositório, uma versão da distribuição ou uma de suas variantes, como `trixie`, `trixie-updates` e `trixie-security`.

**Trava**: mecanismo que impede dois programas de alterar o banco de dados de pacotes ao mesmo tempo. Em inglês, *lock*.

**unattended-upgrades**: programa que instala atualizações automaticamente, em segundo plano, cobrindo por padrão as correções de segurança.

**Zypper**: gerenciador de pacotes de alto nível do openSUSE e do SUSE Linux Enterprise, que trabalha com pacotes RPM.
