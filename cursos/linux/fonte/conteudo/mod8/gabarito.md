# Gabarito da avaliação do módulo

O quadro a seguir apresenta as respostas da avaliação e a aula em que cada assunto foi tratado. Em seguida, cada questão é comentada.

::: quadro titulo=Gabarito da avaliação do Módulo 8
| Questão | Resposta | Aula de referência |
|---|---|---|
| 1 | c | Aula 1 |
| 2 | a | Aula 1 |
| 3 | e | Aula 1 |
| 4 | b | Aula 1 |
| 5 | d | Aula 2 |
| 6 | b | Aula 2 |
| 7 | e | Aula 2 |
| 8 | a | Aula 2 |
| 9 | c | Aula 3 |
| 10 | d | Aula 3 |
| 11 | a | Aula 3 |
| 12 | d | Aula 3 |
| 13 | b | Aula 4 |
| 14 | e | Aula 4 |
| 15 | c | Aula 4 |
| 16 | e | Aula 4 |
| 17 | b | Aula 5 |
| 18 | d | Aula 5 |
| 19 | a | Aula 5 |
| 20 | c | Aula 5 |
:::

**Questão 1.** Alternativa c. O programa é um arquivo, passivo; o processo é esse programa em execução, com memória, dono, estado e PID próprios. Abrir três terminais gera três processos do mesmo programa `bash`. Um serviço não depende de terminal, o PPID é o identificador do processo pai e o PID não identifica o terminal.

**Questão 2.** Alternativa a. O sinal padrão do `kill` é o `TERM`, um pedido de encerramento que dá ao programa a chance de fechar arquivos. O `KILL` não pode ser tratado pelo programa e deve ser o último recurso. O `renice` apenas altera a prioridade, o `systemctl` gerencia unidades e não PIDs avulsos, e desligar no botão é justamente o que mais arrisca corromper dados.

**Questão 3.** Alternativa e. `active (running)` responde à pergunta "está rodando agora?"; `enabled` ou `disabled` responde à pergunta "iniciará no próximo boot?". São estados independentes. O comando `systemctl enable` cria a associação com o alvo de inicialização; `start` não seria necessário, pois o serviço já está em execução.

**Questão 4.** Alternativa b. Os campos são minuto (0), hora (7), dia do mês (qualquer), mês (qualquer) e dia da semana (1 a 5, isto é, de segunda a sexta-feira). O quinto campo refere-se ao dia da semana, não ao mês nem ao dia do mês.

**Questão 5.** Alternativa d. Se o roteador e um endereço externo respondem, enlace, endereço, rota e saída para a internet estão funcionando. Falhando apenas os nomes, o defeito está na resolução, e a investigação segue com `resolvectl status` e `dig`.

**Questão 6.** Alternativa b. As faixas privadas são `10.0.0.0/8`, `172.16.0.0/12` (de 172.16.0.0 a 172.31.255.255) e `192.168.0.0/16`. O endereço 172.20.5.9 está na segunda. O 127.0.0.1 é o *loopback*, que não faz parte do RFC 1918, e 192.169.1.10 está fora do bloco 192.168.

**Questão 7.** Alternativa e. A chave pública é a parte que pode ser distribuída e fica no `authorized_keys` da conta remota. A chave privada nunca sai do computador do usuário. O arquivo `known_hosts` fica no cliente e guarda as chaves dos servidores já conhecidos.

**Questão 8.** Alternativa a. `NO-CARRIER` indica ausência de sinal no meio físico: cabo desconectado ou defeituoso, ou equipamento da outra ponta desligado. Sem enlace, não há como obter endereço, por isso não aparece a linha `inet`. As demais alternativas tratam de camadas superiores, que só fazem sentido investigar depois.

**Questão 9.** Alternativa c. O privilégio mínimo consiste em usar apenas os poderes necessários para cada tarefa. As demais alternativas ampliam privilégios sem necessidade ou eliminam a possibilidade de saber quem fez o quê.

**Questão 10.** Alternativa d. Define-se a política padrão, cria-se a exceção para o SSH e só então se ativa o *firewall*. Ativar antes de liberar o SSH pode derrubar a própria sessão de administração.

**Questão 11.** Alternativa a. Urgência, ameaça e pedido de senha por link são sinais clássicos de *phishing*. A conduta segura é não interagir com a mensagem e procurar a instituição por um canal oficial conhecido. O golpe não depende do sistema operacional.

**Questão 12.** Alternativa d. O plano de resposta prevê identificar, conter, preservar, comunicar, recuperar e aprender. A LGPD atribui ao controlador o dever de comunicar à autoridade nacional e aos titulares os incidentes que possam acarretar risco ou dano relevante; o papel de quem administra a máquina é levar o fato imediatamente ao responsável, sem omitir nem destruir evidências, e sem expor dados em público.

**Questão 13.** Alternativa b. O *shebang* informa ao kernel qual interpretador deve ler o arquivo. Ele não dá permissão de execução, não altera o `PATH` e não ativa depuração.

**Questão 14.** Alternativa e. As aspas duplas permitem a expansão da variável e mantêm o valor com espaços como um único argumento. Sem aspas, o nome é dividido em três; com aspas simples, o texto `$arquivo` é tomado literalmente.

**Questão 15.** Alternativa c. A convenção é universal: zero para sucesso, diferente de zero para falha, e o valor fica em `$?` até o próximo comando. A variável `$#` contém a quantidade de argumentos.

**Questão 16.** Alternativa e. O cron executa os comandos em um ambiente mínimo e sem tela; caminhos relativos passam a referir-se a outro diretório, e mensagens de erro se perdem se não forem redirecionadas. Usuários comuns podem agendar tarefas livremente, e não há exigência de extensão ou de local especial.

**Questão 17.** Alternativa b. A documentação instalada corresponde exatamente à versão do programa presente na máquina. As demais fontes vêm depois, e tutoriais exigem verificação de data e de versão.

**Questão 18.** Alternativa d. Uma boa pergunta permite que um desconhecido entenda e reproduza o problema. Urgência, fotos de tela, mensagens privadas não solicitadas e, sobretudo, exposição de senhas são práticas a evitar.

**Questão 19.** Alternativa a. Segundo o LPI, a LPIC-1 exige aprovação nos exames 101 e 102. O exame prático em sistema Red Hat corresponde a outra certificação, e o Linux Essentials é um certificado introdutório distinto.

**Questão 20.** Alternativa c. Um portfólio é público. Senhas, chaves privadas, endereços e nomes reais e dados de terceiros jamais devem ser publicados; o material deve ser revisado e descaracterizado antes.

# Respostas dos exercícios de fixação

## Aula 1

**Questão 1.** Programa é o arquivo com instruções guardado no disco, por exemplo `/usr/bin/firefox`. Processo é o programa em execução, com PID, memória, dono e estado; cada janela aberta do navegador corresponde a processos em memória. Serviço é um processo de longa duração, em segundo plano, normalmente iniciado com o sistema para atender a pedidos, como o `cups`, que espera trabalhos de impressão.

**Questão 2.** Revela que o processo 4395 foi criado pelo processo 4212, que é seu pai. Para identificar o pai, basta consultar `ps -p 4212 -o pid,comm` ou procurar a linha de PID 4212 na própria saída de `ps -ef`; o `pstree -p` também mostra a relação.

**Questão 3.** Alternativa b. O estado `Z` (zumbi) indica um processo que já terminou e aguarda apenas que o pai recolha seu código de saída. Ele não consome memória nem processador e não pode ser "morto"; se houver acúmulo, a solução é tratar o processo pai.

**Questão 4.** O `TERM` pode ser tratado pelo programa, que tem a oportunidade de salvar dados, fechar arquivos e remover temporários. O `KILL` é aplicado pelo kernel sem aviso ao programa. Usá-lo como primeira opção pode deixar arquivos corrompidos ou incompletos e recursos sem liberar.

**Questão 5.** Apertar Ctrl+Z para suspender a cópia; executar `bg` para que ela continue em segundo plano; conferir com `jobs`. O *prompt* fica livre. Se for preciso, `fg` traz a tarefa de volta ao primeiro plano.

**Questão 6.** Após a reinicialização, o serviço não será iniciado automaticamente e ficará parado até alguém iniciá-lo. Para que esteja sempre disponível, executa-se `sudo systemctl enable nome` (ou `enable --now`, que também inicia).

**Questão 7.** Uma resposta possível, lembrando que domingo é 0 (ou 7) no campo de dia da semana:

```
15 6 * * 0 /home/maria/bin/limpa.sh >> /home/maria/logs/limpa.log 2>&1
```

**Questão 8.** Com carga baixa, o processador não é o gargalo. Verificações possíveis: memória e *swap* (`free -h`, procurando pouca memória disponível e *swap* em uso); espera por disco (campo `wa` do `top` e processos em estado `D`); espaço em disco (`df -h`, procurando partições cheias); e registros (`journalctl -b -p err`, procurando erros de leitura de disco ou de montagem de pastas de rede).

## Aula 2

**Questão 1.** O endereço identifica a interface na rede; se estiver errado ou duplicado, a máquina não se comunica ou sofre conflitos. A máscara define quais endereços são vizinhos; errada, a máquina tenta falar diretamente com quem está longe ou envia ao *gateway* o que é local. O *gateway* é a saída para outras redes; errado, a rede local funciona, mas não há internet. O DNS traduz nomes; errado, endereços numéricos funcionam e nomes não.

**Questão 2.** Alternativa d. O endereço 200.150.10.3 não pertence a nenhum dos três blocos do RFC 1918; os demais pertencem, respectivamente, aos blocos `10.0.0.0/8`, `172.16.0.0/12` e `192.168.0.0/16`.

**Questão 3.** Indica que não há enlace físico: a placa está ativada, mas não detecta sinal. A primeira verificação é o cabo, nas duas pontas, e se o roteador ou *switch* está ligado, observando as luzes do conector.

**Questão 4.** Na camada de nomes (DNS). Para investigar: `resolvectl status` (ou `cat /etc/resolv.conf`), para ver quais servidores estão configurados, e `dig +short debian.org @endereço`, para testar um servidor específico; `getent hosts nome` também ajuda.

**Questão 5.** Dispositivo é a interface de rede (por exemplo, `wlp2s0`); conexão é um perfil de configuração gravado, que pode ser aplicado a um dispositivo. O `modify` altera o perfil armazenado, mas a configuração em uso só é substituída quando o perfil é reaplicado, com `nmcli connection up`.

**Questão 6.** No cliente ficam a chave privada (`~/.ssh/id_ed25519`) e a pública; a pública (`id_ed25519.pub`) é copiada para o servidor e acrescentada ao arquivo `~/.ssh/authorized_keys` da conta remota. A frase secreta cifra a chave privada no disco, de modo que, se o arquivo for copiado ou o notebook for roubado, a chave não poderá ser usada sem ela.

**Questão 7.** O serviço em `0.0.0.0:22`, pois escuta em todas as interfaces e aceita conexões vindas da rede (salvo bloqueio por *firewall*). O serviço em `127.0.0.1:631` escuta apenas no *loopback* e só pode ser acessado da própria máquina.

**Questão 8.** O endereço fixo é preferível para equipamentos que outros precisam localizar sempre no mesmo endereço: servidores, impressoras de rede, máquinas acessadas por SSH. Para evitar conflitos, escolhe-se um endereço fora da faixa distribuída pelo DHCP (ou faz-se a reserva no próprio roteador) e mantém-se um registro dos endereços fixos em uso.

## Aula 3

**Questão 1.** Privilégio mínimo é conceder a cada pessoa e a cada programa apenas as permissões necessárias à sua função. Exemplo com usuários: usar conta comum no dia a dia e manter no grupo `sudo` apenas quem administra. Exemplo com serviços: cada serviço roda com um usuário próprio e restrito, e só escuta na rede se precisar.

**Questão 2.** Porque, com uma cópia íntegra dos dados, é possível recomeçar depois de qualquer tipo de perda: defeito, erro humano, roubo, desastre ou ataque. Diante de programas que cifram arquivos, é preciso manter ao menos uma cópia desconectada da máquina ou em outro local, pois um disco permanentemente montado pode ser cifrado junto com os originais; e testar periodicamente a restauração.

**Questão 3.** Alternativa b. Primeiro a política padrão, depois a liberação do SSH e, por último, a ativação. Nas demais sequências, o *firewall* é ativado antes de existir a regra do SSH ou a regra é removida.

**Questão 4.** A primeira forma libera a porta 631 para qualquer origem; a segunda, apenas para os endereços da rede `192.168.1.0/24`. A segunda é preferível sempre que o serviço só precisa ser usado pela rede local, como uma impressora compartilhada, pois reduz a exposição.

**Questão 5.** Sinais: tom de urgência ou ameaça; pedido de senha, código ou dados de cartão; link com endereço estranho ou encurtado; anexo inesperado; oferta boa demais. Conduta: não clicar no link, não informar dados e, havendo dúvida, acessar o serviço digitando o endereço oficial ou usar um canal de atendimento já conhecido.

**Questão 6.** Protege os dados quando o equipamento desligado é perdido, roubado ou descartado: sem a frase secreta, o conteúdo do disco é ilegível. Não protege com o sistema ligado e a sessão aberta, nem contra programas maliciosos executados pelo próprio usuário, nem contra falha do disco. Aumenta a importância do backup porque o esquecimento da frase ou um defeito na área de chaves torna os dados irrecuperáveis.

**Questão 7.** Localizar: `df -h` para confirmar a partição; `sudo du -xh --max-depth=1 / | sort -h` e, em seguida, o mesmo nos diretórios maiores; ou `ncdu -x /`. Ações seguras: `sudo apt clean` e `sudo apt autoremove`; reduzir o journal com `journalctl --vacuum-time`; esvaziar a lixeira e limpar Downloads e `~/.cache`; mover arquivos grandes para outro disco.

**Questão 8.** A conduta é inadequada porque oculta um incidente que envolve dados pessoais sensíveis de terceiros, impede que a organização avalie os riscos e cumpra o dever de comunicação previsto na LGPD, e deixa a causa sem investigação. Ele deveria conter o incidente, preservar registros e evidências, comunicar imediatamente o responsável pela clínica, trocar credenciais, investigar a porta de entrada e corrigir a falha, registrando tudo.

## Aula 4

**Questão 1.** A linha indica ao kernel o interpretador que deve executar o arquivo quando ele é chamado diretamente; precisa ser a primeira porque o kernel só examina o início do arquivo. Ao executar `bash script.sh`, o interpretador é chamado explicitamente: o *shebang* é tratado como comentário, e a permissão de execução não é necessária.

**Questão 2.** Em atribuições não pode haver espaços em torno do sinal de igual; com espaços, o shell interpreta `total` como um comando com dois argumentos. A forma correta é `total=10`.

**Questão 3.** Alternativa c. As aspas duplas expandem a variável e preservam os espaços como parte de um único argumento. A forma `${arquivo}` sem aspas também é dividida nos espaços, e as aspas simples impedem a expansão.

**Questão 4.** `$1` é o primeiro argumento (em `backup.sh /mnt/hd`, vale `/mnt/hd`); `$#` é a quantidade de argumentos, usada para validar a chamada (`[ "$#" -ne 1 ]`); `"$@"` representa todos os argumentos, cada um preservado, usado em `for item in "$@"`; `$?` é o código de saída do último comando, usado para saber se ele funcionou.

**Questão 5.** Uma resposta possível:

```
if [ ! -d "$1" ]; then
    echo "Erro: diretório '$1' não encontrado." >&2
    exit 1
fi
```

**Questão 6.** Com `*.pdf`, o próprio shell gera a lista de nomes, mantendo cada nome como um item, mesmo que contenha espaços. Com `$(ls *.pdf)`, a saída do `ls` é um texto que o shell divide nos espaços, de modo que "Nota Fiscal.pdf" vira dois itens inexistentes.

**Questão 7.** `set -u` faz o script terminar com erro ao usar uma variável não definida, evitando que nomes digitados errado virem texto vazio; é útil permanentemente, no topo do script. `bash -x` exibe cada comando com as variáveis já substituídas, antes de executá-lo; é útil na depuração, quando o script não se comporta como esperado.

**Questão 8.** Causas prováveis: caminhos relativos ou comandos fora do `PATH` reduzido do cron (verificar usando caminhos absolutos); saída e erros não redirecionados, o que esconde a mensagem de falha (redirecionar para um arquivo de registro e lê-lo); dependência de algo que só existe na sessão interativa, como variáveis do `~/.bashrc` ou um disco montado apenas após o login gráfico (testar a existência no script e registrar). Também vale conferir a linha com `crontab -l`, a permissão de execução e se a máquina estava ligada no horário.

## Aula 5

**Questão 1.** Porque ela corresponde exatamente à versão do programa instalada, está sempre disponível, mesmo sem internet, e é mantida pelos próprios desenvolvedores ou pela distribuição. Tutoriais podem referir-se a outra versão ou distribuição, estar desatualizados ou conter comandos inseguros.

**Questão 2.** (I) Referência Debian; (II) página de manual do `tar` ou manual do GNU tar; (III) uma obra de administração, como o *UNIX and Linux System Administration Handbook* ou o *Debian Administrator's Handbook*; (IV) *Shell Script Profissional*.

**Questão 3.** Alternativa c. Informar ambiente, comandos, mensagens de erro como texto e tentativas anteriores permite que outra pessoa entenda e reproduza o problema. As demais alternativas descrevem práticas que dificultam a ajuda ou violam a etiqueta.

**Questão 4.** Utilidades: fornece um roteiro de estudos organizado; estabelece uma meta com prazo; serve como evidência de conhecimento perante terceiros. Limites: não substitui a prática nem garante contratação; tem custo e, em alguns casos, validade limitada; o conteúdo cobrado pode não coincidir com as necessidades do contexto em que a pessoa atua.

**Questão 5.** Dois exames, o 101 e o 102. Os exames do LPI são compostos de questões de múltipla escolha e de preenchimento de lacunas, enquanto as certificações da Red Hat e da Linux Foundation citadas na aula usam exames práticos, em que o candidato executa tarefas em um sistema real.

**Questão 6.** Porque o Git registra o histórico de alterações de arquivos de texto, permite voltar a versões anteriores, facilita o trabalho em equipe e é a forma padrão de publicar e compartilhar trabalho técnico. Exemplos: os scripts `backup.sh`, `relatorio.sh` e `organiza.sh`; o relatório do projeto final e a lista de verificação de manutenção.

**Questão 7.** Revisar cada arquivo e remover senhas, chaves privadas, endereços, nomes de máquinas e de pessoas reais e quaisquer dados de terceiros, substituindo-os por exemplos fictícios; incluir um arquivo de apresentação com instruções e limitações; e escolher uma licença para o material.

**Questão 8.** Porque documentar o que foi configurado não prova que funciona; os testes são a evidência. Exemplos: entrar com a conta de um usuário comum e confirmar que ele não acessa a pasta de outro grupo nem consegue usar `sudo`; restaurar um arquivo do backup em uma pasta temporária e compará-lo com o original; consultar `sudo ufw status` e tentar, de outra máquina, conectar a uma porta não liberada.
