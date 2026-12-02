# Exercício 6 — Movimentação e rotação dos tetraminós

## Objetivo

Evoluir o Tetris desenvolvido no Exercício 5 para movimentar e rotacionar peças, atualizando somente as regiões necessárias do terminal. Nesta etapa, as ações serão executadas por uma sequência automatizada, sem interação pelo teclado, gravidade, colisões entre peças ou pontuação dinâmica.

O ponto de partida é o projeto [Daraki164/tetris](https://github.com/Daraki164/tetris/tree/d579ddee4fb3a77b80513e0edbd65bebc97d8935), commit `d579ddee`, analisado após o Exercício 5. Preserve a organização `src/`, `include/` e o Makefile.

---

# Parte A — Adequações obrigatórias antes do exercício

Esta parte não constitui o conteúdo novo do Exercício 6. Seu objetivo é estabilizar os contratos da implementação existente. Aplique as correções indicadas antes de prosseguir; não substitua os contratos por convenções alternativas nesta etapa.

## A.1 — Validação do tipo de peça

Em `src/tetris.c`, a função `iInitPiece()` contém:

```c
if(iType < 0 && iType > PIECE_COUNT - 1) return 1;
```

Nenhum inteiro pode satisfazer simultaneamente essas duas condições. Um tipo inválido poderá acessar memória fora das tabelas `gaiPieces` e `gaiColors`.

Substitua por:

```c
if(iType < 0 || iType >= PIECE_COUNT) return 1;
```

O operador `||` expressa que qualquer uma das duas condições invalida o índice. Preserve o teste de ponteiro nulo e o retorno zero em caso de sucesso.

## A.2 — Cópia da matriz

A chamada atual utiliza `sizeof(int) * pow(PIECE_SIZE, 2)`. Embora produza o tamanho esperado para a matriz atual, `pow()` trabalha com ponto flutuante e não é necessário para medir objetos em memória.

Substitua a implementação de `iInitPiece()` por:

```c
int iInitPiece(PSTRUCT_PIECE pstPiece, int iType, int iX, int iY)
{
  if(pstPiece == NULL) return 1;
  if(iType < 0 || iType >= PIECE_COUNT) return 1;

  memcpy(pstPiece->iMatrix, gaiPieces[iType],
         sizeof(pstPiece->iMatrix));
  pstPiece->iX = iX;
  pstPiece->iY = iY;
  pstPiece->iColor = gaiColors[iType];
  return 0;
}
```

`sizeof` mede o array incorporado à estrutura, e não um ponteiro. Remova `<math.h>` de `tetris.c` e a dependência de `-lm` do Makefile, caso nenhuma outra função a utilize.

## A.3 — Contrato de dimensões dos painéis

O Exercício 5 definiu dimensões externas para os retângulos. O projeto atual recebe dimensões internas em `iCreateRect()` e adiciona dois ao armazená-las. Essa alternativa é funcional para os painéis existentes, mas diverge do contrato estabelecido e deixa a validação de overflow incompleta.

Para manter a biblioteca consistente com o Exercício 5, restaure o contrato original: `iWidth` e `iHeight` incluem as bordas, tanto nos argumentos quanto na estrutura armazenada.

Em `iCreateRect()`, substitua a validação inicial e a atribuição das dimensões por:

```c
if(iType <= 0 || iX < 1 || iY < 1 ||
   iWidth < 3 || iHeight < 3 ||
   !bValidBG(iBGColor) || !bValidFG(iTColor)) return 1;

if(iWidth - 1 > INT_MAX - iX ||
   iHeight - 1 > INT_MAX - iY) return 1;
```

```c
pstNew->iWidth = iWidth;
pstNew->iHeight = iHeight;
```

Preserve a verificação de identificadores duplicados, a alocação e o encadeamento existentes. As funções `vDrawBox()`, `vFillRect()` e `iDrawText()` já interpretam as dimensões armazenadas como externas; não altere essa interpretação.

Adapte simultaneamente as chamadas em `iCreateInterface()` para preservar exatamente as dimensões físicas atuais:

| Painel | X | Y | Largura externa | Altura externa |
|---|---:|---:|---:|---:|
| TITLE | 2 | 2 | 42 | 3 |
| BOARD | 2 | 5 | 22 | 22 |
| NEXT | 25 | 5 | 20 | 8 |
| SCORE | 25 | 13 | 20 | 6 |
| CONTROLS | 25 | 19 | 20 | 8 |

Preserve as cores existentes. Para BOARD, prefira `BOARD_WIDTH * CELL_WIDTH + 2` e `BOARD_HEIGHT + 2` em vez de números fixos. O tabuleiro já tem o tamanho físico correto no projeto atual; não há necessidade de aumentá-lo.

## A.4 — Coordenadas lógicas e coordenadas do terminal

A origem lógica do jogo é `(0, 0)`. X representa coluna e Y representa linha. O terminal começa em `(1, 1)`, e cada célula lógica ocupa `CELL_WIDTH` caracteres horizontais.

O código atual rejeita coordenadas menores que 1 e acrescenta uma unidade à coluna em `vDrawPiece()`. Isso elimina células válidas na origem e desloca a peça horizontalmente.

A conversão deve acontecer uma única vez, em `vDrawCell()`:

```c
void vDrawCell(int iX, int iY, int iColor)
{
  PSTRUCT_RECT pstBoard;
  int iTerminalX, iTerminalY;

  if(iX < 0 || iX >= BOARD_WIDTH ||
     iY < 0 || iY >= BOARD_HEIGHT) return;

  pstBoard = pstGetRect(PANEL_BOARD);
  if(pstBoard == NULL) return;

  iTerminalX = pstBoard->iX + 1 + iX * CELL_WIDTH;
  iTerminalY = pstBoard->iY + 1 + iY;
  vFillArea(iTerminalX, iTerminalY, CELL_WIDTH, 1, iColor);
}
```

Em `vDrawPiece()`, utilize somente a posição da peça somada aos índices da matriz:

```c
void vDrawPiece(const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol;

  if(pstPiece == NULL) return;

  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol])
        vDrawCell(pstPiece->iX + iCol,
                  pstPiece->iY + iRow,
                  pstPiece->iColor);
}
```

Atualize também o protótipo no header. `const PSTRUCT_PIECE` qualifica o ponteiro, não a estrutura apontada; `const STRUCT_PIECE *` expressa corretamente que o desenho não modifica a peça.

Com BOARD em `(2,5)`, a célula `(0,0)` ocupa as colunas 3 e 4 da linha 6; `(9,19)` ocupa as colunas 21 e 22 da linha 25. As bordas permanecem nas colunas 2 e 23 e nas linhas 5 e 26.

O teste de limites em `vDrawCell()` protege a apresentação, mas não constitui um mecanismo de colisão. Neste exercício, a sequência de movimentos deverá utilizar posições válidas.

## A.5 — Painel NEXT

A implementação atual preenche parte das bordas, utiliza a cor da peça como fundo e avança apenas um caractere por coluna da matriz. Como cada célula ocupa dois caracteres, os blocos acabam sobrepostos.

Limpe o interior com `vFillRect()`, preserve a linha do título e desenhe a matriz em coordenadas relativas ao painel. A posição lógica da peça no BOARD não deve influenciar NEXT.

```c
void vDrawNext(const STRUCT_PIECE *pstPiece)
{
  PSTRUCT_RECT pstNext;
  int iRow, iCol, iX, iY;

  if(pstPiece == NULL) return;
  pstNext = pstGetRect(PANEL_NEXT);
  if(pstNext == NULL) return;
  if(pstNext->iWidth - 2 < PIECE_SIZE * CELL_WIDTH ||
     pstNext->iHeight - 2 < PIECE_SIZE + 1) return;

  vFillRect(PANEL_NEXT);
  if(iDrawLine(PANEL_NEXT, "NEXT", 1)) return;

  iX = pstNext->iX + 1 +
       (pstNext->iWidth - 2 - PIECE_SIZE * CELL_WIDTH) / 2;
  iY = pstNext->iY + 2;

  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol])
        vFillArea(iX + iCol * CELL_WIDTH, iY + iRow,
                  CELL_WIDTH, 1, pstPiece->iColor);
}
```

Atualize o protótipo em `tetris.h`. O painel possui seis linhas internas: uma para o título, quatro para a matriz e uma livre. O exemplo centraliza a região 4 × 4, não necessariamente os quatro blocos ocupados.

## A.6 — Identificadores e responsabilidades

O header possui `ENUM_PANEL` e macros `TITLE`, `BOARD`, `NEXT`, `SCORE`, `CONTROLS` com os mesmos valores. Mantenha somente `PANEL_TITLE`, `PANEL_BOARD`, `PANEL_NEXT`, `PANEL_SCORE` e `PANEL_CONTROLS`, substituindo as referências antigas.

A função `iDrawTextCentered()` foi declarada em `tetris.h`, mas implementada em `terminal_utils.c`, duplicando o trabalho de `iDrawCentered()`. Para o título de uma única linha interna, substitua sua chamada por `iDrawCentered(PANEL_TITLE, "TETRIS", 1)` e remova a função duplicada e seu protótipo.

Em `vDrawInterface()`, acrescente o desenho de BOARD, atualmente ausente. Para cada painel, desenhe a moldura e preencha seu interior antes de imprimir textos. Não preencha novamente o interior depois de escrever seus textos.

## A.7 — Inicialização e compilação

Remova as quebras de linha e o `vGotoXY(4, 6)` usados antes de `vDrawPiece()` no `main.c`: o desenho da peça já possui posicionamento próprio. Limpe a tela no início, esconda o cursor durante a demonstração e restaure atributos e cursor ao sair, inclusive em caminhos de erro. Posicione o cursor abaixo da interface antes de retornar ao shell. Libere a lista de retângulos em todos os caminhos de encerramento.

Utilize `void` nas declarações e definições de funções sem argumentos, por exemplo `int iCreateInterface(void)` e `void vDrawInterface(void)`.

No Makefile, retire `clean` das dependências de `all`. A compilação normal não deve apagar os objetos existentes; com `make -j`, a limpeza pode inclusive concorrer com a compilação. Garanta a criação dos diretórios antes de escrever objetos e binários. Uma forma é utilizar dependências de ordem (`|`):

```makefile
all: $(BIN_DIR)/main

$(BIN_DIR)/main: $(OBJS) | diretorio
	$(CC) $(CFLAGS) -o $@ $(OBJS)

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c | diretorio
	$(CC) $(CFLAGS) -I$(INC_DIR) -MMD -MP -c $< -o $@

-include $(OBJS:.o=.d)
```

Preserve as definições de diretórios, `diretorio`, `clean` e `.PHONY`. Para alternar entre debug e release com os mesmos objetos, execute `make clean` antes de recompilar com outras flags. Remova `*.md` do `.gitignore` se desejar versionar documentação; isso é uma recomendação, não requisito funcional.

## A.8 — Validação das adequações

Antes de implementar funcionalidades novas, verifique:

- [ ] Tipos `-1` e `PIECE_COUNT` são rejeitados; os sete tipos válidos são aceitos.
- [ ] Cada matriz inicial contém exatamente quatro valores 1.
- [ ] BOARD possui 20 caracteres internos de largura e 20 linhas internas.
- [ ] As células `(0,0)` e `(9,19)` são desenhadas sem sobrescrever bordas.
- [ ] Uma célula fora dos limites não produz desenho.
- [ ] NEXT mostra quatro blocos na cor correta; trocar a peça não deixa resíduos nem apaga o título.
- [ ] Todos os cinco painéis aparecem corretamente.
- [ ] O cursor e os atributos são restaurados ao encerrar.
- [ ] `make clean && make` compila; uma segunda execução de `make` não recompila objetos inalterados.

---

# FIM DAS ADEQUAÇÕES — INÍCIO DO EXERCÍCIO 6

A partir daqui, o aluno deverá desenvolver suas próprias implementações, respeitando os contratos e resultados esperados. As assinaturas sugeridas podem ser adaptadas quando a responsabilidade de cada operação for preservada.

---

# Parte B — Movimentação lógica

Crie uma operação que altere a posição da peça por deslocamentos relativos. Sugestão:

```c
void vMovePiece(PSTRUCT_PIECE pstPiece, int iDX, int iDY);
```

Um deslocamento `(1,0)` move uma célula à direita; `(-1,0)` move à esquerda; `(0,1)` move para baixo. A matriz e a cor devem permanecer inalteradas. A operação deve tratar ponteiro nulo e não imprimir nada no terminal.

Utilize posições previamente escolhidas para que todos os blocos permaneçam no tabuleiro. Não implemente ainda colisões, wall kicks ou gravidade.

# Parte C — Rotação dos tetraminós

A matriz de armazenamento continua sendo 4 × 4. Entretanto, a região efetivamente rotacionada depende do tipo da peça:

| Peça | Região de rotação | Centro (linha, coluna) |
|---|---|---|
| T, S, Z, J, L | 3 × 3 superior esquerda | (1, 1) |
| I | 4 × 4 | (1,5; 1,5) |
| O | Nenhuma transformação | Aparência e posição preservadas |

Esses são centros simplificados para o projeto, não uma implementação completa do sistema oficial de rotação do Tetris.

## C.1 — Identificação do tipo

Acrescente um campo `ENUM_PIECE eType` à estrutura `STRUCT_PIECE` e inicialize-o em `iInitPiece()` após validar `iType`. O tipo deve permanecer associado à peça durante toda a sua existência. Não deduza o tipo pela cor ou pela aparência atual da matriz.

## C.2 — Rotação horária

Implemente uma operação de rotação, por exemplo:

```c
void vRotatePiece(PSTRUCT_PIECE pstPiece);
```

Utilize a relação estudada no material 14.43:

```c
aiDest[iCol][iN - 1 - iRow] = aiOrig[iRow][iCol];
```

`iN` é o tamanho da região de rotação, não necessariamente `PIECE_SIZE`. Utilize uma matriz temporária 4 × 4 inicializada com zeros para evitar sobrescrever elementos ainda não lidos. Copie o resultado de volta para a estrutura somente após completar a transformação. Para O, mantenha a matriz inalterada.

Exemplo de referência para T (somente região 3 × 3):

```text
  0°       90°      180°     270°
0 1 0    0 1 0    0 0 0    0 1 0
1 1 1    0 1 1    1 1 1    1 1 0
0 0 0    0 1 0    0 1 0    0 1 0
```

A posição lógica, o tipo e a cor não devem mudar durante a rotação. A quarta linha e coluna das peças de região 3 × 3 devem permanecer vazias. Para I, utilize toda a matriz; para O, todas as rotações devem preservar a matriz original.

# Parte D — Atualização visual

Desenhar uma peça na nova posição não remove os caracteres já escritos no terminal. Implemente uma operação de apagamento, por exemplo:

```c
void vErasePiece(const STRUCT_PIECE *pstPiece);
```

Percorra as células ocupadas da matriz anterior e desenhe-as com a cor de fundo de BOARD, obtida pelo identificador do painel. Não altere a cor armazenada na peça. Não apague toda a tela nem as molduras.

A sequência esperada para cada transformação é:

```c
vErasePiece(&stPiece);
/* Movimentar ou rotacionar a peça. */
vDrawPiece(&stPiece);
fflush(stdout);
```

Também é aceitável preservar uma cópia do estado anterior e utilizá-la para o apagamento. O essencial é que as coordenadas e a matriz usadas para apagar correspondam ao desenho anterior, não ao novo estado.

Neste exercício o tabuleiro não possui blocos consolidados. Por isso, restaurar a cor de fundo é suficiente; quando houver outras peças no tabuleiro, esse contrato precisará considerar a matriz de ocupação.

# Parte E — Demonstração automatizada

Adapte `main.c` para apresentar a interface uma única vez, inicializar uma peça ativa e uma peça independente para NEXT, e executar uma sequência de ações com intervalo perceptível entre elas.

Sugestão de sequência com T iniciada em `(3,4)`:

| Etapa | Ação | Posição esperada | Orientação |
|---|---|---|---|
| 1 | Desenho inicial | (3,4) | 0° |
| 2 | Direita | (4,4) | 0° |
| 3 | Baixo | (4,5) | 0° |
| 4 | Rotação | (4,5) | 90° |
| 5 | Esquerda | (3,5) | 90° |
| 6 | Rotação | (3,5) | 180° |
| 7 | Rotação | (3,5) | 270° |
| 8 | Rotação | (3,5) | 0° |

Use, por exemplo, `sleep(1)` de `<unistd.h>` no Linux, após `fflush(stdout)`. O intervalo serve apenas para observar a demonstração, não representa gravidade nem um game loop definitivo.

Depois, apague T, inicialize I em uma posição central válida e demonstre quatro rotações. Repita com O, demonstrando que sua aparência não muda. Teste também S, Z, J e L, ainda que em uma sequência separada. Mantenha NEXT independente da peça ativa; demonstre pelo menos uma troca de sua representação.

# Parte F — Testes e entrega

Valide o comportamento lógico e visual separadamente. Para cada um dos sete tipos, guarde a matriz inicial, execute quatro rotações e compare o resultado com a original. Verifique também a quantidade de blocos após cada rotação, não apenas no final.

| Teste | Resultado esperado |
|---|---|
| Movimento direita e esquerda | Retorno à posição inicial; matriz intacta |
| Rotação de T | Quatro orientações conforme o exemplo |
| Rotação de I | Alternância horizontal/vertical, com posições coerentes na região 4 × 4 |
| Rotação de O | Matriz e posição invariáveis |
| Quatro rotações de qualquer peça | Matriz original, exatamente quatro blocos |
| Atualização visual | Nenhum resíduo da posição ou orientação anterior |
| Painéis | Molduras e textos preservados durante os movimentos |
| Encerramento | Recursos liberados e terminal restaurado |

Entregue os fontes e o Makefile atualizados no repositório. A demonstração deve ser executável sem intervenção do usuário. Não é necessário adicionar teclado, colisões, gravidade, remoção de linhas, pontuação dinâmica ou regras avançadas de rotação.

## Resultado esperado

Ao finalizar, o projeto deverá ser capaz de representar, mover, rotacionar, apagar e redesenhar qualquer tetraminó, mantendo a lógica independente das operações de terminal. Essa será a base para o Exercício 7, no qual as ações automatizadas passarão a ser acionadas pelo teclado.
