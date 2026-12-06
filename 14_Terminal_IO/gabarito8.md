# Gabarito 8 — Motor do jogo: colisões, consolidação e gravidade

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Referência: `exercicio8.md`, partes B a I, materiais 14.54 a 14.61. Este gabarito apresenta uma implementação possível do motor e critérios de avaliação. Os contratos e invariantes são obrigatórios; diferenças de organização interna que os preservem são aceitáveis. Os trechos abaixo compõem a evolução dos fontes existentes, não um projeto independente.

## B — Estado da partida e módulos

`piece.h` concentra `PIECE_SIZE`, `ENUM_PIECE`, `STRUCT_PIECE` e os quatro protótipos de extremos ocupados. `board.h` inclui `piece.h` e `terminal_utils.h`; `tetris.h` inclui `board.h`. Cada header possui seu próprio include guard. Não duplique tipos nem constantes.

### include/board.h

```c
#ifndef BOARD_H
#define BOARD_H

#include <piece.h>
#include <terminal_utils.h>

#define BOARD_WIDTH 10
#define BOARD_HEIGHT 20
#define CELL_WIDTH 2

typedef struct STRUCT_BOARD {
  int aiMatrix[BOARD_HEIGHT][BOARD_WIDTH];
  int aiColor[BOARD_HEIGHT][BOARD_WIDTH];
  PSTRUCT_RECT pstRect;
} STRUCT_BOARD, *PSTRUCT_BOARD;

int iInitBoard(PSTRUCT_BOARD pstBoard);
int bIsPieceOnBoard(const STRUCT_PIECE *pstPiece);
int bCanPlacePiece(const STRUCT_BOARD *pstBoard,
                   const STRUCT_PIECE *pstPiece);
void vDrawCell(const STRUCT_BOARD *pstBoard,
               int iX, int iY, int iColor);
void vDrawBoard(const STRUCT_BOARD *pstBoard);
void vLockPiece(PSTRUCT_BOARD pstBoard,
                const STRUCT_PIECE *pstPiece);
#endif
```

### include/tetris.h — estado e interfaces do motor

Preserve as declarações dos painéis, teclas, inicialização de peças e interface. As interfaces abaixo substituem as assinaturas correspondentes e acrescentam as novas operações.

```c
typedef struct STRUCT_GAME {
  STRUCT_BOARD stBoard;
  STRUCT_PIECE stPiece;
  STRUCT_PIECE stNext;
  unsigned long ulLastGravity;
  unsigned long ulGravityInterval;
  int bGameOver;
} STRUCT_GAME, *PSTRUCT_GAME;

void vDrawPiece(const STRUCT_BOARD *pstBoard,
                const STRUCT_PIECE *pstPiece);
void vErasePiece(const STRUCT_BOARD *pstBoard,
                 const STRUCT_PIECE *pstPiece);
int bMovePiece(const STRUCT_BOARD *pstBoard,
               PSTRUCT_PIECE pstPiece, int iDX, int iDY);
int bRotatePiece(const STRUCT_BOARD *pstBoard,
                 PSTRUCT_PIECE pstPiece);
int iGeneratePiece(PSTRUCT_PIECE pstPiece, int iX, int iY);
int iPromoteNext(PSTRUCT_GAME pstGame);
int iStepDown(PSTRUCT_GAME pstGame);
int iInitGravity(PSTRUCT_GAME pstGame);
int iHandleGravity(PSTRUCT_GAME pstGame);
int iHandleInput(PSTRUCT_GAME pstGame);
```

### src/board.c — inicialização

```c
#include <string.h>
#include <board.h>
#include <tetris.h> /* PANEL_BOARD */

int iInitBoard(PSTRUCT_BOARD pstBoard)
{
  if(pstBoard == NULL) return 1;
  memset(pstBoard, 0, sizeof(*pstBoard));
  pstBoard->pstRect = pstGetRect(PANEL_BOARD);
  return pstBoard->pstRect == NULL;
}
```

Acrescente `$(OBJ_DIR)/board.o` à lista `OBJS` do Makefile, mantendo as demais regras. O include de `tetris.h` em `board.c` fornece o identificador do painel, sem dependência circular entre headers. Outra solução aceitável é concentrar os identificadores de painéis em um header comum.

**Aceitável:** inicializar matrizes por laços ou `memset`; inicializar a partida por `STRUCT_GAME stGame = {0};`. **Erro:** usar matrizes não inicializadas, procurar o retângulo a cada célula, liberar individualmente `pstRect`, duplicar definições ou manter a peça ativa nas matrizes persistentes.

## C — Representação persistente

Em `board.c`:

```c
void vDrawCell(const STRUCT_BOARD *pstBoard,
               int iX, int iY, int iColor)
{
  int iTerminalX, iTerminalY;
  if(pstBoard == NULL || pstBoard->pstRect == NULL) return;
  if(iX < 0 || iX >= BOARD_WIDTH ||
     iY < 0 || iY >= BOARD_HEIGHT) return;
  iTerminalX = pstBoard->pstRect->iX + 1 + iX * CELL_WIDTH;
  iTerminalY = pstBoard->pstRect->iY + 1 + iY;
  vFillArea(iTerminalX, iTerminalY, CELL_WIDTH, 1, iColor);
}

void vDrawBoard(const STRUCT_BOARD *pstBoard)
{
  int iX, iY, iColor;
  if(pstBoard == NULL || pstBoard->pstRect == NULL) return;
  for(iY = 0; iY < BOARD_HEIGHT; iY++)
    for(iX = 0; iX < BOARD_WIDTH; iX++) {
      iColor = pstBoard->aiMatrix[iY][iX] ?
        pstBoard->aiColor[iY][iX] : pstBoard->pstRect->iBGColor;
      vDrawCell(pstBoard, iX, iY, iColor);
    }
}
```

Em `tetris.c` (preserve os includes existentes e acrescente `<stdlib.h>` e `<time.h>`):

```c
void vDrawPiece(const STRUCT_BOARD *pstBoard,
                const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol;
  if(pstBoard == NULL || pstPiece == NULL) return;
  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol])
        vDrawCell(pstBoard, pstPiece->iX + iCol,
                  pstPiece->iY + iRow, pstPiece->iColor);
  fflush(stdout);
}

void vErasePiece(const STRUCT_BOARD *pstBoard,
                 const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol, iX, iY, iColor;
  if(pstBoard == NULL || pstBoard->pstRect == NULL ||
     pstPiece == NULL) return;
  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++) {
      if(!pstPiece->iMatrix[iRow][iCol]) continue;
      iX = pstPiece->iX + iCol;
      iY = pstPiece->iY + iRow;
      if(iX < 0 || iX >= BOARD_WIDTH ||
         iY < 0 || iY >= BOARD_HEIGHT) continue;
      iColor = pstBoard->aiMatrix[iY][iX] ?
        pstBoard->aiColor[iY][iX] : pstBoard->pstRect->iBGColor;
      vDrawCell(pstBoard, iX, iY, iColor);
    }
}
```

A cor zero (`NO_COLOR`) representa ausência de bloco, não uma cor ANSI de fundo válida. O desenho usa a cor do retângulo para células livres. `vDrawBoard()` reconstrói somente a camada persistente; se houver peça ativa, o chamador deve desenhá-la depois.

**Aceitável:** compartilhar um auxiliar que restaura uma célula; agrupar células contíguas para reduzir impressões. **Erro:** apagar blocos persistidos, desenhar zeros da peça como blocos, trocar linha por coluna, alterar as matrizes durante o desenho ou redesenhar continuamente sem mudanças.

## D — Motor de colisões

Transfira a função de limites para `board.c`, preservando seu contrato para peças inicializadas. Uma implementação equivalente é:

```c
int bIsPieceOnBoard(const STRUCT_PIECE *pstPiece)
{
  if(pstPiece == NULL) return 0;
  return pstPiece->iX + iGetPieceMinX(pstPiece) >= 0 &&
         pstPiece->iX + iGetPieceMaxX(pstPiece) < BOARD_WIDTH &&
         pstPiece->iY + iGetPieceMinY(pstPiece) >= 0 &&
         pstPiece->iY + iGetPieceMaxY(pstPiece) < BOARD_HEIGHT;
}

int bCanPlacePiece(const STRUCT_BOARD *pstBoard,
                   const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol, iX, iY;
  if(pstBoard == NULL || !bIsPieceOnBoard(pstPiece)) return 0;
  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++) {
      if(!pstPiece->iMatrix[iRow][iCol]) continue;
      iX = pstPiece->iX + iCol;
      iY = pstPiece->iY + iRow;
      if(pstBoard->aiMatrix[iY][iX]) return 0;
    }
  return 1;
}
```

Em `tetris.c`:

```c
int bMovePiece(const STRUCT_BOARD *pstBoard,
               PSTRUCT_PIECE pstPiece, int iDX, int iDY)
{
  STRUCT_PIECE stWorkPiece;
  if(pstBoard == NULL || pstPiece == NULL) return 0;
  stWorkPiece = *pstPiece;
  stWorkPiece.iX += iDX;
  stWorkPiece.iY += iDY;
  if(!bCanPlacePiece(pstBoard, &stWorkPiece)) return 0;
  *pstPiece = stWorkPiece;
  return 1;
}

int bRotatePiece(const STRUCT_BOARD *pstBoard,
                 PSTRUCT_PIECE pstPiece)
{
  STRUCT_PIECE stWorkPiece;
  int iRow, iCol, iSize;
  int aiDest[PIECE_SIZE][PIECE_SIZE] = {{0}};
  if(pstBoard == NULL || pstPiece == NULL) return 0;
  iSize = pstPiece->iRotationSize;
  if(iSize < 2 || iSize > PIECE_SIZE) return 0;
  stWorkPiece = *pstPiece;
  for(iRow = 0; iRow < iSize; iRow++)
    for(iCol = 0; iCol < iSize; iCol++)
      aiDest[iCol][iSize - 1 - iRow] = pstPiece->iMatrix[iRow][iCol];
  memcpy(stWorkPiece.iMatrix, aiDest, sizeof(stWorkPiece.iMatrix));
  if(!bCanPlacePiece(pstBoard, &stWorkPiece)) return 0;
  *pstPiece = stWorkPiece;
  return 1;
}
```

Exemplo: T inicial `010/111/000` em (3,14), com bloco persistido em (4,16). A rotação horária `010/011/010` é rejeitada, pois ocupa (4,16). A peça original continua válida. Uma descida também seria rejeitada. Um movimento para a esquerda pode ser aceito se as demais células estiverem livres.

**Aceitável:** validar limites e ocupação em um único percurso, desde que os limites sejam verificados antes de cada acesso; copiar estruturas com `memcpy`; rejeitar antecipadamente ponteiros nulos. **Erro:** colisão baseada na caixa 4 × 4, acesso fora da matriz, modificar a peça original antes da validação sem restaurá-la integralmente, validar apenas deslocamentos e não rotações, consolidar dentro dessas funções ou introduzir wall kicks.

## E — Geração randômica

```c
int iGeneratePiece(PSTRUCT_PIECE pstPiece, int iX, int iY)
{
  return iInitPiece(pstPiece, rand() % PIECE_COUNT, iX, iY);
}

static void vPositionSpawn(PSTRUCT_PIECE pstPiece)
{
  pstPiece->iX = (BOARD_WIDTH - pstPiece->iRotationSize) / 2;
  pstPiece->iY = 0;
}
```

A semente é configurada uma vez no `main()`. A função auxiliar acima pertence a `tetris.c`. Como também será necessária na inicialização, exponha uma operação de inicialização de peças da partida:

```c
int iInitGamePieces(PSTRUCT_GAME pstGame)
{
  if(pstGame == NULL) return 1;
  if(iGeneratePiece(&pstGame->stPiece, 0, 0)) return 1;
  vPositionSpawn(&pstGame->stPiece);
  if(!bCanPlacePiece(&pstGame->stBoard, &pstGame->stPiece)) return 1;
  return iGeneratePiece(&pstGame->stNext, 0, 0);
}
```

Declare `int iInitGamePieces(PSTRUCT_GAME pstGame);` em `tetris.h`. Este auxiliar é uma escolha do gabarito, não um requisito adicional. O spawn centraliza a região lógica: X=3 para I e peças 3 × 3, X=4 para O. Y=0 é a origem da matriz, não necessariamente a primeira linha ocupada.

**Aceitável:** inicializar as duas peças diretamente no `main()`; usar semente fixa em testes. **Erro:** gerar a peça ativa novamente a cada consolidação, reinicializar a semente a cada chamada, excluir algum tipo, exigir que tipos consecutivos sejam diferentes ou utilizar coordenadas do painel NEXT como coordenadas de spawn.

## F — Consolidação, promoção e descida

### F.1 — board.c

```c
void vLockPiece(PSTRUCT_BOARD pstBoard,
                const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol, iX, iY;
  if(!bCanPlacePiece(pstBoard, pstPiece)) return;
  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++) {
      if(!pstPiece->iMatrix[iRow][iCol]) continue;
      iX = pstPiece->iX + iCol;
      iY = pstPiece->iY + iRow;
      pstBoard->aiMatrix[iY][iX] = 1;
      pstBoard->aiColor[iY][iX] = pstPiece->iColor;
    }
}
```

O contrato pressupõe uma peça válida. A validação defensiva evita gravação parcial ou sobrescrita em caso de uso indevido. Não há desenho: os quatro blocos já estão visíveis.

### F.2 — tetris.c

Declare `static int iGetTimeMs(unsigned long *pulTime);` antes das funções que utilizam o relógio.

```c
int iPromoteNext(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;
  if(pstGame == NULL) return -1;
  pstGame->stPiece = pstGame->stNext;
  vPositionSpawn(&pstGame->stPiece);
  if(!bCanPlacePiece(&pstGame->stBoard, &pstGame->stPiece)) {
    pstGame->bGameOver = 1;
    return 1;
  }
  if(iGeneratePiece(&pstGame->stNext, 0, 0)) return -1;
  vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
  vDrawNext(&pstGame->stNext);
  if(iGetTimeMs(&ulNow)) return -1;
  pstGame->ulLastGravity = ulNow;
  return 0;
}

int iStepDown(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious;
  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  stPrevious = pstGame->stPiece;
  if(bMovePiece(&pstGame->stBoard, &pstGame->stPiece, 0, 1)) {
    vErasePiece(&pstGame->stBoard, &stPrevious);
    vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
    return 0;
  }
  vLockPiece(&pstGame->stBoard, &pstGame->stPiece);
  return iPromoteNext(pstGame);
}
```

Retornos: 0 = continuar; 1 = fim normal por spawn bloqueado; -1 = erro operacional. A promoção inválida não é desenhada. O estado da peça ativa deixa de ser utilizável após Game Over; o loop termina imediatamente. Uma falha operacional também encerra a sessão, sem tentar continuar uma promoção incompleta.

**Aceitável:** preparar a próxima configuração em variável local antes de atribuí-la; redesenhar o BOARD pontualmente após consolidação, desde que não apague os blocos e desenhe a nova peça válida depois. **Erro:** persistir a candidata rejeitada, apagar a peça consolidada, substituir NEXT por um tipo diferente do que foi exibido, consolidar ao detectar mero contato, consolidar por A/D/W rejeitados, remover linhas ou confundir falha operacional com fim normal.

## G — Gravidade

Em `tetris.c`:

```c
static int iGetTimeMs(unsigned long *pulTime)
{
  struct timespec stTime;
  if(pulTime == NULL) return 1;
  if(clock_gettime(CLOCK_MONOTONIC, &stTime) == -1) return 1;
  *pulTime = (unsigned long)stTime.tv_sec * 1000UL +
             (unsigned long)stTime.tv_nsec / 1000000UL;
  return 0;
}

int iInitGravity(PSTRUCT_GAME pstGame)
{
  if(pstGame == NULL) return -1;
  pstGame->ulGravityInterval = 500UL;
  if(iGetTimeMs(&pstGame->ulLastGravity)) return -1;
  return 0;
}

int iHandleGravity(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;
  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(iGetTimeMs(&ulNow)) return -1;
  if(ulNow - pstGame->ulLastGravity < pstGame->ulGravityInterval)
    return 0;
  pstGame->ulLastGravity = ulNow;
  return iStepDown(pstGame);
}
```

A referência temporal é atualizada **antes** da tentativa automática. Se houver promoção, `iPromoteNext()` registra um instante novo, que não será sobrescrito. Uma descida manual aceita não reinicia o relógio. Uma promoção manual reinicia. A subtração unsigned funciona inclusive na passagem pelo limite do tipo, para intervalos inferiores ao período de wraparound.

Exemplo com referência inicial 1000 ms:

| Instante | Evento | Resultado |
|---|---|---|
| 1200 | W válido | Rotação; referência 1000 |
| 1499 | Gravidade consultada | Nenhuma descida |
| 1500 | Gravidade consultada | Uma tentativa; referência 1500 |
| 1700 | S aceito | Uma linha; referência 1500 |
| 1800 | S bloqueado | Consolidação e promoção; nova referência próxima de 1800 |
| 2000 | Gravidade consultada | Nenhuma descida da nova peça |
| 2300 ou depois | Intervalo completo | Uma tentativa automática |

**Aceitável:** auxiliar equivalente baseado em `CLOCK_MONOTONIC`, mantendo os contratos e a unidade; registrar um instante posterior à descida aceita. **Erro:** contar iterações, usar horário civil sujeito a ajustes, bloquear o teclado por 500 ms, executar várias descidas acumuladas, reiniciar o relógio a cada tecla ou sobrescrever a referência da promoção com um instante antigo.

## H — Integração

### tetris.c — entrada

```c
int iHandleInput(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious;
  int iKey, iResult, bChanged = 0;
  if(pstGame == NULL) return -2;
  iKey = iReadKey();
  if(iKey == -1) return 0;
  if(iKey == -2) return -2;
  stPrevious = pstGame->stPiece;
  switch(toupper(iKey)) {
    case KEY_LEFT:
      bChanged = bMovePiece(&pstGame->stBoard, &pstGame->stPiece, -1, 0);
      break;
    case KEY_RIGHT:
      bChanged = bMovePiece(&pstGame->stBoard, &pstGame->stPiece, 1, 0);
      break;
    case KEY_ROTATE:
      bChanged = bRotatePiece(&pstGame->stBoard, &pstGame->stPiece);
      break;
    case KEY_DOWN:
      iResult = iStepDown(pstGame);
      return iResult < 0 ? -2 : 0;
    case KEY_QUIT:
      return -1;
    default:
      break;
  }
  if(bChanged) {
    vErasePiece(&pstGame->stBoard, &stPrevious);
    vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
  }
  return 0;
}
```

S retorna diretamente após `iStepDown()`, evitando uma segunda atualização visual que poderia apagar a peça consolidada. A/D/W compartilham a atualização localizada.

### src/main.c — implementação de referência

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#include <terminal_utils.h>
#include <tetris.h>

int main(void)
{
  STRUCT_TERMIOS stOriginal;
  STRUCT_GAME stGame = {0};
  int iInput, iGravity, iResult = 1;
  int bKeyboardActive = 0;

  srand((unsigned int)time(NULL));
  vShowCursor(0);
  vClearScreen();
  if(iCreateInterface()) goto cleanup;
  if(iInitBoard(&stGame.stBoard)) goto cleanup;
  if(iInitGamePieces(&stGame)) goto cleanup;
  if(iInitKeyboard(&stOriginal)) goto cleanup;
  bKeyboardActive = 1;

  vDrawInterface();
  vDrawBoard(&stGame.stBoard);
  vDrawPiece(&stGame.stBoard, &stGame.stPiece);
  vDrawNext(&stGame.stNext);
  fflush(stdout);
  if(iInitGravity(&stGame)) goto cleanup;

  while(!stGame.bGameOver) {
    iInput = iHandleInput(&stGame);
    if(iInput == -2) goto cleanup;
    if(iInput == -1 || stGame.bGameOver) break;
    iGravity = iHandleGravity(&stGame);
    if(iGravity < 0) goto cleanup;
    if(iGravity == 1 || stGame.bGameOver) break;
    usleep(10000);
  }
  iResult = 0;

cleanup:
  if(bKeyboardActive && iRestoreKeyboard(&stOriginal))
    iResult = 1;
  vGotoXY(1, 28);
  vShowCursor(1);
  fflush(stdout);
  vFreeRectList();
  if(iResult)
    fprintf(stderr, "Falha na sessao interativa.\n");
  else if(stGame.bGameOver)
    printf("Game Over.\n");
  return iResult;
}
```

**Aceitável:** outro fluxo de limpeza equivalente; auxiliares de inicialização ou atualização visual; pequena espera equivalente. **Erro:** executar gravidade depois de Q ou Game Over, ignorar erros de relógio/entrada, deixar terminal alterado em caminhos tratados, limpar a tela durante o loop ou transferir a propriedade dos retângulos para o BOARD.

## I — Validação e critérios de avaliação

Use uma semente fixa ou peças determinadas para os testes, sem deixar essas condições na versão entregue. Os cenários abaixo são critérios de execução, não resultados de testes já realizados.

| Cenário | Resultado obrigatório |
|---|---|
| Inicialização | 200 células livres, cores NO_COLOR; peça ativa e NEXT válidas |
| Sete tipos, quatro rotações livres | Quatro células por peça; matriz original após quatro rotações |
| I vertical com margem vazia fora do BOARD | Aceitar se as quatro células ocupadas estiverem dentro |
| T em (3,14), bloco em (4,16) | Rotação horária rejeitada; peça e BOARD intactos |
| T em (3,14), bloco em (3,14) | Aceitar a configuração inicial: a célula local (0,0) é vazia |
| O em (4,18), BOARD vazio | Descida rejeitada; persistir (4,18), (5,18), (4,19), (5,19) com a cor de O |
| O apoiada, A/D válidos antes da descida | Continua ativa; nenhuma persistência antecipada |
| A/D/W rejeitados | Nenhuma consolidação nem alteração visual |
| NEXT conhecida, por exemplo J | Após lock, J ativa com atributos preservados e spawn centralizado; nova NEXT |
| Spawn ocupado | Game Over, sem desenho inválido nem sobrescrita |
| Linha inferior preenchida | Linha permanece completa |
| Sem teclado | Gravidade tenta descer aproximadamente a cada 500 ms |
| Promoção por S imediatamente antes da gravidade | Nova peça não cai imediatamente; intervalo completo |
| Q, Game Over, falhas controladas | Limpeza, cursor visível, `stty -g` preservado; retorno zero apenas no fim normal |

Para o teste de margem da I, sua orientação vertical após uma rotação horária ocupa a coluna local 2; origem X=-2 é válida se Y e as quatro células estiverem livres. X=-3 é inválida. Para testar spawn bloqueado, prepare um bloco exatamente em uma célula ocupada da próxima peça na posição inicial, não apenas dentro da caixa de rotação.

### Classificação das diferenças

- **Indispensável:** contratos de retorno, autoridade do BOARD, validação antes de efetivar, persistência de quatro células, promoção fiel, temporização independente, encerramento correto.
- **Implementação alternativa válida:** laços diferentes, auxiliares privados, atribuição ou cópia de estruturas, agrupamento de desenho, organização interna equivalente aos módulos solicitados. Não penalize diferenças meramente estilísticas.
- **Melhoria não obrigatória:** testes automatizados, redução de chamadas de desenho, mensagens de erro mais específicas, instrumentação temporária do relógio.
- **Erro funcional:** perda de blocos, colisões falsas ou não detectadas, acesso inválido à memória, alteração após rejeição, consolidação antecipada, promoção incorreta, gravidade dependente do teclado ou falha de restauração em caminhos tratados.
- **Fora do escopo:** remoção de linhas, score, níveis, pausa, queda instantânea, SRS, 7-bag, lock delay adicional e otimização do Makefile. Não exigir esses recursos para aprovação.

### Orientação para a correção

Avalie primeiro a lógica sem depender da aparência do terminal. Compare matrizes antes e depois de operações aceitas e rejeitadas; depois verifique a representação visual e, por último, o comportamento temporal e a limpeza. Uma interface visualmente convincente não comprova que o estado persistente esteja correto. A entrega deve conter os fontes organizados, o novo objeto no Makefile e o commit solicitado.

**Resultado esperado:** motor jogável, com peças controláveis entre atuações da gravidade, blocos persistentes, renovação por NEXT e encerramento seguro. O próximo exercício evoluirá esse motor sem precisar substituir sua arquitetura.
