# Contrato — criação de mídias didáticas originais

**Destino:** `curadoria/contrato_criacao_midia.md`  
**Versão:** 0.4  
**Estado:** proposta de consolidação após os oito pacotes do capítulo 15, sujeita à homologação humana.  
**Escopo:** produção de originais didáticos PNG e GIF orientada por especificações, em pacotes delimitados.

## 1. Finalidade

Separar a elaboração da proposta pedagógica, sua homologação e a produção dos originais. Na concepção autorizada, o agente propõe progressão, objetivos e demonstrações dentro do escopo curricular definido pelo responsável, seguindo o modelo de especificação. O responsável delibera sobre a proposta. A produção autorizada usa a especificação homologada para implementar, verificar e publicar candidatos em PR.

Este contrato é reutilizável, não uma fonte de conteúdo curricular, um catálogo semântico ou uma autorização permanente para gerar materiais. Sua existência não autoriza execução. O piloto destina-se a novos materiais; não implica migração ou revisão retroativa do acervo.

## 2. Responsabilidades e fontes

| Fonte | Autoridade | Limite |
| --- | --- | --- |
| `AGENTS.md` | Governança, autorização, Git e manutenção coordenada | Não substitui a especificação pedagógica |
| Este contrato | Produção, composição, validação e entrega de originais | Não escolhe conteúdos curriculares |
| `curadoria/modelo_especificacao_midia.md` | Estrutura das especificações | Não fornece conteúdo curricular |
| Roadmap do capítulo | Progressão, IDs, recortes e formatos | Não basta isoladamente para produzir uma demonstração ambígua |
| Especificação de mídias do capítulo | Objetivo, conteúdo, sequência, requisitos e critérios de aceitação de cada mídia | Não autoriza outros pacotes |
| Referências visuais selecionadas | Linguagem gráfica e qualidade de apresentação | Não fornecem conteúdo pedagógico novo |
| Inventário, catálogos e vocabulário | Identidade, cobertura existente e terminologia | Não substituem a inspeção dos originais |
| Responsável humano | Decisões pedagógicas, homologação e integração | Não se presume aprovação pela abertura de PR |

Consultar `curadoria/checklist.md` para decisões e ocorrências pertinentes. Avaliações históricas não sobrepõem contratos vigentes. Usar `curadoria/protocolo_mapeamento_espacial.md` como referência de integridade das regiões recortáveis e `curadoria/protocolo_retroalimentacao.md` para encaminhamento de divergências. Não executar mapeamento espacial, roteirização ou produção audiovisual como consequência automática desta atividade.

Conflitos relevantes entre fontes devem ser explicitados e encaminhados para deliberação; não escolher silenciosamente uma interpretação. São delegadas ao produtor as escolhas de composição, exemplos complementares e estados intermediários compatíveis com os requisitos homologados.

## 3. Entrada e autorização

A solicitação de produção deve identificar capítulo, documento de especificação vigente e intervalo ou conjunto de IDs autorizado. O roadmap deve estar disponível e coerente com a especificação. Localizar o diretório pelo prefixo numérico e conferir caminhos existentes e `inventario.csv`.

Antes de produzir:

1. Conferir checkout, branch, alterações preexistentes e revisão das fontes.
2. Identificar todos os IDs, formatos, nomes de destino e critérios de aceitação do pacote; conferir colisões e dependências.
3. Consultar o catálogo pertinente, se existente, e o vocabulário para evitar redundância e terminologia incompatível. Ausência de catálogo inaugural não impede produção autorizada de novos originais.
4. Inspecionar os arquivos reais escolhidos como referência visual, incluindo quadros dos GIFs. Registrar caminhos, dimensões, organização, tipografia, margens, destaques, ritmo e características a preservar. Não afirmar inspeção baseada apenas no catálogo.
5. Verificar disponibilidade das ferramentas de renderização, fontes, compilação, execução e inspeção necessárias.
6. Resolver ambiguidades ordinárias por escolhas conservadoras; solicitar decisão apenas quando faltar requisito indispensável, houver conflito pedagógico, risco de sobrescrita ou impossibilidade de validar.

A autorização de um pacote permite produzir, testar, corrigir defeitos da própria implementação, criar commit, push e PR no escopo, conforme `AGENTS.md`. Não autoriza exercícios, gabaritos, outros pacotes, alteração de originais aprovados ou merge.

## 4. Contrato da especificação de entrada

Cada mídia deve possuir, no mínimo:

- ID estável, título, formato e nome de arquivo (ou regra inequívoca para derivá-lo).
- Objetivo pedagógico observável e pré-requisitos pertinentes.
- Conteúdo indispensável: exemplo, conceitos, relações, textos ou resultados que precisam aparecer.
- Composição pretendida e regiões que precisam permanecer independentes para recorte.
- Para GIF: sequência ordenada de estados didáticos, mudanças esperadas, elementos estacionários e restrições de duração, quando essenciais.
- Requisitos obrigatórios, liberdade de implementação e critério de aceitação verificável.
- Referências específicas e ressalvas, quando necessárias.

A especificação pode fornecer código literal ou delegar sua elaboração. Se fornecer código literal obrigatório, não alterar sua semântica sem autorização. Se delegar, escolher o menor exemplo correto que demonstre o objetivo. Não inventar objetivos adicionais para preencher espaço. A quantidade de quadros físicos pode diferir da quantidade de estados didáticos, desde que preserve todos os estados e a leitura.

Interpretar a intenção visual da ficha conforme o modelo vigente. Quando a ficha anterior não explicitar a semântica gráfica ou estados intermediários, resolver escolhas delegadas sem modificar requisitos homologados; encaminhar ambiguidades conceituais relevantes para decisão humana.

## 5. Regras de composição visual

### CM-01 — Identidade e legibilidade

Adotar identidade coerente por capítulo e pacote. Usar o capítulo 14 (Terminal I/O) como referência inaugural de apresentação, não como gabarito de conteúdo nem como obrigação de copiar todos os seus estilos. Extrair o perfil visual efetivo antes do piloto. Preservar hierarquia, contraste, tipografia monoespaçada para código e terminal, alinhamentos e margens de segurança. Textos em português, salvo código, comandos, saídas e termos cuja forma original seja necessária.

Proposta inicial para novas mídias: tela 16:9, preferencialmente 1920 × 1080, com dimensões constantes no pacote. Esta é uma escolha de partida a homologar no piloto, não uma medida constatada no acervo. Se a referência selecionada ou especificação exigir outra geometria, registrar e justificar. Não redimensionar originais antigos.

Preservar a identidade sem cristalizar a composição: escolher a organização conforme a natureza do conceito, não por repetição mecânica do leiaute anterior. Não exigir novidade estética quando a composição existente for adequada.

### CM-02 — Regiões independentes e recortáveis

Organizar unidades visuais completas: código, terminal, representação de memória, pilha, tabela, comparação ou fluxo. Preferir código à esquerda e execução ou representação à direita quando adequado. Usar comparação lado a lado para transformações. Não impor dois painéis a materiais que se beneficiem de uma composição única.

Manter limites reconhecíveis, títulos e legendas associados à região correta, margens internas suficientes e separação entre painéis. Evitar textos, setas ou relações essenciais atravessando limites de recorte sem necessidade. Quando a relação entre painéis for indispensável, preservar também a composição integral. Não sacrificar conteúdo para obter recortes estreitos. Testar a leitura integral e recortes representativos, inclusive em composição vertical quando pertinente. Conferir se recortes ou reenquadramentos preservam relações essenciais, a correspondência temporal entre elementos e as ressalvas que delimitam seu sentido. Quando a relação exigir uma composição conjunta ou a visão integral, registrá-la na entrega para orientar o mapeamento e a montagem. A leitura de uma composição 16:9 em 9:16 pode depender de mais de um recorte.

### CM-03 — Fidelidade e economia gráfica

Cada elemento deve contribuir para o objetivo: destaque, moldura, seta, indicador ou legenda não é mero ornamento quando comunica estado ou relação. Não remover elementos pedagogicamente relevantes para simplificar a renderização. Evitar excesso de texto, efeitos decorativos, redundância e informações não previstas. Cor não deve ser o único meio de distinguir estados importantes.

A semântica de setas, linhas, cores e destaques deve ser inequívoca no contexto: distinguir agrupamento, dependência, transferência, mudança de estado, ordem garantida e possibilidade ilustrativa. Usar legenda quando a interpretação não for evidente. Não representar relações estruturais como cronologia garantida. Conferir contraste também de conectores, espaçamento e associação de rótulos aos elementos correspondentes.

### CM-03A — Curadoria da representação didática

Avaliar se diagramas, agrupamentos, comparações, modelos de estado ou outras representações podem tornar perceptível um mecanismo que o texto isolado apenas descreve. Preferir a alternativa que favoreça a compreensão, sem impor quantidade mínima de diagramas, redução artificial de texto ou variedade obrigatória de leiautes. Considerar a possibilidade de o aluno antecipar um resultado, localizar sua causa e conferir sua previsão. Preservar rigor e clareza; uma representação ilustrativa não deve ser confundida com evidência observada.

## 6. PNG e GIF

### CM-04 — PNG

Usar PNG para conceitos estáticos, comparações, sínteses e estruturas. Entregar imagem final sem cortes acidentais, sobreposição, texto ilegível, caracteres corrompidos ou conteúdo provisório. Conferir a imagem decodificada, não apenas o código gerador.

### CM-05 — GIF

Usar GIF quando mudança de estado, ordem de execução ou passagem do tempo constituir parte da explicação. Preservar dimensões, posição dos painéis, fontes, alinhamento e elementos estacionários em todos os quadros. Mover apenas o que representa mudança ou transição intencional. Garantir correspondência entre instrução destacada, estado representado e saída naquele instante; não antecipar efeitos.

Cada estado didático deve permanecer visível tempo suficiente para leitura. Como ponto de partida, utilizar 2,5 segundos para estados discretos com texto curto; adaptar ao conteúdo e à especificação. Não impor duração fixa, número fixo de quadros ou duração de vídeo editorial. Transições rápidas podem complementar estados, mas não substituí-los. Conferir início, término e reinício do loop; quando o reinício representar retorno ao estado inicial, torná-lo inequívoco. Evitar cintilação, ghosting, deslocamentos involuntários e perda de contraste por quantização de cores.

Explorar estados intermediários quando necessários para compreender uma decisão, transformação ou relação de causa e efeito. Distinguir estado anterior, decisão e efeito quando pertinente. Não inventar uma microcronologia de execução que a linguagem ou o modelo não garante; quando a sequência for apenas explicativa, deixar isso claro. Não indicar execução de uma operação que foi ignorada. A granularidade deve servir ao objetivo, não a uma contagem de quadros.

## 7. Correção técnica e pedagógica

### CM-06 — Código

Respeitar a linguagem, versão, plataforma e convenções declaradas na especificação. Para ANSI C, usar C89/C90, declarações no início dos blocos, comentários `/* */`, indentação de dois espaços e convenções de nomenclatura documentadas pelo responsável. Consultar a referência de estilo fornecida; não presumir acesso à skill ou ao `modelo.c` externo. Se a referência necessária não estiver acessível, registrar e solicitar somente quando impedir conformidade.

Não introduzir recursos C99 ou posteriores em exemplos apresentados como ANSI C89. Identificar extensões, POSIX, pseudocódigo e fragmentos não compiláveis. Quando houver exemplo deliberadamente incorreto, rotulá-lo e explicitar o motivo; não tratá-lo como programa válido.

### CM-07 — Evidência de execução

Para exemplos executáveis em C89, compilar com `-std=c89 -Wall -Wextra -pedantic-errors` ou equivalente documentado; executar com entradas controladas e conferir saída, código de retorno e estados pertinentes. Para fragmentos, usar contexto de teste mínimo quando viável, sem apresentar o contexto omitido como parte do slide. Registrar comandos e resultados reais. Não fabricar terminal, mensagens de compilação, endereços, diagnósticos ou resultados alegadamente observados.

Distinguir as garantias do domínio, os resultados observados no ambiente de teste e os modelos ou simplificações usados para explicá-los. Modelos de memória, pilha e registradores não são garantias de implementação da linguagem. Não apresentar comportamento indefinido como resultado determinístico; distinguir comportamento não especificado e definido pela implementação quando pertinente. Não executar exemplos perigosos ou indefinidos para produzir suposta prova de semântica.

### CM-08 — Continuidade pedagógica

Preservar a ordem do roadmap e os pré-requisitos. Cada mídia deve ser compreensível individualmente dentro de seu contexto e contribuir para a sequência. Não antecipar conteúdo reservado a etapas posteriores, salvo referência explicitamente autorizada. Conferir terminologia, exemplos e transições entre mídias adjacentes do pacote.

Planejar a progressão integral do pacote e sua conexão com os pacotes anteriores homologados antes de definir as composições. Identificar o conhecimento retomado, a contribuição própria de cada mídia e a preparação para o próximo conceito. Reutilizar exemplos, objetos ou representações quando isso reduzir a carga de introduzir um novo contexto ou favorecer a comparação.

## 8. Implementação e reprodutibilidade

Preferir renderização programática para código, terminal, tabelas, diagramas e estados discretos. Reutilizar componentes existentes adequados; não criar framework amplo antes de demonstrar necessidade. A tecnologia é decisão técnica delegada, condicionada à qualidade e à disponibilidade real. Geração artística é admissível quando pertinente, sem substituir texto exato ou evidência de execução.

Preservar fontes de geração, parâmetros, dependências, comandos e entradas necessários à reprodução, com sementes quando aplicáveis. Documentar limitações de determinismo. Manter scripts e evidências técnicas em localização autorizada, fora da descoberta de materiais didáticos quando forem derivados técnicos; não alterar o contrato do inventário para acomodá-los. Não incluir fontes tipográficas sem licença de redistribuição, caches, protótipos, dumps ou dependências vendorizadas desnecessárias. Se a localização de fontes persistentes exigir nova estrutura, propor a menor solução e registrar a decisão.

Nomes dos novos arquivos devem ser minúsculos, preferencialmente ASCII e com separadores coerentes com o capítulo, salvo convenção existente ou nome explícito da especificação. Manter correspondência inequívoca ID → caminho. Não renomear arquivos existentes para aplicar esta regra.

## 9. Autoauditoria obrigatória

### CM-09 — Validação técnica

Para cada arquivo, verificar existência, decodificação, formato real, dimensões, integridade e correspondência com o ID. Para GIF, verificar todos os quadros compostos, duração por quadro, duração total, loop e ordem dos estados. Conferir o resultado final após codificação, inclusive paleta e descarte de quadros. Calcular SHA-256 dos originais entregues.

### CM-10 — Validação visual e conceitual

Abrir cada PNG e examinar todos os quadros de cada GIF, em tamanho suficiente para ler código e textos. Inspecionar também a animação em sequência e recortes representativos das regiões essenciais. Uma folha de contato pode auxiliar, mas não substitui inspeção em resolução adequada. Confrontar cada requisito obrigatório da especificação com evidência visual e, quando aplicável, execução real. Conferir ortografia, sintaxe, alinhamento, ausência de truncamento, continuidade, significado de setas e destaques.

Corrigir defeitos próprios dentro do escopo e reinspecionar arquivos afetados. Preservar mídias válidas. Se não houver capacidade real de inspeção visual, declarar a limitação; métricas, hashes ou OCR não equivalem a homologação visual. Não marcar como validado o que não foi examinado.

Checklist mínimo por mídia:

- [ ] ID, formato e caminho correspondem à especificação.
- [ ] Objetivo e requisitos obrigatórios estão demonstrados.
- [ ] Código e resultados conferidos quando aplicável.
- [ ] Imagem final e todos os quadros do GIF inspecionados.
- [ ] Regiões essenciais recortáveis sem perda conceitual.
- [ ] Continuidade, legibilidade e ritmo conferidos.
- [ ] Hash e evidências registrados; ressalvas explicitadas.
- [ ] Semântica dos recursos gráficos e estados intermediários pertinentes conferidos.

### CM-10A — Autoauditoria integrada do pacote

Percorrer as mídias na ordem do roadmap, verificando CM-08 e avaliando criticamente a adequação das composições, o aproveitamento do espaço, a hierarquia visual e as oportunidades de representação previstas em CM-03A. Verificar também se um material aparentemente correto favorece uma interpretação equivocada, como atribuir ordem temporal a uma relação estrutural ou confundir o destaque de uma instrução com um efeito já ocorrido. Distinguir defeitos verificáveis de sugestões de evolução qualitativa. Registrar achados relevantes com evidência, sem exigir justificativas artificiais para cada decisão gráfica ordinária.

## 10. Entrega por pacote e integração Git

### CM-11 — Publicação para revisão

Produzir somente o pacote autorizado. Manter protótipos fora do checkout conforme `AGENTS.md`; colocar os candidatos finais no branch da PR para revisão humana, sem integrá-los à main. A publicação de candidatos em PR não constitui aprovação visual nem semântica.

Após inclusão dos materiais, executar `python ferramentas/reconciliar_documentacao.py` e `python ferramentas/reconciliar_documentacao.py --check`, consultar `ferramentas/README.md`, executar testes e verificações aplicáveis do GitHub Actions e conferir `git diff --check`, diff e arquivos preparados. Preservar o contrato de `inventario.csv` e os blocos editoriais não gerados do README. A reconciliação física não exige homologação semântica. Não iniciar catalogação inaugural ou incremental por mera iniciativa desta tarefa; seguir autorização e protocolos próprios. Se a introdução deste componente modificar a arquitetura global, aplicar a manutenção da representação arquitetural prevista em `AGENTS.md` dentro do escopo autorizado.

Criar commit coerente, push e PR delimitada. Não exigir apresentação de cada mídia no chat: os binários finais devem estar acessíveis no branch da PR. Para GIFs, indicar como obter e inspecionar a animação integral se a interface exibir apenas miniaturas. Não alegar acessibilidade sem verificação. Não fazer merge automático, nem sobrescrever trabalho alheio.

### CM-12 — Relatório de entrega

A descrição da PR deve conter:

1. Capítulo, pacote, IDs previstos e efetivamente entregues; totais PNG/GIF.
2. Revisão Git de base, versão do contrato, caminho e revisão da especificação e referências visuais inspecionadas.
3. Tabela por mídia: ID, caminho, formato, dimensões, hash, estados didáticos e quadros físicos/duração para GIF, situação das verificações e ressalvas.
4. Ferramentas, comandos de reprodução e testes executados, resultados e limitações; indicar localização de evidências leves quando necessárias.
5. Desvios da especificação, arquivos não entregues e decisões delegadas relevantes.
6. Reconciliação documental, escopo do diff, commit, push e estado da PR.
7. Síntese da autoauditoria integrada, correções efetuadas e propostas de evolução fundamentadas, quando houver.

Estados operacionais propostos: `PROPOSTO`, `EM_PRODUCAO`, `AUTOAUDITADO_SEM_DEFEITOS_IDENTIFICADOS`, `AUTOAUDITADO_COM_RESSALVAS`, `BLOQUEADO`, `AGUARDANDO_HOMOLOGACAO`. Homologação e integração são decisões humanas separadas. Uma ressalva impeditiva não pode ser convertida em aprovação. Se houver entrega parcial, identificá-la explicitamente e não declarar pacote completo. Não criar registro persistente adicional por execução quando a PR e evidências existentes forem suficientes.

## 11. Retroalimentação e evolução do contrato

Classificar cada ocorrência pela origem antes de corrigir:

| Origem | Encaminhamento |
| --- | --- |
| Regra geral ausente ou insuficiente | Propor revisão deste contrato |
| Objetivo, exemplo ou estado didático ambíguo | Propor revisão da especificação |
| Regra vigente não cumprida | Corrigir implementação e revalidar |
| Defeito em componente reutilizável | Corrigir componente no escopo e revalidar mídias afetadas |
| Divergência documental ou defeito de original aprovado | Aplicar `protocolo_retroalimentacao.md` e deliberação pertinente |
| Preferência estética sem perda didática | Registrar como sugestão, não como erro objetivo |
| Insuficiência recorrente na estrutura das fichas | Propor revisão do modelo de especificação |

Registrar evidência, ID, causa, proposta e decisão conforme `curadoria/checklist.md`. Não alterar autonomamente o contrato, a especificação pedagógica ou originais homologados. Versionar refinamentos aprovados; aplicar ao próximo pacote e aos candidatos afetados quando autorizado. Não regenerar materiais válidos nem retroalimentar capítulos anteriores por padrão.

Incorporar aprendizados generalizáveis somente quando acrescentarem valor às regras vigentes. Não converter soluções específicas ou preferências estéticas em obrigações universais; preservar a autonomia de implementação e evitar redundâncias.

## 12. Vigência documental e maturidade operacional

Avaliar fidelidade pedagógica, qualidade visual, recortabilidade, correção técnica, reprodutibilidade, quantidade de intervenções humanas e retrabalho. Comparar pacotes sucessivos para verificar se refinamentos reduziram ocorrências recorrentes. A homologação pedagógica ou editorial de um pacote confirma a adequação aos critérios avaliados. Atribuir aprendizagem observada exige evidência específica de avaliação com o público.

O contrato e o modelo passam a vigorar após homologação documental explícita. Registre a decisão no estado da versão correspondente e mantenha a maturidade operacional descrita separadamente, com as evidências e seus limites.

A produção e a homologação das 69 mídias demonstram a aplicação do processo de produção no capítulo 15, a partir de especificações preparadas pelo responsável. A concepção pedagógica inicial delegada ao agente tem aprovação conceitual e permanece experimental até que sua aplicação em novos contextos seja demonstrada e avaliada pelo responsável humano. A homologação documental, por si só, não comprova essas capacidades.

## 13. Integração ao AGENTS.md

O `AGENTS.md` contextualiza esta responsabilidade na arquitetura global, estabelece seu acionamento, autonomia e limites. Este contrato detalha a produção dos originais; não duplica nem substitui a governança geral. A autorização explícita de um pacote permite publicar candidatos finais em branch e PR para revisão, mas não autoriza integração à main. Protótipos intermediários permanecem fora do checkout. A correção de defeitos dos próprios candidatos é parte da execução autorizada; mudanças de objetivos, requisitos pedagógicos ou originais homologados exigem deliberação específica.

Na adoção deste contrato, conferir a representação arquitetural do README e sua fonte em `ferramentas/reconciliar_documentacao.py`, conforme a regra vigente de manutenção da arquitetura. Representar a maturidade de cada capacidade conforme as evidências e os limites da seção 12. A atualização documental não autoriza iniciar produção.
