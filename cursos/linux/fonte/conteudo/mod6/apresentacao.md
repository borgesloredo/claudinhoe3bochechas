## Título e carga horária

**Módulo 6 – Gerenciamento de Arquivos, Usuários e Permissões**

Carga horária: 25 horas, distribuídas em 5 aulas de 5 horas cada.

Este módulo dá continuidade ao trabalho com o terminal iniciado no Módulo 5. Lá, você aprendeu a percorrer a árvore de diretórios, a manipular arquivos e a buscar ajuda no próprio sistema. Agora, vai entender as regras que governam esses arquivos e dominar as ferramentas que fazem do terminal um ambiente de trabalho completo: quem são os usuários e os grupos de um sistema Linux, como as permissões decidem o que cada um pode fazer, como empacotar, compactar e proteger os dados com cópias de segurança, como editar arquivos de texto sem sair do terminal e como combinar comandos simples para resolver problemas complexos.

São conhecimentos que separam quem apenas usa o sistema de quem começa a administrá-lo. Eles serão exigidos nos módulos seguintes: a instalação de programas com o APT, no Módulo 7, depende do uso consciente do `sudo`; a administração básica e os *scripts* de *shell*, no Módulo 8, apoiam-se nos editores de texto, nos redirecionamentos e nos filtros estudados aqui.

## Objetivos do módulo

Ao concluir este módulo, você deverá ser capaz de:

- explicar o caráter multiusuário do Linux, identificar usuários e grupos e administrar contas com os comandos adequados, aplicando o princípio do privilégio mínimo;
- ler e alterar permissões e propriedade de arquivos e diretórios, montar uma pasta compartilhada de grupo e diagnosticar mensagens de "Permissão negada";
- empacotar e compactar arquivos com `tar`, `gzip`, `bzip2`, `xz` e `zip`, sincronizar diretórios com `rsync` e planejar, executar e testar cópias de segurança;
- editar arquivos de texto no terminal com `nano` e com o essencial do `vi` e do Vim, alterando arquivos de configuração com método e segurança;
- redirecionar entradas e saídas, encadear comandos com *pipes* e usar filtros de texto para analisar arquivos de dados e de *log*.

## Como estudar este módulo

Este é um módulo essencialmente prático. Estude com o terminal aberto e digite todos os exemplos, em vez de apenas lê-los; compare a saída obtida com a apresentada na apostila e procure explicar as diferenças, que são naturais entre versões e instalações. Sempre que possível, use uma máquina virtual, como aprendeu no Módulo 3: várias atividades criam e removem contas, alteram permissões e editam arquivos do sistema, e um ambiente de testes permite errar sem receio.

Cada aula traz uma atividade prática com roteiro passo a passo, exercícios de fixação (cujas respostas comentadas estão no gabarito, ao final da apostila), sugestões de pesquisa em fontes oficiais e um estudo de caso ambientado na realidade brasileira. As aulas foram planejadas para ser estudadas na ordem: os grupos da Aula 1 são usados nas permissões da Aula 2; as permissões explicam cuidados da Aula 3; os editores da Aula 4 servem para criar os arquivos de dados da Aula 5.

O quadro a seguir apresenta a organização do módulo.

::: quadro titulo=Organização do Módulo 6
| Aula | Tema | Carga horária |
|---|---|---|
| 1 | Usuários e grupos | 5 h |
| 2 | Permissões e propriedade de arquivos | 5 h |
| 3 | Compactação, empacotamento e backup | 5 h |
| 4 | Editores de texto no terminal | 5 h |
| 5 | Redirecionamentos, pipes e filtros de texto | 5 h |
| Total | | 25 h |
:::

Ao final do módulo, a avaliação reúne 20 questões objetivas, quatro por aula. Antes de respondê-la, revise os resumos e os pontos-chave de cada aula e refaça, sem consultar a apostila, os comandos que lhe pareceram mais difíceis. Um aviso de segurança vale para todo o módulo: comandos executados com `sudo` têm poder sobre o sistema inteiro; leia-os com atenção antes de pressionar Enter e nunca execute, como administrador, um comando que você não compreende.
