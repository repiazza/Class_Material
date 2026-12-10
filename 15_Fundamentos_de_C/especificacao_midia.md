# Especificação de mídias — Capítulo 15 — Fundamentos da Linguagem C

**Versão:** 0.1  
**Estado:** PROPOSTO — revisão humana antes da produção.  
**Roadmap:** `roadmap.md`, v0.1.  
**Contrato:** `curadoria/contrato_criacao_midia.md`, v0.1.  
**Modelo:** `curadoria/modelo_especificacao_midia.md`, v0.1.

## 1. Contexto pedagógico

Consolidar a semântica de C para estudante com conhecimentos elementares de lógica e programação. Referência: Kernighan e Ritchie, The C Programming Language, 2ª edição, ANSI C89/C90. Ambiente Linux para verificação, sem depender de extensões nos exemplos ANSI. Respeitar limites curriculares do roadmap; exercícios são apenas marcos.

## 2. Diretrizes específicas

Inspecionar originais do capítulo 14 antes do piloto: selecionar exemplos de código/terminal, código/modelo e GIFs com painéis estacionários. Registrar caminhos e características observadas. Preferir 16:9, fundo escuro, código monoespaçado, regiões recortáveis e estáveis. Aplicar o contrato; não copiar conteúdo curricular.

Exemplos com código são ELABORACAO_DELEGADA: fragmentos, valores e comportamentos obrigatórios, não fontes completos nem resultados já executados. Completar programas mínimos, compilar com -std=c89 -pedantic -Wall -Wextra e executar casos válidos; exemplos inválidos são apenas ilustrativos. Sem código: NAO_APLICAVEL. Usar indentação de dois espaços, nomenclatura documentada e comentários C89; conferir referência de estilo acessível. Modelos de memória e pilha são abstratos.

Cada estado GIF é didático, não necessariamente um quadro físico. Manter código, títulos e geometria estacionários; destacar instrução antes do efeito e atualizar estado/saída depois, quando pertinente. Reinício explícito. Aplicar tempos do contrato e ampliar quando necessário. Liberdade comum: tipografia, cores, setas, disposição fina, transições e implementação técnica sem alterar valores, relações ou sequência. Critérios comuns: legibilidade integral e dos recortes, correspondência código/estado/saída, inspeção de todos os quadros e ausência de cortes.

## 3. Pacotes de produção

| Pacote | IDs | PNG | GIF | Objetivo | Marco posterior |
| --- | --- | ---: | ---: | --- | --- |
| 01 | 15.01–15.10 | 8 | 2 | Anatomia, variáveis e constantes | Exercício 01 |
| 02 | 15.11–15.19 | 5 | 4 | Operadores e expressões | Exercício 02 |
| 03 | 15.20–15.31 | 6 | 6 | Funções, parâmetros e retornos | Exercício 03 |
| 04 | 15.32–15.36 | 2 | 3 | Escopo e visibilidade | Exercício 04 |
| 05 | 15.37–15.45 | 6 | 3 | Armazenamento e linkage | Exercício 05 |
| 06 | 15.46–15.52 | 3 | 4 | Recursão | Exercício 06 |
| 07 | 15.53–15.63 | 5 | 6 | Pré-processador | Exercício 07 |
| 08 | 15.64–15.69 | 4 | 2 | Biblioteca padrão e consolidação | Exercício 08 |

## 4. Especificações individuais


### Pacote 01 — Anatomia, variáveis e constantes

#### 15.01 — Anatomia de um programa C

**Formato:** PNG  
**Arquivo:** `15_01_anatomia_programa.png`  
**Pré-requisitos:** Nenhum específico; lógica elementar.

**Objetivo pedagógico:** Reconhecer as partes de um programa completo.

**Conteúdo obrigatório e demonstração:** Programa com stdio.h, int main(void), int iValor = 10; printf("%d\\n", iValor); return 0; saída 10.

**Composição visual:** Código integral à esquerda; à direita legenda alinhada para inclusão, assinatura, bloco, declaração, chamada e retorno.

**Restrições conceituais:** Não chamar #include de instrução executável nem return de impressão.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Todas as seis partes identificáveis e saída coerente.

#### 15.02 — Fluxo inicial de execução

**Formato:** GIF  
**Arquivo:** `15_02_fluxo_execucao.gif`  
**Pré-requisitos:** Progressão até 15.01; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar a execução sequencial do programa de 15.01.

**Conteúdo obrigatório e demonstração:** Reutilizar exatamente o exemplo anterior.

**Composição visual:** Código fixo e terminal inicialmente vazio; indicador de fluxo separado.

**Sequência de estados (GIF):**

1. Entrada em main.
2. inicialização de iValor em 10.
3. chamada printf e surgimento de 10.
4. return 0 e término.

**Restrições conceituais:** Não mostrar execução do include nem imprimir o status de retorno.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Saída aparece somente após printf; término distinguível da saída.

#### 15.03 — Elementos léxicos

**Formato:** PNG  
**Arquivo:** `15_03_elementos_lexicos.png`  
**Pré-requisitos:** Progressão até 15.02; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Classificar tokens de C.

**Conteúdo obrigatório e demonstração:** Fragmento int iValor = 10; e chamada printf("%d\\n", iValor); distinguir palavra reservada, identificador, literal, operador e pontuador.

**Composição visual:** Código anotado e legenda de categorias com exemplos.

**Restrições conceituais:** printf não é palavra reservada; string inteira é literal; espaços não são tokens do exemplo.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Cada categoria possui exemplo correto; não classificar = como igualdade.

#### 15.04 — Instruções, expressões e blocos

**Formato:** PNG  
**Arquivo:** `15_04_instrucoes_expressoes_blocos.png`  
**Pré-requisitos:** Progressão até 15.03; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir expressão, instrução e bloco.

**Conteúdo obrigatório e demonstração:** Fragmento { int iValor = 2; iValor = iValor + 3; } destacar expressão iValor + 3, expressão de atribuição, instrução completa e bloco.

**Composição visual:** Código com contornos aninhados e legenda independente.

**Restrições conceituais:** Declaração não é instrução em C89; nem toda instrução termina em ponto e vírgula.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Limites sintáticos visíveis e categorias não confundidas.

#### 15.05 — Comentários e organização

**Formato:** PNG  
**Arquivo:** `15_05_comentarios_organizacao.png`  
**Pré-requisitos:** Progressão até 15.04; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer comentários e organização C89.

**Conteúdo obrigatório e demonstração:** Comparar dois programas equivalentes, um compacto e outro indentado com comentário /* ... */; ambos imprimem 10.

**Composição visual:** Dois painéis de código e saída comum.

**Restrições conceituais:** Não usar // como comentário C89; comentários não executam; não insinuar que espaços são sempre irrelevantes.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Mesma saída nos dois programas; declaração no início do bloco.

#### 15.06 — Declaração e definição

**Formato:** PNG  
**Arquivo:** `15_06_declaracao_definicao.png`  
**Pré-requisitos:** Progressão até 15.05; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir declaração de definição de objeto.

**Conteúdo obrigatório e demonstração:** Comparar int iValor; em bloco com extern int iTotal; em escopo de arquivo e definição int iTotal = 10; em outro módulo; extern apenas antecipação identificada.

**Composição visual:** Painéis declaração/definição e objeto abstrato.

**Restrições conceituais:** Definição também é declaração; não afirmar que toda declaração reserva armazenamento; sem leitura de iValor.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Relação de inclusão entre conceitos e identidade do objeto externo explícitas.

#### 15.07 — Inicialização e atribuição

**Formato:** GIF  
**Arquivo:** `15_07_inicializacao_atribuicao.gif`  
**Pré-requisitos:** Progressão até 15.06; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir inicialização de alteração posterior.

**Conteúdo obrigatório e demonstração:** int iValor = 10; seguido de iValor = 20; dentro de main.

**Composição visual:** Código fixo e caixa do mesmo objeto.

**Sequência de estados (GIF):**

1. Antes da definição.
2. objeto inicializado com 10.
3. destacar atribuição antes do efeito.
4. atualizar mesma caixa para 20.
5. síntese inicialização versus atribuição.

**Restrições conceituais:** Não criar novo objeto na atribuição nem mostrar endereço físico inventado.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Identidade visual constante e valores na ordem correta.

#### 15.08 — Variáveis não inicializadas

**Formato:** PNG  
**Arquivo:** `15_08_variaveis_nao_inicializadas.png`  
**Pré-requisitos:** Progressão até 15.07; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer risco de leitura indeterminada.

**Conteúdo obrigatório e demonstração:** Comparar int iValor; seguido de tentativa de leitura com int iValor = 0; seguido de leitura válida; caso inválido não executado.

**Composição visual:** Dois painéis, caixa marcada indeterminado versus 0.

**Restrições conceituais:** Não representar lixo como número garantido; não afirmar que todo objeto sem inicializador explícito é indeterminado (estáticos são inicializados).

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Caso perigoso sinalizado sem saída fictícia; alternativa válida clara.

#### 15.09 — Literais e constantes

**Formato:** PNG  
**Arquivo:** `15_09_literais_constantes.png`  
**Pré-requisitos:** Progressão até 15.08; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir formas de literais.

**Conteúdo obrigatório e demonstração:** Exibir 42, 3.5, 'A', "A"; tipos int, double, int para constante de caractere em C, array de char para literal string com terminador.

**Composição visual:** Quatro cartões com sintaxe, categoria e representação.

**Restrições conceituais:** Não confundir caractere com string ou afirmar que literal string é ponteiro; não assumir ASCII universal.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Aspas e tipos corretos; terminador visível no modelo da string.

#### 15.10 — Constantes simbólicas

**Formato:** PNG  
**Arquivo:** `15_10_constantes_simbolicas.png`  
**Pré-requisitos:** Progressão até 15.09; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Comparar macro simbólica e objeto const.

**Conteúdo obrigatório e demonstração:** #define LIMITE 10 versus const int iLimite = 10; uso em printf; expansão da macro apenas ilustrativa.

**Composição visual:** Dois painéis código/representação, saída comum 10.

**Restrições conceituais:** const não implica expressão constante inteira em C89; macro não é objeto; não tentar modificar const.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Diferença entre substituição e objeto qualificado explícita.


### Pacote 02 — Operadores e expressões

#### 15.11 — Operadores aritméticos

**Formato:** PNG  
**Arquivo:** `15_11_operadores_aritmeticos.png`  
**Pré-requisitos:** Progressão até 15.10; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever resultados de operações básicas.

**Conteúdo obrigatório e demonstração:** Com operandos positivos 7 e 3, mostrar + 10, - 4, * 21, / 2, % 1.

**Composição visual:** Tabela de expressões e resultados; divisão e resto relacionados.

**Restrições conceituais:** % exige inteiros; divisor zero não permitido; evitar negativos dependentes de implementação C89.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Cinco resultados corretos e tipos indicados.

#### 15.12 — Divisão inteira e divisão real

**Formato:** GIF  
**Arquivo:** `15_12_divisao_inteira_real.gif`  
**Pré-requisitos:** Progressão até 15.11; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir divisão inteira de real.

**Conteúdo obrigatório e demonstração:** 5 / 2 = 2; 5.0 / 2 = 2.5; (double)5 / 2 = 2.5; (double)(5 / 2) = 2.0.

**Composição visual:** Expressões fixas e painel de tipos/resultados.

**Sequência de estados (GIF):**

1. Inteiros e resultado 2.
2. operando double e conversão do outro.
3. cast antes da divisão.
4. cast depois da divisão.
5. comparação final.

**Restrições conceituais:** Cast posterior não recupera fração; não confundir representação decimal com tipo.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Quatro resultados e momento da conversão inequívocos.

#### 15.13 — Atribuições compostas

**Formato:** GIF  
**Arquivo:** `15_13_atribuicoes_compostas.gif`  
**Pré-requisitos:** Progressão até 15.12; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar atualizações do mesmo objeto.

**Conteúdo obrigatório e demonstração:** iValor começa 10; += 3, -= 2, *= 2, /= 4, %= 3; valores 13,11,22,5,2.

**Composição visual:** Código fixo e caixa de valor com histórico.

**Sequência de estados (GIF):**

1. Inicial 10.
2. += produz 13.
3. -= produz 11.
4. *= produz 22.
5. /= produz 5.
6. %= produz 2.

**Restrições conceituais:** Equivalência expandida apenas para objeto simples; operando esquerdo composto avaliado uma vez.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Histórico e destaque sincronizados, sem reinicialização intermediária.

#### 15.14 — Pré e pós-incremento

**Formato:** GIF  
**Arquivo:** `15_14_pre_pos_incremento.gif`  
**Pré-requisitos:** Progressão até 15.13; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir valor da expressão e efeito no objeto.

**Conteúdo obrigatório e demonstração:** Casos independentes iValor=5; iResultado=++iValor; e iResultado=iValor++; resultados (6,6) e (6,5).

**Composição visual:** Dois painéis com caixas de objeto e resultado.

**Sequência de estados (GIF):**

1. Caso prefixo inicial.
2. prefixo após instrução.
3. reinício explícito para sufixo.
4. sufixo após instrução.
5. comparação.

**Restrições conceituais:** Não prometer ordem temporal interna do efeito pós-incremento além das garantias; observar após expressão completa.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Valores finais corretos e casos independentes.

#### 15.15 — Precedência de operadores

**Formato:** PNG  
**Arquivo:** `15_15_precedencia.png`  
**Pré-requisitos:** Progressão até 15.14; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer agrupamento implícito.

**Conteúdo obrigatório e demonstração:** 2 + 3 * 4 = 14 versus (2 + 3) * 4 = 20.

**Composição visual:** Duas árvores de agrupamento e expressões.

**Restrições conceituais:** Árvore não é cronograma de avaliação.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Agrupamentos e resultados corretos.

#### 15.16 — Associatividade

**Formato:** PNG  
**Arquivo:** `15_16_associatividade.png`  
**Pré-requisitos:** Progressão até 15.15; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir agrupamento à esquerda e à direita.

**Conteúdo obrigatório e demonstração:** 10 - 3 - 2 = 5, agrupado (10 - 3) - 2; iA = iB = 7 agrupado iA = (iB = 7).

**Composição visual:** Árvores e resultados independentes.

**Restrições conceituais:** Associatividade não é ordem temporal geral.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Dois sentidos de agrupamento e resultados explícitos.

#### 15.17 — Avaliação de curto-circuito

**Formato:** GIF  
**Arquivo:** `15_17_curto_circuito.gif`  
**Pré-requisitos:** Progressão até 15.16; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever quando o segundo operando não é avaliado.

**Conteúdo obrigatório e demonstração:** iValor=0; iValor != 0 && 10/iValor > 1; e iValor == 0 || 10/iValor > 1; casos adicionais com iValor=2 para mostrar avaliação efetiva.

**Composição visual:** Código e fluxo com ramos avaliados/ignorados.

**Sequência de estados (GIF):**

1. && com esquerda falsa ignora direita.
2. || com esquerda verdadeira ignora direita.
3. && com 2 avalia direita.
4. || com 2 avalia direita.

**Restrições conceituais:** Não executar divisão por zero; resultados lógicos 0 ou 1.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Quatro casos e marcação inequívoca de operando não avaliado.

#### 15.18 — Precedência versus ordem de avaliação

**Formato:** PNG  
**Arquivo:** `15_18_ordem_avaliacao.png`  
**Pré-requisitos:** Progressão até 15.17; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Separar precedência de ordem temporal.

**Conteúdo obrigatório e demonstração:** Expressão f() + g() * h() com funções sem efeitos conflitantes; árvore fixa e duas ordens possíveis de chamadas, sem afirmar exaustividade.

**Composição visual:** Árvore à esquerda e linhas temporais possíveis à direita.

**Restrições conceituais:** Não afirmar que multiplicação exige g antes de f; não confundir ordem não especificada com UB.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Agrupamento único e múltiplas ordens admissíveis visíveis.

#### 15.19 — Efeitos colaterais e sequence points

**Formato:** PNG  
**Arquivo:** `15_19_efeitos_colaterais.png`  
**Pré-requisitos:** Progressão até 15.18; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer modificações e sequence points C89.

**Conteúdo obrigatório e demonstração:** Comparar iValor++; iValor++; em instruções separadas com iValor = iValor++ + 1; inválido por UB.

**Composição visual:** Painel válido com estado inicial 1 e final 3; painel UB sem resultado.

**Restrições conceituais:** Não executar exemplo UB para deduzir saída; usar terminologia C89.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Limites de expressões completas e risco explicitados.


### Pacote 03 — Funções, parâmetros e retornos

#### 15.20 — Anatomia de uma função

**Formato:** PNG  
**Arquivo:** `15_20_anatomia_funcao.png`  
**Pré-requisitos:** Progressão até 15.19; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar interface e corpo.

**Conteúdo obrigatório e demonstração:** int iSomar(int iA, int iB) { return iA + iB; }

**Composição visual:** Código e legendas de retorno, nome, parâmetros e corpo.

**Restrições conceituais:** Tipo de retorno não é valor retornado.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Quatro elementos identificados corretamente.

#### 15.21 — Declaração, protótipo e definição

**Formato:** PNG  
**Arquivo:** `15_21_declaracao_prototipo_definicao.png`  
**Pré-requisitos:** Progressão até 15.20; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir declaração, protótipo e definição.

**Conteúdo obrigatório e demonstração:** int iSomar(int, int); e definição de 15.20; contrastar int iSomar(); como declaração sem protótipo em C89.

**Composição visual:** Três regiões com relação conceitual.

**Restrições conceituais:** Definição com lista tipada também fornece protótipo; () não significa sem parâmetros em declaração C89.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Diferenças e relação de inclusão claras.

#### 15.22 — Chamada de uma função

**Formato:** GIF  
**Arquivo:** `15_22_chamada_funcao.gif`  
**Pré-requisitos:** Progressão até 15.21; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar transferência e retorno.

**Conteúdo obrigatório e demonstração:** main chama iSomar(2,3), recebe 5 e imprime 5.

**Composição visual:** Código fixo com funções e terminal.

**Sequência de estados (GIF):**

1. main antes da chamada.
2. entrada em iSomar.
3. cálculo 5.
4. retorno ao ponto de chamada.
5. impressão 5.

**Restrições conceituais:** Não confundir retorno com impressão.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Fluxo retorna ao chamador e saída só surge no printf.

#### 15.23 — Encadeamento de chamadas

**Formato:** GIF  
**Arquivo:** `15_23_encadeamento_chamadas.gif`  
**Pré-requisitos:** Progressão até 15.22; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar chamadas aninhadas.

**Conteúdo obrigatório e demonstração:** main chama iDobrarSoma(2,3), que chama iSomar(2,3), retorna 2*5=10.

**Composição visual:** Código e diagrama de chamadas.

**Sequência de estados (GIF):**

1. main.
2. entrada em iDobrarSoma.
3. entrada em iSomar.
4. retorno 5.
5. retorno 10.
6. impressão 10.

**Restrições conceituais:** Não mostrar chamadas simultâneas nem impor representação física de pilha.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Ordem de chamadas e retornos correta.

#### 15.24 — Funções void

**Formato:** PNG  
**Arquivo:** `15_24_funcoes_void.png`  
**Pré-requisitos:** Progressão até 15.23; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir retorno void e lista void.

**Conteúdo obrigatório e demonstração:** void vMostrar(void) e int iObter(void); primeira imprime mensagem, segunda retorna 10.

**Composição visual:** Dois painéis com assinatura e efeito.

**Restrições conceituais:** void na lista indica ausência de parâmetros; void de retorno não impede efeitos; return; válido em função void.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** As duas posições de void têm significado distinto.

#### 15.25 — Compatibilidade de interfaces

**Formato:** PNG  
**Arquivo:** `15_25_compatibilidade_interfaces.png`  
**Pré-requisitos:** Progressão até 15.24; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar incompatibilidades de chamadas.

**Conteúdo obrigatório e demonstração:** Protótipo int iSomar(int,int); chamada válida (2,3), inválida (2), inválida (2,3,4), conversão válida (2.5,3) com resultado 5.

**Composição visual:** Tabela com chamada, classificação e motivo.

**Restrições conceituais:** Não classificar toda diferença de tipo como erro; casos de violação de restrição não executados.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Aridade e conversão distinguíveis.

#### 15.26 — Passagem por valor

**Formato:** GIF  
**Arquivo:** `15_26_passagem_valor.gif`  
**Pré-requisitos:** Progressão até 15.25; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Compreender cópia de valor para parâmetro.

**Conteúdo obrigatório e demonstração:** main possui iValor=10 e chama função que recebe int iNumero e retorna iNumero.

**Composição visual:** Código e caixas separadas.

**Sequência de estados (GIF):**

1. Objeto chamador 10.
2. avaliação argumento.
3. parâmetro inicializado 10.
4. retorno.
5. parâmetro deixa de existir.

**Restrições conceituais:** Não dizer que objetos compartilham identidade.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Duas caixas independentes e valor transmitido.

#### 15.27 — Alteração de um parâmetro local

**Formato:** GIF  
**Arquivo:** `15_27_alteracao_parametro.gif`  
**Pré-requisitos:** Progressão até 15.26; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever efeito de atribuição local.

**Conteúdo obrigatório e demonstração:** main iValor=10; vAlterar(int iNumero) atribui 20; main imprime 10.

**Composição visual:** Código e caixas chamador/parâmetro.

**Sequência de estados (GIF):**

1. Inicial 10.
2. parâmetro 10.
3. atribuição local 20.
4. retorno.
5. impressão 10.

**Restrições conceituais:** Não confundir nome ou valor com identidade.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Chamador permanece 10 durante toda a sequência.

#### 15.28 — Passagem de endereço por valor

**Formato:** GIF  
**Arquivo:** `15_28_endereco_por_valor.gif`  
**Pré-requisitos:** Progressão até 15.27; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Explicar alteração indireta.

**Conteúdo obrigatório e demonstração:** main iValor=10; vAlterar(int *piNumero) recebe &iValor e executa *piNumero=20; imprime 20.

**Composição visual:** Código e caixas com seta de referência abstrata.

**Sequência de estados (GIF):**

1. Objeto 10.
2. cópia do endereço para parâmetro.
3. dereferência.
4. objeto original 20.
5. retorno e impressão 20.

**Restrições conceituais:** C continua passagem por valor; não inventar endereço físico.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Seta aponta ao objeto original e alteração é indireta.

#### 15.29 — Retorno de valores

**Formato:** GIF  
**Arquivo:** `15_29_retorno_valores.gif`  
**Pré-requisitos:** Progressão até 15.28; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar uso do valor retornado.

**Conteúdo obrigatório e demonstração:** iSomar(2,3) retorna 5; main atribui a iResultado e imprime.

**Composição visual:** Código e fluxo de valor.

**Sequência de estados (GIF):**

1. Chamada.
2. cálculo 5.
3. retorno 5.
4. atribuição a iResultado.
5. impressão.

**Restrições conceituais:** Não representar retorno como compartilhamento de objeto local.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Destino e momento da atribuição claros.

#### 15.30 — Parâmetros versus argumentos

**Formato:** PNG  
**Arquivo:** `15_30_parametros_argumentos.png`  
**Pré-requisitos:** Progressão até 15.29; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir termos.

**Conteúdo obrigatório e demonstração:** Definição iSomar(int iA,int iB) e chamada iSomar(iValor, 3) com iValor=2.

**Composição visual:** Dois painéis com correspondência posicional.

**Restrições conceituais:** Argumento pode ser expressão; parâmetro é declarado na interface/definição.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Dois pares mapeados sem confundir nomes.

#### 15.31 — Conversões em chamadas e retornos

**Formato:** PNG  
**Arquivo:** `15_31_conversoes_chamadas_retornos.png`  
**Pré-requisitos:** Progressão até 15.30; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever conversões em interfaces.

**Conteúdo obrigatório e demonstração:** Função int iConverter(double dValor) { return dValor; }; chamada iConverter(7) e iConverter(3.75), resultados 7 e 3.

**Composição visual:** Tabela argumento, parâmetro e retorno.

**Restrições conceituais:** Valores dentro da faixa; conversão real para inteiro descarta fração em direção a zero.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Tipos e valores em cada fronteira corretos.


### Pacote 04 — Escopo e visibilidade

#### 15.32 — Escopo de bloco e de arquivo

**Formato:** PNG  
**Arquivo:** `15_32_escopo_bloco_arquivo.png`  
**Pré-requisitos:** Progressão até 15.31; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar regiões de visibilidade.

**Conteúdo obrigatório e demonstração:** Objeto de arquivo declarado antes de duas funções; objeto local em uma função; mostrar onde cada nome é visível.

**Composição visual:** Código com faixas de escopo e legenda.

**Restrições conceituais:** Escopo de arquivo começa após declarador; não equivale a linkage externo.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Limites e distinção visíveis.

#### 15.33 — Variáveis locais em funções diferentes

**Formato:** GIF  
**Arquivo:** `15_33_locais_independentes.gif`  
**Pré-requisitos:** Progressão até 15.32; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir objetos locais homônimos.

**Conteúdo obrigatório e demonstração:** Duas funções com int iValor inicializado respectivamente 10 e 20; chamadas sequenciais.

**Composição visual:** Código e caixas por função.

**Sequência de estados (GIF):**

1. Entrada A e valor 10.
2. retorno A.
3. entrada B e valor 20.
4. retorno B.

**Restrições conceituais:** Não garantir endereços distintos em chamadas não simultâneas.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Identidades e valores independentes.

#### 15.34 — Blocos aninhados

**Formato:** GIF  
**Arquivo:** `15_34_blocos_aninhados.gif`  
**Pré-requisitos:** Progressão até 15.33; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar visibilidade de nomes em blocos.

**Conteúdo obrigatório e demonstração:** Bloco externo iA=10; interno iB=20; usar ambos dentro, apenas iA fora.

**Composição visual:** Código com contornos e painel de nomes visíveis.

**Sequência de estados (GIF):**

1. Entrada externa.
2. entrada interna.
3. ambos visíveis.
4. saída interna.
5. somente iA.

**Restrições conceituais:** Não executar referência inválida a iB fora do bloco.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Limites de visibilidade claros.

#### 15.35 — Sombreamento de identificadores

**Formato:** GIF  
**Arquivo:** `15_35_sombreamento.gif`  
**Pré-requisitos:** Progressão até 15.34; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer ocultação de nome.

**Conteúdo obrigatório e demonstração:** iValor externo ao bloco interno=10; interno declara iValor=20; imprimir 10,20,10.

**Composição visual:** Código e duas caixas, destaque de resolução.

**Sequência de estados (GIF):**

1. Externo 10.
2. entrada interna e novo objeto 20.
3. impressão 20.
4. saída interna.
5. impressão externa 10.

**Restrições conceituais:** Ocultação não destrói objeto externo.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Objetos coexistem e saída 10,20,10.

#### 15.36 — Escopos especiais

**Formato:** PNG  
**Arquivo:** `15_36_escopos_especiais.png`  
**Pré-requisitos:** Progressão até 15.35; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar escopo de protótipo e de label.

**Conteúdo obrigatório e demonstração:** int iSomar(int iA,int iB); nomes terminam no declarador; função com goto fim; e label fim: em bloco.

**Composição visual:** Dois exemplos anotados.

**Restrições conceituais:** Label tem escopo de função; não incentivar goto nem confundir com variável.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Limites de ambos os escopos corretos.


### Pacote 05 — Armazenamento e linkage

#### 15.37 — Escopo, duração e linkage

**Formato:** PNG  
**Arquivo:** `15_37_escopo_duracao_linkage.png`  
**Pré-requisitos:** Progressão até 15.36; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Separar três propriedades.

**Conteúdo obrigatório e demonstração:** Comparar local automático, local static e objeto de arquivo static; tabela escopo, duração, linkage.

**Composição visual:** Três linhas com exemplos e colunas independentes.

**Restrições conceituais:** Linkage é propriedade de identificadores; duração de objetos; escopo não é duração.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Local static tem bloco, duração estática, sem linkage.

#### 15.38 — Duração de armazenamento automática

**Formato:** GIF  
**Arquivo:** `15_38_duracao_automatica.gif`  
**Pré-requisitos:** Progressão até 15.37; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar duração de objeto automático.

**Conteúdo obrigatório e demonstração:** Função com int iValor=10 chamada duas vezes, incrementa para 11 e retorna.

**Composição visual:** Código e caixa abstrata por invocação.

**Sequência de estados (GIF):**

1. Primeira entrada e inicialização.
2. incremento.
3. retorno e fim da duração.
4. segunda entrada e nova inicialização.
5. incremento.
6. retorno.

**Restrições conceituais:** Não garantir alocação em stack nem endereço novo.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Duas inicializações e fim de duração explícitos.

#### 15.39 — Variável local static

**Formato:** GIF  
**Arquivo:** `15_39_local_static.gif`  
**Pré-requisitos:** Progressão até 15.38; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever persistência entre chamadas.

**Conteúdo obrigatório e demonstração:** Função com static int iContador=0; retorna ++iContador; três chamadas separadas imprimem 1,2,3.

**Composição visual:** Código e caixa persistente.

**Sequência de estados (GIF):**

1. Objeto inicializado antes da execução.
2. primeira chamada 1.
3. retorno preserva.
4. segunda 2.
5. terceira 3.

**Restrições conceituais:** Não inicializar static a cada entrada; escopo permanece local.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Mesma caixa e sequência 1,2,3.

#### 15.40 — Variáveis em escopo de arquivo

**Formato:** PNG  
**Arquivo:** `15_40_objetos_arquivo.png`  
**Pré-requisitos:** Progressão até 15.39; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir duração estática e linkage.

**Conteúdo obrigatório e demonstração:** int iTotal; static int iPrivado; ambos em arquivo, inicialização implícita zero.

**Composição visual:** Código e tabela propriedades.

**Restrições conceituais:** Não confundir global com visibilidade universal; declaração tentativa tratada no contexto de unidade sem outra definição.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Ambos duração estática; linkage externo/interno distintos.

#### 15.41 — Linkage interno e externo

**Formato:** PNG  
**Arquivo:** `15_41_linkage_interno_externo.png`  
**Pré-requisitos:** Progressão até 15.40; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Compreender identidade entre unidades.

**Conteúdo obrigatório e demonstração:** Dois arquivos com static int iPrivado; e um objeto externo definido em A e declarado extern em B.

**Composição visual:** Diagrama de unidades e objetos.

**Restrições conceituais:** Mesmo nome static em arquivos distintos não identifica mesmo objeto.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Duas identidades privadas e uma compartilhada.

#### 15.42 — Utilização de extern

**Formato:** GIF  
**Arquivo:** `15_42_extern.gif`  
**Pré-requisitos:** Progressão até 15.41; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar acesso ao objeto compartilhado.

**Conteúdo obrigatório e demonstração:** a.c define int iTotal=10; b.c declara extern int iTotal; função altera para 20; main imprime 20.

**Composição visual:** Arquivos fixos e caixa única.

**Sequência de estados (GIF):**

1. Definição e declaração.
2. ligação conceitual.
3. leitura 10.
4. alteração por B.
5. leitura 20 por A.

**Restrições conceituais:** extern sem inicializador não cria segunda definição; não confundir linker com execução.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Um objeto e resultado 20.

#### 15.43 — Funções static

**Formato:** PNG  
**Arquivo:** `15_43_funcoes_static.png`  
**Pré-requisitos:** Progressão até 15.42; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer interface privada de módulo.

**Conteúdo obrigatório e demonstração:** a.c contém static int iAuxiliar(void) e função pública que a chama; b.c chama apenas pública.

**Composição visual:** Diagrama de arquivos e setas permitidas.

**Restrições conceituais:** Linkage interno não é mecanismo de segurança nem escopo de bloco.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Auxiliar não exposta como símbolo externo; pública acessível por declaração adequada.

#### 15.44 — Classes auto e register

**Formato:** PNG  
**Arquivo:** `15_44_auto_register.png`  
**Pré-requisitos:** Progressão até 15.43; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Entender classes e restrições.

**Conteúdo obrigatório e demonstração:** auto int iA=1; register int iB=2; comparar duração e tentativa inválida &iB.

**Composição visual:** Tabela e fragmentos.

**Restrições conceituais:** register não garante registrador; não aplicar & a objeto register.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Ambos automáticos, sem linkage; restrição explícita.

#### 15.45 — Síntese das classes de armazenamento

**Formato:** PNG  
**Arquivo:** `15_45_classes_armazenamento.png`  
**Pré-requisitos:** Progressão até 15.44; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Consolidar propriedades.

**Conteúdo obrigatório e demonstração:** Tabela auto, register, static local, static arquivo, extern arquivo sem inicializador e função static.

**Composição visual:** Tabela com contexto, duração de objeto, linkage e observações.

**Restrições conceituais:** extern pode ser definição com inicializador em arquivo; funções não têm duração de armazenamento de objeto.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Casos contextualizados, sem regra universal falsa.


### Pacote 06 — Recursão

#### 15.46 — Conceito de recursão

**Formato:** PNG  
**Arquivo:** `15_46_conceito_recursao.png`  
**Pré-requisitos:** Progressão até 15.45; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar caso base e progresso.

**Conteúdo obrigatório e demonstração:** Função de contagem regressiva para n>=0, caso n==0 retorna, senão chama com n-1.

**Composição visual:** Código e diagrama de redução 3→2→1→0.

**Restrições conceituais:** Domínio explícito; não prometer término fora dele.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Caso base e redução visíveis.

#### 15.47 — Contagem regressiva recursiva

**Formato:** GIF  
**Arquivo:** `15_47_contagem_recursiva.gif`  
**Pré-requisitos:** Progressão até 15.46; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar descida recursiva.

**Conteúdo obrigatório e demonstração:** Função imprime n antes da chamada; para n=3 imprime 3,2,1,0, caso zero retorna.

**Composição visual:** Código e terminal.

**Sequência de estados (GIF):**

1. Entrada 3 e imprime.
2. chamada 2 e imprime.
3. chamada 1 e imprime.
4. chamada 0 e imprime.
5. caso base.

**Restrições conceituais:** Não antecipar retorno detalhado de 15.49.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Saída acumulada 3,2,1,0.

#### 15.48 — Pilha de chamadas

**Formato:** GIF  
**Arquivo:** `15_48_pilha_chamadas.gif`  
**Pré-requisitos:** Progressão até 15.47; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir estados de invocações.

**Conteúdo obrigatório e demonstração:** Reutilizar função de 15.47 e parâmetros 3,2,1,0.

**Composição visual:** Código e pilha abstrata.

**Sequência de estados (GIF):**

1. Quadro 3.
2. adicionar 2.
3. adicionar 1.
4. adicionar 0.
5. destacar independência.

**Restrições conceituais:** Pilha é modelo usual, não exigência física de C.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Quatro estados independentes e ordem coerente.

#### 15.49 — Retorno das chamadas recursivas

**Formato:** GIF  
**Arquivo:** `15_49_retorno_recursivo.gif`  
**Pré-requisitos:** Progressão até 15.48; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar retomada após chamadas.

**Conteúdo obrigatório e demonstração:** Variante da contagem com impressão após chamada, incluindo zero; saída 0,1,2,3.

**Composição visual:** Código e pilha abstrata com terminal.

**Sequência de estados (GIF):**

1. Pilha 3,2,1,0.
2. imprime 0 e retorna.
3. retoma 1 e imprime.
4. retoma 2 e imprime.
5. retoma 3 e imprime.
6. fim.

**Restrições conceituais:** Não reutilizar saída descendente do exemplo anterior.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Retomada e ordem ascendente corretas.

#### 15.50 — Fatorial recursivo

**Formato:** GIF  
**Arquivo:** `15_50_fatorial_recursivo.gif`  
**Pré-requisitos:** Progressão até 15.49; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Construir resultado durante retornos.

**Conteúdo obrigatório e demonstração:** int iFatorial(int iN) para 0..5, base 0 retorna 1; chamada 4 retorna 24.

**Composição visual:** Código e pilha com resultados parciais.

**Sequência de estados (GIF):**

1. Descida 4,3,2,1,0.
2. base 1.
3. retorno 1*1=1.
4. 2*1=2.
5. 3*2=6.
6. 4*6=24.

**Restrições conceituais:** Domínio limitado para evitar overflow; não generalizar para negativos.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Produtos e retorno final corretos.

#### 15.51 — Recursão versus iteração

**Formato:** PNG  
**Arquivo:** `15_51_recursao_iteracao.png`  
**Pré-requisitos:** Progressão até 15.50; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Comparar soluções equivalentes.

**Conteúdo obrigatório e demonstração:** Fatorial 4 recursivo e laço com acumulador 1,1,2,6,24.

**Composição visual:** Dois códigos e estados comparáveis.

**Restrições conceituais:** Não garantir custo físico de pilha ou otimização; ambos O(n) passos no modelo usual.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Mesmo resultado e diferença de estado explícita.

#### 15.52 — Recursão sem condição de término

**Formato:** PNG  
**Arquivo:** `15_52_recursao_sem_termino.png`  
**Pré-requisitos:** Progressão até 15.51; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Identificar ausência de progresso.

**Conteúdo obrigatório e demonstração:** Função chama a si mesma com mesmo argumento sem base; comparar com redução válida.

**Composição visual:** Diagrama truncado com reticências e alerta.

**Restrições conceituais:** Não executar caso sem término; não garantir stack overflow específico.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Ausência de base/progresso e risco de recursos claros.


### Pacote 07 — Pré-processador

#### 15.53 — O papel do pré-processador

**Formato:** PNG  
**Arquivo:** `15_53_papel_preprocessador.png`  
**Pré-requisitos:** Progressão até 15.52; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Localizar transformação antes da compilação.

**Conteúdo obrigatório e demonstração:** Fluxo fonte→pré-processamento→unidade de tradução→compilação→ligação; exemplo macro simples.

**Composição visual:** Diagrama de etapas e entrada/saída simplificada.

**Restrições conceituais:** Não afirmar que todas implementações têm executáveis separados.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Transformação de tokens anterior à compilação visível.

#### 15.54 — Inclusão de headers

**Formato:** GIF  
**Arquivo:** `15_54_inclusao_headers.gif`  
**Pré-requisitos:** Progressão até 15.53; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Entender inclusão de conteúdo.

**Conteúdo obrigatório e demonstração:** Header próprio com protótipo; fonte com #include "exemplo.h" e chamada; expansão simplificada.

**Composição visual:** Dois arquivos e painel transformado.

**Sequência de estados (GIF):**

1. Fonte e header.
2. localizar diretiva.
3. inserir protótipo.
4. unidade resultante.

**Restrições conceituais:** Não expandir stdio.h fictício; não confundir inclusão com ligação.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Protótipo aparece no lugar da diretiva no modelo.

#### 15.55 — Expansão de macros simbólicas

**Formato:** GIF  
**Arquivo:** `15_55_macros_simbolicas.gif`  
**Pré-requisitos:** Progressão até 15.54; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Acompanhar substituição de tokens.

**Conteúdo obrigatório e demonstração:** #define LIMITE 10; int iValor = LIMITE; expansão para 10.

**Composição visual:** Código original e transformado.

**Sequência de estados (GIF):**

1. Definição.
2. localizar uso.
3. substituir token.
4. resultado.

**Restrições conceituais:** Não substituir texto dentro de string nem parte de identificador.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Expansão correta e ausência de objeto macro.

#### 15.56 — Macros parametrizadas

**Formato:** GIF  
**Arquivo:** `15_56_macros_parametrizadas.gif`  
**Pré-requisitos:** Progressão até 15.55; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Entender substituição de argumentos.

**Conteúdo obrigatório e demonstração:** #define DOBRO(x) ((x) * 2); DOBRO(3 + 1) → ((3 + 1) * 2) → 8.

**Composição visual:** Painéis original e expansão.

**Sequência de estados (GIF):**

1. Identificar argumento.
2. substituir parâmetro.
3. mostrar expansão.
4. avaliar 8.

**Restrições conceituais:** Não representar macro como chamada de função.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Tokens e parênteses preservados.

#### 15.57 — Macros e precedência

**Formato:** PNG  
**Arquivo:** `15_57_macros_precedencia.png`  
**Pré-requisitos:** Progressão até 15.56; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer necessidade de parênteses.

**Conteúdo obrigatório e demonstração:** #define DOBRO(x) x * 2 versus ((x) * 2); DOBRO(3+1) produz 5 versus 8.

**Composição visual:** Comparação de expansão e resultado.

**Restrições conceituais:** Não dizer que parênteses resolvem avaliação múltipla.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Expansões e resultados corretos.

#### 15.58 — Avaliação múltipla em macros

**Formato:** GIF  
**Arquivo:** `15_58_macros_avaliacao_multipla.gif`  
**Pré-requisitos:** Progressão até 15.57; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer repetição de argumento com efeito.

**Conteúdo obrigatório e demonstração:** #define QUADRADO(x) ((x)*(x)); QUADRADO(iValor++) expande duas modificações sem sequence point; alternativa função com argumento iValor++ avaliado uma vez, iValor inicial 3, resultado 9 e final 4.

**Composição visual:** Código e expansão, painel de alternativa.

**Sequência de estados (GIF):**

1. Identificar argumento.
2. expandir primeira ocorrência.
3. expandir segunda.
4. sinalizar UB sem executar.
5. mostrar alternativa válida e estados finais.

**Restrições conceituais:** Não animar resultado numérico do UB; não sugerir ordem das duas modificações.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Duas ocorrências visíveis e alternativa 9/4 correta.

#### 15.59 — Macros versus funções

**Formato:** PNG  
**Arquivo:** `15_59_macros_funcoes.png`  
**Pré-requisitos:** Progressão até 15.58; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Comparar mecanismos.

**Conteúdo obrigatório e demonstração:** QUADRADO(3+1) e função iQuadrado(3+1) retornam 16; expansão versus parâmetro.

**Composição visual:** Dois painéis com interface e fluxo.

**Restrições conceituais:** Não afirmar que macro sempre mais rápida ou função sempre gera chamada física.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Diferença de substituição e avaliação por valor clara.

#### 15.60 — Compilação condicional

**Formato:** GIF  
**Arquivo:** `15_60_compilacao_condicional.gif`  
**Pré-requisitos:** Progressão até 15.59; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Prever seleção de trechos.

**Conteúdo obrigatório e demonstração:** Exemplos #if NIVEL > 0 / #else / #endif e #ifdef DEBUG / #ifndef DEBUG; configurações separadas.

**Composição visual:** Fonte fixa e saída pré-processada.

**Sequência de estados (GIF):**

1. Configuração NIVEL=1.
2. selecionar ramo verdadeiro.
3. NIVEL=0 e ramo alternativo.
4. DEBUG definido.
5. DEBUG ausente.
6. síntese.

**Restrições conceituais:** Não representar seleção como if em runtime; #ifdef testa definição, não valor.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Trechos selecionados corretos em cada configuração.

#### 15.61 — Include guards

**Formato:** GIF  
**Arquivo:** `15_61_include_guards.gif`  
**Pré-requisitos:** Progressão até 15.60; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Entender proteção contra inclusão repetida.

**Conteúdo obrigatório e demonstração:** Header com #ifndef EXEMPLO_H, #define EXEMPLO_H, declaração e #endif; fonte inclui duas vezes.

**Composição visual:** Fonte, header e saída simplificada.

**Sequência de estados (GIF):**

1. Macro ausente.
2. primeira inclusão define e emite conteúdo.
3. segunda inclusão encontra macro.
4. ignora corpo.
5. saída única.

**Restrições conceituais:** Proteção por unidade de tradução, não global ao projeto.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Uma emissão do conteúdo e estado da macro claro.

#### 15.62 — Operadores # e ##

**Formato:** PNG  
**Arquivo:** `15_62_operadores_preprocessador.png`  
**Pré-requisitos:** Progressão até 15.61; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir stringificação e concatenação.

**Conteúdo obrigatório e demonstração:** #define TEXTO(x) #x e #define JUNTA(a,b) a##b; TEXTO(ola) → "ola"; JUNTA(i,Valor) → iValor.

**Composição visual:** Dois painéis de tokens.

**Restrições conceituais:** ## deve produzir token válido; não confundir # com comentário; não generalizar expansão prévia de argumentos adjacentes.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Aspas e token concatenado corretos.

#### 15.63 — Macros predefinidas e diretivas

**Formato:** PNG  
**Arquivo:** `15_63_macros_predefinidas.png`  
**Pré-requisitos:** Progressão até 15.62; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer macros e diretivas ANSI.

**Conteúdo obrigatório e demonstração:** Tabela __FILE__, __LINE__, __DATE__, __TIME__, __STDC__, #undef, #error; exemplos de uso e natureza dos valores.

**Composição visual:** Tabela em regiões independentes.

**Restrições conceituais:** Valores de arquivo/data/hora dependem do ambiente; __STDC__ 1 em implementação conforme; #error exige diagnóstico, não prometer texto exato.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Sete itens corretos, sem __func__ ou __VA_ARGS__.


### Pacote 08 — Biblioteca padrão e consolidação

#### 15.64 — Biblioteca padrão ANSI C

**Formato:** PNG  
**Arquivo:** `15_64_biblioteca_padrao.png`  
**Pré-requisitos:** Progressão até 15.63; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Reconhecer organização da biblioteca C89.

**Conteúdo obrigatório e demonstração:** Agrupar headers stdio.h, stdlib.h, string.h, math.h, ctype.h, time.h, assert.h, errno.h, limits.h, float.h, stdarg.h, stddef.h, locale.h, setjmp.h, signal.h.

**Composição visual:** Mapa por finalidade, grupos recortáveis.

**Restrições conceituais:** Não incluir headers C99 ou POSIX como ANSI C89; headers declaram interfaces, não são a implementação.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** 15 headers C89 identificados com finalidade correta.

#### 15.65 — Conhecendo uma interface de biblioteca

**Formato:** PNG  
**Arquivo:** `15_65_interface_biblioteca.png`  
**Pré-requisitos:** Progressão até 15.64; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Interpretar contrato de função.

**Conteúdo obrigatório e demonstração:** Exemplo strlen de string.h: size_t strlen(const char *s); string "C" tem comprimento 1, terminador excluído.

**Composição visual:** Protótipo anotado, array ilustrativo e resultado.

**Restrições conceituais:** Exige string terminada em nulo; size_t não necessariamente int; evitar %zu C99.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Parâmetro, retorno, pré-condição e resultado claros.

#### 15.66 — Biblioteca padrão versus extensões

**Formato:** PNG  
**Arquivo:** `15_66_padrao_extensoes.png`  
**Pré-requisitos:** Progressão até 15.65; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Distinguir portabilidade de interfaces.

**Conteúdo obrigatório e demonstração:** Comparar printf/stdio.h (ANSI), read/unistd.h (POSIX), typeof como extensão GNU não C89.

**Composição visual:** Tabela com origem, exemplo e dependência.

**Restrições conceituais:** Não dizer que POSIX é exclusivo Linux ou que toda extensão é inválida no seu ambiente.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Três categorias e limites explícitos.

#### 15.67 — Construção de um programa integrado

**Formato:** GIF  
**Arquivo:** `15_67_programa_integrado.gif`  
**Pré-requisitos:** Progressão até 15.66; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Integrar constantes, funções e estado.

**Conteúdo obrigatório e demonstração:** Mini contador de pontos: LIMITE=100, função iAdicionar recebe total e incremento, satura no limite; entradas 0,40,70 produzem 40,100; main imprime após cada chamada.

**Composição visual:** Código e terminal/estado.

**Sequência de estados (GIF):**

1. Inicial 0.
2. chamada com 40.
3. retorno e impressão 40.
4. chamada com 70.
5. saturação.
6. retorno e impressão 100.

**Restrições conceituais:** Domínio não negativo e pequeno; não introduzir projeto obrigatório dos exercícios.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Resultados 40 e 100, interfaces e estado coerentes.

#### 15.68 — Organização do programa em módulos

**Formato:** GIF  
**Arquivo:** `15_68_organizacao_modulos.gif`  
**Pré-requisitos:** Progressão até 15.67; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Separar interface pública de implementação.

**Conteúdo obrigatório e demonstração:** Evoluir 15.67 para pontos.h com protótipo e guard, pontos.c com static int iTotal=0 e função pública de adicionar/retornar total, main.c chama duas vezes e imprime 40,100.

**Composição visual:** Três arquivos e diagrama de dependências; terminal.

**Sequência de estados (GIF):**

1. Programa anterior.
2. extrair interface.
3. mover estado e implementação.
4. main usa header.
5. ligação conceitual.
6. execução equivalente.

**Restrições conceituais:** Não incluir .c via #include; estado privado por linkage interno; não afirmar equivalência geral fora das entradas.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Três arquivos coerentes e saída preservada.

#### 15.69 — Mapa conceitual de C

**Formato:** PNG  
**Arquivo:** `15_69_mapa_conceitual.png`  
**Pré-requisitos:** Progressão até 15.68; conceitos pertinentes já apresentados ou referenciados.

**Objetivo pedagógico:** Relacionar fundamentos e aprofundamentos.

**Conteúdo obrigatório e demonstração:** Mapa com sintaxe/objetos/expressões/funções/escopo/duração/linkage/recursão/pré-processador/biblioteca e referências aos capítulos 02,03,04,05,06,07,08,09,10,11,13,14 conforme roadmap.

**Composição visual:** Grupos semânticos com setas rotuladas, recortáveis.

**Restrições conceituais:** Não impor ordem global nem inventar relações homologadas; conexões são referências de aprofundamento.

**Liberdade de implementação:** aplicar seção 2, preservando exemplo e estados.

**Critérios de aceitação:** Todos os eixos e destinos do roadmap representados sem ambiguidade.

## 5. Pendências e decisões

- Homologar especificação e nomes físicos propostos antes da execução.
- Conferir referência de estilo acessível ao Codex e perfil visual real do capítulo 14.
- Adequar AGENTS.md à nomenclatura definitiva do contrato e avaliar workflow do README.
- A conferência estrutural confirmou os 69 IDs e as contagens de todos os oito pacotes do roadmap: 39 PNGs e 30 GIFs.
- Autorizar exclusivamente 15.01–15.10 no piloto; demais pacotes aguardam autorização. Não produzir exercícios nem realizar merge automático.

## 6. Histórico de revisões

- v0.1 — especificação inaugural dos 69 materiais; exemplos e nomes físicos propostos; sem produção ou validação experimental.
