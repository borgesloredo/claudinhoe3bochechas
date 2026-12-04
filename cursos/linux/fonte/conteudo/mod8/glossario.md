**Agente de tratamento**: na LGPD, o controlador ou o operador, isto é, quem decide sobre o tratamento de dados pessoais ou quem o realiza em nome de outro.

**Alvo (target)**: unidade do systemd que agrupa outras unidades e representa um estado do sistema, como `multi-user.target` ou `graphical.target`.

**Carga média (load average)**: indicador da quantidade média de processos em execução ou à espera de processador e de disco nos últimos 1, 5 e 15 minutos; interpreta-se em comparação com o número de núcleos.

**Chave privada**: parte secreta de um par de chaves criptográficas; no SSH, permanece apenas no computador do usuário e deve ser protegida por frase secreta.

**Chave pública**: parte de um par de chaves que pode ser distribuída; no SSH, é gravada no arquivo `authorized_keys` do servidor para autorizar o acesso.

**Código de saída (exit status)**: número de 0 a 255 que um comando devolve ao terminar; zero indica sucesso e qualquer outro valor indica falha.

**Controle de tarefas (job control)**: recurso do shell para suspender, retomar e alternar comandos entre primeiro e segundo plano, com `jobs`, `fg`, `bg` e Ctrl+Z.

**Cron**: serviço que executa comandos em horários programados, conforme tabelas de agendamento chamadas crontabs.

**Crontab**: tabela de agendamento do cron; cada linha tem cinco campos de tempo (minuto, hora, dia do mês, mês e dia da semana) seguidos do comando.

**Daemon**: processo de longa duração que roda em segundo plano, geralmente iniciado com o sistema, para prestar um serviço.

**Defesa em camadas**: princípio de segurança que combina várias barreiras independentes, de modo que a falha de uma não comprometa todo o sistema.

**DHCP**: protocolo que fornece automaticamente a uma máquina o endereço IP, a máscara, o *gateway* e os servidores DNS.

**DNS**: sistema que traduz nomes de domínio em endereços IP e vice-versa.

**Endereço IP**: identificador numérico de uma interface de rede; no IPv4 tem 32 bits e é escrito como quatro números separados por pontos.

**Endereço privado**: endereço IPv4 de uma das faixas reservadas pelo RFC 1918 para uso interno em redes locais, não encaminhado na internet pública.

**Engenharia social**: conjunto de técnicas de persuasão usadas para induzir pessoas a revelar informações ou executar ações que comprometem a segurança.

**Escalonador**: componente do kernel que decide qual processo usa o processador a cada instante.

**Firewall**: filtro de tráfego de rede que permite ou bloqueia conexões de acordo com regras; no Linux, é implementado pelo kernel e configurado por ferramentas como o `ufw`.

**Função (shell)**: bloco de comandos com nome, definido dentro de um script, que pode ser chamado como se fosse um comando.

**Gateway padrão**: equipamento, em geral o roteador, para o qual a máquina envia os pacotes destinados a redes diferentes da sua.

**Incidente de segurança**: evento, confirmado ou suspeito, que compromete a confidencialidade, a integridade ou a disponibilidade de informações ou sistemas.

**Journal**: registro centralizado e indexado de mensagens do sistema mantido pelo systemd e consultado com `journalctl`.

**LGPD**: Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709, de 2018), que disciplina o tratamento de dados pessoais no Brasil.

**Loopback**: interface de rede virtual (`lo`) com o endereço `127.0.0.1`, pela qual a máquina se comunica consigo mesma.

**Máscara de rede**: valor que indica quantos bits do endereço IP identificam a rede; na notação CIDR é escrita após uma barra, como em `/24`.

**NAT**: tradução de endereços de rede, técnica pela qual o roteador substitui endereços privados por um endereço público nos pacotes que saem para a internet.

**NetworkManager**: serviço de gerenciamento de conexões de rede usado nas estações de trabalho das principais distribuições, controlado pela interface gráfica, pelo `nmtui` e pelo `nmcli`.

**Nice (gentileza)**: valor de -20 a 19 que influencia a prioridade de um processo; quanto maior, menor a prioridade.

**Parâmetro posicional**: variável especial (`$1`, `$2`, ...) que contém um argumento passado ao script na linha de comando.

**Phishing**: golpe em que mensagens falsas, que imitam instituições conhecidas, induzem a vítima a fornecer senhas e dados ou a instalar programas maliciosos.

**PID**: número que identifica um processo de forma única enquanto ele existe.

**Porta**: número de 0 a 65535 que identifica, em um endereço IP, o serviço ou programa ao qual uma conexão se destina.

**PPID**: PID do processo pai, isto é, daquele que criou o processo em questão.

**Privilégio mínimo**: princípio segundo o qual cada usuário e cada programa deve ter apenas as permissões necessárias à sua função.

**Processo**: programa em execução, com sua memória, seus arquivos abertos, seu dono e seu estado.

**Rotação de logs**: mecanismo que arquiva, compacta e descarta periodicamente arquivos de registro antigos para evitar que ocupem todo o disco.

**Script de shell**: arquivo de texto com comandos a serem executados em sequência por um interpretador de comandos, como o Bash.

**Serviço**: no systemd, unidade do tipo `.service` que descreve um processo gerenciado pelo sistema, com regras de início, parada e reinício.

**Shebang**: primeira linha de um script, iniciada por `#!`, que indica o interpretador a ser usado, como `#!/bin/bash`.

**Sinal**: aviso enviado pelo kernel a um processo para comunicar um evento ou pedir uma ação, como `TERM` (encerrar) e `KILL` (encerrar à força).

**SMART**: tecnologia de automonitoramento de discos que registra indicadores de saúde, consultados com o comando `smartctl`.

**SSH**: protocolo de acesso remoto seguro, que cifra toda a comunicação entre cliente e servidor; implementado pelo OpenSSH.

**systemd**: gerenciador de sistema e de serviços que ocupa o PID 1 nas principais distribuições, responsável pela inicialização e pela supervisão dos serviços.

**Timer**: unidade do systemd que dispara a execução de outra unidade em momentos programados, alternativa ao cron.

**Verificação em duas etapas**: método de autenticação que exige, além da senha, um segundo fator, como um código gerado no celular ou uma chave física.
