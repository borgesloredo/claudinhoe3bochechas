## Título e carga horária

**Módulo 7 – Gerenciamento de Pacotes com o APT**

Carga horária: 25 horas, distribuídas em 5 aulas de 5 horas cada.

Até aqui você aprendeu a instalar o Linux, a usar o ambiente gráfico, a navegar pelo sistema de arquivos no terminal, a cuidar de usuários e permissões e a combinar comandos com redirecionamentos e *pipes*. Falta uma habilidade que separa quem apenas usa o sistema de quem de fato o mantém: instalar, atualizar e remover programas com segurança. Nas distribuições da família Debian, como o próprio Debian, o Ubuntu e o Linux Mint, esse trabalho é feito pelo APT, o conjunto de ferramentas que busca programas em repositórios oficiais, confere a autenticidade do que foi baixado, resolve dependências e mantém tudo atualizado com poucos comandos.

Este módulo foi organizado para que você entenda primeiro as ideias (o que é um pacote, o que é um repositório, por que o modelo é diferente de baixar instaladores em sites) e só depois os comandos. Assim, quando uma mensagem de erro aparecer, você saberá em que parte da engrenagem ela nasceu e o que fazer a respeito.

## Objetivos do módulo

Ao concluir as cinco aulas, você deverá ser capaz de:

- explicar o que são pacotes, dependências, repositórios e espelhos, e descrever a relação entre o APT e o `dpkg`;
- localizar, instalar, reinstalar e remover programas com o comando `apt`, interpretando a tela de confirmação antes de aceitar qualquer operação;
- manter o sistema atualizado, distinguindo `apt upgrade` de `apt full-upgrade`, segurando pacotes quando necessário e configurando atualizações automáticas de segurança;
- adicionar e remover repositórios de terceiros com os cuidados exigidos, e diagnosticar com método os problemas mais comuns do gerenciamento de pacotes;
- reconhecer os formatos universais (Snap, Flatpak e AppImage) e os gerenciadores de outras famílias de distribuições, escolhendo com critério a origem de cada programa que instala.

## Como estudar este módulo

Este é um módulo essencialmente prático. Leia cada aula com um terminal aberto e repita os comandos, de preferência em uma máquina virtual como a que você criou no Módulo 3: nela você pode errar à vontade, tirar um instantâneo (*snapshot*) antes de um experimento arriscado e voltar atrás se algo sair do previsto. Os exemplos usam o Debian e o Ubuntu como referência; sempre que o comportamento muda de uma distribuição para outra, o texto avisa.

Três recomendações valem para todas as aulas. A primeira: leia o que o APT escreve na tela antes de responder "sim". A maior parte dos acidentes com pacotes acontece quando alguém confirma uma operação sem ler a lista de pacotes que seriam removidos. A segunda: nunca copie e cole comandos de páginas da internet sem entender o que cada parte faz, principalmente quando envolvem `sudo`, repositórios ou chaves. A terceira: anote. Mantenha um arquivo de texto com os comandos que usou, os erros que encontrou e como os resolveu.

Em cada aula, faça a atividade prática por inteiro, responda aos exercícios de fixação sem consultar o gabarito e só então confira as respostas. O estudo de caso, ao final, mostra o conteúdo aplicado em uma situação verossímil do cotidiano brasileiro. O quadro a seguir mostra a organização do módulo.

::: quadro titulo=Organização do Módulo 7
| Aula | Tema | Carga horária |
|---|---|---|
| 1 | Pacotes, repositórios e o APT | 5 h |
| 2 | Instalando e removendo pacotes com o APT | 5 h |
| 3 | Atualizando o sistema com o APT | 5 h |
| 4 | Repositórios, dpkg e solução de problemas | 5 h |
| 5 | Outros formatos e gerenciadores de pacotes | 5 h |
| Total | Cinco aulas | 25 h |
:::

Ao final das cinco aulas, resolva a avaliação do módulo: são 20 questões objetivas, quatro por aula. Use o gabarito comentado para entender cada resposta e, se errar uma questão, volte à seção correspondente antes de seguir para o Módulo 8.
