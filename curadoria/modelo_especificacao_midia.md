# Modelo de especificação pedagógica de mídias

**Destino:** `curadoria/modelo_especificacao_midia.md`  
**Versão:** 0.3  
**Estado:** proposta de consolidação após os oito pacotes do capítulo 15, sujeita à homologação humana.  
**Referências:** `AGENTS.md`, `curadoria/contrato_criacao_midia.md`.

## 1. Finalidade

Padronizar a elaboração das especificações pedagógicas que orientam a produção autônoma de PNGs e GIFs. O modelo é reutilizável por capítulo e independente de linguagem, assunto e tecnologia de renderização.

A especificação deve permitir que um produtor sem acesso às conversas de planejamento compreenda o que ensinar, o que demonstrar, o que preservar e como verificar o resultado. Não é um roteiro de vídeo, catálogo semântico, mapa espacial ou autorização de execução.

**Princípio:** especificar rigorosamente o significado e os acontecimentos indispensáveis; delegar as decisões gráficas e técnicas que não alterem esse significado.

Especificar não apenas as informações que devem aparecer, mas também o que a representação deve tornar perceptível ao aluno. Preservar espaço para soluções gráficas inventivas, sem confundir identidade visual com composição obrigatória.

## 2. Responsabilidades e precedência

| Documento | Responsabilidade |
| --- | --- |
| `AGENTS.md` | Governança, autorização, integração Git e limites de atuação. |
| `curadoria/contrato_criacao_midia.md` | Produção, padrões gráficos, validação e entrega. |
| `curadoria/modelo_especificacao_midia.md` | Estrutura e critérios de elaboração da especificação. |
| `roadmap.md` do capítulo | Progressão, IDs, formatos, recortes e marcos de exercícios. |
| `especificacao_midia.md` do capítulo | Conteúdo e demonstração de cada mídia. |

Quando solicitado, o agente elabora propostas de roadmap e especificação dentro do escopo curricular definido pelo responsável. A homologação pedagógica é decisão humana. O produtor executa somente os IDs autorizados. Referências visuais orientam apresentação, não fornecem conteúdo curricular adicional. Conflitos relevantes devem ser encaminhados para deliberação; não corrigir silenciosamente uma fonte por meio de outra.

Não repetir integralmente regras do contrato nas fichas. Declarar somente particularidades, restrições adicionais e exceções explicitamente autorizadas. O modelo não impõe retroalimentação dos capítulos existentes.

## 3. Processo de elaboração

1. Identificar capítulo, objetivos, público, pré-requisitos e limites curriculares.
2. Conferir inventário, materiais relacionados e vocabulário. Consultar roadmap e catálogo quando disponíveis. Distinguir cobertura comprovada de inferência; ausência de catálogo não impede especificação inaugural.
3. Dividir a progressão em pacotes pedagogicamente coerentes. Preservar IDs e recortes homologados; não renumerar por conveniência.
4. Especificar cada mídia como unidade didática com objetivo observável. Definir o exemplo, as relações e os estados necessários antes de decidir a apresentação.
5. Verificar continuidade entre fichas, ausência de antecipação indevida e coerência de código, valores e resultados. Considerar a contribuição de cada mídia para o pacote e a conexão com os conhecimentos já apresentados nos pacotes anteriores. Quando a comparação depender de uma mídia próxima, registrar essa relação nos pré-requisitos ou na composição da ficha.
6. Submeter o documento à revisão pedagógica. Identificar lacunas impeditivas e decisões ainda pendentes. A aprovação documental não equivale à aprovação das mídias nem autoriza produção por si só.

Na concepção, considerar quais relações, mecanismos ou transformações se beneficiam de representação gráfica e quais informações exigem texto. Quando pertinente, prever uma oportunidade para o aluno antecipar um resultado e confrontá-lo com a demonstração. Não impor essas estratégias quando não contribuírem para o objetivo.

## 4. Estrutura do documento de capítulo

Criar `especificacao_midia.md` no diretório do capítulo, salvo caminho explicitamente definido pelo responsável. Usar Markdown UTF-8, nomes minúsculos para novos arquivos e IDs estáveis conforme roadmap. Os blocos abaixo são modelos a preencher; marcadores entre colchetes não devem permanecer em uma especificação liberada.

```markdown
# Especificação de mídias — Capítulo NN — [Título]

**Versão:** [versão]
**Estado:** [PROPOSTO / HOMOLOGADO_PARA_PRODUCAO]
**Roadmap:** [caminho relativo e revisão]
**Contrato:** curadoria/contrato_criacao_midia.md [versão]
**Modelo:** curadoria/modelo_especificacao_midia.md [versão]

## 1. Contexto pedagógico
- Público e conhecimentos prévios:
- Objetivo geral:
- Progressão pretendida:
- Limites e assuntos reservados a outros capítulos:
- Referências conceituais:
- Linguagem, padrão, plataforma e referência de estilo, quando aplicáveis:

## 2. Diretrizes específicas do capítulo
- Referências visuais selecionadas (caminhos reais ou regra de seleção):
- Elementos recorrentes e convenções de representação:
- Continuidade de exemplos, valores e nomenclatura:
- Restrições adicionais e exceções autorizadas:

## 3. Pacotes de produção
| Pacote | IDs | PNG | GIF | Objetivo | Marco posterior |
| --- | --- | ---: | ---: | --- | --- |
| [ID] | [intervalo ou conjunto] | [n] | [n] | [objetivo] | [exercício ou outro marco] |

## 4. Especificações individuais
### Pacote [ID] — [Título]
[Fichas na ordem do roadmap]

## 5. Pendências e decisões
[ID afetado, questão, impacto, decisão necessária e estado]

## 6. Histórico de revisões
[Versão, alteração, motivo e IDs afetados]
```

Os exercícios podem constar como marcos, sem enunciado ou gabarito. A tabela de pacotes não constitui autorização para produzir todos os pacotes. Não criar arquivos de exercícios por consequência da produção de mídias.

## 5. Ficha individual canônica

```markdown
#### NN.XX — [Título]

**Formato:** PNG ou GIF
**Arquivo:** [nome exato com extensão]
**Pré-requisitos:** [IDs, conceitos ou nenhum]

**Objetivo pedagógico**
[O que o aluno deverá ser capaz de distinguir, explicar ou prever.]

**Conteúdo obrigatório**
- [Conceitos, relações, valores, textos ou acontecimentos indispensáveis.]

**Demonstração e evidência**
[Exemplo concreto; código literal obrigatório, código delegado ou não aplicável.
Entradas, resultados esperados e natureza da evidência, quando pertinentes.]

**Composição visual**
[Organização pretendida, regiões independentes, relações entre regiões,
ressalvas que devem acompanhar a região e referências específicas, quando necessárias.]

**Intenção visual e semântica gráfica**
[O que a representação deve tornar perceptível; significado dos recursos
visuais relevantes quando necessário para evitar ambiguidades.]

**Sequência de estados (GIF)**
[Tabela de estados didáticos, incluindo decisões e transformações intermediárias
indispensáveis; omitir para PNG.]

**Restrições conceituais**
[Interpretações incorretas a evitar e limites do modelo demonstrado.]

**Liberdade de implementação**
[Escolhas delegadas ao produtor sem alteração do objetivo.]

**Critérios de aceitação**
- [Condição observável no arquivo final.]

**Ressalvas e dependências**
[Somente quando pertinentes; identificar pendências impeditivas.]
```

### 5.1. Obrigatoriedade e granularidade

| Campo | Aplicação |
| --- | --- |
| ID, título, formato, arquivo | Todas as mídias; admite-se regra inequívoca de derivação do nome. |
| Objetivo, pré-requisitos, conteúdo obrigatório | Todas; indicar ausência de pré-requisitos quando pertinente. |
| Demonstração e evidência | Todas; código somente quando necessário. |
| Composição e regiões recortáveis | Todas; não impor dois painéis universalmente. |
| Intenção visual e semântica gráfica | Explicitar quando acrescentar informação necessária à composição ou evitar ambiguidade; pode integrar a própria descrição da composição. |
| Sequência de estados | Obrigatória para GIF; dispensada para PNG. |
| Restrições conceituais | Quando houver risco relevante de interpretação incorreta. |
| Liberdade e critérios de aceitação | Todas. |
| Ressalvas, referências específicas e dependências | Quando necessárias. |

Não preencher campos com texto genérico apenas para cumprir o formato. Uma ficha curta e inequívoca é preferível a uma ficha extensa e redundante. Cada requisito indispensável deve possuir critério de aceitação correspondente; um critério pode verificar vários requisitos relacionados.

### 5.2. Código e evidência

Classificar o exemplo como `LITERAL_OBRIGATORIO`, `ELABORACAO_DELEGADA` ou `NAO_APLICAVEL`. No primeiro caso, incluir o código exato e identificar se é programa completo ou fragmento. No segundo, fornecer comportamento, interfaces, valores e restrições suficientes para uma implementação correta. Não exigir que o produtor invente convenções de estilo indisponíveis; fornecer referência acessível e versionada quando necessária.

Distinguir resultado esperado de resultado efetivamente verificado. A especificação pode prever saídas; somente a execução posterior comprova o resultado observado. Identificar representações ilustrativas, pseudocódigo, exemplos deliberadamente inválidos e comportamentos dependentes de implementação. Não especificar saída determinística para comportamento indefinido.

### 5.3. Estados didáticos de GIF

| Estado | Acontecimento | Destaque | Resultado/estado visível | Permanência |
| --- | --- | --- | --- | --- |
| E01 | [situação inicial] | [elemento] | [valor, saída ou relação] | [se essencial] |
| E02 | [mudança] | [elemento] | [novo estado] | [se essencial] |

Declarar separadamente os elementos estacionários, transições indispensáveis e significado do reinício. Estados didáticos não equivalem necessariamente a quadros físicos. Delegar a quantidade de quadros intermediários e tempos não essenciais ao contrato. Quando um destaque indicar execução, esclarecer se o estado representa antes ou depois do efeito. Não antecipar resultados.

Identificar decisões ou transformações cuja compreensão depende de um estado intermediário. Especificar, quando indispensável, o que o aluno precisa observar antes da revelação do efeito, distinguindo condição, decisão e resultado. Não estabelecer número fixo de estados nem inventar ordem temporal não garantida. Se a animação mostrar uma decomposição conceitual ou uma ordem possível, identificar sua natureza.

### 5.4. Intenção visual e semântica gráfica

A ficha deve orientar a compreensão, não prescrever uma decoração. Quando relevante, identificar:

- A relação ou mecanismo que deve tornar-se perceptível (por exemplo, identidade de um objeto, transferência de valor, agrupamento ou dependência).
- O significado de setas, conectores, cores e destaques cuja interpretação possa alterar o entendimento: estrutura, fluxo garantido, possibilidade, mudança de estado ou associação.
- A distinção entre representação abstrata, evidência observada e hipótese ilustrativa.
- A oportunidade de comparação ou antecipação de resultado, quando contribuir para a aprendizagem.

Delegar ao produtor as escolhas de leiaute, diagramas, tipografia e demais recursos que não alterem o significado especificado. Não exigir um diagrama, legenda ou estado adicional apenas para cumprir o modelo. A clareza da semântica deve ser verificável no material final; uma legenda é necessária somente quando o contexto não for suficiente.

## 6. Exemplos ilustrativos de preenchimento

Os exemplos abaixo são fictícios e não integram o inventário nem autorizam produção. Seus IDs são apenas demonstrativos.

### Exemplo A — PNG: comparação de expressões

**ID:** EX-A  
**Formato:** PNG  
**Arquivo:** `comparacao_expressoes.png`  
**Pré-requisitos:** operadores aritméticos e parênteses.

**Objetivo pedagógico:** distinguir agrupamento implícito por precedência de agrupamento explícito por parênteses.

**Conteúdo obrigatório:** comparar `2 + 3 * 4` (14) com `(2 + 3) * 4` (20), evidenciando os agrupamentos distintos.

**Demonstração e evidência:** fragmentos de expressões C, não programas completos; resultados esperados a conferir em contexto de teste válido. Não representar os agrupamentos como ordem temporal obrigatória de avaliação dos operandos.

**Composição visual:** duas regiões completas lado a lado, cada uma com expressão, agrupamento e resultado. Preservar a comparação integral e permitir recorte individual.

**Intenção visual e semântica gráfica:** tornar perceptível quais operandos pertencem a cada operador. Se forem usadas árvores, seus ramos representam relações de agrupamento, não sequência temporal. A forma gráfica concreta permanece delegada.

**Liberdade de implementação:** cores, setas, caixas e tipografia dentro do contrato.

**Critérios de aceitação:** ambas as expressões e resultados estão legíveis; os agrupamentos são inequívocos; cada região permanece compreensível isoladamente; não há afirmação de ordem temporal garantida.

### Exemplo B — GIF: inicialização e atribuição

**ID:** EX-B  
**Formato:** GIF  
**Arquivo:** `inicializacao_atribuicao.gif`  
**Pré-requisitos:** declaração de objeto e tipo inteiro.

**Objetivo pedagógico:** distinguir a inicialização de um objeto durante sua definição da alteração posterior do valor do mesmo objeto.

**Conteúdo obrigatório:** definição com valor inicial 10; atribuição posterior de 20; preservação da identidade do objeto.

**Demonstração e evidência:** fragmento literal obrigatório de um bloco C, não programa completo:

```c
int iValor = 10;
iValor = 20;
```

Valores esperados: 10 após inicialização e 20 após atribuição. Representação abstrata do objeto, não captura de endereço ou memória física. Conferir o fragmento em contexto de teste válido durante a produção.

**Composição visual:** código à esquerda, objeto e valor à direita. Manter código, painéis e posição do objeto fixos. As duas regiões devem ser recortáveis.

**Intenção visual e semântica gráfica:** evidenciar a permanência do objeto e a mudança de seu valor. O destaque de uma instrução deve distinguir preparação para execução de efeito já observado. Eventuais setas de atribuição representam a alteração do valor no modelo, não uma microcronologia de operações internas.

| Estado | Acontecimento | Destaque | Resultado visível |
| --- | --- | --- | --- |
| E01 | Antes da execução da definição | Nenhum | Nenhum valor atribuído visualmente ao objeto |
| E02 | Após inicialização | Primeira linha | Objeto identificado como `iValor`, valor 10 |
| E03 | Antes da atribuição | Segunda linha, indicação de antes | Mesmo objeto, valor 10 |
| E04 | Após atribuição | Segunda linha, indicação de depois | Mesmo objeto, valor 20 |
| E05 | Síntese | Comparação dos dois acontecimentos | Inicialização e atribuição distinguidas, valor final 20 |

O estado E03 é indispensável neste exemplo para contrastar o valor anterior com o efeito da atribuição; não constitui regra de quantidade de estados para outros GIFs.

**Restrições conceituais:** não afirmar que a duração de armazenamento necessariamente começa na execução da declaração; não representar atribuição como criação de outro objeto. Reinício do GIF é reinício da demonstração, não nova instrução do programa.

**Liberdade de implementação:** transições, destaques e tempos de leitura conforme contrato; manter todos os estados didáticos.

**Critérios de aceitação:** código exato e legível; valores correspondem aos estados; identidade do objeto preservada; diferença entre antes e depois inequívoca; nenhum endereço fictício apresentado como observado; painéis estáveis e recortáveis.

## 7. Verificação antes da liberação

- [ ] Roadmap e especificação possuem os mesmos IDs, formatos e recortes.
- [ ] Cada ID possui destino físico inequívoco, sem colisões.
- [ ] Totais por pacote e capítulo conferem.
- [ ] Objetivos são observáveis e conteúdo obrigatório é suficiente para execução sem contexto conversacional.
- [ ] Pré-requisitos, exemplos e terminologia respeitam a progressão.
- [ ] Código, resultados esperados e modelos conceituais são coerentes com o padrão declarado.
- [ ] GIFs possuem estados ordenados, elementos estacionários e reinício compreensível.
- [ ] Regiões essenciais e critérios de aceitação estão explícitos.
- [ ] Requisitos obrigatórios estão separados de escolhas delegadas.
- [ ] Referências necessárias estão acessíveis ou possuem pendência registrada.
- [ ] Não há conflitos impeditivos, placeholders ou decisões pedagógicas silenciosamente assumidas nos IDs liberados.
- [ ] Exercícios e demais etapas fora do escopo permanecem apenas como referências.
- [ ] Intenção visual, significado dos recursos gráficos relevantes e estados intermediários indispensáveis estão suficientemente definidos quando pertinentes.
- [ ] A sequência integral do pacote possui contribuição pedagógica identificável e continuidade com os conhecimentos anteriores.

## 8. Revisão e retroalimentação

Preservar IDs e histórico. Quando a homologação detectar falha de objetivo, exemplo, estado ou critério, propor revisão da ficha afetada. Quando detectar insuficiência de regra geral, encaminhar ao contrato de criação; quando detectar insuficiência recorrente na forma de especificar, propor revisão deste modelo. Falha de implementação de regra clara deve ser corrigida na produção, sem alterar a intenção pedagógica.

Registrar evidência, causa, proposta e decisão conforme `curadoria/checklist.md` e `curadoria/protocolo_retroalimentacao.md`. Não regenerar mídias válidas nem alterar capítulos anteriores automaticamente. A revisão deste modelo não modifica especificações já homologadas sem decisão explícita.

Aplicar os refinamentos às novas fichas. Para fichas vigentes, aproveitar as escolhas já delegadas e registrar propostas quando a melhoria exigir mudança de requisito pedagógico. Não exigir preenchimento retroativo de novos campos como condição automática de produção. Evitar duplicação de regras gerais e generalização de soluções particulares.

## 9. Uso operacional

A especificação homologada é entrada do contrato, não autorização permanente. Uma solicitação de produção deve identificar capítulo, caminho da especificação vigente e IDs autorizados. O produtor segue `AGENTS.md` e `curadoria/contrato_criacao_midia.md`, entrega candidatos finais em PR e aguarda homologação humana. Não é necessário apresentar cada mídia no chat; a PR deve permitir inspeção dos arquivos reais.

Este modelo não altera `AGENTS.md` nem o workflow do README por si só. Na adoção da arquitetura, conferir as referências ao nome definitivo `contrato_criacao_midia.md`, inclusive na proposta de integração contida no contrato, e aplicar a manutenção arquitetural prevista em `AGENTS.md` quando autorizada. A vigência do modelo depende de homologação documental explícita. A aplicação da concepção delegada permanece experimental conforme a seção 12 de `curadoria/contrato_criacao_midia.md`, que distingue vigência documental de maturidade operacional.
