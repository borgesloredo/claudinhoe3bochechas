# Avaliação do módulo

Esta avaliação contém 20 questões objetivas, quatro para cada aula do módulo, com cinco alternativas cada e apenas uma correta. Cada questão vale 0,5 ponto, totalizando 10 pontos. Para aprovação é necessário acertar no mínimo 70% das questões, isto é, 14 acertos. O tempo sugerido é de 60 minutos. Responda sem consultar o material e, depois, confira suas respostas no gabarito comentado, retornando à aula indicada em cada questão que tiver errado.

**Questão 1.** Em um desktop Linux, a interface gráfica é corretamente descrita como:
a) uma parte do kernel, carregada obrigatoriamente em toda inicialização.
b) um componente exclusivo de cada distribuição, que não pode ser trocado.
c) um conjunto de programas em camadas, executado sobre o núcleo do sistema e substituível.
d) um recurso que impede o acesso aos consoles de texto.
e) um serviço que só funciona em computadores com placa de vídeo dedicada.

**Questão 2.** Maria executou `echo $XDG_SESSION_TYPE` e obteve `wayland`. Nessa sessão, quem desempenha o papel de servidor de exibição?
a) O compositor do ambiente de desktop, que reúne servidor de exibição, gerenciador de janelas e composição.
b) O servidor Xorg, com um gerenciador de janelas como cliente separado.
c) O gerenciador de login, que permanece ativo desenhando as janelas.
d) O *toolkit* GTK, que fala diretamente com a placa de vídeo.
e) O XWayland, que substitui integralmente o compositor.

**Questão 3.** Assinale a alternativa que diferencia corretamente gerenciador de janelas e ambiente de desktop.
a) São dois nomes para o mesmo programa.
b) O ambiente de desktop cuida apenas das bordas das janelas; o gerenciador de janelas fornece painel e aplicativos.
c) O gerenciador de janelas só existe em sessões Wayland.
d) O ambiente de desktop dispensa qualquer gerenciador de janelas.
e) O gerenciador de janelas controla posição, foco e bordas; o ambiente de desktop o inclui e acrescenta painel, configurações e aplicativos integrados.

**Questão 4.** Um usuário instalou o Xfce em um Debian que já tinha o GNOME. Para iniciar uma sessão no novo ambiente, ele deve:
a) reinstalar o sistema escolhendo o Xfce no instalador.
b) encerrar a sessão e escolher o Xfce no seletor de sessões da tela de login, antes de digitar a senha.
c) remover o GNOME, pois dois ambientes não podem coexistir.
d) executar `systemctl get-default` no terminal.
e) trocar obrigatoriamente o gerenciador de login.

**Questão 5.** No GNOME, a visão de Atividades é aberta com a tecla Super e serve para:
a) configurar as contas online do usuário.
b) exibir apenas o calendário e as notificações.
c) instalar extensões da comunidade.
d) alternar entre janelas e áreas de trabalho, abrir aplicativos pelo Dash e pesquisar aplicativos, configurações e arquivos.
e) desligar o compositor para economizar memória.

**Questão 6.** Um notebook importado tem teclado sem a tecla `Ç`, mas foi instalado com a disposição "Português (Brasil)", e as teclas não correspondem ao que está impresso. A correção adequada, no painel Teclado do GNOME, é:
a) trocar o idioma da interface para inglês.
b) adicionar a disposição "Inglês (EUA, internacional, com teclas mortas)" e remover a disposição ABNT2.
c) instalar o aplicativo Ajustes e mudar o tema.
d) ativar o teclado virtual do painel Acessibilidade.
e) alterar os formatos regionais para os dos Estados Unidos.

**Questão 7.** Sobre as extensões do GNOME Shell, é correto afirmar:
a) podem deixar de funcionar quando o ambiente muda de versão; por isso convém instalar poucas, de origem confiável, e desativá-las ao investigar instabilidades.
b) são mantidas pelo kernel e não afetam a estabilidade da sessão.
c) só existem no Ubuntu.
d) exigem a reinstalação do sistema para serem removidas.
e) substituem o aplicativo Configurações.

**Questão 8.** O Debian estável traz uma versão do GNOME anterior à mais recente publicada pelo projeto. Isso ocorre porque:
a) o Debian não tem permissão para distribuir versões novas do GNOME.
b) o GNOME só publica versões novas a cada cinco anos.
c) as versões novas do GNOME funcionam apenas no Fedora.
d) o usuário esqueceu de executar o aplicativo Ajustes.
e) distribuições de versão fixa congelam o ambiente na versão testada e a mantêm, com correções, durante o ciclo de suporte.

**Questão 9.** No uso atual dos nomes, "KDE" e "Plasma" designam, respectivamente:
a) o *toolkit* gráfico e o gerenciador de arquivos.
b) o gerenciador de login e o gerenciador de janelas.
c) a comunidade que produz o software e o ambiente de desktop produzido por ela.
d) a distribuição Linux e a sua loja de aplicativos.
e) o servidor de exibição e o compositor.

**Questão 10.** Uma professora quer manter, no mesmo usuário do Plasma, um espaço "Aulas" e um espaço "Pessoal", cada qual com papel de parede, *widgets* e favoritos próprios. O recurso indicado é:
a) o paginador.
b) o KRunner.
c) as regras de janelas.
d) o tema global.
e) as Atividades.

**Questão 11.** No Plasma, o KRunner, aberto com `Alt+Espaço`, permite:
a) abrir aplicativos, localizar arquivos, fazer cálculos e conversões e executar comandos.
b) apenas alternar entre áreas de trabalho virtuais.
c) parear o celular com o computador.
d) editar a disposição dos painéis.
e) restaurar os padrões de fábrica de todos os módulos de configuração.

**Questão 12.** Após muitas personalizações, o painel de um computador com Plasma desapareceu. Uma forma de recuperação compatível com o que foi estudado é:
a) formatar o disco e reinstalar a distribuição.
b) trocar o gerenciador de login por outro.
c) desinstalar o Dolphin.
d) adicionar um painel padrão pelo menu de contexto da área de trabalho ou reaplicar o tema global padrão com restauração da disposição da área de trabalho.
e) desligar o KDE Connect.

**Questão 13.** Dizer que o Xfce é um ambiente modular significa que:
a) ele só funciona se todos os seus pacotes forem instalados de uma vez.
b) ele é formado por componentes separados, como painel, gerenciador de janelas e área de trabalho, que podem ser substituídos ou reiniciados individualmente.
c) ele não possui gerenciador de arquivos.
d) ele exige aceleração gráfica para iniciar.
e) ele usa o *toolkit* Qt em conjunto com o Plasma.

**Questão 14.** Observe a saída a seguir, obtida logo após o login: memória total de 3,7 Gi, usada 1,1 Gi, livre 1,3 Gi, buff/cache 1,5 Gi, disponível 2,6 Gi, e área de troca sem uso. A interpretação correta é:
a) restam apenas 1,3 Gi para novos programas, pois o restante está perdido.
b) o sistema está em colapso, porque o *cache* ocupa 1,5 Gi.
c) é preciso desligar o *cache* para liberar memória.
d) cerca de 2,6 Gi podem ser entregues a novos programas, pois o *cache* é liberado quando necessário.
e) a área de troca está mal configurada, pois deveria estar em uso.

**Questão 15.** Entre os ambientes estudados na Aula 4, aquele que tem desenho tradicional, é desenvolvido pelo projeto Linux Mint e **não** deve ser classificado como propriamente leve, por depender de composição acelerada, é o:
a) Xfce.
b) LXQt.
c) Cinnamon.
d) MATE.
e) i3.

**Questão 16.** Um computador de mesa antigo, com processador de 64 bits, 4 GB de memória e disco mecânico, será reaproveitado em uma recepção. Entre as medidas a seguir, a de maior impacto percebido na velocidade de inicialização e de abertura de programas tende a ser:
a) substituir o disco mecânico por um SSD.
b) trocar o papel de parede por uma cor sólida.
c) instalar um tema de ícones mais simples.
d) aumentar a resolução do monitor.
e) adicionar mais itens ao painel.

**Questão 17.** As extensões `.odt`, `.ods` e `.odp` identificam documentos:
a) no formato PDF, respectivamente texto, imagem e formulário.
b) no formato OOXML, nativo do Microsoft Office.
c) exclusivos do GIMP e do Inkscape.
d) temporários, que não devem ser guardados.
e) no formato aberto ODF, nativo do LibreOffice, respectivamente texto, planilha e apresentação.

**Questão 18.** Maria precisa enviar uma proposta comercial a um cliente que irá apenas ler e imprimir o documento. A melhor prática é:
a) enviar o arquivo `.odt` e pedir que o cliente instale o LibreOffice.
b) manter o original em ODF e enviar uma cópia exportada em PDF.
c) enviar uma captura de tela de cada página.
d) salvar somente em `.docx` e apagar o original.
e) enviar o arquivo `.xcf`.

**Questão 19.** No Linux, as preferências dos aplicativos de cada usuário ficam guardadas principalmente:
a) em `/boot`, junto com o kernel.
b) no banco de dados do gerenciador de login.
c) na pasta `~/.cache`, que deve ser a prioridade da cópia de segurança.
d) em arquivos e pastas ocultos da pasta pessoal, como `~/.config` e `~/.local/share`.
e) na memória RAM, perdendo-se a cada desligamento.

**Questão 20.** Uma empresa depende de um programa que só existe para Windows e que utiliza certificado digital em *token* USB. Considerando a ordem de decisão e os cuidados estudados, a conduta mais adequada é:
a) confiar no Wine sem testes, pois ele executa qualquer programa do Windows.
b) baixar uma versão modificada do programa em um site de terceiros.
c) verificar se há versão web ou multiplataforma e, não havendo, usar máquina virtual com Windows licenciado ou manter uma máquina com Windows para essa função.
d) desistir de usar Linux em todos os computadores da empresa.
e) copiar o programa para a pasta `~/.config`.
