Esta avaliação é composta por 20 questões objetivas, quatro sobre cada aula do módulo, com cinco alternativas cada e apenas uma correta. Cada questão vale 0,5 ponto, totalizando 10 pontos. Para aprovação, é necessário obter pelo menos 70% de aproveitamento, o que corresponde a 14 acertos. O tempo sugerido é de 60 minutos. Recomenda-se responder sem consultar a apostila e, depois, conferir as respostas e os comentários no gabarito, retomando as aulas correspondentes às questões em que houver erro.

**Questão 1.** Sobre os conceitos de programa, processo e serviço, assinale a alternativa correta.
a) Programa e processo são sinônimos; ambos designam um arquivo executável guardado no disco.
b) Um mesmo programa só pode originar um processo por vez, razão pela qual cada processo tem um PID.
c) Um processo é um programa em execução, com memória, dono e estado próprios; um mesmo programa pode originar vários processos simultâneos.
d) Um serviço é um processo que só existe enquanto houver um terminal aberto pelo usuário que o iniciou.
e) O PPID identifica o usuário dono do processo, e o PID identifica o terminal em que ele roda.

**Questão 2.** Uma janela do editor de planilhas deixou de responder. O usuário localizou o PID 3920 com `pgrep`. Qual é a sequência de ações mais adequada?
a) Executar `kill 3920`, aguardar alguns segundos e, somente se o processo continuar existindo, executar `kill -KILL 3920`.
b) Executar imediatamente `kill -9 3920`, pois é a única forma de encerrar um processo.
c) Executar `renice -n 19 -p 3920`, o que encerra o processo de forma segura.
d) Executar `sudo systemctl stop 3920`, já que todo processo é um serviço do systemd.
e) Desligar o computador pelo botão de energia, para garantir que nenhum arquivo seja corrompido.

**Questão 3.** A saída de `systemctl status cups` mostra `Active: active (running)` e, na linha `Loaded`, a palavra `disabled`. O que isso significa e que providência garante a disponibilidade permanente do serviço?
a) O serviço está parado; é preciso executar `sudo systemctl start cups`.
b) O serviço falhou; é preciso reinstalar o pacote.
c) O serviço está rodando e iniciará nos próximos boots; nenhuma ação é necessária.
d) O serviço está mascarado; é preciso editar o arquivo de unidade em `/usr/lib/systemd/system`.
e) O serviço está rodando agora, mas não iniciará automaticamente no próximo boot; é preciso executar `sudo systemctl enable cups`.

**Questão 4.** Considere a seguinte linha de uma crontab: `0 7 * * 1-5 /home/maria/bin/relatorio.sh`. Quando o script será executado?
a) Todos os dias, às 7h, de janeiro a maio.
b) De segunda a sexta-feira, às 7h.
c) A cada 7 minutos, nos dias 1 a 5 de cada mês.
d) Às 0h07, nos cinco primeiros dias de cada mês.
e) Uma única vez, às 7h do dia 1º de maio.

**Questão 5.** Em uma estação, `ping -c 3 192.168.1.1` (o roteador) e `ping -c 3` em um endereço IP externo funcionam sem perdas, mas `ping -c 3 debian.org` devolve "falha temporária na resolução de nome". Em que camada está o problema?
a) No enlace: o cabo de rede está desconectado.
b) No endereço: a máquina não recebeu IP do servidor DHCP.
c) Na rota: não existe *gateway* padrão configurado.
d) Na resolução de nomes: o servidor DNS configurado não está respondendo ou está incorreto.
e) No provedor: a conexão com a internet está interrompida.

**Questão 6.** Qual dos endereços abaixo pertence a uma das faixas de endereços privados definidas no RFC 1918?
a) 8.8.4.4
b) 172.20.5.9
c) 200.160.2.3
d) 127.0.0.1
e) 192.169.1.10

**Questão 7.** Na autenticação SSH por par de chaves, o que deve ser instalado no servidor para autorizar o acesso do usuário?
a) A chave privada, gravada no arquivo `~/.ssh/known_hosts` da conta remota.
b) A frase secreta da chave, gravada no arquivo `/etc/ssh/sshd_config`.
c) A chave privada, gravada no arquivo `~/.ssh/authorized_keys` da conta remota.
d) A senha da conta local, gravada no arquivo `~/.ssh/config` do servidor.
e) A chave pública, acrescentada ao arquivo `~/.ssh/authorized_keys` da conta remota, por exemplo com `ssh-copy-id`.

**Questão 8.** Na saída de `ip addr`, a interface `enp3s0` aparece com `NO-CARRIER`, `state DOWN` e sem linha `inet`. Qual é a interpretação mais provável e a primeira verificação a fazer?
a) Não há enlace físico; deve-se verificar o cabo e o equipamento da outra ponta.
b) O servidor DNS está fora do ar; deve-se editar o `/etc/resolv.conf`.
c) O *firewall* está bloqueando a interface; deve-se desativar o `ufw`.
d) A máquina está com endereço fixo em conflito; deve-se reiniciar o roteador.
e) A interface é o *loopback*; esse estado é normal e não requer ação.

**Questão 9.** Qual das situações abaixo é um exemplo de aplicação do princípio do privilégio mínimo?
a) Aplicar `chmod 777` em uma pasta compartilhada para evitar mensagens de permissão negada.
b) Usar a conta root para navegar na internet, a fim de não precisar digitar senhas.
c) Trabalhar no dia a dia com uma conta de usuário comum e usar `sudo` apenas para tarefas administrativas.
d) Incluir todos os usuários no grupo `sudo`, para que qualquer um possa instalar programas.
e) Compartilhar uma única conta entre todos os funcionários, para simplificar o suporte.

**Questão 10.** Um servidor é administrado exclusivamente por SSH. Qual sequência de comandos ativa o `ufw` com segurança, sem risco de perder o acesso remoto?
a) `sudo ufw enable`; `sudo ufw default deny incoming`; `sudo ufw allow ssh`.
b) `sudo ufw default deny outgoing`; `sudo ufw enable`; `sudo ufw allow ssh`.
c) `sudo ufw deny ssh`; `sudo ufw enable`; `sudo ufw status`.
d) `sudo ufw default deny incoming`; `sudo ufw allow ssh`; `sudo ufw enable`.
e) `sudo ufw reset`; `sudo ufw enable`; `sudo ufw delete allow ssh`.

**Questão 11.** Um funcionário recebe um e-mail, aparentemente do banco, afirmando que a conta será bloqueada em duas horas se ele não confirmar a senha por meio de um link. Qual é a conduta recomendada?
a) Não clicar no link nem informar dados; em caso de dúvida, acessar o site do banco digitando o endereço oficial ou usar um canal de atendimento já conhecido.
b) Clicar no link e informar apenas a senha, sem o código de verificação.
c) Responder ao e-mail pedindo que o remetente comprove sua identidade.
d) Encaminhar o e-mail a todos os colegas, para que também confirmem suas senhas a tempo.
e) Abrir o link em um computador com Linux, onde páginas falsas não funcionam.

**Questão 12.** Quem administra o computador de uma clínica percebe indícios de acesso indevido a fichas de pacientes. Considerando a LGPD e o plano de resposta a incidentes estudado, qual é a conduta adequada?
a) Trocar a senha e não comentar o assunto, para não alarmar ninguém.
b) Formatar imediatamente a máquina, apagando registros, para eliminar o problema.
c) Aguardar um novo acesso indevido para ter certeza antes de tomar qualquer providência.
d) Conter o incidente, preservar as evidências e comunicar imediatamente o responsável pela organização, a quem cabe avaliar as comunicações à autoridade nacional e aos titulares.
e) Publicar o ocorrido em um fórum de suporte, anexando os registros completos do sistema, para pedir orientação.

**Questão 13.** Qual é a função da linha `#!/bin/bash` no início de um script?
a) É um comentário opcional, sem efeito, usado apenas para identificar o autor.
b) Indica ao sistema qual interpretador deve executar o arquivo quando ele é chamado diretamente.
c) Concede permissão de execução ao arquivo, dispensando o `chmod`.
d) Acrescenta o diretório do script à variável `PATH`.
e) Ativa o modo de depuração, exibindo cada comando antes de executá-lo.

**Questão 14.** Um script contém a atribuição `arquivo="Lista de Compras.txt"`. Qual das linhas abaixo exibe corretamente o conteúdo desse arquivo?
a) `cat $arquivo`
b) `cat '$arquivo'`
c) `cat arquivo`
d) `cat $(arquivo)`
e) `cat "$arquivo"`

**Questão 15.** Sobre o código de saída dos comandos, assinale a alternativa correta.
a) O código 1 indica sucesso, e o código 0 indica falha.
b) O código de saída só existe em scripts; comandos digitados no terminal não o produzem.
c) O código 0 indica sucesso, valores diferentes de zero indicam falha, e o código do último comando fica disponível em `$?`.
d) O código de saída é sempre igual ao PID do processo que terminou.
e) A variável `$#` guarda o código de saída do último comando executado.

**Questão 16.** Um script de backup funciona quando executado manualmente no terminal, a partir da pasta pessoal, mas não gera nenhum arquivo quando agendado no cron. O script usa `tar -czf backup.tar.gz Documentos` e não redireciona a saída. Qual é a explicação mais provável e a correção adequada?
a) O cron não executa scripts de usuários comuns; é preciso agendar com `sudo`.
b) O cron não aceita o comando `tar`; é preciso substituí-lo por `cp`.
c) Scripts agendados precisam ter extensão `.cron`; basta renomear o arquivo.
d) O cron só executa scripts gravados em `/etc`; é preciso mover o arquivo.
e) O script depende do diretório de trabalho e de caminhos relativos; é preciso usar caminhos absolutos e redirecionar saída e erros para um arquivo de registro.

**Questão 17.** Segundo a hierarquia de fontes de consulta recomendada no módulo, qual deve ser a primeira fonte ao surgir uma dúvida sobre as opções de um comando?
a) Um vídeo recente sobre o assunto, por ser mais didático.
b) A documentação instalada na própria máquina, como a página de manual e a opção `--help`, pois corresponde à versão em uso.
c) Um grupo de mensagens, perguntando diretamente a outros usuários.
d) Um tutorial de blog, desde que tenha muitos comentários positivos.
e) Um livro de sistemas operacionais de nível de graduação.

**Questão 18.** Qual alternativa descreve uma pergunta bem formulada para um canal de suporte comunitário?
a) "Urgente! Meu Linux parou de funcionar, alguém me ajuda?"
b) Uma foto da tela com o erro, sem texto, enviada a vários canais ao mesmo tempo.
c) Uma mensagem privada ao membro mais ativo do fórum, relatando que "a rede não funciona".
d) Uma mensagem com título específico, distribuição e versão, comandos executados e mensagens de erro copiadas como texto, além do que já foi tentado.
e) Uma mensagem que inclui a senha do usuário, para que os voluntários possam acessar a máquina e resolver.

**Questão 19.** De acordo com as informações do Linux Professional Institute apresentadas no módulo, como se obtém a certificação LPIC-1?
a) Sendo aprovado em dois exames, o 101 e o 102.
b) Sendo aprovado em um único exame prático realizado em um sistema Red Hat Enterprise Linux.
c) Concluindo qualquer curso livre de Linux com carga horária mínima de 200 horas.
d) Sendo aprovado no exame Linux Essentials, que confere automaticamente a LPIC-1.
e) Apresentando um portfólio de scripts avaliado por uma banca.

**Questão 20.** Ao publicar em um portfólio os scripts e os relatos do projeto final, que cuidado é indispensável?
a) Publicar os arquivos exatamente como estão na máquina, incluindo chaves e arquivos de configuração com senhas, para demonstrar transparência.
b) Remover todos os comentários dos scripts, para proteger o conhecimento.
c) Revisar o material e retirar senhas, chaves privadas, endereços e nomes reais e dados de terceiros, substituindo-os por exemplos fictícios.
d) Publicar apenas capturas de tela, pois texto pode ser copiado.
e) Evitar arquivos de apresentação, já que o código fala por si.
