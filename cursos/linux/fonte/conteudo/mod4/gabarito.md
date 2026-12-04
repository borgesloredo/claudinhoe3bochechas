# Gabarito da avaliação do módulo

O quadro a seguir apresenta a resposta correta de cada questão e a aula em que o assunto foi tratado. Em seguida, cada resposta é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 4
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | c | Aula 1 |
| 2 | a | Aula 1 |
| 3 | e | Aula 1 |
| 4 | b | Aula 1 |
| 5 | d | Aula 2 |
| 6 | b | Aula 2 |
| 7 | a | Aula 2 |
| 8 | e | Aula 2 |
| 9 | c | Aula 3 |
| 10 | e | Aula 3 |
| 11 | a | Aula 3 |
| 12 | d | Aula 3 |
| 13 | b | Aula 4 |
| 14 | d | Aula 4 |
| 15 | c | Aula 4 |
| 16 | a | Aula 4 |
| 17 | e | Aula 5 |
| 18 | b | Aula 5 |
| 19 | d | Aula 5 |
| 20 | c | Aula 5 |
:::

**Questão 1 – alternativa c.** No Linux, a interface gráfica é formada por programas comuns, organizados em camadas e executados sobre o kernel. Por isso pode ser trocada, removida ou instalada em mais de uma versão. O kernel funciona sem ela, os consoles de texto continuam acessíveis e não há exigência de placa de vídeo dedicada.

**Questão 2 – alternativa a.** Em Wayland não existe um servidor genérico como o Xorg: o compositor de cada ambiente (Mutter no GNOME, KWin no Plasma) acumula as funções de servidor de exibição, gerenciador de janelas e compositor. O XWayland é apenas a ponte para aplicativos X11 e roda como cliente do compositor.

**Questão 3 – alternativa e.** O gerenciador de janelas cuida somente das janelas (posição, foco, bordas, alternância). O ambiente de desktop é o conjunto completo, que contém um gerenciador de janelas e acrescenta painel, menu, central de configurações, gerenciador de arquivos e aplicativos integrados.

**Questão 4 – alternativa b.** Cada ambiente instalado acrescenta uma opção ao seletor de sessões do gerenciador de login. Basta encerrar a sessão, selecionar o usuário, escolher a sessão desejada e informar a senha. Não é preciso reinstalar, remover o ambiente anterior nem trocar o gerenciador de login.

**Questão 5 – alternativa d.** A visão de Atividades concentra a gerência do GNOME: mostra as janelas abertas e as áreas de trabalho, dá acesso ao Dash e à grade de aplicativos e aciona a pesquisa assim que se começa a digitar.

**Questão 6 – alternativa b.** A disposição do teclado deve corresponder ao teclado físico. Para teclados de padrão americano, usa-se a disposição internacional com teclas mortas, que permite acentuar e produzir o cedilha. Idioma da interface e formatos regionais são ajustes independentes da disposição.

**Questão 7 – alternativa a.** As extensões modificam o próprio GNOME Shell e dependem de partes internas que mudam entre versões. São úteis, mas devem ser poucas e de origem confiável; diante de instabilidade, o primeiro passo é desligá-las e religá-las uma a uma.

**Questão 8 – alternativa e.** O GNOME publica versões semestrais, mas distribuições de versão fixa, como o Debian estável, adotam a versão disponível quando foram preparadas e a mantêm, com correções, por todo o ciclo. A diferença de versão é consequência do modelo de lançamento, e não um defeito.

**Questão 9 – alternativa c.** KDE é a comunidade internacional que desenvolve vários produtos; Plasma é o ambiente de desktop produzido por ela, baseado no *toolkit* Qt.

**Questão 10 – alternativa e.** As Atividades do Plasma são espaços de trabalho completos, com papel de parede, *widgets*, favoritos e histórico próprios. As áreas de trabalho virtuais separam apenas janelas e compartilham o restante.

**Questão 11 – alternativa a.** O KRunner é uma barra de pesquisa e de comandos com módulos que abrem aplicativos e configurações, localizam arquivos, calculam, convertem unidades, alternam janelas e executam comandos.

**Questão 12 – alternativa d.** O Plasma oferece recuperação em níveis: adicionar um painel padrão pelo menu de contexto da área de trabalho, usar o botão Padrões dos módulos, reaplicar o tema global restaurando a disposição ou, por fim, testar com um usuário novo. Reinstalar o sistema é desnecessário.

**Questão 13 – alternativa b.** O Xfce é composto por programas independentes (`xfce4-panel`, `xfwm4`, `xfdesktop`, entre outros). Essa modularidade permite substituir peças e reiniciar apenas o componente com problema, sem encerrar a sessão.

**Questão 14 – alternativa d.** A coluna de memória disponível estima quanto pode ser entregue a novos programas sem recorrer à área de troca, somando a memória livre à parte do *cache* que pode ser liberada. O *cache* é um uso proveitoso da memória ociosa, e a área de troca sem uso é sinal de folga.

**Questão 15 – alternativa c.** O Cinnamon, do projeto Linux Mint, deriva do GNOME 3 e oferece desktop tradicional, mas usa composição acelerada e tem consumo mais próximo dos ambientes completos. Xfce e LXQt são os leves; o MATE é intermediário; o i3 é um gerenciador de janelas em mosaico.

**Questão 16 – alternativa a.** A troca do disco mecânico por SSD é a melhoria de maior impacto percebido em máquinas antigas, pois acelera a inicialização, a abertura de programas e o eventual uso da área de troca. As demais alternativas são cosméticas ou até aumentam o consumo.

**Questão 17 – alternativa e.** As três extensões pertencem ao ODF, padrão aberto e formato nativo do LibreOffice: `.odt` para texto, `.ods` para planilha e `.odp` para apresentação. As extensões `.docx`, `.xlsx` e `.pptx` são do OOXML.

**Questão 18 – alternativa b.** Para quem apenas lê e imprime, o PDF garante a mesma aparência em qualquer sistema. O original deve permanecer em ODF, formato nativo do programa em que o documento é editado.

**Questão 19 – alternativa d.** As configurações de cada usuário ficam em itens ocultos da pasta pessoal, principalmente em `~/.config` e `~/.local/share`. A pasta `~/.cache` contém dados recriáveis e pode ficar fora da cópia de segurança.

**Questão 20 – alternativa c.** A ordem de decisão recomenda buscar alternativa nativa, versão web ou versão multiplataforma. Para programa crítico com dispositivo USB, o Wine não é indicado; máquina virtual com Windows licenciado ou uma máquina dedicada são as saídas seguras. Programas de origem duvidosa nunca devem ser usados.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** Porque a interface gráfica não faz parte do kernel: é um conjunto de programas de usuário (servidor de exibição ou compositor, gerenciador de janelas, ambiente de desktop) executados sobre o sistema. Sendo programas comuns, podem ser instalados, removidos e substituídos pelo sistema de pacotes, sem alterar o núcleo nem os dados do usuário.

**Questão 2.** Alternativa c. Em Wayland, o compositor do ambiente é o próprio servidor de exibição e reúne também as funções de gerenciador de janelas.

**Questão 3.** O gerenciador de janelas controla apenas as janelas: bordas, posição, foco e alternância (exemplos: Mutter, KWin, xfwm4, Openbox). O ambiente de desktop é o conjunto integrado que inclui um gerenciador de janelas e acrescenta painel, menu, configurações, gerenciador de arquivos e aplicativos (exemplos: GNOME, KDE Plasma, Xfce).

**Questão 4.** Alternativa b. A variável `XDG_SESSION_TYPE` contém `x11` ou `wayland`. O comando `systemctl get-default` mostra o alvo de inicialização, e o arquivo `default-display-manager` indica o gerenciador de login.

**Questão 5.** Cada ambiente traz seus próprios utilitários (terminal, gerenciador de arquivos, editor, central de configurações). Com dois ambientes instalados, o menu lista os aplicativos de ambos. Não é defeito: todos funcionam, mas a central de configurações de um ambiente não altera o outro, e a duplicação é um dos efeitos colaterais previstos.

**Questão 6.** Alternativa d. O LXQt e o KDE Plasma usam Qt; GNOME, Xfce, MATE e Cinnamon usam GTK.

**Questão 7.** Bloquear mantém a sessão aberta, com os programas em execução, exigindo a senha para retomar; é adequado ao se afastar do computador. Encerrar a sessão fecha todos os programas do usuário e retorna à tela de login; é adequado para trocar de ambiente, dar lugar a outro usuário ou aplicar mudanças que só valem em nova sessão.

**Questão 8.** Consumo de recursos, usabilidade e acessibilidade. As tabelas da internet devem ser vistas com cautela porque os valores mudam a cada versão e dependem da distribuição, do *driver* de vídeo e dos programas de início automático; o confiável é medir no próprio hardware e lembrar que o navegador costuma consumir mais que o ambiente.

## Aula 2

**Questão 1.** Resposta esperada: dois entre os princípios estudados, com sua manifestação. Por exemplo: foco na tarefa (não há lista de janelas nem ícones na área de trabalho; a gerência fica na visão de Atividades) e bons padrões no lugar de muitas opções (o aplicativo Configurações mostra poucas opções, e ajustes finos exigem o Ajustes ou extensões). Também valem a coerência entre aplicativos e a igualdade entre teclado, mouse e toque.

**Questão 2.** Alternativa b. A pesquisa da visão de Atividades consulta aplicativos, painéis de configuração, arquivos e outras fontes ao mesmo tempo.

**Questão 3.** São áreas de trabalho criadas e removidas automaticamente: há sempre uma vazia ao final, e as que ficam sem janelas desaparecem. Exemplo: navegador e apostila na primeira, e-mail e mensagens na segunda, música ou lazer na terceira, alternando com `Super+Page Up` e `Super+Page Down`.

**Questão 4.** Alternativa c. Arquivos apagados com `Delete` em dispositivos removíveis vão para uma lixeira oculta no próprio dispositivo e continuam ocupando espaço até que a Lixeira seja esvaziada com ele conectado.

**Questão 5.** O Configurações reúne os ajustes essenciais do sistema para o usuário. O Ajustes expõe opções adicionais que o ambiente suporta, mas não exibe. Exemplos de ajuste feito pelo Ajustes: reativar os botões de minimizar e maximizar, escolher fontes da interface, definir temas de ícones.

**Questão 6.** Alternativa d. As extensões dependem de partes internas do GNOME Shell, que mudam entre versões.

**Questão 7.** O projeto GNOME lança versões a cada seis meses, mas o Debian estável é uma distribuição de versão fixa: adota a versão do ambiente disponível e testada quando a distribuição foi preparada e a mantém, com correções, por todo o ciclo de suporte. Isso privilegia estabilidade e previsibilidade; quem precisa da versão mais recente deve escolher uma distribuição com outro modelo de lançamento.

**Questão 8.** Entre outras: dock sempre visível, botões de minimizar e maximizar, ícones na área de trabalho, indicadores de aplicativos, tema próprio, atalho `Ctrl+Alt+T` e loja própria. O dock, os ícones na área de trabalho e os indicadores são implementados como extensões do GNOME Shell mantidas pela própria distribuição.

## Aula 3

**Questão 1.** KDE é a comunidade internacional de software livre que desenvolve vários produtos (ambiente, bibliotecas e aplicativos). Plasma é o ambiente de desktop criado por essa comunidade. "Usar o KDE" é uma forma abreviada de dizer "usar o Plasma".

**Questão 2.** Alternativa c. As Atividades separam contextos completos; as áreas de trabalho virtuais separam apenas janelas.

**Questão 3.** Quatro entre: abrir aplicativos; abrir módulos de configuração; localizar arquivos e pastas; fazer cálculos; converter unidades e moedas; alternar para janelas abertas; executar comandos de terminal; abrir endereços de rede; bloquear a tela ou encerrar a sessão.

**Questão 4.** Alternativa b. `F3` divide a janela do Dolphin em duas pastas e `F4` abre o terminal embutido, que acompanha a pasta exibida.

**Questão 5.** Primeiro nível: adicionar um painel padrão pelo menu de contexto da área de trabalho e usar o botão Padrões dos módulos, com o realce das configurações alteradas. Segundo nível: reaplicar o tema global padrão, marcando a restauração da disposição da área de trabalho. Terceiro nível: criar um novo usuário, que nasce com as configurações de fábrica, o que também serve para confirmar que o problema está nas configurações do usuário antigo.

**Questão 6.** Alternativa b. O KDE Connect funciona pela rede local, após pareamento aceito nos dois dispositivos; existe para outros ambientes e exige cautela em redes públicas.

**Questão 7.** É uma definição do gerenciador de janelas KWin que aplica propriedades a um aplicativo ou janela específica, como posição, tamanho, área de trabalho ou manter acima das demais. Exemplo: abrir o cliente de e-mail sempre na área de trabalho 2. "Inicialmente" aplica a propriedade na abertura e permite mudá-la depois; "forçar" impõe a propriedade o tempo todo, impedindo a alteração pelo usuário.

**Questão 8.** Três entre: não há letras de unidade, e sim uma árvore única de diretórios; os programas vêm da loja ou dos repositórios, e arquivos `.exe` não funcionam diretamente; tarefas administrativas pedem senha; nomes de arquivo diferenciam maiúsculas de minúsculas; nem todo programa do Windows tem versão para Linux; as atualizações abrangem o sistema e os aplicativos de uma só vez.

## Aula 4

**Questão 1.** Decisões que economizam: menos serviços em segundo plano, componentes modulares carregados conforme o uso, efeitos visuais opcionais, aplicativos acessórios enxutos e ritmo lento de mudanças. Funcionalidades sacrificadas: integração com contas online, pesquisa global em arquivos e configurações, recursos de acessibilidade mais abrangentes, suporte precoce a novidades como Wayland e telas de alta densidade.

**Questão 2.** Alternativa e. A coluna de memória disponível considera a memória livre e a parte do *cache* que pode ser liberada.

**Questão 3.** O Xfce é formado por programas separados (sessão, gerenciador de janelas, painel, área de trabalho, configurações, gerenciador de arquivos). Exemplo: se o painel travar ou sumir, basta executar `xfce4-panel` ou `xfce4-panel -r` pelo `Alt+F2`, sem encerrar a sessão nem perder o trabalho aberto.

**Questão 4.** Alternativa b. Thunar é do Xfce, Caja é do MATE e Nemo é do Cinnamon; o LXQt usa o PCManFM-Qt.

**Questão 5.** A afirmação é equivocada. O Cinnamon tem desenho tradicional, o que facilita a adaptação, mas não é propriamente leve: usa composição acelerada e tem consumo próximo ao do GNOME. Para um computador antigo, Xfce ou LXQt seriam escolhas mais adequadas, e o próprio Linux Mint oferece edições com Xfce e MATE; o correto é medir no equipamento.

**Questão 6.** Alternativa b. São gerenciadores de janelas, e não ambientes completos; dividem a tela automaticamente, consomem poucos recursos e exigem mais conhecimento do usuário.

**Questão 7.** Reiniciar o computador, para partir de estado limpo; entrar no ambiente a medir; aguardar alguns minutos, para que os serviços de início terminem de carregar; abrir apenas o terminal e executar `free -h`; anotar memória usada e disponível; repetir na mesma máquina para o outro ambiente. Os cuidados garantem condições iguais, sem programas residuais nem diferenças de hardware distorcendo a comparação.

**Questão 8.** Resposta esperada, com variações aceitáveis: (1) fazer o inventário com `lscpu`, `free -h` e `lsblk` em modo *live*; (2) substituir o disco mecânico por SSD e, se possível, ampliar a memória; (3) instalar distribuição com suporte vigente e ambiente leve, como Xfce ou LXQt; (4) ajustar o ambiente: compositor desligado se a placa de vídeo for fraca, poucos programas de início automático, navegador com poucas abas e complementos, impressora configurada; (5) medir a memória disponível no uso real, avaliar zram se faltar memória e registrar a configuração.

## Aula 5

**Questão 1.** Porque o programa é apenas um meio. Quem procura um programa específico pode não encontrá-lo no Linux e concluir que a tarefa é impossível; quem parte da tarefa (editar texto, tratar imagem, assinar PDF) descobre os aplicativos livres equivalentes, as versões web e outras formas de realizá-la.

**Questão 2.** Alternativa b. São formatos ODF: `.odt` para texto, `.ods` para planilha e `.odp` para apresentação.

**Questão 3.** Em PDF, porque a aparência é idêntica em qualquer sistema e o destinatário não precisa editar; o original fica em ODF. Se o cliente precisasse editar no Microsoft Office, enviaria uma cópia salva em `.docx`, com formatação simples e fontes disponíveis nos dois sistemas, mantendo o original em ODF.

**Questão 4.** Alternativa c. A substituição de uma fonte ausente por outra com medidas diferentes altera as quebras de linha e de página. Instalar fontes de medidas compatíveis resolve a maior parte dos casos.

**Questão 5.** O CUPS é o sistema de impressão: recebe os trabalhos dos aplicativos, organiza as filas, converte os documentos e os envia à impressora. O SANE é a base de digitalização, com *backends* (controladores dos equipamentos) e *frontends* (programas de digitalização). Impressão sem *driver* é o uso de padrões abertos pelos quais a impressora se anuncia na rede e informa suas capacidades, dispensando software específico do fabricante.

**Questão 6.** Alternativa c. As preferências ficam em itens ocultos da pasta pessoal; `~/.cache` é descartável, e aplicativos Flatpak e Snap usam locais próprios.

**Questão 7.** Não. O Wine é uma camada de compatibilidade: carrega o programa do Windows e traduz as chamadas que ele faria ao sistema para chamadas equivalentes do Linux, sem simular um computador com Windows. Cuidados: instalar pelos repositórios ou pelo site oficial; consultar os relatos de compatibilidade e testar o uso real antes de depender; não usar para programas críticos com hardware, *tokens* ou *drivers*; não executar instaladores de origem duvidosa, pois programas maliciosos também podem rodar nele.

**Questão 8.** Descartam-se primeiro, depois de verificadas, a alternativa nativa, a versão web e a versão multiplataforma, se não existirem; descarta-se também o Wine, por se tratar de programa crítico dependente de dispositivo USB. Recomenda-se máquina virtual com Windows licenciado, testando o reconhecimento do dispositivo USB, ou, se isso falhar, manter uma máquina com Windows ou dual boot para essa função.
