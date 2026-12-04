Esta avaliação é composta de 20 questões objetivas, quatro referentes a cada aula do módulo. Cada questão tem cinco alternativas e apenas uma correta, e vale 0,5 ponto, totalizando 10 pontos. Para aprovação, é necessário acertar no mínimo 70% da avaliação, o que corresponde a 14 questões. O tempo sugerido é de 60 minutos. Responda sem consultar a apostila e, depois, confira suas respostas no gabarito comentado, relendo os trechos das aulas indicadas para as questões em que tiver errado.

**Questão 1.** Considerando a distinção entre kernel, sistema operacional e distribuição, é correto afirmar que uma distribuição Linux é:
a) o programa que gerencia diretamente o processador, a memória e os dispositivos.
b) o conjunto de ferramentas do Projeto GNU, sem o kernel.
c) o sistema completo, que reúne o kernel a ferramentas, gerenciador de pacotes, instalador e política de manutenção.
d) o ambiente gráfico escolhido pelo usuário após a instalação.
e) a versão do kernel publicada pelo projeto original, sem modificações.

**Questão 2.** Em uma máquina, o arquivo `/etc/os-release` traz os campos `ID=ubuntu` e `ID_LIKE=debian`. Essa informação indica que:
a) a distribuição instalada é o Ubuntu, aparentada com o Debian, e usa o mesmo formato de pacotes.
b) a máquina tem duas distribuições instaladas em inicialização dupla.
c) o Ubuntu está configurado para usar os repositórios do Debian.
d) a distribuição instalada é o Debian, com aparência de Ubuntu.
e) o kernel em uso foi compilado pelo Projeto Debian.

**Questão 3.** Uma pequena clínica precisa de um computador de recepção que funcione do mesmo modo por anos, com correções de segurança e sem mudanças de comportamento. O modelo de lançamento mais adequado é:
a) atualização contínua, pois dispensa reinstalação.
b) versão intermediária de ciclo curto, por ter o número mais alto.
c) ramo de desenvolvimento, por receber correções antes.
d) qualquer um, pois o modelo de lançamento não afeta a manutenção.
e) versão de suporte de longo prazo, por ser versão fixa com manutenção estendida.

**Questão 4.** Uma pessoa com notebook de processador Intel de 64 bits encontra, na página de download, imagens identificadas como amd64 e arm64. Ela deve baixar:
a) arm64, pois amd64 serve apenas para processadores da AMD.
b) amd64, nome dado à arquitetura de 64 bits dos processadores Intel e AMD.
c) qualquer uma, pois as imagens funcionam em todas as arquiteturas.
d) nenhuma, pois processadores Intel exigem imagem identificada como i386.
e) arm64, pois é a arquitetura dos notebooks em geral.

**Questão 5.** O Contrato Social Debian e as diretrizes que o acompanham estabelecem, entre outros pontos, que:
a) o projeto pode ocultar relatos de falhas para proteger sua reputação.
b) o sistema só pode ser usado para fins não comerciais.
c) programas não livres são proibidos nos servidores do projeto.
d) o sistema Debian é composto de software livre, e programas que não atendem às diretrizes ficam em áreas separadas do repositório.
e) as decisões técnicas cabem à empresa que patrocina o projeto.

**Questão 6.** No Debian, um pacote novo percorre os ramos na seguinte ordem até chegar aos usuários da versão publicada:
a) estável, teste, instável.
b) instável, teste, estável.
c) teste, instável, estável.
d) estável, instável, teste.
e) teste, estável, instável.

**Questão 7.** Sobre a cadência de versões do Ubuntu, é correto afirmar que:
a) as versões LTS são publicadas a cada dois anos e recebem cinco anos de manutenção padrão, enquanto as intermediárias recebem nove meses.
b) todas as versões são LTS e recebem dez anos de manutenção padrão.
c) as versões intermediárias são publicadas a cada dois anos e recebem cinco anos de manutenção.
d) não há calendário; as versões saem quando ficam prontas.
e) as versões LTS são publicadas a cada seis meses e recebem nove meses de manutenção.

**Questão 8.** Um programa está no componente universe do repositório do Ubuntu. Isso significa que ele é:
a) software proprietário mantido pela Canonical.
b) software livre mantido e suportado diretamente pela Canonical.
c) um *driver* proprietário necessário a dispositivos.
d) software com restrições de licença mantido pela comunidade.
e) software livre mantido pela comunidade.

**Questão 9.** No processo de desenvolvimento da família Red Hat, a ordem correta das etapas é:
a) Red Hat Enterprise Linux, CentOS Stream, Fedora.
b) CentOS Stream, Fedora, Red Hat Enterprise Linux.
c) Fedora, CentOS Stream, Red Hat Enterprise Linux.
d) Fedora, Red Hat Enterprise Linux, CentOS Stream.
e) CentOS Stream, Red Hat Enterprise Linux, Fedora.

**Questão 10.** Sobre o CentOS, assinale a alternativa correta.
a) O CentOS Linux 8 chegou ao fim de vida em 30 de junho de 2024, e o CentOS Linux 7, em 31 de dezembro de 2021.
b) O CentOS Stream é uma reconstrução que reproduz o produto corporativo depois de cada lançamento.
c) O CentOS Linux continua sendo mantido, em paralelo ao CentOS Stream.
d) O CentOS Linux 8 chegou ao fim de vida em 31 de dezembro de 2021, e o CentOS Linux 7, em 30 de junho de 2024.
e) O projeto CentOS foi encerrado por completo, e o nome deixou de existir.

**Questão 11.** Um administrador configura um servidor web em uma distribuição da família Red Hat, confere as permissões tradicionais dos arquivos e, mesmo assim, o serviço recebe "permissão negada" ao ler uma pasta. A conduta adequada é:
a) verificar se o SELinux está bloqueando o acesso, consultar os registros e corrigir o rótulo ou a política.
b) desativar definitivamente o SELinux, como recomendam muitos tutoriais.
c) reinstalar o sistema com outra distribuição.
d) conceder permissão total a todos os usuários sobre a pasta.
e) executar o servidor web com a conta de administrador.

**Questão 12.** Você assume o suporte de uma empresa e encontra um servidor com CentOS Linux 7 em produção, acessível pela internet. A primeira ação deve ser:
a) executar imediatamente, no próprio servidor, uma ferramenta de conversão para outra distribuição.
b) identificar e documentar o sistema e garantir uma cópia de segurança completa e testada.
c) desligar o servidor em definitivo, sem avisar os usuários.
d) atualizar apenas o kernel, que é a parte mais exposta.
e) aguardar, pois o sistema continua funcionando normalmente.

**Questão 13.** Sobre as duas linhas do openSUSE, é correto afirmar que:
a) o Leap é de atualização contínua, e o Tumbleweed, de versões fixas.
b) ambas usam o gerenciador APT e pacotes `.deb`.
c) o Tumbleweed não passa por nenhum teste antes de chegar aos usuários.
d) o Leap é mantido por uma única pessoa, sem relação com a SUSE.
e) o Leap é de versões fixas, e o Tumbleweed, de atualização contínua, com conjuntos de pacotes testados antes da liberação.

**Questão 14.** Um estudante quer praticar testes de segurança com o Kali Linux. A conduta correta, do ponto de vista ético e legal, é:
a) testar a rede sem fio da escola, desde que não cause danos.
b) testar qualquer rede que esteja sem senha, pois redes abertas são públicas.
c) praticar em laboratório próprio e isolado, ou em sistemas para os quais tenha autorização formal.
d) testar sites de empresas e avisá-las depois, caso encontre falhas.
e) usar o Kali como sistema principal, pois isso dispensa autorização.

**Questão 15.** Um cliente pede a instalação de "um Linux leve" em um computador antigo de 64 bits, com pouca memória e disco mecânico. A orientação tecnicamente mais adequada é:
a) instalar uma distribuição de testes de segurança, por ser a mais avançada.
b) prometer desempenho equivalente ao de um computador novo.
c) instalar a edição padrão mais pesada, pois o kernel compensa a falta de memória.
d) usar uma versão de longo prazo com ambiente gráfico leve, sugerir a troca do disco e alinhar a expectativa quanto ao navegador.
e) recusar o serviço, pois Linux não funciona em máquinas antigas.

**Questão 16.** O Android utiliza o kernel Linux, mas não é classificado como distribuição no sentido estudado no módulo porque:
a) constrói sobre o kernel um sistema próprio, com biblioteca C, ambiente de execução, formato de aplicativos e interface diferentes dos do GNU/Linux tradicional.
b) não possui kernel, apenas uma interface gráfica.
c) é software proprietário em todas as suas camadas, inclusive o kernel.
d) só funciona em processadores de 32 bits.
e) usa o gerenciador APT com repositórios fechados.

**Questão 17.** No método de escolha apresentado, um programa obrigatório que só funciona em determinadas distribuições deve ser tratado como:
a) critério de peso 1 na matriz de decisão.
b) exigência eliminatória, aplicada antes da matriz.
c) detalhe a resolver depois da instalação.
d) critério de desempate entre candidatas com o mesmo total.
e) motivo para aumentar o peso do critério "comunidade".

**Questão 18.** Em uma matriz de decisão, os critérios "suporte" (peso 5), "facilidade" (peso 3) e "programas" (peso 2) receberam, para a candidata X, as notas 4, 5 e 3, e, para a candidata Y, as notas 5, 3 e 4. Os totais ponderados de X e Y são, respectivamente:
a) 12 e 12.
b) 41 e 41.
c) 42 e 41.
d) 40 e 43.
e) 41 e 42.

**Questão 19.** O modo *live* é especialmente indicado, na etapa de teste, para:
a) usar a distribuição por semanas, guardando todas as alterações.
b) conhecer o instalador sem iniciar o computador pelo pendrive.
c) verificar se o hardware real da máquina é reconhecido, sem alterar o disco.
d) substituir a verificação de integridade da imagem.
e) executar a distribuição dentro do sistema operacional atual.

**Questão 20.** Quanto à obtenção da imagem de instalação, a prática correta é:
a) baixar de qualquer site bem posicionado em buscadores, pois o nome do arquivo garante a origem.
b) preferir imagens modificadas por terceiros, por já virem otimizadas.
c) dispensar a conferência quando o download vier de um espelho.
d) baixar do site oficial ou de espelho por ele indicado e conferir a soma de verificação publicada pelo projeto.
e) usar pendrives recebidos em eventos, sem conferir a versão.
