# Aplicativos do dia a dia e personalização

## Objetivos de aprendizagem

- Identificar os aplicativos livres equivalentes aos programas mais usados em outros sistemas, raciocinando por tarefa e não por marca.
- Utilizar o LibreOffice com segurança na troca de documentos, distinguindo os formatos ODF e OOXML.
- Escolher e configurar aplicativos de navegação, e-mail, comunicação, imagem, mídia e PDF.
- Instalar impressoras e scanners e diagnosticar os problemas mais comuns com CUPS e SANE.
- Instalar fontes, temas e ícones e fazer cópia de segurança das configurações pessoais guardadas na pasta do usuário.
- Decidir o que fazer quando um programa só existe para Windows, avaliando alternativas, versões web, máquinas virtuais e o Wine.

## Introdução

Chegamos à última aula do módulo, e ela trata da pergunta que, no fundo, decide se alguém fica ou não no Linux: "vou conseguir fazer as minhas coisas?". Ninguém liga o computador para admirar o ambiente de desktop. Liga para escrever um currículo, fechar a planilha do mês, responder a e-mails, participar de uma reunião por vídeo, imprimir um boleto, digitalizar um documento, tratar a foto do produto que vai para a loja virtual. O ambiente gráfico, que estudamos nas quatro aulas anteriores, é o palco; os aplicativos são a peça.

A boa notícia é que, para a imensa maioria das tarefas cotidianas, existem aplicativos livres maduros, gratuitos, em português e disponíveis na loja da sua distribuição. Vários deles você talvez já use no Windows sem saber que são software livre: o Firefox, o VLC, o LibreOffice, o GIMP. A notícia que exige franqueza é que nem tudo tem equivalente perfeito, que a troca de documentos com quem usa outros programas pede alguns cuidados, e que certos programas específicos só existem para Windows. Esta aula trata das duas notícias com a mesma seriedade.

O fio condutor é uma mudança de mentalidade: parar de perguntar "onde está o programa X?" e passar a perguntar "que tarefa eu preciso realizar?". Quem procura o programa X se frustra por não encontrá-lo; quem procura uma forma de editar textos, tratar imagens ou assinar um PDF descobre que há mais de um caminho.

Na segunda metade da aula, voltamos ao próprio computador: como fazer impressora e scanner funcionarem, como instalar fontes e mudar a aparência, onde ficam guardadas as suas configurações e como protegê-las com cópia de segurança, e quais hábitos de produtividade valem em qualquer ambiente. Como sempre, o detalhamento técnico da instalação de programas fica para o Módulo 7; aqui, usaremos a loja gráfica e alguns comandos simples.

## Equivalentes livres: pensar em tarefas, não em marcas

### O mapa de equivalências

O quadro a seguir relaciona tarefas comuns aos aplicativos livres mais difundidos para cada uma. Todos estão nos repositórios das grandes distribuições; vários já vêm instalados.

::: quadro titulo=Tarefas do dia a dia e aplicativos livres correspondentes
| Tarefa | Aplicativos livres | Observação |
|---|---|---|
| Textos, planilhas e apresentações | LibreOffice Writer, Calc e Impress | abre e grava também formatos da Microsoft |
| Navegar na web | Firefox, Chromium | Chromium é a base aberta do Chrome |
| E-mail, agenda e contatos | Thunderbird, Evolution, KMail | ou o webmail do provedor |
| Editar fotos e imagens | GIMP, Krita | Krita é voltado à pintura digital |
| Desenho vetorial | Inkscape | formato nativo SVG |
| Ver e anotar PDF | visualizador do ambiente, Okular | edição leve com o LibreOffice Draw |
| Vídeo e música | VLC, reprodutores do ambiente | VLC traz seus próprios codecs |
| Editar áudio e vídeo | Audacity, Kdenlive, Shotcut | gravação de tela com OBS Studio |
| Compactar arquivos | integrado ao gerenciador de arquivos | zip, tar e outros formatos |
:::

Duas observações ajudam a ler esse quadro. Primeiro, **software livre não é sinônimo de "exclusivo do Linux"**: quase todos esses programas têm versão para Windows e macOS. Isso permite uma migração em duas etapas, muito recomendada: adotar primeiro os aplicativos livres no sistema atual e, quando eles já forem familiares, trocar o sistema por baixo. Segundo, o que os une é o modelo de licenciamento que você estudou no Módulo 1: as quatro liberdades de usar, estudar, modificar e redistribuir [@fsf_freesw]. Na prática cotidiana, isso significa poder instalar em quantas máquinas quiser, sem chave de ativação e sem preocupação com licenças vencidas.

### Onde obter os aplicativos

Como vimos nas Aulas 2 e 3, cada ambiente tem sua **loja gráfica**: Software no GNOME, Discover no Plasma, a central de aplicativos no Ubuntu; nos ambientes leves, as distribuições incluem uma loja ou um gerenciador de pacotes gráfico. O procedimento é o mesmo em todas: pesquisar pelo nome ou pela função, abrir a página do aplicativo, clicar em instalar e informar a senha.

Antes de instalar, crie o hábito de ler três informações na página do aplicativo:

- a **origem** (repositório da distribuição ou formato universal, como Flatpak e Snap, que serão comparados no Módulo 7);
- a **licença**, que indica se o programa é livre ou proprietário;
- a **data da última atualização** e as avaliações, que sinalizam se o projeto está vivo.

::: atencao
No Linux, o caminho normal para obter um programa é a loja ou o repositório da distribuição, e não o instalador baixado de um site qualquer. Desconfie de páginas que oferecem "baixar grátis" versões de programas conhecidos, e nunca execute comandos copiados de fóruns ou vídeos sem entender o que fazem. Quando um programa não estiver na loja, vá ao **site oficial do projeto** e siga as instruções de lá. A Cartilha de Segurança para Internet recomenda obter programas apenas de fontes confiáveis e mantê-los atualizados [@certbr], e as lojas das distribuições atendem a ambos os requisitos de uma vez.
:::

## LibreOffice e os formatos de documento

### A suíte

O **LibreOffice** é a suíte de escritório livre mantida pela fundação The Document Foundation e vem instalado por padrão na maioria das distribuições de desktop. Seus módulos são:

- **Writer**: editor de textos, para cartas, relatórios, trabalhos acadêmicos, currículos e livros.
- **Calc**: planilhas, com fórmulas, gráficos, tabelas dinâmicas e filtros.
- **Impress**: apresentações de slides.
- **Draw**: desenhos, fluxogramas, cartazes e edição leve de PDF.
- **Base**: banco de dados de mesa.
- **Math**: editor de fórmulas matemáticas.

A interface padrão usa menus e barras de ferramentas clássicas. Quem prefere o estilo de abas, parecido com o das versões recentes do Microsoft Office, pode trocá-la no menu Exibir, opção Interface do usuário. Os conceitos de trabalho são os mesmos de qualquer suíte: estilos de parágrafo, cabeçalhos e rodapés, sumário automático e mala direta no Writer; referências de células, funções e gráficos no Calc; modelos, transições e modo de apresentador no Impress. Os nomes das funções do Calc em português seguem o padrão que você conhece de outras planilhas (`SOMA`, `MÉDIA`, `SE`, `PROCV`).

### Dois mundos de formatos: ODF e OOXML

Aqui está o ponto que mais gera dúvidas e que você precisa dominar. Existem duas grandes famílias de formatos de documentos de escritório:

- **ODF** (*OpenDocument Format*): padrão aberto, publicado como norma internacional, e formato nativo do LibreOffice, que por padrão carrega e salva arquivos nele [@m4_libreoffice_help]. As extensões são `.odt` (texto), `.ods` (planilha) e `.odp` (apresentação).
- **OOXML** (*Office Open XML*): formato criado pela Microsoft e nativo do Microsoft Office. As extensões são `.docx`, `.xlsx` e `.pptx`.

O LibreOffice abre e grava os dois. O Microsoft Office também abre e grava ODF. Então, onde está o problema? Está na palavra **fidelidade**. Cada programa foi projetado em torno do seu formato nativo; ao gravar no formato do outro, faz uma tradução, e traduções podem perder nuances. Um documento simples (texto corrido, títulos, uma tabela, uma imagem) atravessa a fronteira sem danos. Um documento complexo (formatação elaborada, caixas de texto sobrepostas, controle de alterações extenso, macros, gráficos sofisticados, fontes incomuns) pode chegar do outro lado com quebras de página deslocadas, textos fora do lugar ou recursos inoperantes.

::: figura tipo=comparativo | titulo=Formatos de documentos de escritório e suas extensões | fonte=@m4_libreoffice_help
ODF, padrão aberto | Nativo do LibreOffice; Texto em odt; Planilha em ods; Apresentação em odp; Norma internacional pública
OOXML, da Microsoft | Nativo do Microsoft Office; Texto em docx; Planilha em xlsx; Apresentação em pptx; Lido e gravado pelo LibreOffice
PDF, para entrega final | Aparência fixa em qualquer sistema; Ideal para enviar e imprimir; Não se destina a edição; Exportado por um botão do LibreOffice
:::

### Regras práticas para a troca de documentos

A experiência acumulada por quem convive com os dois mundos pode ser resumida em seis regras:

1. **Trabalhe no formato nativo do programa que você usa.** Se você edita no LibreOffice, mantenha o original em ODF. Você evita traduções repetidas, que acumulam pequenos desvios.
2. **Se o destinatário só vai ler ou imprimir, envie PDF.** O botão de exportar diretamente como PDF gera um arquivo com aparência idêntica em qualquer computador. É a regra para currículos, propostas comerciais, ofícios e trabalhos escolares.
3. **Se o destinatário vai editar e usa o Microsoft Office, envie uma cópia em OOXML.** Use Arquivo, Salvar como, e escolha o formato Word, Excel ou PowerPoint. Guarde o original em ODF.
4. **Quando o documento vai e volta muitas vezes entre pessoas com programas diferentes, combinem um formato único** e mantenham a formatação simples: estilos em vez de formatação manual, tabelas em vez de tabulações, imagens ancoradas de forma simples.
5. **Cuide das fontes.** Boa parte dos "defeitos" de compatibilidade é, na verdade, falta da fonte usada no documento: o programa a substitui por outra de largura diferente, e as quebras de linha e de página mudam. Trataremos disso na seção sobre fontes.
6. **Macros não são portáveis.** Planilhas com macros escritas para o Microsoft Office em geral precisam ser reescritas ou mantidas no programa original.

Ao salvar em formato que não é o nativo, o LibreOffice exibe um aviso perguntando se você quer manter o formato atual ou usar ODF. Não é uma mensagem de erro; é um lembrete da primeira regra.

::: exemplo O currículo que chega certo em qualquer lugar
Maria preparou o currículo no Writer e vai enviá-lo a três empresas. Ela procede assim:

1. Salva o original como `curriculo-maria-souza.odt`, na pasta Documentos. Esse é o arquivo que ela vai atualizar no futuro.
2. Clica no botão de exportar diretamente como PDF e gera `curriculo-maria-souza.pdf`. Abre o PDF para conferir se está em uma página e se os acentos estão corretos.
3. Para a empresa cujo formulário de inscrição exige arquivo do Word, usa Arquivo, Salvar como, formato Word, e gera `curriculo-maria-souza.docx`. Em seguida, fecha esse arquivo e reabre o `.odt` para continuar trabalhando no original.

Maria envia o PDF sempre que há escolha. Ela sabe que o recrutador pode abrir o arquivo no celular, em um computador com outra versão de programa ou em um sistema de triagem, e o PDF é o único dos três formatos cuja aparência não depende de quem abre.
:::

::: saiba PDF híbrido e conversão em lote
Na janela de opções da exportação para PDF, o LibreOffice oferece o **PDF híbrido**, que embute dentro do PDF uma cópia do documento em ODF. O destinatário vê um PDF comum; você, ao abri-lo no LibreOffice, recupera o documento editável. Outra facilidade pouco conhecida é a conversão pela linha de comando, sem abrir a interface, útil para converter muitos arquivos de uma vez:

```
$ soffice --headless --convert-to pdf relatorio.odt
```

O comando gera `relatorio.pdf` na pasta atual. Com o uso de curingas, que você aprenderá no Módulo 5, converte-se uma pasta inteira de documentos com uma única linha.
:::

### E as suítes na nuvem?

As suítes de escritório que funcionam pelo navegador, oferecidas por grandes provedores, operam normalmente no Linux, porque dependem apenas de um navegador atualizado. Para quem trabalha em equipes que editam documentos simultaneamente nesses serviços, nada muda. Vale apenas lembrar a diferença de natureza: ali os documentos ficam nos servidores do provedor, sob os termos de uso dele, enquanto no LibreOffice ficam no seu disco, sob o seu controle e a sua responsabilidade de fazer cópias de segurança.

## Internet e comunicação

### Navegadores

O **Firefox**, desenvolvido pela Mozilla, é o navegador padrão da maioria das distribuições. O **Chromium** é o projeto de código aberto que serve de base ao Google Chrome e a vários outros navegadores; tem a mesma aparência e o mesmo motor, sem alguns componentes proprietários. Navegadores proprietários populares também costumam oferecer versão para Linux, obtida no site oficial do fabricante ou na loja de aplicativos.

Para o usuário, o navegador no Linux é idêntico ao que ele conhece: mesmas abas, mesmos favoritos, mesmos complementos. O recurso de **sincronização**, que exige uma conta no serviço do navegador, traz favoritos, senhas e histórico de outro computador em minutos, o que torna a migração quase indolor. Três cuidados merecem menção:

- **Complementos**: instale poucos, apenas do catálogo oficial do navegador. Cada extensão tem acesso ao que você faz nas páginas e consome memória.
- **Perfis**: favoritos, senhas e histórico ficam em um perfil dentro da sua pasta pessoal. Veremos onde, na seção sobre cópia de segurança.
- **Navegação privativa**: em computadores compartilhados, use a janela privativa, que não guarda histórico nem mantém sessões abertas ao ser fechada.

Como a web é hoje a plataforma de boa parte dos serviços (bancos, governo, ensino a distância, sistemas de gestão), ter um bom navegador resolve, sozinho, uma grande parcela da pergunta "vou conseguir fazer as minhas coisas?".

### E-mail

Quem usa webmail não precisa de mais nada. Para quem prefere um programa de e-mail, o mais difundido é o **Thunderbird**: reúne várias contas em uma só janela, mantém cópia local das mensagens, tem calendário, catálogo de endereços e filtros. Ao adicionar uma conta, basta informar nome, endereço e senha; para os provedores mais conhecidos, o programa descobre sozinho os servidores. Para os demais, você precisará dos dados que o provedor informa: servidor de entrada, servidor de saída e tipo de acesso.

Convém entender a diferença entre os dois tipos de acesso de entrada. No **IMAP**, as mensagens ficam no servidor e o programa mostra uma cópia sincronizada; ler no celular e no computador mantém tudo igual nos dois. No **POP**, as mensagens são baixadas para o computador e, em geral, apagadas do servidor; ficam só naquela máquina. Para a maioria das pessoas, o IMAP é a escolha certa. O Evolution, do GNOME, e o KMail, do KDE, são alternativas integradas aos respectivos ambientes.

### Videoconferência e mensagens

Os principais serviços de **videoconferência** funcionam diretamente no navegador, sem instalar nada: você recebe o endereço da reunião, abre, autoriza o uso da câmera e do microfone e participa. Há também serviços inteiramente baseados em software livre, como o Jitsi Meet, que pode ser usado pelo navegador. Vários serviços comerciais oferecem, além disso, aplicativo próprio para Linux; verifique no site oficial de cada um.

Antes de uma reunião importante, faça um teste de cinco minutos: confirme no painel de som qual microfone e qual saída estão selecionados, teste a câmera e experimente o **compartilhamento de tela**. Em sessões Wayland, como vimos na Aula 1, ao compartilhar a tela o próprio ambiente exibe uma janela pedindo que você escolha qual tela ou janela será mostrada. É uma proteção de privacidade, e não um defeito.

Para **mensagens instantâneas**, os serviços mais populares têm versão web, que funciona em qualquer navegador, e alguns oferecem aplicativo para Linux na loja da distribuição. Vale o critério da origem: prefira o aplicativo publicado pelo próprio serviço ou empacotado pela distribuição.

::: atencao
Câmera, microfone e compartilhamento de tela dão a um site ou aplicativo acesso ao que acontece na sua casa ou no seu escritório. Conceda a permissão apenas quando for usar, e revise periodicamente, nas configurações do navegador, quais sites têm autorização permanente. Antes de compartilhar a tela, feche janelas com dados pessoais, extratos e conversas; sempre que possível, compartilhe **uma janela específica**, e não a tela inteira. E lembre-se de que as notificações que surgem durante o compartilhamento também são vistas por todos: ative o modo "não perturbe" do ambiente.
:::

## Imagem, mídia e PDF

### Imagens: GIMP, Krita e Inkscape

Há dois tipos de imagem digital, e saber a diferença evita escolher a ferramenta errada. Imagens **matriciais** (ou de mapa de bits) são formadas por pontos: fotografias, capturas de tela, digitalizações. Perdem qualidade quando ampliadas. Imagens **vetoriais** são descritas por formas geométricas: logotipos, ícones, diagramas. Podem ser ampliadas sem perda, do cartão de visita ao *outdoor*.

O **GIMP** é o editor de imagens matriciais mais completo do software livre: recorte, redimensionamento, ajuste de cores e de exposição, remoção de imperfeições, camadas, máscaras, filtros. É a resposta para "preciso tratar uma foto". Seu formato nativo é o `.xcf`, que preserva as camadas; para publicar, exporta-se para JPEG, PNG ou outro formato. Um detalhe confunde os iniciantes: no GIMP, **Salvar** grava sempre em `.xcf`, e **Exportar** gera os formatos de uso geral. O **Krita** também trabalha com imagens matriciais, mas é voltado à pintura e à ilustração digital.

O **Inkscape** é o editor vetorial, indicado para logotipos, cartazes, convites, etiquetas e ilustrações. Seu formato nativo é o SVG, um padrão aberto da web. Para a gráfica, exporta PDF; para as redes sociais, PNG.

Para tarefas simples do dia a dia (recortar, girar, redimensionar uma foto para anexar a um e-mail), o visualizador de imagens do próprio ambiente costuma bastar, sem abrir um editor completo.

::: exemplo Foto de produto para a loja virtual
Dona Cida vende bolos por encomenda e precisa de fotos padronizadas para o catálogo. Com o GIMP, seu neto ensina o roteiro:

1. Abrir a foto e usar a ferramenta de corte com proporção fixa de 1 por 1, para deixar a imagem quadrada.
2. Em Imagem, Redimensionar imagem, definir 1.080 pontos de largura.
3. Em Cores, ajustar brilho e contraste até o bolo ficar com aparência natural.
4. Em Arquivo, Exportar como, salvar com o nome `bolo-cenoura-01.jpg`, com qualidade em torno de 85.

O original da câmera permanece intacto, porque o GIMP só altera um arquivo quando se exporta sobre ele. Para vinte fotos, o roteiro leva menos de meia hora, e todas ficam no mesmo padrão.
:::

### Áudio e vídeo

O **VLC** é o reprodutor multimídia mais conhecido do software livre e tem uma virtude prática: traz embutidos os decodificadores para quase todos os formatos de áudio e de vídeo, de modo que "simplesmente toca". Os ambientes também trazem reprodutores próprios, mais simples e integrados ao visual do sistema.

Se um vídeo não abrir no reprodutor do ambiente, a causa mais provável é a falta de um decodificador (*codec*) que, por razões de patente ou de licença, algumas distribuições não instalam por padrão. Há duas saídas: usar o VLC ou instalar os pacotes de suporte multimídia que a distribuição oferece, no Ubuntu apresentados já na tela do instalador como software de terceiros [@ubuntu_docs].

Para produzir conteúdo, as ferramentas livres cobrem bem o uso doméstico e o de pequenas empresas: **Audacity** para gravar e editar áudio; **Kdenlive** e **Shotcut** para editar vídeo; **OBS Studio** para gravar a tela e fazer transmissões ao vivo, muito usado em videoaulas.

### PDF

Trabalhar com PDF envolve quatro necessidades distintas, cada uma com sua ferramenta:

- **Ler, pesquisar e imprimir**: o visualizador de documentos do ambiente.
- **Anotar, destacar e preencher formulários**: o visualizador do GNOME e, com mais recursos, o Okular, do KDE, permitem destacar trechos, inserir notas e preencher campos de formulários.
- **Juntar, separar, girar e reordenar páginas**: aplicativos específicos de organização de páginas, como o PDF Arranger, disponível nos repositórios.
- **Criar PDF**: qualquer programa imprime em PDF. Na janela de impressão, escolha a opção de imprimir em arquivo. No LibreOffice, prefira o botão de exportação direta.

Para pequenas correções em um PDF existente, o LibreOffice Draw abre o arquivo e permite alterar textos e imagens, com resultados razoáveis em documentos simples. O PDF, porém, é um formato de entrega final; sempre que possível, edite o documento original e exporte de novo.

## Impressoras e scanners

### Como a impressão funciona no Linux

O sistema de impressão usado pelas distribuições Linux é o **CUPS**. Ele roda como um serviço em segundo plano, recebe os trabalhos enviados pelos aplicativos, organiza-os em filas, converte cada documento para a linguagem que a impressora entende e o entrega ao dispositivo, por USB ou pela rede [@nemeth2018]. Os painéis de impressoras dos ambientes, que você viu nas aulas anteriores, são apenas interfaces gráficas para o CUPS; por isso, uma impressora adicionada no GNOME aparece igualmente em qualquer aplicativo e em qualquer outro ambiente instalado.

Durante muito tempo, cada modelo de impressora exigia um *driver* específico. Hoje predomina a **impressão sem *driver***: impressoras que seguem padrões abertos de impressão em rede anunciam-se sozinhas na rede local e informam ao computador as suas capacidades (tamanhos de papel, frente e verso, cores), de modo que o sistema as utiliza sem nenhum software do fabricante [@m4_debian_cups]. A maior parte das impressoras de rede e multifuncionais vendidas nos últimos anos funciona assim, inclusive muitas ligadas por USB, com o auxílio de um componente que apresenta o dispositivo USB como se fosse de rede.

A figura a seguir mostra o caminho de um documento até o papel.

::: figura tipo=fluxo | titulo=Caminho de um trabalho de impressão no Linux | fonte=@m4_debian_cups
Aplicativo: o usuário aciona Imprimir e escolhe impressora e opções
Fila do CUPS: o trabalho entra na fila da impressora escolhida
Conversão: o documento é convertido para o formato aceito pela impressora
Envio: o trabalho segue por USB ou pela rede até o dispositivo
Impressora: o equipamento imprime e informa o estado ao sistema
:::

### Adicionando uma impressora

Na maioria dos casos, o roteiro é curto:

1. Ligue a impressora e conecte-a ao computador por USB ou à mesma rede (cabo ou Wi-Fi) em que o computador está.
2. Abra o painel de impressoras do seu ambiente. Impressoras de rede compatíveis costumam aparecer sozinhas, até mesmo sem que você adicione nada, diretamente na janela de impressão dos aplicativos.
3. Se não aparecer, clique em adicionar, aguarde a busca e selecione o modelo encontrado.
4. Imprima uma página de teste e, no mesmo painel, defina-a como padrão.

Nos ambientes que não têm painel próprio, como o Xfce, as distribuições incluem um utilitário genérico de configuração de impressão, que faz o mesmo trabalho. E há uma terceira via, que funciona em qualquer sistema: a **interface web do CUPS**, acessada digitando `http://localhost:631` no navegador da própria máquina. Ela permite adicionar e remover impressoras, ver filas e consultar registros; para as tarefas administrativas, pede usuário e senha de uma conta com permissão para administrar impressão.

Pelo terminal, dois comandos de consulta ajudam no diagnóstico. O primeiro mostra as impressoras configuradas, seu estado e qual é a padrão; o segundo lista os trabalhos na fila:

```
$ lpstat -p -d
impressora Escritorio_L3250 está inativa.  habilitada desde seg 30 nov 2026
destino padrão do sistema: Escritorio_L3250
$ lpstat -o
Escritorio_L3250-42     maria     184320   sex 04 dez 2026 09:12:31
```

"Inativa", aqui, significa pronta e sem trabalhos em andamento. A última linha indica um trabalho de número 42, enviado por `maria`, parado na fila. O comando `cancel -a` remove todos os trabalhos pendentes do usuário, o que resolve o caso clássico da fila travada por um documento problemático.

### Quando a impressora não é reconhecida

Siga uma ordem de investigação, do mais simples ao mais trabalhoso:

- **Conexão.** A impressora está ligada, sem erro no visor, e na mesma rede do computador? Redes para visitantes costumam isolar os dispositivos entre si.
- **Fila.** Há um trabalho antigo travando os demais? Limpe a fila e tente de novo.
- **Modelo antigo ou sem suporte aos padrões abertos.** Procure, na loja ou nos repositórios da distribuição, o pacote de *drivers* para a marca; vários fabricantes têm conjuntos de *drivers* livres empacotados, como o HPLIP, para equipamentos HP.
- ***Driver* do fabricante.** Em último caso, consulte o site oficial do fabricante, na seção de suporte do modelo, procurando pacotes para Linux no formato da sua distribuição. A instalação de pacotes avulsos é assunto do Módulo 7.

Antes de **comprar** uma impressora, a ordem se inverte: verifique, na especificação do produto, se ela suporta impressão em rede por padrões abertos, usados também por celulares, pois esse é o melhor indicador de que funcionará sem esforço no Linux. É a mesma lógica de verificação prévia de compatibilidade que estudamos no Módulo 3.

### Scanners

Para digitalização, a base é o projeto **SANE**, sigla de *Scanner Access Now Easy*, que define uma interface comum de acesso a scanners. A arquitetura separa claramente duas partes: os *backends*, que são os controladores de cada família de equipamentos, e os *frontends*, que são os programas com os quais o usuário digitaliza [@m4_sane]. Assim como na impressão, as multifuncionais de rede atuais costumam ser atendidas por um *backend* genérico, sem *driver* do fabricante.

O *frontend* mais simples é o aplicativo de digitalização de documentos presente em muitas distribuições (o Digitalizador de documentos, de nome técnico Simple Scan): escolhe-se entre texto e foto, clica-se em digitalizar, giram-se ou recortam-se as páginas e salva-se em PDF ou em imagem. Ele reúne várias páginas em um único PDF, o que atende à necessidade mais comum de escritórios e estudantes. No KDE há aplicativos equivalentes, e o XSane oferece controle fino para quem precisa.

Para saber se o sistema enxerga o scanner, use o comando de linha do próprio SANE:

```
$ scanimage -L
device `airscan:e0:EPSON L3250 Series' is a eSCL EPSON L3250 Series
```

Se a lista vier vazia, verifique a conexão, a rede e se os pacotes de suporte a scanners estão instalados. Lembre-se de que, em uma multifuncional, impressão e digitalização são funções independentes: é comum uma funcionar e a outra exigir ajuste.

::: exemplo Multifuncional nova no escritório
O escritório de Maria comprou uma multifuncional com Wi-Fi. Ela conecta o equipamento à rede do escritório pelo visor da própria impressora e, no notebook com Ubuntu, abre um documento e clica em Imprimir: a impressora já aparece na lista, sem nenhuma instalação. Imprime uma página de teste em frente e verso.

Para digitalizar, abre o Digitalizador de documentos; o equipamento é detectado, e ela digitaliza um contrato de quatro páginas pelo alimentador automático, salvando em um único PDF. Na estação da recepção, que fica na rede de visitantes, a impressora não aparece. Maria lembra que essa rede isola os dispositivos; depois de mover a estação para a rede interna, tudo funciona. Nenhum *driver* foi baixado em nenhum momento.
:::

## Fontes, temas e ícones

### Fontes

As fontes merecem mais atenção do que costumam receber, porque estão na raiz de muitos problemas de compatibilidade de documentos. Quando um arquivo usa uma fonte que não existe no computador, o programa a substitui por outra; se a substituta tiver letras mais largas ou mais estreitas, o texto "anda", e o documento de uma página passa a ocupar duas.

As distribuições trazem famílias de fontes livres projetadas para ter **as mesmas medidas** de fontes proprietárias muito usadas, justamente para preservar a paginação. As fontes Liberation, por exemplo, correspondem em medidas a Arial, Times New Roman e Courier New; as fontes Carlito e Caladea, a Calibri e Cambria. Você pode perguntar ao sistema qual fonte será usada no lugar de outra:

```
$ fc-match Arial
LiberationSans-Regular.ttf: "Liberation Sans" "Regular"
$ fc-match Calibri
Carlito-Regular.ttf: "Carlito" "Regular"
```

A primeira resposta diz que, onde um documento pedir Arial, o sistema usará Liberation Sans. Se a resposta para Calibri for uma fonte genérica qualquer, é sinal de que o pacote com a fonte compatível não está instalado; no Debian e no Ubuntu, procure por pacotes cujo nome começa com `fonts-` na loja ou nos repositórios.

Para instalar uma fonte avulsa (um arquivo `.ttf` ou `.otf` obtido de fonte legítima, como a tipografia da identidade visual da sua empresa), há dois caminhos:

- **Pelo ambiente gráfico**: dê um duplo clique no arquivo; o visualizador de fontes mostra uma amostra e um botão de instalar.
- **Manualmente**: copie o arquivo para a pasta `~/.local/share/fonts` (crie-a, se não existir). A fonte fica disponível apenas para o seu usuário. Fontes para todos os usuários ficam em diretórios do sistema e exigem privilégios de administrador.

Depois de copiar, feche e reabra o aplicativo em que pretende usar a fonte. O comando `fc-list` mostra todas as fontes que o sistema enxerga, e `fc-cache -f` força a atualização do cadastro de fontes.

::: atencao
Fontes são obras protegidas por direito autoral e distribuídas sob licenças, como qualquer programa. Copiar as fontes de uma instalação do Windows para outro computador ou baixar "pacotes de fontes" de sites de procedência duvidosa pode violar essas licenças e, no segundo caso, ainda expõe a máquina a arquivos adulterados. Prefira as fontes livres dos repositórios e, para fontes comerciais, respeite os termos sob os quais foram adquiridas. A legislação brasileira trata o programa de computador e seu licenciamento em lei própria, que você estudou no Módulo 1 [@brasil1998a].
:::

### Temas e ícones

A aparência dos ambientes, como vimos, é formada por camadas: tema dos componentes das janelas, tema das bordas, conjunto de ícones, cursor e papel de parede. Cada ambiente tem sua tela para escolher entre os temas instalados (Aparência nas Configurações do GNOME e do Xfce, o grupo de aparência nas Configurações do Sistema do Plasma, o aplicativo Ajustes para opções adicionais no GNOME).

A fonte mais segura de temas e ícones adicionais são os repositórios da distribuição, que trazem diversos conjuntos empacotados e testados. Temas obtidos em outros lugares são copiados para pastas dentro do diretório pessoal: por convenção, temas em `~/.themes` ou `~/.local/share/themes`, e ícones e cursores em `~/.icons` ou `~/.local/share/icons`. Como ficam na sua pasta pessoal, não exigem senha de administrador e afetam apenas o seu usuário.

Dois conselhos práticos poupam aborrecimentos. O primeiro: prefira os ajustes que o ambiente oferece de fábrica (estilo claro ou escuro, cor de destaque, papel de parede), porque são testados a cada versão; temas de terceiros podem deixar aplicativos com textos ilegíveis ou botões desalinhados após uma atualização. O segundo: personalização deve servir ao uso. Um tema escuro reduz o cansaço visual à noite; ícones maiores e fonte ampliada ajudam quem tem dificuldade de visão; um papel de parede sóbrio distrai menos. Comece por aí.

## Configurações pessoais: cópia de segurança, acessibilidade e produtividade

### Onde ficam as suas configurações

No Linux, as preferências de cada usuário ficam **dentro da própria pasta pessoal**, em arquivos e pastas ocultos, isto é, com nome iniciado por ponto. Essa organização tem uma consequência extraordinária: copiar a pasta pessoal, incluindo os itens ocultos, leva consigo documentos **e** configurações. Trocar de computador ou reinstalar o sistema deixa de significar "configurar tudo de novo".

Pressione `Ctrl+H` no gerenciador de arquivos, com a pasta pessoal aberta, e os itens ocultos aparecerão. A figura a seguir mostra os mais importantes.

::: figura tipo=arvore | titulo=Itens ocultos da pasta pessoal que guardam configurações e dados de aplicativos
/home/maria
  .config  # configurações dos aplicativos e do ambiente
  .local
    share  # dados dos aplicativos, fontes e ícones do usuário
  .cache  # arquivos temporários, pode ficar fora do backup
  .mozilla  # perfil do Firefox, com favoritos e senhas
  .thunderbird  # perfil do Thunderbird, com contas e mensagens
  .ssh  # chaves de acesso remoto
  .bashrc  # configuração do shell
  .var
    app  # dados de aplicativos Flatpak
  snap  # dados de aplicativos Snap
:::

Os três primeiros seguem os padrões XDG que apresentamos na Aula 1: `~/.config` para configurações, `~/.local/share` para dados e `~/.cache` para o que pode ser recriado. Programas mais antigos, ou com tradição própria, usam uma pasta oculta com o seu nome diretamente na pasta pessoal. Aplicativos instalados nos formatos Flatpak e Snap guardam seus dados em locais próprios, o que explica por que o perfil de um mesmo programa pode estar em lugares diferentes conforme a forma de instalação. Para saber com certeza onde está o perfil do Firefox, digite `about:profiles` na barra de endereços; no Thunderbird, consulte a página de informações para solução de problemas, no menu de ajuda.

::: quadro titulo=O que incluir e o que deixar de fora da cópia de segurança da pasta pessoal
| Item | Incluir? | Motivo |
|---|---|---|
| Documentos, Imagens e demais pastas visíveis | sim | são os seus arquivos de trabalho |
| `~/.config` e `~/.local/share` | sim | configurações e dados dos aplicativos |
| Perfis de navegador e de e-mail | sim | favoritos, senhas salvas, contas e mensagens |
| `~/.ssh` e chaves de criptografia | sim, com proteção | dão acesso a outros sistemas |
| `~/.cache` | não | é recriado automaticamente e ocupa muito espaço |
| Lixeira e Downloads antigos | em geral, não | revise antes e descarte o que não serve |
:::

### Fazendo a cópia

A forma mais simples, suficiente para começar, é gráfica: conecte um disco externo, abra a pasta pessoal, mostre os ocultos com `Ctrl+H`, selecione as pastas visíveis e os itens ocultos relevantes e copie-os para uma pasta com a data no nome, como `backup-maria-2026-12-04`. Há também aplicativos de cópia de segurança com interface gráfica nas lojas das distribuições, que agendam cópias periódicas e guardam versões anteriores dos arquivos.

No GNOME, cujas preferências ficam no banco dconf, é possível exportar todas as configurações do ambiente para um arquivo de texto e importá-las depois em outra máquina:

```
$ dconf dump / > gnome-configuracoes.txt
$ dconf load / < gnome-configuracoes.txt
```

O primeiro comando grava as configurações no arquivo indicado; o segundo as carrega de volta. Os sinais `>` e `<` são redirecionamentos, que você estudará no Módulo 6, assim como as ferramentas apropriadas para cópias de segurança completas e automatizadas (`tar` e `rsync`) e a estratégia 3-2-1, já apresentada no Módulo 3.

::: exemplo Migrando o Firefox e o Thunderbird para o computador novo
Maria comprou um notebook e quer levar para ele os favoritos, as senhas salvas e os e-mails. No computador antigo, com os dois programas fechados, ela mostra os ocultos na pasta pessoal e copia para um pendrive as pastas `.mozilla` e `.thunderbird` (confirmando antes, em `about:profiles`, que o perfil está mesmo ali). No notebook novo, com os mesmos programas instalados da mesma forma e ainda não abertos, cola as duas pastas na pasta pessoal. Ao abrir o Firefox, encontra favoritos, histórico e complementos; no Thunderbird, as contas e as mensagens.

Dois cuidados garantiram o sucesso: os programas estavam **fechados** durante a cópia, para que nenhum arquivo ficasse pela metade, e a versão no computador novo era **igual ou mais recente** que a do antigo. Como o pendrive passou a conter senhas salvas e toda a correspondência, Maria apagou as pastas dele logo após a migração.
:::

::: saiba Configuração que viaja com você
Como as configurações são arquivos comuns dentro da pasta pessoal, usuários experientes guardam os seus arquivos de configuração (conhecidos pelo apelido *dotfiles*, "arquivos de ponto") em um local sincronizado ou em um sistema de controle de versões, e os restauram em qualquer máquina nova em minutos. Você não precisa chegar a tanto agora, mas vale fixar o princípio descrito na referência do Debian: a configuração de cada usuário reside em seu diretório pessoal e é independente da configuração do sistema [@debian_reference]. Reinstalar o sistema preservando a pasta pessoal mantém o seu ambiente de trabalho quase intacto.
:::

### Acessibilidade nos aplicativos

Os recursos de acessibilidade do ambiente, vistos na Aula 2, combinam-se com os dos aplicativos. Três merecem destaque por servirem a todos:

- **Ampliação.** Em navegadores, visualizadores e no LibreOffice, `Ctrl` com a roda do mouse, ou `Ctrl` com as teclas de mais e de menos, aumenta e diminui o tamanho do conteúdo.
- **Modo de leitura** dos navegadores, que remove menus e anúncios e apresenta apenas o texto, com tamanho e cores ajustáveis.
- **Documentos acessíveis.** O LibreOffice inclui uma verificação de acessibilidade, que aponta imagens sem texto alternativo, títulos fora de hierarquia e baixo contraste, e pode exportar PDF com marcações de estrutura, lidas por leitores de tela. Quem produz documentos para o público, em especial no serviço público e na educação, deve adotá-la como rotina.

### Hábitos de produtividade

Grande parte do que torna alguém rápido no computador independe do ambiente. O quadro a seguir reúne atalhos que valem em praticamente todos os aplicativos gráficos do Linux.

::: quadro titulo=Atalhos de teclado comuns à maioria dos aplicativos gráficos
| Atalho | Ação |
|---|---|
| `Ctrl+C`, `Ctrl+X`, `Ctrl+V` | copiar, recortar e colar |
| `Ctrl+Shift+V` | colar sem formatação (em editores e suítes) |
| `Ctrl+Z` e `Ctrl+Y` ou `Ctrl+Shift+Z` | desfazer e refazer |
| `Ctrl+S` e `Ctrl+P` | salvar e imprimir |
| `Ctrl+F` | localizar no documento ou na página |
| `Ctrl+A` | selecionar tudo |
| `Ctrl+T`, `Ctrl+W`, `Ctrl+Shift+T` | nova aba, fechar aba e reabrir aba fechada |
| `F2` | renomear o item selecionado |
| `F11` | tela cheia |
:::

A eles se somam os recursos de ambiente que você conheceu nas aulas anteriores e que convém transformar em hábito:

- **Um contexto por área de trabalho.** Estudo em uma, comunicação em outra. Menos janelas à vista significam menos distração.
- **Abrir pelo teclado.** Tecla Super ou Meta, três letras, `Enter`.
- **Encaixar janelas lado a lado** para comparar e transcrever, em vez de alternar a todo momento.
- **Fixar o que se usa sempre** no painel ou no dock, e remover o resto.
- **Nomes de arquivo informativos**, com data no formato ano-mês-dia no início (`2026-12-04-orcamento-cliente.ods`), para que a ordem alfabética coincida com a cronológica.
- **Silenciar notificações** nos períodos de concentração, com o modo "não perturbe".

## Quando o programa só existe para Windows

### Uma ordem de decisão

Cedo ou tarde aparece um programa do qual você depende e que não tem versão para Linux: o sistema do contador, o programa da máquina de corte, o jogo preferido, um aplicativo exigido por um curso. Não existe resposta única, mas existe uma ordem sensata de tentativas, do caminho mais simples e seguro ao mais trabalhoso, mostrada na figura a seguir.

::: figura tipo=fluxo | titulo=Ordem de decisão para programas que só existem para Windows
Alternativa nativa: existe aplicativo livre que realiza a mesma tarefa
Versão web: o fornecedor oferece o serviço pelo navegador
Versão multiplataforma: há edição oficial para Linux ou em Java
Máquina virtual: executar o Windows licenciado dentro do Linux
Wine: tentar a camada de compatibilidade, com testes e cautela
Dual boot: manter o Windows instalado ao lado para esse uso
:::

**Alternativa nativa.** Volte à pergunta inicial desta aula: qual é a tarefa? Muitas vezes o programa é só o meio habitual, e um aplicativo livre resolve. Teste com um trabalho real antes de decidir.

**Versão web.** Um número crescente de sistemas comerciais, de gestão, de emissão de notas e de bancos funciona pelo navegador. Pergunte ao fornecedor; às vezes a versão web já está incluída no contrato.

**Versão multiplataforma.** Alguns programas, inclusive vários distribuídos por órgãos públicos, são oferecidos em edição para Linux ou em tecnologia que roda em qualquer sistema. Verifique sempre na página oficial de quem distribui o programa.

**Máquina virtual.** Como você aprendeu no Módulo 3, é possível instalar o Windows em uma máquina virtual e executar nela o programa necessário, em uma janela do seu Linux [@virtualbox_manual]. A compatibilidade é a melhor possível, porque o programa roda no sistema para o qual foi feito. Os custos são dois: a máquina precisa de memória suficiente para dois sistemas ao mesmo tempo, e o Windows instalado na máquina virtual precisa de licença válida, como qualquer outra instalação. Dispositivos USB específicos e programas que exigem alto desempenho gráfico podem não funcionar bem.

**Wine.** O **Wine** é uma camada de compatibilidade que permite executar programas feitos para Windows diretamente no Linux, sem o Windows. O próprio projeto esclarece que ele não é um emulador: em vez de simular um computador com Windows, o Wine carrega o programa e traduz, em tempo real, as chamadas que ele faria ao Windows para chamadas equivalentes do sistema [@m4_wine_faq]. Quando funciona, o programa abre como uma janela comum, com bom desempenho.

**Dual boot.** Manter o Windows instalado ao lado do Linux, como visto no Módulo 3, é a solução definitiva de compatibilidade, ao preço de reiniciar a máquina para trocar de sistema.

### Wine: expectativas e cuidados

O Wine merece uma conversa franca, porque é frequentemente apresentado como solução mágica. Não é. A compatibilidade **varia de programa para programa e de versão para versão**: alguns funcionam perfeitamente, outros com pequenos defeitos, outros não abrem. O projeto mantém um banco de dados público de aplicativos no qual os usuários relatam o funcionamento de cada programa em cada versão; consultá-lo antes de qualquer tentativa poupa horas.

Com isso em mente, adote estes cuidados:

- **Instale o Wine pelos repositórios da distribuição** ou conforme as instruções do site oficial do projeto, nunca por pacotes de terceiros desconhecidos.
- **Teste antes de depender.** Reproduza no Wine o seu uso real do programa (abrir, salvar, imprimir, exportar) antes de abandonar a alternativa que funcionava.
- **Não conte com o Wine para programas críticos** que envolvam *drivers* de hardware, dispositivos de proteção por USB, certificados digitais em *token* ou integração profunda com o Windows. Para esses casos, máquina virtual ou dual boot são mais seguros.
- **Programas maliciosos para Windows também podem rodar no Wine** e alcançar os arquivos da sua pasta pessoal. O fato de estar no Linux não torna seguro executar um instalador de origem duvidosa.
- **Atualizações podem mudar o comportamento.** Um programa que funcionava pode deixar de funcionar após a atualização do Wine ou do próprio programa.

Existem ferramentas gráficas que facilitam a administração de programas instalados com o Wine, e plataformas de jogos que incorporam camadas de compatibilidade derivadas dele, o que ampliou muito o catálogo de jogos utilizáveis no Linux. O princípio, porém, é o mesmo, e a recomendação também: consulte os relatos de compatibilidade do título específico antes de contar com ele.

::: exemplo Decidindo caso a caso
A loja de materiais de construção do seu Osvaldo vai migrar três computadores para Linux. A filha, Patrícia, lista os programas usados e aplica a ordem de decisão:

- **Planilhas e orçamentos**: alternativa nativa, o LibreOffice. Ela converte os modelos e testa a impressão.
- **Sistema de emissão de notas**: o fornecedor oferece versão web, incluída no plano. Resolvido pelo navegador.
- **Programa de etiquetas da impressora térmica**: só existe para Windows e depende do *driver* do equipamento. Patrícia decide manter um dos três computadores com Windows para essa função, em vez de arriscar o Wine com um programa que conversa diretamente com hardware.
- **Jogo de paciência de que o pai gosta**: há vários equivalentes livres na loja de aplicativos.

Resultado: dois computadores com Linux, um com Windows, nenhuma interrupção no balcão. Patrícia registrou em um caderno que, quando a impressora térmica for trocada, a compatibilidade com Linux será critério de compra.
:::

Esse exemplo ilustra a conclusão mais madura sobre o tema: migrar não precisa ser tudo ou nada. Uma casa ou empresa pode usar Linux onde ele atende bem e manter outro sistema onde há uma dependência real, reduzindo custos e riscos sem criar um problema novo.

## Atividades de aprendizagem

### Atividade prática

**Objetivo:** realizar um conjunto de tarefas cotidianas com aplicativos livres, configurar impressão em PDF, instalar uma fonte e fazer cópia de segurança de configurações pessoais. Tempo estimado: 1 hora e 30 minutos.

1. Abra a loja de aplicativos do seu ambiente e localize as páginas do GIMP, do Inkscape e do VLC. Para cada um, anote a origem do pacote, a licença e a versão. Instale os que ainda não estiverem instalados.
2. No LibreOffice Writer, redija um currículo de uma página (pode ser fictício), usando estilos de título e uma tabela simples. Salve como `curriculo.odt` em uma pasta `pratica-aula5`, dentro de Documentos.
3. Exporte o currículo diretamente como PDF e abra o resultado no visualizador de documentos. Depois, use Salvar como para gerar `curriculo.docx`. Feche e reabra o `.docx` no próprio Writer e compare com o original: houve alguma diferença de formatação?
4. No LibreOffice Calc, monte uma planilha de orçamento doméstico com cinco despesas, uma coluna de valores e a função `SOMA`. Salve em `.ods` e exporte em PDF.
5. No terminal, execute `fc-match Arial`, `fc-match "Times New Roman"` e `fc-match Calibri`. Anote as respostas e explique, em uma frase, o que elas significam para a compatibilidade de documentos.
6. Crie a pasta `~/.local/share/fonts`, se não existir. Instale uma fonte livre adicional pela loja ou pelos repositórios (por exemplo, um pacote de fontes cujo nome comece com `fonts-`) e confirme com `fc-list | grep -i` seguido de parte do nome da fonte. Use-a no título do currículo.
7. Abra uma fotografia qualquer no GIMP, recorte-a em formato quadrado, redimensione para 800 pontos de largura e exporte como JPEG com outro nome. Confirme que o arquivo original não foi alterado.
8. Se houver impressora disponível, adicione-a pelo painel do ambiente e imprima uma página de teste; execute `lpstat -p -d` e interprete a saída. Se não houver, abra `http://localhost:631` no navegador, explore a interface do CUPS e, em um aplicativo qualquer, imprima um documento em arquivo PDF.
9. Se houver scanner ou multifuncional, execute `scanimage -L` e digitalize uma página com o aplicativo de digitalização, salvando em PDF.
10. No gerenciador de arquivos, mostre os itens ocultos da pasta pessoal. Localize `.config`, `.local/share` e `.cache` e, pelas propriedades de cada pasta, anote o tamanho de cada uma. Localize a pasta do perfil do Firefox consultando `about:profiles`.
11. Com o navegador fechado, copie a pasta `.config` e a pasta do perfil do navegador para uma pasta `backup-config-AAAA-MM-DD` (com a data de hoje), em um pendrive ou em outra pasta do disco. Se usa GNOME, gere também o arquivo com `dconf dump / > gnome-configuracoes.txt` e guarde-o junto.
12. Escolha um programa que você usa no Windows e que não conheça equivalente. Aplique a ordem de decisão desta aula: pesquise alternativa nativa, versão web e versão para Linux no site oficial; se nada servir, consulte o banco de dados de aplicativos do projeto Wine e registre o que os relatos dizem. Escreva a sua conclusão em cinco linhas.

### Exercícios de fixação

**Questão 1.** Explique por que a pergunta "que tarefa preciso realizar?" é mais produtiva, para quem migra para o Linux, do que a pergunta "onde está o programa X?".

**Questão 2.** As extensões `.odt`, `.ods` e `.odp` pertencem a qual família de formatos e correspondem, respectivamente, a que tipos de documento?
a) OOXML: texto, planilha e apresentação.
b) ODF: texto, planilha e apresentação.
c) PDF: texto, imagem e formulário.
d) ODF: planilha, texto e desenho.
e) OOXML: apresentação, planilha e texto.

**Questão 3.** Você redigiu uma proposta comercial no Writer e vai enviá-la a um cliente que apenas a lerá e imprimirá. Em que formato deve enviar e por quê? E se o cliente precisasse editar o texto no Microsoft Office?

**Questão 4.** Um documento recebido de um colega aparece com as quebras de página deslocadas em relação ao original. A causa mais provável, entre as alternativas, é:
a) o arquivo foi corrompido no envio por e-mail.
b) o Linux não é capaz de abrir documentos de outros sistemas.
c) a fonte usada no documento não está instalada e foi substituída por outra de medidas diferentes.
d) o monitor está com a escala configurada de forma errada.
e) o documento foi salvo em PDF.

**Questão 5.** Descreva o papel do CUPS e do SANE e explique o que significa "impressão sem *driver*".

**Questão 6.** Sobre a pasta pessoal do usuário no Linux, assinale a alternativa correta.
a) As configurações dos aplicativos ficam em diretórios do sistema, inacessíveis ao usuário.
b) A pasta `~/.cache` é a mais importante para a cópia de segurança.
c) As configurações ficam em arquivos e pastas ocultos, como `~/.config`, e copiá-los preserva as preferências do usuário.
d) Arquivos ocultos não podem ser copiados pelo gerenciador de arquivos.
e) Aplicativos Flatpak e Snap guardam seus dados sempre em `~/.config`.

**Questão 7.** O Wine é um emulador do Windows? Explique o que ele faz e cite três cuidados ao utilizá-lo.

**Questão 8.** Uma pequena empresa depende de um programa que só existe para Windows e que usa um dispositivo USB de proteção. Seguindo a ordem de decisão estudada, quais opções você descartaria primeiro e qual recomendaria? Justifique.

### Pesquisa complementar orientada

1. Na ajuda oficial do LibreOffice (help.libreoffice.org), localize a página sobre os formatos de arquivo XML e a página sobre exportação para PDF. Produza um resumo de uma página explicando quais versões do ODF podem ser escolhidas e quais opções de exportação para PDF são relevantes para acessibilidade e arquivamento.
2. Na Cartilha de Segurança para Internet, do CERT.br, leia os fascículos sobre navegação segura e sobre cópias de segurança. Elabore uma lista de verificação com dez itens aplicáveis ao seu computador.
3. No site oficial do projeto Wine, leia as perguntas frequentes e consulte o banco de dados de aplicativos para dois programas de seu interesse. Registre, para cada um, a avaliação informada pelos usuários, a versão testada e os problemas relatados.

## Resumo da aula

Para a maior parte das tarefas cotidianas existem aplicativos livres maduros: LibreOffice para escritório, Firefox e Chromium para a web, Thunderbird para e-mail, GIMP, Krita e Inkscape para imagem, VLC e outros para mídia, além de boas ferramentas para PDF. A chave é raciocinar pela tarefa a realizar e obter os programas pela loja ou pelos repositórios da distribuição.

Na troca de documentos, vimos que o ODF é o formato aberto e nativo do LibreOffice, que os formatos da Microsoft são lidos e gravados com fidelidade variável, e que o PDF é o formato de entrega quando o destinatário apenas lê. Tratamos de impressão e digitalização, com o CUPS e o SANE por trás dos painéis gráficos e com a impressão sem *driver* simplificando a maior parte dos casos.

Na personalização, aprendemos a instalar fontes e a entender sua relação com a compatibilidade de documentos, a escolher temas e ícones com prudência e, principalmente, a localizar e copiar as configurações pessoais guardadas em itens ocultos da pasta do usuário. Encerramos com hábitos de produtividade e com uma ordem de decisão para programas que só existem para Windows, na qual o Wine é uma possibilidade a testar, e não uma garantia.

- Pense na tarefa, não na marca do programa; instale a partir da loja ou do site oficial do projeto.
- Mantenha o original em ODF, envie PDF para leitura e OOXML apenas quando o destinatário precisar editar.
- Fontes ausentes são causa frequente de documentos desalinhados; `fc-match` mostra a substituição em uso.
- CUPS gerencia a impressão e SANE a digitalização; equipamentos de rede recentes costumam funcionar sem *driver*.
- Configurações pessoais ficam em itens ocultos da pasta pessoal, como `~/.config` e `~/.local/share`; `~/.cache` pode ficar fora da cópia.
- Copie perfis de navegador e de e-mail com os programas fechados e proteja a mídia que os contém.
- Atalhos universais, áreas de trabalho e nomes de arquivo com data são hábitos que valem em qualquer ambiente.
- Para programas exclusivos do Windows: alternativa nativa, versão web, versão multiplataforma, máquina virtual, Wine e dual boot, nessa ordem.

## Estudo de caso

Caso fictício elaborado para fins didáticos. Os nomes de pessoas e de órgãos são inventados.

**Contexto.** A Secretaria de Assistência Social do município de Serra Azul, no interior de Minas Gerais, tem catorze computadores distribuídos entre a sede e dois centros de atendimento. Diante do fim do suporte da versão do sistema operacional instalada e do custo de renovar licenças de sistema e de suíte de escritório, a secretária, Dra. Regina, autorizou um projeto-piloto de migração para Linux com LibreOffice em quatro máquinas da sede. O piloto é conduzido por Leandro, servidor do setor de informática da prefeitura, com o apoio de Vanessa, assistente administrativa que se ofereceu para ser a primeira usuária.

**Problema.** Depois de três semanas, Leandro reuniu as ocorrências. A primeira: os ofícios da secretaria usam um modelo em `.docx`, herdado de gestões anteriores, com cabeçalho feito de caixas de texto e imagens sobrepostas e uma fonte que não existe nas máquinas com Linux; aberto no Writer, o brasão sai deslocado e o texto invade a segunda página. A segunda: a Secretaria de Fazenda devolveu duas planilhas enviadas em `.ods`, dizendo que "o arquivo veio em formato estranho". A terceira: a multifuncional de rede da sede imprimiu de imediato, mas a impressora antiga do setor de cadastro, ligada por USB, não foi reconhecida. A quarta: o programa de envio de dados a um órgão estadual só é fornecido para Windows e utiliza certificado digital em *token* USB. A quinta, positiva: o sistema de cadastro de famílias, que funciona pelo navegador, operou sem qualquer alteração, e Vanessa relatou que as máquinas ficaram mais rápidas. Houve ainda um susto: ao reinstalar o sistema em uma das máquinas para corrigir um erro de particionamento, Leandro formatou o disco inteiro e Vanessa perdeu os favoritos do navegador e os modelos pessoais de documento, que ninguém havia copiado.

**Análise.** Leandro tratou cada ocorrência com o que se viu nesta aula. Para os ofícios, concluiu que o problema não era o LibreOffice nem o Linux, e sim um modelo frágil: refez o modelo em ODF, com cabeçalho verdadeiro, imagem ancorada e estilos, usando uma fonte livre disponível nos dois sistemas, e instalou os pacotes de fontes de medidas compatíveis para os documentos antigos. Propôs uma regra de circulação de documentos: originais em ODF, envio em PDF para quem apenas lê e, para os setores que ainda editam no Microsoft Office, cópia em OOXML até que o município defina um padrão. Para a impressora antiga, verificou o modelo, encontrou *driver* nos repositórios da distribuição e a colocou em funcionamento; registrou que, nas próximas compras, o suporte a padrões abertos de impressão deve constar da especificação.

O programa com certificado em *token* foi o ponto mais delicado. Leandro descartou o Wine, por se tratar de programa crítico que depende de dispositivo USB, e avaliou duas saídas: uma máquina virtual com Windows licenciado em um dos computadores ou a permanência de uma única máquina com Windows para essa rotina mensal. Também consultou o órgão estadual sobre a existência de versão web. Quanto à perda dos dados de Vanessa, reconheceu a falha de procedimento e incluiu no roteiro de migração um passo obrigatório: cópia da pasta pessoal completa, com os itens ocultos, e dos perfis de navegador antes de qualquer reinstalação, com conferência da cópia pela própria usuária.

No relatório à Dra. Regina, Leandro apresentou os ganhos observados, as pendências, o custo evitado e uma recomendação de expansão gradual, setor por setor, acompanhada de uma hora de capacitação por equipe.

**Questões para reflexão**

1. O problema dos ofícios foi atribuído, de início, ao LibreOffice. Que elementos do caso mostram que a causa estava no modelo e nas fontes? Que práticas de elaboração de documentos evitam esse tipo de fragilidade?
2. Avalie a regra de circulação de documentos proposta por Leandro. Como você responderia, com cortesia e precisão técnica, à Secretaria de Fazenda sobre o "formato estranho"?
3. Por que Leandro descartou o Wine para o programa com certificado em *token*? Entre máquina virtual e uma máquina dedicada com Windows, que fatores você pesaria?
4. A perda dos favoritos e modelos de Vanessa poderia ter sido evitada de que forma? Que itens da pasta pessoal deveriam constar do roteiro de cópia de segurança antes da migração de cada máquina?
5. A secretaria lida com dados pessoais de famílias atendidas. Que cuidados adicionais a migração exige quanto a cópias de segurança em mídias removíveis, perfis de navegador com senhas salvas e descarte ou reaproveitamento dos discos antigos?
