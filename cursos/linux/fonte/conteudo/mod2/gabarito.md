# Gabarito da avaliação do módulo

O quadro a seguir apresenta as respostas corretas e a aula a que cada questão se refere. Em seguida, cada resposta é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 2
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
| 10 | d | Aula 3 |
| 11 | a | Aula 3 |
| 12 | b | Aula 3 |
| 13 | e | Aula 4 |
| 14 | c | Aula 4 |
| 15 | d | Aula 4 |
| 16 | a | Aula 4 |
| 17 | b | Aula 5 |
| 18 | e | Aula 5 |
| 19 | c | Aula 5 |
| 20 | d | Aula 5 |
:::

**Questão 1 – alternativa c.** A distribuição é o sistema entregue como produto completo: o kernel somado às ferramentas básicas, ao sistema de inicialização, ao gerenciador de pacotes com seus repositórios, ao ambiente gráfico, ao instalador e a uma política de manutenção. A primeira alternativa descreve o kernel; a segunda, apenas parte do sistema; a quarta confunde distribuição com ambiente gráfico; e a quinta ignora que cada distribuição escolhe, configura e mantém a sua própria versão do kernel.

**Questão 2 – alternativa a.** O campo `ID` identifica a distribuição instalada, e o campo `ID_LIKE` informa de qual distribuição ela é aparentada. Uma máquina com Ubuntu pertence à família Debian, usa pacotes `.deb` e o APT, e boa parte da documentação do Debian se aplica a ela. O arquivo não indica inicialização dupla nem altera os repositórios em uso, que continuam sendo os do Ubuntu.

**Questão 3 – alternativa e.** Uma versão de suporte de longo prazo é uma versão fixa mantida por anos: os programas não mudam de versão principal e as correções de segurança continuam chegando. É o modelo adequado a máquinas que precisam de previsibilidade. A atualização contínua e as versões de ciclo curto impõem mudanças frequentes, e ramos de desenvolvimento não são indicados para uso real.

**Questão 4 – alternativa b.** O nome amd64 designa a arquitetura de 64 bits usada tanto por processadores AMD quanto por processadores Intel; o nome se deve a quem criou a extensão de 64 bits. A imagem arm64 destina-se a processadores ARM, como os de placas Raspberry Pi. A arquitetura i386 é a antiga, de 32 bits, em processo de abandono.

**Questão 5 – alternativa d.** O contrato estabelece que o sistema Debian permanece integralmente livre e que os programas que não atendem às diretrizes ficam em áreas separadas — contrib, non-free e non-free-firmware —, que não fazem parte do sistema propriamente dito. O projeto compromete-se a não ocultar problemas, não restringe o uso comercial e não pertence a uma empresa.

**Questão 6 – alternativa b.** Os pacotes entram pelo ramo instável, migram automaticamente para o ramo de teste depois de alguns dias sem falhas graves e, quando o ramo de teste é congelado e depurado, tornam-se a nova versão estável. Essa esteira explica tanto a solidez quanto a idade dos programas da versão estável.

**Questão 7 – alternativa a.** O Ubuntu publica versões a cada seis meses. A cada dois anos, a versão de abril é LTS, com cinco anos de manutenção padrão; as demais são intermediárias, com nove meses. Períodos superiores a cinco anos dependem de serviço adicional, e não da manutenção padrão.

**Questão 8 – alternativa e.** No Ubuntu, o componente universe reúne software livre mantido pela comunidade. O componente main contém software livre mantido pela Canonical; restricted, *drivers* proprietários; e multiverse, software com restrições de licença.

**Questão 9 – alternativa c.** As novidades são integradas primeiro no Fedora; uma versão do Fedora serve de ponto de partida para uma versão principal do produto corporativo; o desenvolvimento das versões secundárias ocorre em público no CentOS Stream; e o resultado estabilizado é o Red Hat Enterprise Linux. As distribuições compatíveis vêm depois do produto.

**Questão 10 – alternativa d.** O CentOS Linux 8 teve o fim de vida antecipado para 31 de dezembro de 2021, e o CentOS Linux 7 foi mantido até 30 de junho de 2024. O nome CentOS permanece no CentOS Stream, que se situa antes do produto corporativo no fluxo de desenvolvimento e, portanto, não é uma reconstrução dele.

**Questão 11 – alternativa a.** Quando as permissões tradicionais estão corretas e o acesso continua negado, a causa provável é a camada adicional de controle de acesso, o SELinux. A conduta correta é diagnosticar pelos registros e ajustar o rótulo do arquivo ou a política. Desativar o mecanismo, abrir permissões a todos ou executar o serviço como administrador são atalhos que reduzem a segurança do servidor.

**Questão 12 – alternativa b.** Diante de um sistema em fim de vida, o roteiro começa por reconhecer e documentar o que a máquina faz e por garantir uma cópia de segurança verificada. Só então se reduz a exposição, decide-se o caminho de migração e ensaia-se o procedimento em uma cópia. Converter ou atualizar diretamente em produção pode transformar um risco em uma parada sem retorno; aguardar mantém as falhas abertas.

**Questão 13 – alternativa e.** O Leap é a linha de versões fixas, com base compartilhada com o produto corporativo da SUSE; o Tumbleweed é a linha de atualização contínua, cujos conjuntos de pacotes passam por testes automatizados antes de serem liberados. Ambos usam pacotes `.rpm` e o gerenciador Zypper.

**Questão 14 – alternativa c.** Ferramentas de teste de segurança só podem ser usadas em sistemas próprios ou mediante autorização formal de quem tem poder para concedê-la. Redes abertas ou mal protegidas não são redes autorizadas, e a boa intenção ou o aviso posterior não afastam a responsabilidade. A invasão de dispositivo informático sem autorização é crime previsto na legislação brasileira.

**Questão 15 – alternativa d.** Em máquina de 64 bits com pouca memória, a solução sustentável é uma versão de longo prazo de distribuição consolidada com ambiente gráfico leve. O profissional deve informar os limites: o navegador consome muita memória em qualquer sistema e o disco mecânico é gargalo importante, de modo que a troca por unidade de estado sólido costuma trazer o maior ganho.

**Questão 16 – alternativa a.** O Android compartilha o kernel, mas tudo o que está acima dele é diferente do GNU/Linux tradicional: biblioteca C, ambiente de execução dos aplicativos, formato e loja de aplicativos, interface. Por isso, programas de uma distribuição comum não rodam nele sem adaptação. O exemplo reforça a diferença entre kernel e sistema operacional.

**Questão 17 – alternativa b.** Condições que, se não atendidas, inviabilizam o uso são exigências eliminatórias e devem excluir candidatas antes da matriz. Não faz sentido compensar a impossibilidade de executar um programa obrigatório com notas altas em outros critérios.

**Questão 18 – alternativa e.** Para X: 5 × 4 + 3 × 5 + 2 × 3 = 20 + 15 + 6 = 41. Para Y: 5 × 5 + 3 × 3 + 2 × 4 = 25 + 9 + 8 = 42. A diferença de um ponto indica empate técnico, a ser resolvido por teste.

**Questão 19 – alternativa c.** O modo *live* inicia o sistema pelo pendrive, diretamente no hardware real, sem alterar o disco; por isso é a melhor forma de conferir se vídeo, som, rede e periféricos funcionam. O uso prolongado com alterações guardadas e a execução dentro do sistema atual são características da máquina virtual.

**Questão 20 – alternativa d.** A imagem deve vir do site oficial do projeto ou de espelho indicado por ele, e sua integridade deve ser conferida com a soma de verificação publicada. Nome de arquivo não garante origem, imagens modificadas por terceiros não têm as garantias do projeto, e mídias de procedência ou versão desconhecida não devem ser usadas.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** O kernel é o programa que gerencia o hardware e os processos; sozinho, não oferece nada que o usuário reconheça como uso do computador. O sistema operacional é o kernel somado aos programas básicos — shell, comandos, bibliotecas. A distribuição é esse sistema entregue como produto: com pacotes, instalador, repositórios, ambiente gráfico e manutenção. Um exemplo aceitável: o kernel é o motor; o sistema operacional, o motor com chassi e direção; a distribuição, o carro montado, revisado e com assistência técnica. Qualquer analogia que preserve a ideia de parte, conjunto básico e produto integrado está correta.

**Questão 2.** Alternativa b. Gerenciador de pacotes, instalador e ambiente gráfico padrão são escolhas da distribuição. As demais alternativas incluem funções internas do kernel, como agendamento de processos, gerenciamento de memória, chamadas de sistema e *drivers*.

**Questão 3.** O campo `ID_LIKE` mostra que a distribuição é aparentada com Ubuntu e Debian. Conclui-se que ela usa pacotes `.deb` e o gerenciador APT, e que a documentação e os tutoriais escritos para Ubuntu e Debian tendem a se aplicar a ela, com ressalvas quanto às ferramentas próprias.

**Questão 4.** Alternativa d. A versão LTS é uma versão fixa cuja manutenção é garantida por período estendido. Na atualização contínua não há reinstalação a cada versão, pois não há versões; na versão fixa, os programas não mudam de versão principal durante o ciclo; e a atualização contínua é a menos indicada para máquinas que não podem mudar.

**Questão 5.** Fim de vida é a data em que a distribuição deixa de publicar correções para aquela versão. O sistema continua funcionando, mas as falhas descobertas depois permanecem abertas. Riscos: exploração de falhas de segurança conhecidas e não corrigidas; impossibilidade de instalar programas, porque os repositórios são movidos para arquivo histórico; incompatibilidade crescente com programas e sites atuais.

**Questão 6.** Deve baixar a imagem amd64. O nome designa a arquitetura de 64 bits dos processadores Intel e AMD; arm64 é para processadores ARM, que não é o caso.

**Questão 7.** Aproveitam-se integralmente, por exemplo: os comandos básicos do shell; a estrutura de diretórios; os conceitos de usuários, permissões, processos e serviços. Exigem consulta: os comandos do gerenciador de pacotes e os nomes dos pacotes; as ferramentas próprias de configuração e a localização de alguns arquivos; as políticas padrão de segurança e o ciclo de vida.

**Questão 8.** Comunitária: mantida por voluntários segundo regras do próprio projeto, sem empresa dona, como o Debian. Corporativa: desenvolvida e vendida por empresa, em geral por assinatura com suporte, como o Red Hat Enterprise Linux. Comunitária com patrocínio: projeto aberto e gratuito, com desenvolvedores e infraestrutura pagos em parte por uma empresa, como o Fedora ou o openSUSE.

## Aula 2

**Questão 1.** Os cinco compromissos são: o Debian permanecerá integralmente livre; o projeto retribuirá à comunidade de software livre; não esconderá problemas; terá como prioridades os usuários e o software livre; e manterá em áreas separadas os programas que não atendem aos seus padrões de liberdade. O último explica os componentes: contrib abriga software livre que depende de algo não livre; non-free, software não livre redistribuível; e non-free-firmware, os *firmwares* não livres de dispositivos. Nenhum deles integra o sistema Debian propriamente dito, que corresponde ao componente main.

**Questão 2.** Alternativa c. O ramo de teste recebe os pacotes vindos do instável e prepara a próxima versão estável.

**Questão 3.** Usando o codinome, a máquina permanece naquela versão até que o administrador altere a configuração; usando o nome `stable`, ela passará a apontar para a nova versão no dia em que esta for lançada, o que pode provocar uma migração involuntária. Recomenda-se o codinome, para que a troca de versão seja um ato planejado.

**Questão 4.** Alternativa c. As versões intermediárias recebem nove meses de manutenção. As LTS saem a cada dois anos e têm cinco anos de manutenção padrão; o número da versão indica ano e mês do lançamento.

**Questão 5.** Informa que o programa é software livre e que sua manutenção cabe à comunidade, e não diretamente à Canonical. Em consequência, a cobertura de segurança garantida pela manutenção padrão não o alcança do mesmo modo que alcança os pacotes do componente main.

**Questão 6.** Sabor oficial é uma variação reconhecida da mesma distribuição, com os mesmos repositórios e calendário, mas outro ambiente gráfico: o Kubuntu é o Ubuntu com KDE Plasma. Edição é uma forma de entrega do mesmo sistema para outra finalidade: o Ubuntu Server é o Ubuntu sem ambiente gráfico, preparado para servidores. Derivada é outro projeto, com equipe e decisões próprias, construído sobre a base: o Linux Mint parte do Ubuntu e acrescenta ambiente e ferramentas próprios.

**Questão 7.** No instalador do Debian, quando se define senha para o root, a conta de administrador fica ativa e o usuário comum criado na instalação não é incluído entre os autorizados a usar o `sudo`. O sistema está funcionando como configurado: a administração deve ser feita com a conta root, ou o usuário deve ser autorizado posteriormente a usar o `sudo`, assunto do Módulo 6.

**Questão 8.** Para o servidor, Debian estável ou Ubuntu Server LTS são respostas aceitas, desde que justificadas pelo ciclo longo, pelo sistema mínimo e pela previsibilidade; o Debian costuma ser lembrado pela independência e pela tradição em servidores. Para o notebook novo de um iniciante, o Ubuntu LTS ou uma derivada bem estabelecida, pela instalação simples, pelo melhor atendimento a hardware recente e pela quantidade de material em português.

## Aula 3

**Questão 1.** O código dos programas é livre, e a empresa cumpre as licenças. O que se vende é o serviço: acesso aos repositórios oficiais com pacotes compilados, testados e assinados; correções durante todo o ciclo de vida; suporte técnico com prazos; documentação; e certificação de compatibilidade com equipamentos e programas de terceiros.

**Questão 2.** Ordem: projetos originais dos programas; Fedora; CentOS Stream; Red Hat Enterprise Linux. As distribuições compatíveis, como Rocky Linux e AlmaLinux, situam-se depois do produto corporativo, pois reconstroem o seu resultado.

**Questão 3.** Alternativa b. Cada versão do Fedora é mantida até quatro semanas após o lançamento da segunda versão seguinte, o que resulta em cerca de treze meses.

**Questão 4.** O CentOS Linux era uma reconstrução feita depois de cada lançamento do produto corporativo, reproduzindo-o. O CentOS Stream é a etapa pública de desenvolvimento que vem antes do produto e recebe mudanças continuamente. Um tutorial antigo que recomenda CentOS para servidores pressupõe a primeira situação, que não existe mais; além disso, as versões 7 e 8 do CentOS Linux estão em fim de vida.

**Questão 5.** Alternativa e. Versão 7 em 30 de junho de 2024 e versão 8 em 31 de dezembro de 2021.

**Questão 6.** O SELinux é um mecanismo de controle de acesso do kernel que acrescenta, às permissões tradicionais, uma política baseada em rótulos, limitando o que cada processo pode acessar. Desativá-lo elimina uma camada de proteção que confina os danos em caso de falha explorada. A mensagem de erro tem solução correta: identificar nos registros o que foi bloqueado e ajustar o rótulo do arquivo ou a política, usando o modo permissivo apenas para diagnóstico.

**Questão 7.** O formato `.deb` corresponde ao `.rpm`; a ferramenta `dpkg` corresponde ao `rpm`; o `apt` corresponde ao `dnf`; e o AppArmor corresponde, em função, ao SELinux.

**Questão 8.** Uma sequência adequada: identificar a distribuição, a versão, os serviços e os dados; fazer cópia de segurança completa e testar a restauração; reduzir a exposição da máquina à rede; e decidir o caminho de migração, ensaiando-o em uma cópia. A atualização direta não vem primeiro porque, sem cópia de segurança e sem ensaio, uma falha no processo pode deixar o serviço fora do ar sem possibilidade de retorno.

## Aula 4

**Questão 1.** O Leap é de versões fixas, indicado para trabalho e servidores; o Tumbleweed é de atualização contínua, indicado para quem quer programas recentes e aceita mudança constante. No Tumbleweed, o risco é reduzido por dois mecanismos: as atualizações são agrupadas em conjuntos que só são liberados após testes automatizados, e o sistema registra o estado do disco antes e depois de cada atualização, permitindo voltar ao estado anterior pelo menu de inicialização.

**Questão 2.** Alternativa b. No Arch, simplicidade significa poucas modificações próprias e ausência de camadas que decidam pelo usuário.

**Questão 3.** O AUR é o repositório de usuários do Arch, que reúne receitas para construir pacotes de programas não presentes nos repositórios oficiais. Exige atenção porque as receitas são mantidas por usuários e não passam pela revisão dos mantenedores oficiais; cabe a quem usa conferir o que cada uma faz.

**Questão 4.** Os três limites: o navegador e os sites modernos consomem muita memória em qualquer sistema; o disco mecânico é um gargalo que o sistema operacional não elimina, e a troca por unidade de estado sólido costuma trazer o maior ganho; e, se o processador for apenas de 32 bits, restam poucas distribuições e programas disponíveis.

**Questão 5.** Alternativa c. O Kali reúne ferramentas de auditoria para profissionais autorizados; o Tails busca preservar privacidade e anonimato.

**Questão 6.** A má proteção de uma rede não equivale a autorização. Testar sistemas de terceiros sem consentimento formal de quem tem poder para concedê-lo é conduta antiética e pode configurar o crime de invasão de dispositivo informático, incluído no Código Penal pela Lei nº 12.737, de 2012. A prática deve ocorrer em laboratório próprio ou sob autorização escrita.

**Questão 7.** Em uma distribuição imutável, a base do sistema é montada somente para leitura e atualizada como um bloco, por meio de uma nova imagem que entra em uso na reinicialização. Vantagem: a atualização não fica pela metade e é possível retornar à imagem anterior. Limitação: instalar programas na base exige procedimento diferente e, em geral, reinicialização, e depende-se mais de formatos de aplicativos isolados.

**Questão 8.** Porque, acima do kernel, o Android é outro sistema: usa biblioteca C própria, ambiente de execução próprio, formato e loja de aplicativos específicos e interface exclusiva, sem o conjunto habitual de ferramentas GNU e de pacotes de uma distribuição. Compartilha o kernel, e não o sistema operacional.

## Aula 5

**Questão 1.** Porque a adequação depende do cenário: quem usa, para quê, em que máquina, por quanto tempo e com que apoio. Uma reformulação possível: "qual distribuição é mais adequada para um iniciante usar em um notebook de 64 bits com 8 GB de memória, para estudo e tarefas de escritório, por pelo menos dois anos, sem suporte presencial?".

**Questão 2.** Alternativa c. As exigências eliminatórias são aplicadas antes da matriz e excluem as candidatas que não as atendem.

**Questão 3.** Candidata A: 5 × 5 + 3 × 3 + 2 × 4 = 25 + 9 + 8 = 42. Candidata B: 5 × 4 + 3 × 5 + 2 × 3 = 20 + 15 + 6 = 41. A candidata A fica à frente por um ponto, diferença que caracteriza empate técnico e recomenda o teste das duas.

**Questão 4.** Os pesos expressam a importância de cada critério no cenário e devem ser definidos olhando apenas para ele; se forem definidos depois das notas, há o risco de ajustá-los para favorecer a candidata preferida. A análise de sensibilidade consiste em alterar os pesos, simulando outro cenário ou outra avaliação de importância, e observar se a ordem das candidatas muda; ela mostra o quanto o resultado depende dos julgamentos adotados.

**Questão 5.** O modo *live* roda no hardware real, sem alterar o disco, e permite verificar se vídeo, som, rede e periféricos funcionam; é mais lento e, em regra, não guarda alterações. A máquina virtual permite instalar e usar a distribuição por tempo prolongado dentro do sistema atual, conhecendo instalador e gerenciador de pacotes; não testa o hardware real, pois o sistema enxerga dispositivos simulados.

**Questão 6.** Alternativa b. Espelhos indicados pelo projeto são fontes legítimas, e a integridade do arquivo deve ser conferida com a soma de verificação.

**Questão 7.** É o hábito de trocar de distribuição com frequência no computador principal. Custos: tempo gasto em reinstalar e reconfigurar; risco de perda de dados a cada formatação; aprendizado superficial, pois as dificuldades são abandonadas em vez de resolvidas; perda de continuidade de configurações e anotações. Alternativa: manter uma distribuição estável no computador principal e experimentar outras em máquinas virtuais ou em modo *live*.

**Questão 8.** Para o servidor de arquivos: versão de longo prazo, com sistema mínimo e sem ambiente gráfico, como Debian estável ou Ubuntu Server LTS; evitar versões intermediárias, atualização contínua e derivadas pequenas, e não deixar de registrar o fim de manutenção. Para o laboratório escolar: versão de longo prazo com ambiente leve o bastante para a máquina mais fraca, instalada de forma idêntica em todas; evitar instalações diferentes em cada máquina e distribuições educacionais sem manutenção vigente.
