## Título e carga horária

**Módulo 8 – Configuração, Administração Básica e Próximos Passos**

Carga horária: 25 horas, distribuídas em 5 aulas de 5 horas cada.

Este é o módulo de encerramento do curso. Nos sete módulos anteriores, você conheceu o software livre e as distribuições, instalou o sistema, aprendeu a usar o ambiente gráfico e o terminal, a gerenciar arquivos, usuários, permissões e pacotes. Agora, o foco passa a ser o sistema em funcionamento: o que está rodando, como a máquina se comunica com as outras, como mantê-la segura e saudável, como fazê-la trabalhar sozinha e como você pode continuar evoluindo depois do curso.

## Objetivos do módulo

Ao final deste módulo, você deverá ser capaz de:

- observar e controlar processos, gerenciar serviços com o systemd, consultar registros do sistema e agendar tarefas;
- compreender os conceitos mínimos de rede, configurar conexões com o NetworkManager, diagnosticar falhas de conectividade e acessar máquinas remotamente com SSH;
- aplicar princípios e práticas de segurança básica, configurar um *firewall* simples, executar rotinas de manutenção e reconhecer as responsabilidades de quem administra máquinas com dados de terceiros, à luz da LGPD;
- escrever, testar, depurar e agendar scripts de shell para automatizar tarefas do dia a dia;
- planejar a continuidade dos estudos, usando documentação oficial, comunidades, certificações e um projeto final integrador.

## Como estudar este módulo

Este módulo é essencialmente prático. Cada aula apresenta os conceitos, mostra os comandos com saídas comentadas e termina com um roteiro de diagnóstico ou uma lista de verificação que você poderá reaproveitar na vida real. Estude com o terminal aberto e digite os exemplos; ler sem praticar rende pouco.

Recomendamos fortemente que as atividades sejam feitas na máquina virtual criada no Módulo 3, com um *snapshot* tirado antes de cada sessão. Nas aulas de rede e de segurança, você alterará configurações que podem interromper a conexão; no laboratório, um erro custa apenas alguns minutos. Para a prática de SSH, o ideal é dispor de duas máquinas na mesma rede, que podem ser o seu computador e uma máquina virtual.

As aulas têm uma sequência intencional. A primeira, sobre processos e serviços, fornece ferramentas (`systemctl`, `journalctl`, `cron`) que serão usadas em todas as seguintes. A segunda e a terceira formam um par: primeiro se aprende a conectar, depois a proteger. A quarta, sobre scripts, reúne comandos de todo o curso em pequenos programas. A quinta fecha o percurso com orientações de estudo e o projeto final, que integra os oito módulos.

Mantenha, desde a primeira aula, um caderno de laboratório: um arquivo de texto ou um caderno de papel em que você anota a data, o que tentou fazer, os comandos usados, os erros encontrados e como os resolveu. Esse registro será matéria-prima para o projeto final e, mais adiante, para o seu portfólio.

Cada aula traz uma atividade prática de cerca de uma hora e meia, exercícios de fixação com respostas comentadas no gabarito ao final da apostila, tarefas de pesquisa em fontes oficiais e um estudo de caso para reflexão. Ao concluir as cinco aulas, faça a avaliação do módulo. O quadro a seguir apresenta a organização das aulas.

::: quadro titulo=Organização do Módulo 8
| Aula | Tema | Carga horária |
|---|---|---|
| 1 | Processos e serviços | 5 h |
| 2 | Configuração básica de rede | 5 h |
| 3 | Segurança básica e manutenção do sistema | 5 h |
| 4 | Introdução a scripts de shell | 5 h |
| 5 | Comunidades, certificações e próximos passos | 5 h |
| Total | | 25 h |
:::

Uma sugestão de distribuição do tempo em cada aula: cerca de duas horas para a leitura atenta com reprodução dos exemplos, uma hora e meia para a atividade prática, uma hora para os exercícios e o estudo de caso, e meia hora para a pesquisa complementar e para atualizar o caderno de laboratório. Bons estudos.
