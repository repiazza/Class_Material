# Gabarito 9 — Tetris: regras finais e integração

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Referência: `exercicio9_revisado.md`, partes B a J. Assume-se integralmente aplicada e validada a Parte A sobre o checkpoint `4d607f6`. Os trechos compõem a evolução dessa base, não um projeto independente. Os contratos e invariantes são obrigatórios; soluções equivalentes são aceitáveis.

## B — Identificação e remoção de linhas

### include/board.h

```c
int bIsLineFull(const STRUCT_BOARD *pstBoard, int iRow);
int iClearFullLines(PSTRUCT_BOARD pstBoard);
```

### src/board.c

```c
int bIsLineFull(const STRUCT_BOARD *pstBoard, int iRow)
{
  int iCol;
  if(pstBoard == NULL || iRow < 0 || iRow >= BOARD_HEIGHT)
    return 0;
  for(iCol = 0; iCol < BOARD_WIDTH; iCol++)
    if(!pstBoard->aiMatrix[iRow][iCol]) return 0;
  return 1;
}

int iClearFullLines(PSTRUCT_BOARD pstBoard)
{
  int iRow, iSrc, iCol, iCount = 0;
  if(pstBoard == NULL) return -1;
  iRow = BOARD_HEIGHT - 1;
  while(iRow >= 0) {
    if(!bIsLineFull(pstBoard, iRow)) {
      iRow--;
      continue;
    }
    for(iSrc = iRow; iSrc > 0; iSrc--)
      for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
        pstBoard->aiMatrix[iSrc][iCol] =
          pstBoard->aiMatrix[iSrc - 1][iCol];
        pstBoard->aiColor[iSrc][iCol] =
          pstBoard->aiColor[iSrc - 1][iCol];
      }
    for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
      pstBoard->aiMatrix[0][iCol] = 0;
      pstBoard->aiColor[0][iCol] = NO_COLOR;
    }
    iCount++;
  }
  return iCount;
}
```

**Obrigatório:** preservar a ordem e as cores das linhas sobreviventes, limpar o topo, retornar a contagem correta (inclusive até BOARD_HEIGHT em testes isolados), não desenhar nem alterar peças. **Aceitável:** compactação com dois índices, cópia de linhas com `memcpy` ou `memmove` respeitando sobreposição, outro percurso equivalente. **Erro:** saltar linhas adjacentes, deslocar apenas ocupação, acessar índice negativo ou remover linhas parcialmente preenchidas.

## C — Pontuação e progressão

### include/tetris.h

Acrescente a `STRUCT_GAME`:

```c
unsigned long ulScore;
unsigned long ulLines;
unsigned long ulLevel;
```

Declare:

```c
int iApplyClearedLines(PSTRUCT_GAME pstGame, int iLines);
```

### src/tetris.c

A implementação já integra o cálculo de velocidade da Parte D; coloque o auxiliar antes de `iApplyClearedLines()`.

```c
static unsigned long ulGravityForLevel(unsigned long ulLevel)
{
  if(ulLevel <= 1UL) return 500UL;
  if(ulLevel >= 9UL) return 100UL;
  return 500UL - (ulLevel - 1UL) * 50UL;
}

int iApplyClearedLines(PSTRUCT_GAME pstGame, int iLines)
{
  static const unsigned long gaulPoints[] = {
    0UL, 100UL, 300UL, 500UL, 800UL
  };
  unsigned long ulPreviousLevel;
  if(pstGame == NULL || iLines < 0 || iLines > 4) return -1;
  if(iLines == 0) return 0;
  ulPreviousLevel = pstGame->ulLevel;
  pstGame->ulScore += gaulPoints[iLines] * ulPreviousLevel;
  pstGame->ulLines += (unsigned long)iLines;
  pstGame->ulLevel = 1UL + pstGame->ulLines / 10UL;
  if(pstGame->ulLevel != ulPreviousLevel)
    pstGame->ulGravityInterval = ulGravityForLevel(pstGame->ulLevel);
  return 0;
}
```

O estado inicial usa nível 1 e contadores zerados. Exemplo: nove linhas, nível 1, duas linhas eliminadas: +300 pontos, onze linhas, nível 2. A próxima eliminação de uma linha vale 200 pontos.

**Obrigatório:** pontuar uma vez por consolidação, usar o nível anterior, rejeitar contagens fora de 0–4 antes de acessar a tabela, manter estado intacto para zero. **Aceitável:** `switch`, tabela ou expressão equivalente; auxiliar privado para progressão. **Erro:** pontuar cada linha separadamente, usar o nível novo, pontuar descidas ou rotações.

## D — Velocidade progressiva

O auxiliar `ulGravityForLevel()` da Parte C implementa a regra completa. Preserve `iInitGravity()` para inicialização e `iPromoteNext()` para reiniciar a referência temporal. Não reinicialize o relógio ao atualizar o nível.

| Nível | Intervalo |
|---|---:|
| 1 | 500 ms |
| 2 | 450 ms |
| 8 | 150 ms |
| 9 ou superior | 100 ms |

**Obrigatório:** saturar antes da subtração unsigned, manter a consulta de entrada independente, preservar o intervalo novo após promoção. **Aceitável:** tabela de intervalos ou cálculo limitado equivalente. **Erro:** reduzir `usleep(10000)`, chamar `iInitGravity()` a cada nível ou permitir intervalo inferior a 100 ms.

## E — Atualização dos painéis

### include/tetris.h

```c
int iDrawScore(const STRUCT_GAME *pstGame);
```

### src/tetris.c

```c
static int iDrawScoreField(const char *pszLabel,
                           unsigned long ulValue, int iLine)
{
  char szText[64];
  int iLen, iWidth;
  PSTRUCT_RECT pstRect = pstGetRect(PANEL_SCORE);
  if(pstRect == NULL) return -1;
  iWidth = pstRect->iWidth - 2;
  if(iWidth <= 0) return -1;
  iLen = snprintf(szText, sizeof(szText), "%s: %lu",
                  pszLabel, ulValue);
  if(iLen < 0) return -1;
  if(iLen >= (int)sizeof(szText) || iLen > iWidth) {
    iLen = snprintf(szText, sizeof(szText), "%s: LIM", pszLabel);
    if(iLen < 0 || iLen >= (int)sizeof(szText) || iLen > iWidth)
      return -1;
  }
  return iDrawLine(PANEL_SCORE, szText, iLine) ? -1 : 0;
}

int iDrawScore(const STRUCT_GAME *pstGame)
{
  if(pstGame == NULL) return -1;
  if(iDrawScoreField("SCORE", pstGame->ulScore, 1)) return -1;
  if(iDrawScoreField("LINES", pstGame->ulLines, 2)) return -1;
  if(iDrawScoreField("LEVEL", pstGame->ulLevel, 3)) return -1;
  return fflush(stdout) == EOF ? -1 : 0;
}
```

Em `vDrawInterface()`, o painel SCORE fica somente com `vDrawBox(SCORE);`. A inicialização e a consolidação chamam `iDrawScore()` conforme a Parte H. A função `iDrawLine()` da base deve limpar a linha interna antes de imprimir; se uma implementação equivalente não o fizer, limpe apenas essa linha para evitar caracteres residuais.

**Obrigatório:** valores reais, `%lu`, limite interno, indicação de limite sem sobrescrever moldura, propagação de falhas e atualização pontual. **Aceitável:** zeros à esquerda, rótulo curto de limite, atualizar somente campos alterados. **Erro:** texto fixo, truncamento silencioso que altera o valor exibido, redesenho contínuo ou limpeza integral da tela.

## F — Pausa

### include/tetris.h

Acrescente `int bPaused;` a `STRUCT_GAME` e:

```c
#define KEY_PAUSE 'P'
#define KEY_DROP  ' '
```

### src/tetris.c

```c
static int iTogglePause(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;
  if(pstGame->bPaused) {
    if(iGetTimeMs(&ulNow)) return -1;
    pstGame->ulLastGravity = ulNow;
    pstGame->bPaused = 0;
  } else {
    pstGame->bPaused = 1;
  }
  if(iDrawCentered(PANEL_TITLE,
      pstGame->bPaused ? "TETRIS - PAUSA" : "TETRIS", 1))
    return -1;
  return fflush(stdout) == EOF ? -1 : 0;
}

int iHandleGravity(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;
  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(pstGame->bPaused) return 0;
  if(iGetTimeMs(&ulNow)) return -1;
  if(ulNow - pstGame->ulLastGravity < pstGame->ulGravityInterval)
    return 0;
  pstGame->ulLastGravity = ulNow;
  return iStepDown(pstGame);
}
```

A entrada completa aparece na Parte G. Em `vDrawInterface()`, use `P: PAUSAR`.

**Obrigatório:** congelar gravidade e ações de jogo, aceitar P e Q, retomar com intervalo completo, atualizar TITLE apenas na transição, propagar erro de relógio ou desenho. **Aceitável:** estado enumerado equivalente, auxiliar comum para TITLE. **Erro:** espera bloqueante, acumular tempo pausado, impedir Q ou reiniciar a partida.

## G — Queda instantânea

### include/tetris.h

```c
int iHardDrop(PSTRUCT_GAME pstGame);
```

### src/tetris.c

```c
int iHardDrop(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious, stCandidate;
  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(pstGame->bPaused) return 0;
  stPrevious = pstGame->stPiece;
  stCandidate = stPrevious;
  while(bMovePiece(&pstGame->stBoard, &stCandidate, 0, 1)) {
    /* A candidata permanece na ultima posicao valida. */
  }
  pstGame->stPiece = stCandidate;
  if(stCandidate.iY != stPrevious.iY) {
    vErasePiece(&pstGame->stBoard, &stPrevious);
    vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
  }
  return iStepDown(pstGame);
}

int iHandleInput(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious;
  PSTRUCT_BOARD pstBoard;
  PSTRUCT_PIECE pstPiece;
  int iKey, iStep, bChanged = 0;
  if(pstGame == NULL) return -2;
  iKey = iReadKey();
  if(iKey == -1) return 0;
  if(iKey == -2) return -2;
  iKey = toupper(iKey);
  if(iKey == KEY_QUIT) return -1;
  if(iKey == KEY_PAUSE) return iTogglePause(pstGame) ? -2 : 0;
  if(pstGame->bPaused) return 0;
  pstBoard = &pstGame->stBoard;
  pstPiece = &pstGame->stPiece;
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

Em `iCreateInterface()`, o retângulo CONTROLS passa a ter altura 9:

```c
if(iCreateRect(CONTROLS, 25, 19, 20, 9,
               COLOR_BG_BLACK, COLOR_FG_YELLOW)) return 1;
```

Em `vDrawInterface()`, após Q, acrescente:

```c
if(iDrawLine(CONTROLS, "ESPACO: QUEDA", 7)) return;
```

**Obrigatório:** última posição válida, uma única consolidação e promoção, respeitar pausa, compartilhar `iStepDown()`, não atribuir pontos extras. **Aceitável:** calcular distância por colisões sem desenhar intermediários; omitir desenho redundante quando já apoiada. **Erro:** atravessar blocos, repetir `iStepDown()` para procurar o fundo, promover mais de uma peça ou duplicar as regras de lock.

## H — Game Over e integração final

### src/tetris.c — operação compartilhada de descida

```c
int iStepDown(PSTRUCT_GAME pstGame)
{
  STRUCT_PIECE stPrevious;
  int iLines;
  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  stPrevious = pstGame->stPiece;
  if(bMovePiece(&pstGame->stBoard, &pstGame->stPiece, 0, 1)) {
    vErasePiece(&pstGame->stBoard, &stPrevious);
    vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);
    return 0;
  }
  vLockPiece(&pstGame->stBoard, &pstGame->stPiece);
  iLines = iClearFullLines(&pstGame->stBoard);
  if(iApplyClearedLines(pstGame, iLines)) return -1;
  if(iLines > 0) {
    vDrawBoard(&pstGame->stBoard);
    if(iDrawScore(pstGame)) return -1;
  }
  return iPromoteNext(pstGame);
}
```

Preserve a promoção validada na Parte A: ela verifica o nascimento somente após a remoção, não desenha uma peça inválida e registra o novo instante sem alterar o intervalo de gravidade.

### src/main.c — integração de referência

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#include <terminal_utils.h>
#include <tetris.h>

int main(void)
{
  STRUCT_GAME stGame = {0};
  STRUCT_TERMIOS stOriginal;
  int iInput, iGravity, iResult = 1;
  int bKeyboardActive = 0;

  stGame.ulLevel = 1UL;
  srand((unsigned int)time(NULL));
  vShowCursor(0);
  vClearScreen();
  if(iCreateInterface()) goto cleanup;
  if(iInitBoard(&stGame.stBoard)) goto cleanup;
  if(iGeneratePiece(&stGame.stPiece, 0, 0)) goto cleanup;
  vPositionSpawn(&stGame.stPiece);
  if(!bCanPlacePiece(&stGame.stBoard, &stGame.stPiece)) goto cleanup;
  if(iGeneratePiece(&stGame.stNext, 0, 0)) goto cleanup;
  if(iInitKeyboard(&stOriginal)) goto cleanup;
  bKeyboardActive = 1;

  vDrawInterface();
  if(iDrawScore(&stGame)) goto cleanup;
  vDrawBoard(&stGame.stBoard);
  vDrawPiece(&stGame.stBoard, &stGame.stPiece);
  vDrawNext(&stGame.stNext);
  if(fflush(stdout) == EOF) goto cleanup;
  if(iInitGravity(&stGame) < 0) goto cleanup;

  while(!stGame.bGameOver) {
    iInput = iHandleInput(&stGame);
    if(iInput == -2) goto cleanup;
    if(iInput == -1 || stGame.bGameOver) break;
    iGravity = iHandleGravity(&stGame);
    if(iGravity < 0) goto cleanup;
    if(iGravity == 1 || stGame.bGameOver) break;
    usleep(10000);
  }
  if(stGame.bGameOver) {
    if(iDrawCentered(PANEL_TITLE, "GAME OVER", 1)) goto cleanup;
    if(fflush(stdout) == EOF) goto cleanup;
  }
  iResult = 0;

cleanup:
  if(bKeyboardActive && iRestoreKeyboard(&stOriginal)) iResult = 1;
  vGotoXY(1, 28);
  vShowCursor(1);
  if(iResult) fprintf(stderr, "Falha na sessao interativa.\n");
  fflush(stdout);
  vFreeRectList();
  return iResult;
}
```

**Obrigatório:** remover linhas antes do spawn, preservar o BOARD e SCORE finais, apresentar GAME OVER somente no fim correspondente, terminar imediatamente e restaurar o terminal. **Aceitável:** auxiliares para inicialização, apresentação e limpeza; fluxo equivalente sem `goto`. **Erro:** validar spawn antes de remover linhas, apagar a peça consolidada, desenhar spawn inválido, esperar tecla adicional ou executar gravidade após Q.

## I — Compilação incremental

### Makefile

```makefile
CC = gcc
CFLAGS = -Wall -Wextra -O2
DEBUG_FLAGS = -Wall -Wextra -g -ggdb -O0

INC_DIR = include
SRC_DIR = src
OBJ_DIR = obj
BIN_DIR = bin

MKDIR_CMD = mkdir -p
RM_CMD = rm -rf

OBJS = \
	$(OBJ_DIR)/terminal_utils.o \
	$(OBJ_DIR)/tetris.o \
	$(OBJ_DIR)/board.o \
	$(OBJ_DIR)/main.o

DEPS = $(OBJS:.o=.d)

all: $(BIN_DIR)/main

$(BIN_DIR)/main: $(OBJS) | $(BIN_DIR)
	$(CC) $(CFLAGS) -o $@ $(OBJS)

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c | $(OBJ_DIR)
	$(CC) $(CFLAGS) -I$(INC_DIR) -MMD -MP -c $< -o $@

$(OBJ_DIR) $(BIN_DIR):
	$(MKDIR_CMD) $@

debug:
	$(MAKE) clean
	$(MAKE) CFLAGS="$(DEBUG_FLAGS)" all

clean:
	$(RM_CMD) $(BIN_DIR) $(OBJ_DIR)

-include $(DEPS)

.PHONY: all debug clean
```

Nesta solução, `make debug` limpa os produtos de release antes de compilar. Para retornar ao release, execute `make clean` e depois `make`. Não combine alvos de limpeza e compilação numa mesma invocação paralela. As receitas usam tabulações.

**Obrigatório:** compilação incremental real, dependências de headers, criação de diretórios sem invalidar objetos, funcionamento de `make -j`, limpeza explícita e separação de flags incompatíveis. **Aceitável:** diretórios distintos por configuração, alvo `diretorio` como dependência order-only, variáveis e regras equivalentes. **Erro:** `all: clean`, diretório como dependência normal do binário, ignorar headers ou misturar objetos de debug e release.

## J — Validação e critérios de avaliação

Os cenários abaixo são critérios de execução, não resultados de testes já realizados. Preserve também os critérios da Parte A e do Gabarito 8, exceto a permanência de linhas completas, agora substituída pela remoção.

| Cenário | Resultado obrigatório |
|---|---|
| BOARD vazio ou linhas incompletas | Zero remoções; matrizes intactas |
| Uma linha completa acima de uma incompleta | Remover somente a completa; linhas inferiores intactas |
| Duas linhas adjacentes ou separadas | Remover ambas, sem saltar índices; cores acompanham ocupação |
| Quatro linhas completas | Quatro remoções, quatro linhas vazias no topo; +800 × nível anterior |
| BOARD artificial com 20 linhas completas | Auxiliar de BOARD retorna 20 e limpa ambas as matrizes; motor rejeita essa contagem para pontuação |
| Nove linhas acumuladas, nível 1, remover duas | +300 pontos; 11 linhas; nível 2; 450 ms |
| Nível 8 para 9 | Intervalo passa de 150 a 100 ms |
| Nível superior a 9 | Intervalo permanece 100 ms |
| Zero linhas ou contagem inválida | Zero não altera estado; -1 ou 5 retorna erro sem indexar tabela |
| Valor que excede largura de SCORE | Indicação curta de limite; moldura preservada |
| Pausa por vários segundos | BOARD, peça, NEXT e pontuação imóveis; A/D/S/W/espaço ignorados |
| Retomar pausa | Intervalo completo antes da próxima descida automática |
| Q durante pausa | Fim normal e restauração do terminal |
| Queda instantânea sobre obstáculo | Última posição válida; uma consolidação e uma promoção |
| Queda instantânea de peça já apoiada | Consolidação imediata, sem pontos extras |
| Remoção libera célula necessária ao spawn | Promoção válida após remoção; sem Game Over prematuro |
| Spawn continua bloqueado após remoção | GAME OVER no TITLE; BOARD e SCORE finais preservados |
| Q em partida ativa | Fim normal, sem mensagem GAME OVER |
| Falha controlada de relógio, entrada ou desenho verificável | Retorno de erro e restauração do terminal |
| Dois `make` consecutivos | Segundo não compila nem relinka |
| Alterar um `.c` | Apenas seu objeto recompilado e binário relinkado |
| Alterar header | Objetos dependentes recompilados |
| `make clean` seguido de `make -j` | Diretórios e produtos recriados sem corrida |
| `make debug` | Objetos recompilados com flags de debug |

Use peças determinadas e matrizes artificiais para os testes de BOARD. Para testar a ordem entre remoção e spawn, prepare uma configuração válida em que a remoção desloque um bloco que impediria o nascimento da próxima peça. Compare ambas as matrizes antes e depois. Para testar a pausa, observe o instante de retomada e a primeira descida, não apenas a aparência do TITLE. Compare `stty -g` antes e depois dos encerramentos e confira o código de saída. Retire instrumentações e sementes fixas da entrega.

### Classificação das diferenças

- **Indispensável:** contratos das funções públicas, ocupação e cores sincronizadas, ordem lock → remoção → pontuação/velocidade → promoção, regras numéricas exatas, pausa não bloqueante, queda única, Game Over correto, restauração e compilação incremental.
- **Implementação alternativa válida:** compactação em uma passagem, auxiliares privados, tabela ou switch, enum de estado, agrupamento de desenho, apresentação equivalente dos números, organização interna e Makefile diferentes desde que preservem os contratos e módulos solicitados.
- **Melhoria não obrigatória:** testes automatizados, instrumentação temporária, redução de chamadas de desenho, mensagens de erro mais específicas, diretórios separados para debug e release.
- **Erro funcional:** perda ou troca de cores, acesso fora dos limites, contagem incorreta, alteração de estado em operações rejeitadas, spawn prematuro, relógio acumulado durante pausa, promoção múltipla, falha de restauração em caminhos tratados ou reconstrução desnecessária em toda iteração.
- **Fora do escopo:** SRS, wall kicks, 7-bag, hold, ghost piece, lock delay adicional, recordes persistentes, menus, reinício e tratamento de sinais. Não exigir esses recursos para aprovação.

### Orientação para a correção

Avalie primeiro o estado persistente e os contratos de retorno, depois pontuação e temporização, e por último a apresentação visual e a compilação. Não penalize diferenças meramente estilísticas. A entrega deve conter os fontes organizados, Makefile incremental e commit solicitado.

**Resultado esperado:** Tetris funcional no terminal Linux, com regras finais integradas ao motor consolidado no Exercício 8, sem substituir sua arquitetura.
