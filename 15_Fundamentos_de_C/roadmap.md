# Roadmap — Capítulo 15: Fundamentos da Linguagem C

**Versão:** 0.1 — planejamento pedagógico para homologação.

**Referência:** Kernighan e Ritchie, *The C Programming Language*, 2ª edição. Padrão ANSI C (C89/C90).

## 1. Objetivo e escopo

Consolidar os fundamentos sintáticos e semânticos de C, da anatomia de um programa à organização modular, preenchendo lacunas do acervo sem reproduzir o aprofundamento dos capítulos existentes. A numeração identifica a progressão pedagógica, não impõe uma ordem global de leitura do repositório.

Este roadmap determina **o que ensinar, em que sequência e em quais pacotes**. A especificação detalhada de cada mídia será registrada em `especificacao_midia.md`, conforme `curadoria/modelo_especificacao_midia.md`. A produção seguirá `curadoria/contrato_criacao_midia.md`.

## 2. Progressão e pacotes de produção

Cada pacote corresponde a uma PR independente, aguardando homologação humana antes do merge. O primeiro pacote constitui o piloto da arquitetura. Os exercícios e gabaritos são marcos pedagógicos planejados, mas estão fora do escopo das PRs de criação de mídias.

| Pacote | Intervalo | PNG | GIF | Total | Marco posterior |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 01 — Piloto | 15.01–15.10 | 8 | 2 | 10 | Exercício 01 |
| 02 | 15.11–15.19 | 5 | 4 | 9 | Exercício 02 |
| 03 | 15.20–15.31 | 6 | 6 | 12 | Exercício 03 |
| 04 | 15.32–15.36 | 2 | 3 | 5 | Exercício 04 |
| 05 | 15.37–15.45 | 6 | 3 | 9 | Exercício 05 |
| 06 | 15.46–15.52 | 3 | 4 | 7 | Exercício 06 |
| 07 | 15.53–15.63 | 5 | 6 | 11 | Exercício 07 |
| 08 | 15.64–15.69 | 4 | 2 | 6 | Exercício 08 |
| **Total** | | **39** | **30** | **69** | **8 exercícios** |

## 3. Inventário pedagógico

### Pacote 01 — Anatomia, variáveis e constantes

#### Anatomia da linguagem C

Objetivo: reconhecer os componentes de um programa e seu fluxo elementar.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.01 | PNG | Anatomia de um programa C | Identificar headers, main, declarações, instruções e retorno. |
| 15.02 | GIF | Fluxo inicial de execução | Demonstrar entrada em main, execução sequencial e encerramento. |
| 15.03 | PNG | Elementos léxicos | Distinguir palavras reservadas, identificadores, literais, operadores e pontuadores. |
| 15.04 | PNG | Instruções, expressões e blocos | Explicar ponto e vírgula, chaves e composição de instruções. |
| 15.05 | PNG | Comentários e organização | Demonstrar comentários `/* */` e organização compatível com C89. |

#### Variáveis e constantes

Objetivo: distinguir a existência de um objeto, seu valor e sua manipulação.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.06 | PNG | Declaração e definição | Relacionar identificador, tipo e definição de objeto. |
| 15.07 | GIF | Inicialização e atribuição | Distinguir inicialização de alterações posteriores do mesmo objeto. |
| 15.08 | PNG | Variáveis não inicializadas | Explicar valores indeterminados e riscos de leitura de objetos automáticos. |
| 15.09 | PNG | Literais e constantes | Distinguir literais inteiros, reais, caracteres e strings. |
| 15.10 | PNG | Constantes simbólicas | Comparar macros simbólicas e objetos qualificados com const. |

**Marco — Exercício 01: Construção de um programa básico.** Consolidar estrutura, declarações, inicialização, atribuição, literais, constantes simbólicas e apresentação de resultados. Resultado esperado: programa simples, funcional e corretamente estruturado.

### Pacote 02 — Operadores e expressões

Objetivo: compreender as regras que governam o agrupamento e a avaliação de expressões.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.11 | PNG | Operadores aritméticos | Apresentar adição, subtração, multiplicação, divisão e resto. |
| 15.12 | GIF | Divisão inteira e divisão real | Comparar resultados conforme os tipos dos operandos. |
| 15.13 | GIF | Atribuições compostas | Demonstrar alterações progressivas com +=, -=, *= e outros. |
| 15.14 | GIF | Pré e pós-incremento | Distinguir valor produzido pela expressão e alteração do objeto. |
| 15.15 | PNG | Precedência de operadores | Explicar agrupamento implícito e uso de parênteses. |
| 15.16 | PNG | Associatividade | Explicar agrupamento de operadores de mesma precedência. |
| 15.17 | GIF | Avaliação de curto-circuito | Demonstrar operandos avaliados e não avaliados em && e \|\|. |
| 15.18 | PNG | Precedência versus ordem de avaliação | Mostrar que agrupamento não determina necessariamente ordem temporal. |
| 15.19 | PNG | Efeitos colaterais e sequence points | Distinguir expressões válidas de comportamento indefinido. |

**Marco — Exercício 02: Manipulação e avaliação de expressões.** Incorporar regras de processamento ao programa anterior, consolidando aritmética, divisão, atribuições compostas, incrementos, precedência, associatividade, curto-circuito e efeitos colaterais.

### Pacote 03 — Funções, parâmetros e retornos

#### Funções

Objetivo: compreender funções como unidades de comportamento com interfaces próprias.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.20 | PNG | Anatomia de uma função | Identificar tipo de retorno, nome, parâmetros e corpo. |
| 15.21 | PNG | Declaração, protótipo e definição | Distinguir as três noções e suas relações. |
| 15.22 | GIF | Chamada de uma função | Demonstrar transferência do fluxo, execução e retorno. |
| 15.23 | GIF | Encadeamento de chamadas | Demonstrar main chamando A, A chamando B e o retorno do fluxo. |
| 15.24 | PNG | Funções void | Distinguir ausência de valor de retorno e ausência de parâmetros. |
| 15.25 | PNG | Compatibilidade de interfaces | Explicar tipos, quantidade de argumentos e importância dos protótipos. |

#### Parâmetros e retornos

Objetivo: compreender a comunicação entre funções e a passagem por valor.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.26 | GIF | Passagem por valor | Mostrar o valor do argumento inicializando o parâmetro. |
| 15.27 | GIF | Alteração de um parâmetro local | Demonstrar por que o objeto do chamador permanece inalterado. |
| 15.28 | GIF | Passagem de endereço por valor | Demonstrar alteração indireta do objeto original por ponteiro. |
| 15.29 | GIF | Retorno de valores | Mostrar produção e utilização do resultado de uma função. |
| 15.30 | PNG | Parâmetros versus argumentos | Consolidar a distinção terminológica. |
| 15.31 | PNG | Conversões em chamadas e retornos | Explicar conversões determinadas pelos tipos declarados. |

**Marco — Exercício 03: Decomposição funcional.** Transformar o programa monolítico em unidades funcionais, consolidando protótipos, chamadas, passagem por valor, passagem de endereço e retorno.

### Pacote 04 — Escopo e visibilidade

Objetivo: compreender onde um identificador pode ser utilizado.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.32 | PNG | Escopo de bloco e de arquivo | Identificar regiões de visibilidade. |
| 15.33 | GIF | Variáveis locais em funções diferentes | Demonstrar objetos independentes com identificadores iguais. |
| 15.34 | GIF | Blocos aninhados | Demonstrar entrada e saída de regiões de escopo. |
| 15.35 | GIF | Sombreamento de identificadores | Mostrar declaração interna ocultando declaração externa. |
| 15.36 | PNG | Escopos especiais | Apresentar escopo de protótipo e escopo de função dos labels. |

**Marco — Exercício 04: Organização e visibilidade de identificadores.** Reorganizar o programa, explicitando responsabilidades, independência de objetos e limites de visibilidade; reduzir exposição desnecessária.

### Pacote 05 — Armazenamento e linkage

Objetivo: separar visibilidade, duração de armazenamento e identidade dos objetos.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.37 | PNG | Escopo, duração e linkage | Apresentar as três dimensões independentes. |
| 15.38 | GIF | Duração de armazenamento automática | Demonstrar início e término da duração de objetos locais automáticos. |
| 15.39 | GIF | Variável local static | Demonstrar persistência do valor entre chamadas. |
| 15.40 | PNG | Variáveis em escopo de arquivo | Explicar duração estática e distinguir escopo de linkage. |
| 15.41 | PNG | Linkage interno e externo | Distinguir identidades restritas à unidade de tradução e compartilháveis. |
| 15.42 | GIF | Utilização de extern | Demonstrar declaração em um módulo e definição em outro. |
| 15.43 | PNG | Funções static | Explicar linkage interno de funções. |
| 15.44 | PNG | Classes auto e register | Explicar semântica, restrições e ausência de garantia de uso de registrador. |
| 15.45 | PNG | Síntese das classes de armazenamento | Comparar auto, register, static e extern. |

**Marco — Exercício 05: Persistência de estado e modularização.** Evoluir para arquitetura modular com duração automática e estática, extern, linkage, funções privadas e separação entre arquivos .c e .h.

### Pacote 06 — Recursão

Objetivo: compreender chamadas recursivas e o estado independente de cada invocação.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.46 | PNG | Conceito de recursão | Apresentar caso base e redução progressiva do problema. |
| 15.47 | GIF | Contagem regressiva recursiva | Demonstrar progressão das chamadas até o caso base. |
| 15.48 | GIF | Pilha de chamadas | Representar parâmetros e estados independentes de cada chamada. |
| 15.49 | GIF | Retorno das chamadas recursivas | Demonstrar desempilhamento e retomada da execução. |
| 15.50 | GIF | Fatorial recursivo | Construir progressivamente o resultado durante os retornos. |
| 15.51 | PNG | Recursão versus iteração | Comparar soluções e consumo de recursos. |
| 15.52 | PNG | Recursão sem condição de término | Explicar ausência de progresso e possível esgotamento de recursos. |

**Marco — Exercício 06: Soluções recursivas.** Incorporar uma funcionalidade com justificativa conceitual para recursão, consolidando caso base, progresso, estados independentes e retornos; comparar com solução iterativa.

### Pacote 07 — Pré-processador

Objetivo: compreender transformações de tokens anteriores à compilação propriamente dita.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.53 | PNG | O papel do pré-processador | Localizar o pré-processamento no processo de construção. |
| 15.54 | GIF | Inclusão de headers | Representar de forma simplificada a expansão de #include. |
| 15.55 | GIF | Expansão de macros simbólicas | Demonstrar substituição de identificadores definidos por #define. |
| 15.56 | GIF | Macros parametrizadas | Demonstrar substituição de parâmetros pelos argumentos. |
| 15.57 | PNG | Macros e precedência | Explicar necessidade de parênteses nas expansões. |
| 15.58 | GIF | Avaliação múltipla em macros | Mostrar riscos da repetição de argumentos com efeitos colaterais. |
| 15.59 | PNG | Macros versus funções | Comparar substituição de tokens e chamadas com parâmetros. |
| 15.60 | GIF | Compilação condicional | Demonstrar seleção de trechos com #if, #ifdef, #ifndef e #else. |
| 15.61 | GIF | Include guards | Demonstrar prevenção de inclusões repetidas de conteúdo. |
| 15.62 | PNG | Operadores # e ## | Explicar stringificação e concatenação de tokens. |
| 15.63 | PNG | Macros predefinidas e diretivas | Apresentar `__FILE__`, `__LINE__`, `__DATE__`, `__TIME__`, `__STDC__`, #undef e #error. |

**Marco — Exercício 07: Configuração e abstração.** Tornar o projeto configurável mediante macros, compilação condicional e include guards, distinguindo macros de funções e evitando problemas de precedência e avaliação múltipla.

### Pacote 08 — Biblioteca padrão e consolidação

Objetivo: integrar os fundamentos e estabelecer conexões com o restante do acervo.

| ID | Formato | Título | Objetivo da mídia |
| --- | --- | --- | --- |
| 15.64 | PNG | Biblioteca padrão ANSI C | Apresentar finalidade e organização dos headers padronizados. |
| 15.65 | PNG | Conhecendo uma interface de biblioteca | Interpretar protótipos, parâmetros, retornos e documentação. |
| 15.66 | PNG | Biblioteca padrão versus extensões | Distinguir ANSI C, POSIX e extensões de compiladores. |
| 15.67 | GIF | Construção de um programa integrado | Combinar constantes, funções, parâmetros e estado. |
| 15.68 | GIF | Organização do programa em módulos | Demonstrar separação entre interface pública e implementação privada. |
| 15.69 | PNG | Mapa conceitual de C | Consolidar os fundamentos e relacioná-los aos demais capítulos. |

**Marco — Exercício 08: Projeto integrado.** Consolidar biblioteca padrão, interpretação de interfaces, organização modular, encapsulamento de estado e conformidade ANSI C em um projeto completo.

## 4. Delimitação em relação ao acervo

| Conteúdo referenciado | Capítulo de aprofundamento |
| --- | --- |
| Representação binária e numérica | 02 — Sistemas de Numeração |
| Operadores bitwise | 03 — Operações Bitwise |
| Argumentos de main | 04 — Argumentos CommandLine |
| Estruturas de dados e aplicações de recursão | 05 — Estruturas de Dados |
| Biblioteca stdio.h | 06 — Arquivos e Entrada/Saída |
| Funções variádicas | 07 — Tracing e Execução |
| Ponteiros, arrays, strings e tipos compostos | 08 — Tipos e Memória C |
| Investigação de comportamento indefinido | 09 — Depuração C |
| Condicionais e estruturas de repetição | 10 — Estruturas de Controle |
| Serviços POSIX | 11 — Sistemas Operacionais |
| Compilação e ligação de módulos | 13 — Compilação e Makefile |
| Aplicações interativas | 14 — Terminal I/O |

A referência a outro capítulo não implica autorização para modificá-lo. Conferir possíveis duplicidades antes de produzir; não excluir itens ou mudar objetivos unilateralmente.

## 5. Orientação visual e técnica

- Usar o capítulo 14 como referência visual, mediante inspeção efetiva dos originais pertinentes.
- Preferir composição 16:9, painéis estáveis e regiões independentes recortáveis: código/terminal, código/modelo conceitual ou comparação de representações.
- PNG para conceitos estáticos; GIF quando a evolução temporal ou mudança de estado for parte do aprendizado.
- Garantir ANSI C nos exemplos executáveis, estilo de código estabelecido e correspondência entre código, estados e saída.
- Identificar modelos abstratos de memória e pilha; não apresentá-los como garantias de implementação da linguagem.
- Não representar comportamento indefinido como resultado garantido. Distinguir agrupamento de expressões de ordem de avaliação.
- Preservar elementos estacionários entre quadros e validar todos os quadros produzidos.
- Os detalhes gráficos e critérios operacionais pertencem ao contrato e à especificação, não a este roadmap.

## 6. Metodologia dos exercícios (fase posterior)

Os oito exercícios devem constituir etapas incrementais de um mesmo projeto. O projeto ainda não foi escolhido. Cada exercício terá adequações da etapa anterior, quando necessárias, seguidas de novos requisitos. Cada gabarito apresentará a solução pragmática ideal, presumindo as adequações realizadas, e critérios que distingam requisitos obrigatórios de liberdade criativa. Não exigir conceitos ainda não apresentados ou referenciados.

Planejamento total: 69 mídias, 8 exercícios e 8 gabaritos (85 materiais, sem contar catálogo). Nesta fase, produzir exclusivamente mídias; não gerar exercícios ou gabaritos.

## 7. Marcos de implantação e homologação

- [ ] Consolidar a especificação pedagógica das 69 mídias.
- [ ] Adequar AGENTS.md e avaliar representação arquitetural no README conforme os contratos vigentes.
- [ ] Produzir pacote 01 em uma única PR; homologar visual e conceitualmente os dez materiais.
- [ ] Refinar contrato/modelo/especificação conforme evidências do piloto.
- [ ] Produzir e homologar pacote 02.
- [ ] Produzir e homologar pacote 03.
- [ ] Produzir e homologar pacote 04.
- [ ] Produzir e homologar pacote 05.
- [ ] Produzir e homologar pacote 06.
- [ ] Produzir e homologar pacote 07.
- [ ] Produzir e homologar pacote 08.
- [ ] Definir projeto condutor e autorizar fase de exercícios separadamente.
- [ ] Realizar auditoria integrada e manutenção documental/semântica conforme autorização e contratos vigentes.

A quantidade e a divisão de mídias constituem a linha de base aprovada para planejamento, sujeita a revisão humana fundamentada. Não iniciar produção apenas com este roadmap: a especificação do pacote deve estar disponível. Não antecipar pacotes, não alterar capítulos anteriores e não realizar merge autônomo. A reconciliação documental segue AGENTS.md e os contratos vigentes; não confundir existência física com homologação pedagógica.
