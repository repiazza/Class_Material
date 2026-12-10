# Correção 9 — Tetris: adequações finais

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Ponto de partida: commit [`ad1ab0b5212eecacfb334e5a3f428180470550c7`](https://github.com/Daraki164/tetris/commit/ad1ab0b5212eecacfb334e5a3f428180470550c7).

Aplique as substituições integralmente, na ordem apresentada. Preserve as demais funções, a arquitetura, os controles e as funcionalidades já implementadas. Este documento contém somente adequações, não um novo exercício. O Makefile permanece integralmente como está, por decisão do projeto.

## A.1 — Corrigir a identificação e remoção de linhas

Em `src/board.c`, substitua integralmente `bIsLineFull()` e `iClearFullLines()`:

```c
int bIsLineFull(const STRUCT_BOARD *pstBoard, int iRow)
{
  int iCol;

  if(pstBoard == NULL) return 0;
  if(iRow < 0 || iRow >= BOARD_HEIGHT) return 0;

  for(iCol = 0; iCol < BOARD_WIDTH; iCol++)
    if(!pstBoard->aiMatrix[iRow][iCol]) return 0;

  return 1;
}

int iClearFullLines(PSTRUCT_BOARD pstBoard)
{
  int iRow, iCol, iiRow;
  int iLines = 0;

  if(pstBoard == NULL) return -1;

  iRow = BOARD_HEIGHT - 1;
  while(iRow >= 0) {
    if(!bIsLineFull(pstBoard, iRow)) {
      iRow--;
      continue;
    }

    for(iiRow = iRow; iiRow > 0; iiRow--)
      for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
        pstBoard->aiMatrix[iiRow][iCol] =
          pstBoard->aiMatrix[iiRow - 1][iCol];
        pstBoard->aiColor[iiRow][iCol] =
          pstBoard->aiColor[iiRow - 1][iCol];
      }

    for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
      pstBoard->aiMatrix[0][iCol] = 0;
      pstBoard->aiColor[0][iCol] = NO_COLOR;
    }
    iLines++;
  }
  return iLines;
}
```

Os índices válidos são 0 a 19. Após remover uma linha, examine novamente o mesmo índice: outra linha completa pode ter sido deslocada para ele. A linha zero deve ser processada e limpa. As duas matrizes devem permanecer sincronizadas.

## A.2 — Consolidar os contratos dos módulos

Em `src/board.c`, substitua `bInitBoard()` integralmente:

```c
int iInitBoard(PSTRUCT_BOARD pstBoard)
{
  int iRow, iCol;

  if(pstBoard == NULL) return 1;
  pstBoard->pstRect = pstGetRect(PANEL_BOARD);
  if(pstBoard->pstRect == NULL) return 1;

  for(iRow = 0; iRow < BOARD_HEIGHT; iRow++)
    for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
      pstBoard->aiMatrix[iRow][iCol] = 0;
      pstBoard->aiColor[iRow][iCol] = NO_COLOR;
    }
  return 0;
}
```

Em `include/board.h`, substitua `int bInitBoard(PSTRUCT_BOARD pstBoard);` por:

```c
int iInitBoard(PSTRUCT_BOARD pstBoard);
```

Remova a definição de `bCanPlacePiece()` de `src/tetris.c` e acrescente em `src/board.c`:

```c
int bCanPlacePiece(const STRUCT_BOARD *pstBoard,
                   const STRUCT_PIECE *pstPiece)
{
  int iCol, iRow, iX, iY;

  if(pstPiece == NULL || pstBoard == NULL) return 0;
  if(!bIsPieceOnBoard(pstPiece)) return 0;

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

A declaração já existe em `board.h`; não a duplique. Remova integralmente a definição de `iInitNext()` de `src/tetris.c` e a declaração `int iInitNext(PSTRUCT_PIECE pstPiece, int iType, int iX, int iY);` de `include/tetris.h` (independentemente dos espaços de alinhamento).

Em `src/terminal_utils.c` e `include/terminal_utils.h`, garanta a assinatura `int iReadKey(void)` (com ponto e vírgula no header). Preserve o corpo existente.

## A.3 — Corrigir pontuação, nível e velocidade

Em `src/tetris.c`, substitua integralmente `iApplyClearedLines()` e acrescente imediatamente antes dela o auxiliar abaixo:

```c
static unsigned long ulGravityForLevel(unsigned long ulLevel)
{
  if(ulLevel <= 1UL) return 500UL;
  if(ulLevel >= 9UL) return 100UL;
  return 500UL - (ulLevel - 1UL) * 50UL;
}

int iApplyClearedLines(PSTRUCT_GAME pstGame, int iLines)
{
  static const unsigned long aulPoints[] = {
    0UL, 100UL, 300UL, 500UL, 800UL
  };

  if(pstGame == NULL || iLines < 0 || iLines > 4) return -1;
  if(iLines == 0) return 0;

  pstGame->ulScore += aulPoints[iLines] * pstGame->ulLevel;
  pstGame->ulLines += (unsigned long)iLines;
  pstGame->ulLevel = 1UL + pstGame->ulLines / 10UL;
  pstGame->ulGravityInterval = ulGravityForLevel(pstGame->ulLevel);
  return 0;
}
```

A pontuação utiliza o nível anterior. A velocidade nunca fica abaixo de 100 ms. A atualização lógica não desenha painéis; isso será feito pela operação de descida.

Substitua `bInitScore()` por:

```c
int iInitScore(PSTRUCT_GAME pstGame)
{
  if(pstGame == NULL) return -1;
  pstGame->ulScore = 0UL;
  pstGame->ulLines = 0UL;
  pstGame->ulLevel = 1UL;
  pstGame->ulGravityInterval = ulGravityForLevel(pstGame->ulLevel);
  return 0;
}
```

Em `include/tetris.h`, substitua `int bInitScore(PSTRUCT_GAME pstGame);` por `int iInitScore(PSTRUCT_GAME pstGame);`. O relógio será inicializado somente após o desenho inicial.

## A.4 — Corrigir o painel SCORE

Em `src/tetris.c`, substitua `iDrawScore()` pelas duas funções abaixo, na mesma posição:

```c
static int iDrawScoreValue(const char *pszLabel,
                           unsigned long ulValue, int iLine)
{
  const STRUCT_RECT *pstRect = pstGetRect(PANEL_SCORE);
  char szText[128];
  int iLen, iWidth;

  if(pstRect == NULL) return -1;
  iWidth = pstRect->iWidth - 2;
  iLen = snprintf(szText, sizeof(szText), "%s: %07lu",
                  pszLabel, ulValue);
  if(iLen < 0) return -1;
  if((size_t)iLen >= sizeof(szText) || iLen > iWidth) {
    iLen = snprintf(szText, sizeof(szText), "%s: LIMITE", pszLabel);
    if(iLen < 0 || (size_t)iLen >= sizeof(szText) || iLen > iWidth)
      return -1;
  }
  return iDrawLine(PANEL_SCORE, szText, iLine) ? -1 : 0;
}

int iDrawScore(const STRUCT_GAME *pstGame)
{
  if(pstGame == NULL) return -1;
  if(iDrawScoreValue("SCORE", pstGame->ulScore, 1)) return -1;
  if(iDrawScoreValue("LINES", pstGame->ulLines, 2)) return -1;
  if(iDrawScoreValue("LEVEL", pstGame->ulLevel, 3)) return -1;
  if(iDrawScoreValue("SPEED", pstGame->ulGravityInterval, 4)) return -1;
  return fflush(stdout) == EOF ? -1 : 0;
}
```

Preserve a quarta linha SPEED, acrescentada pelo aluno. Em `vDrawInterface()`, acrescente `vDrawBox(PANEL_SCORE);` imediatamente após `vDrawBox(NEXT);`. A moldura será desenhada apenas na inicialização; as atualizações escrevem somente os valores.

## A.5 — Integrar consolidação, remoção e promoção

Em `src/tetris.c`, substitua integralmente `iStepDown()`:

```c
int iStepDown(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stWorkPiece;
  int iLines;

  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  stWorkPiece = pstGame->stPiece;

  if(bMovePiece(&pstGame->stBoard, &pstGame->stPiece, 0, 1)) {
    vErasePiece(&pstGame->stBoard, &stWorkPiece);
    vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
    return 0;
  }

  vLockPiece(&pstGame->stBoard, &pstGame->stPiece);
  iLines = iClearFullLines(&pstGame->stBoard);
  if(iApplyClearedLines(pstGame, iLines) != 0) return -1;

  if(iLines > 0) {
    vDrawBoard(&pstGame->stBoard);
    if(iDrawScore(pstGame) != 0) return -1;
  }
  return iPromoteNext(pstGame);
}
```

A remoção ocorre antes da promoção. Uma falha de remoção, contagem ou desenho deve impedir a continuação normal. Preserve `iPromoteNext()` como está.

## A.6 — Corrigir a pausa e a gravidade

Em `src/tetris.c`, substitua `iHandleGravity()`:

```c
int iHandleGravity(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;

  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(pstGame->bPaused) return 0;
  if(iGetTimeMs(&ulNow) != 0) return -1;
  if(ulNow - pstGame->ulLastGravity < pstGame->ulGravityInterval)
    return 0;

  pstGame->ulLastGravity = ulNow;
  return iStepDown(pstGame);
}
```

Substitua `iInitGravity()`:

```c
int iInitGravity(PSTRUCT_GAME pstGame)
{
  if(pstGame == NULL) return -1;
  if(iGetTimeMs(&pstGame->ulLastGravity) != 0) return -1;
  return 0;
}
```

O intervalo é definido pela inicialização da pontuação e pela progressão. Reiniciar o relógio não deve restaurar a velocidade inicial.

## A.7 — Corrigir a queda instantânea e os retornos do teclado

Em `src/tetris.c`, substitua `iHardDrop()`:

```c
int iHardDrop(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stWorkPiece;

  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(pstGame->bPaused) return 0;

  stWorkPiece = pstGame->stPiece;
  while(bMovePiece(&pstGame->stBoard, &stWorkPiece, 0, 1))
    ;

  vErasePiece(&pstGame->stBoard, &pstGame->stPiece);
  pstGame->stPiece = stWorkPiece;
  vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
  return iStepDown(pstGame);
}
```

A peça deve aparecer na posição final antes da consolidação, inclusive quando nenhuma linha for removida. Não reconstrua o BOARD após a promoção: isso apagaria a nova peça ativa.

Substitua integralmente `iHandleInput()`:

```c
int iHandleInput(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious;
  PSTRUCT_BOARD pstBoard;
  PSTRUCT_PIECE pstPiece;
  int iKey, iStep, bChanged = 0;

  if(pstGame == NULL) return -2;
  pstBoard = &pstGame->stBoard;
  pstPiece = &pstGame->stPiece;
  iKey = iReadKey();
  if(iKey == -1) return 0;
  if(iKey == -2) return -2;

  iKey = toupper((unsigned char)iKey);
  if(iKey == KEY_QUIT) return -1;

  if(iKey == KEY_PAUSE) {
    if(pstGame->bPaused) {
      if(iInitGravity(pstGame) != 0) return -2;
      pstGame->bPaused = 0;
      if(iDrawCentered(PANEL_TITLE, "TETRIS", 1)) return -2;
    } else {
      pstGame->bPaused = 1;
      if(iDrawCentered(PANEL_TITLE, "TETRIS - PAUSA", 1)) return -2;
    }
    return fflush(stdout) == EOF ? -2 : 0;
  }

  if(pstGame->bPaused) return 0;
  stPrevious = *pstPiece;

  switch(iKey) {
    case KEY_LEFT:
      bChanged = bMovePiece(pstBoard, pstPiece, -1, 0);
      break;
    case KEY_RIGHT:
      bChanged = bMovePiece(pstBoard, pstPiece, 1, 0);
      break;
    case KEY_ROTATE:
      bChanged = bRotatePiece(pstBoard, pstPiece);
      break;
    case KEY_DOWN:
      iStep = iStepDown(pstGame);
      return iStep < 0 ? -2 : 0;
    case KEY_DROP:
      iStep = iHardDrop(pstGame);
      return iStep < 0 ? -2 : 0;
    default:
      break;
  }

  if(bChanged) {
    vErasePiece(pstBoard, &stPrevious);
    vDrawPiece(pstBoard, pstPiece);
  }
  return 0;
}
```

Q permanece disponível durante a pausa. A retomada concede um intervalo completo. Os retornos da descida e da queda instantânea são convertidos para o contrato do teclado; Game Over permanece sinalizado em `bGameOver`.

## A.8 — Consolidar inicialização e Game Over

Substitua integralmente `src/main.c`:

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

#include <terminal_utils.h>
#include <tetris.h>
#include <board.h>

int main(void)
{
  STRUCT_GAME stGame = {0};
  STRUCT_TERMIOS stOriginal;
  int iInput, iGravity, iResult = 1;
  int bKeyboardActive = 0;

  srand((unsigned int)time(NULL));
  vShowCursor(0);
  vClearScreen();

  if(iCreateInterface()) goto cleanup;
  if(iInitScore(&stGame)) goto cleanup;
  if(iInitBoard(&stGame.stBoard)) goto cleanup;
  if(iGeneratePiece(&stGame.stPiece, 0, 0)) goto cleanup;
  vPositionSpawn(&stGame.stPiece);
  if(!bCanPlacePiece(&stGame.stBoard, &stGame.stPiece)) goto cleanup;
  if(iGeneratePiece(&stGame.stNext, 0, 0)) goto cleanup;
  if(iInitKeyboard(&stOriginal)) goto cleanup;
  bKeyboardActive = 1;

  vDrawInterface();
  vDrawBoard(&stGame.stBoard);
  vDrawPiece(&stGame.stBoard, &stGame.stPiece);
  vDrawNext(&stGame.stNext);
  if(iDrawScore(&stGame)) goto cleanup;
  if(iInitGravity(&stGame) != 0) goto cleanup;

  while(!stGame.bGameOver) {
    iInput = iHandleInput(&stGame);
    if(iInput == -1) break;
    if(iInput == -2) goto cleanup;
    if(stGame.bGameOver) break;

    iGravity = iHandleGravity(&stGame);
    if(iGravity < 0) goto cleanup;
    if(iGravity == 1) break;
    usleep(10000);
  }

  if(stGame.bGameOver) {
    if(iDrawCentered(PANEL_TITLE, "GAME OVER", 1)) goto cleanup;
    if(fflush(stdout) == EOF) goto cleanup;
  }
  iResult = 0;

cleanup:
  if(bKeyboardActive && iRestoreKeyboard(&stOriginal))
    iResult = 1;
  vGotoXY(1, 28);
  vShowCursor(1);
  if(iResult)
    fprintf(stderr, "Falha na sessao interativa.\n");
  fflush(stdout);
  vFreeRectList();
  return iResult;
}
```

O Game Over permanece no TITLE, preservando BOARD e pontuação. Q não apresenta Game Over. Falhas operacionais passam pelo caminho comum de limpeza.

## A.9 — Validação final das adequações

- [ ] `make` compila o projeto com o Makefile existente.
- [ ] `bIsLineFull()` rejeita índices -1 e 20; aceita índices 0 a 19 quando completos.
- [ ] Remover zero, uma, duas, três ou quatro linhas preserva as demais células e cores; testar linhas adjacentes, separadas e a linha zero.
- [ ] Com todas as linhas completas, a rotina isolada retorna 20 e deixa o BOARD vazio; na partida, contagens acima de quatro são rejeitadas pela pontuação.
- [ ] Com nove linhas e nível 1, remover duas acrescenta 300 pontos e produz onze linhas, nível 2 e intervalo 450 ms. Remover mais uma acrescenta 200 pontos.
- [ ] Níveis 9 e superiores mantêm 100 ms; contagens inválidas não modificam os contadores.
- [ ] SCORE, LINES, LEVEL e SPEED refletem o estado; valores grandes não invadem a moldura.
- [ ] P congela a partida; A/D/W/S/espaço não alteram o jogo durante a pausa; Q funciona; retomar concede um intervalo completo na velocidade atual.
- [ ] Espaço consolida exatamente uma peça, mesmo já apoiada; testar com e sem remoção de linhas. A peça consolidada e a nova ativa permanecem visíveis.
- [ ] NEXT é promovida somente após a remoção de linhas; nascimento bloqueado mantém o BOARD e apresenta GAME OVER no TITLE.
- [ ] Q e Game Over retornam zero; falhas de relógio, descida ou desenho tratadas retornam erro. Simule falhas temporariamente e compare `stty -g` antes e depois; o cursor deve reaparecer.
- [ ] Remova todas as preparações temporárias de teste antes do commit.

**Fim das adequações.** Não há novas funcionalidades a implementar. Preserve o Makefile e registre um commit após validar as correções.
