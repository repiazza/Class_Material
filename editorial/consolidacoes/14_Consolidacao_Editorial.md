# 14 — Terminal I/O — Consolidação editorial

**Versão** 1.0 · proposta de consolidação pendente de deliberação humana.

**Fonte** [14_Dossie_Editorial.docx](../dossies/14_Dossie_Editorial.docx), versão 1.0.

**Escopo autorizado** investigação e consolidação de propostas do capítulo 14; preparação audiovisual conforme as dependências do workflow.

## Identidades provisórias

Cada linha identifica uma oportunidade pela ficha de origem, sem atribuição de novo ID. Os hooks alternativos estão nas próprias fichas.

| Candidato e seção do dossiê | Pergunta | Promessa |
|---|---|---|
| V14-001 — Quando o terminal esquece que está em vermelho? | Por que a mensagem seguinte herda a cor do aviso? | Prever o estilo da próxima escrita e saber quando emitir reset. |
| V14-002 — Progresso sem pilha de mensagens | Como informar progresso sem gerar uma linha para cada percentual? | Explicar retorno de carro, largura fixa e fflush(stdout) na mesma linha. |
| V14-003 — O personagem perdeu vida. Por que a tela inteira não mudou? | Como mudar HP e status sem redesenhar toda a interface? | Entender desenho inicial e atualização localizada de campos em coordenadas da tela. |
| V14-004 — Uma moldura de terminal é feita de texto | Como compor painéis a partir de operações simples sobre caracteres? | Reconhecer linhas, cantos e preenchimento como primitivas reutilizáveis em C. |
| V14-005 — Por que “poção” bagunça o alinhamento? | Por que medir bytes pode deslocar nomes com acentos numa tabela? | Distinguir tamanho em bytes, caracteres e largura em colunas. |

## Relações propostas

- **V14-002 e V14-003 — SOBREPOSICAO_PARCIAL.** Os dois apresentam indicadores dinâmicos. O primeiro demonstra reescrita de uma linha e descarga da saída. O segundo usa regiões endereçáveis para preservar dados estáticos enquanto muda HP e status.
- **V14-003 e V14-004 — SOBREPOSICAO_PARCIAL.** Ambos usam RPG. A variação de HP explica atualização após o desenho inicial. Os quadros que acrescentam painéis explicam composição e reutilização de primitivas. Combinar exige revisão autorizada do dossiê.
- **V14-001 e V14-004 — INDEPENDENTE.** A cor apoia a composição; a sequência de escritas do primeiro demonstra persistência e efeito do reset.
- **V14-004 e V14-005 — INDEPENDENTE.** Ambos apresentam Unicode. Um constrói contornos com glifos; o outro explica por que bytes e largura exibida diferem na tabulação.

## Deliberação e encaminhamento

**Fonte preferencial sugerida** V14-003, no dossiê 1.0, pelo contraste visível entre HP variável e áreas estáticas.

**Deliberação humana** pendente para propostas e relações. Todos os candidatos permanecem PROPOSTO.

**Encaminhamento para roteiro** sem autorização registrada. A continuidade exige indicação explícita do candidato e do dossiê 1.0 como fonte do roteiro. A montagem depende desse roteiro e das verificações de mídia e mapa.

## Atualização 1.1 — Projeto Tetris

**Fonte complementar** [14_Dossie_Editorial_Suplemento_Tetris.docx](../dossies/14_Dossie_Editorial_Suplemento_Tetris.docx), v1.0. O dossiê canônico v1.0 permanece a fonte das fichas anteriores, sem alteração de versão ou conteúdo. Este registro acrescenta a descoberta e a consolidação dos materiais novos.

| Candidato do suplemento | Pergunta central | Demonstração e conclusão |
|---|---|---|
| V14-006 — Por que uma célula ocupa duas colunas? | Como converter a posição lógica em posição do cursor? | Compara grades e calcula a coluna de escrita a partir da origem interna e da largura da célula. |
| V14-007 — Como girar uma peça sem movê-la? | Como alterar a orientação sem deslocar a origem? | Segue a cópia horária para uma matriz separada e compara regiões de giro 3 × 3 e 4 × 4. |
| V14-008 — Por que a peça deixa um rastro? | Qual estado permite limpar só as células antigas? | Acompanha o apagamento anterior, a transformação e o desenho posterior com a moldura preservada. |
| V14-009 — Como a tecla vira ação sem esperar Enter? | Quando a entrada chega ao programa e como vira ação? | Contrasta linha confirmada e leitura de bytes, acompanha o despacho e volta à restauração do terminal. |

- **V14-004 e V14-006 — INDEPENDENTE.** A moldura dá contexto à origem interna, mas o novo candidato resolve a conversão entre unidades de grade.
- **V14-006 e V14-007 — INDEPENDENTE.** A conversão preserva a forma e muda a posição de escrita. O giro permuta células e conserva a origem lógica.
- **V14-003 e V14-008 — SOBREPOSICAO_PARCIAL.** Ambos preservam áreas estáticas. O painel de HP atualiza endereços fixos; a peça precisa do estado anterior para localizar o que apagar.
- **V14-008 e V14-009 — SOBREPOSICAO_PARCIAL.** O exercício interativo sustenta ambos. Um candidato resolve a ordem de redesenho e o outro explica a semântica da entrada e o despacho.
- **V14-001 e V14-009 — INDEPENDENTE.** O primeiro restaura a apresentação SGR. O segundo recupera os atributos POSIX realmente salvos, relacionados à entrada.

**Histórico de encaminhamentos.** O registro v1.0 acima retrata a deliberação à época de sua abertura. Posteriormente o responsável selecionou V14-004, com a prévia documentada na PR #58, e V14-003, com roteiro na PR #60 e referência experimental na PR #61. As autorizações permanecem restritas aos respectivos artefatos e não estabelecem homologação editorial geral.

**Deliberação desta atualização.** V14-006 a V14-009 permanecem PROPOSTO. Relações e escolhas aguardam revisão humana. Nenhum dos novos candidatos tem encaminhamento autorizado para roteiro, montagem ou produção.

**Evidências de V14-008.** As versões revisadas de [tetris8.gif](../../14_Terminal_IO/tetris8.gif) e [tetris3.gif](../../14_Terminal_IO/tetris3.gif) distinguem a posição candidata da efetiva e mostram o deslocamento de uma coluna por vez. A hipótese do rastro permanece uma proposta de exposição. O estado editorial do candidato foi preservado.
