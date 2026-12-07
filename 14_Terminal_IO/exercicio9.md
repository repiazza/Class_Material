# Exercício 9 — Tetris: regras finais e integração

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Utilize como ponto de partida o checkpoint [`4d607f6b7e3f156d3d3fdc7781ef607db79fc496`](https://github.com/Daraki164/tetris/commit/4d607f6b7e3f156d3d3fdc7781ef607db79fc496) do repositório Daraki164/tetris. Consulte os materiais finais do Tetris no capítulo 14 do Class_Material.

## Parte A — Adequações e consolidação do Exercício 8

A implementação atual já possui tabuleiro persistente, peças candidatas, colisões, geração de peças e uma operação compartilhada de descida. Preserve essa arquitetura. As adequações abaixo reconciliam a entrega com os contratos e invariantes do `gabarito8.md`, sem exigir que soluções equivalentes sejam reescritas. Preserve `bMovePiece()`, `bRotatePiece()`, `bIsPieceOnBoard()`, os auxiliares de extremos, `vDrawCell()`, `vDrawPiece()` e o corpo de `vErasePiece()`: essas implementações já atendem aos respectivos contratos. Aplique integralmente as alterações fornecidas abaixo antes de iniciar o conteúdo novo. Nesta parte ainda não haverá remoção de linhas, pontuação ou pausa.

### A.1 — Corrigir a persistência e a reconstrução do BOARD

Em `src/board.c`, na função `vLockPiece()`, substitua:

```c
pstBoard->aiMatrix[iX][iY] = 1;
pstBoard->aiColor[iX][iY] = pstPiece->iColor;
```

por:

```c
pstBoard->aiMatrix[iY][iX] = 1;
pstBoard->aiColor[iY][iX] = pstPiece->iColor;
```

A matriz é declarada com `[BOARD_HEIGHT][BOARD_WIDTH]`: primeiro a linha, depois a coluna. A inversão pode acessar uma coluna inexistente e comprometer a memória. Preserve o restante da função.

Substitua integralmente `vDrawBoard()`:

```c
void vDrawBoard(const STRUCT_BOARD *pstBoard)
{
  int iRow, iCol, iColor;

  if(pstBoard == NULL || pstBoard->pstRect == NULL) return;

  for(iRow = 0; iRow < BOARD_HEIGHT; iRow++)
    for(iCol = 0; iCol < BOARD_WIDTH; iCol++) {
      iColor = pstBoard->aiMatrix[iRow][iCol] ?
               pstBoard->aiColor[iRow][iCol] :
               pstBoard->pstRect->iBGColor;
      vDrawCell(pstBoard, iCol, iRow, iColor);
    }
}
```

O desenho recebe X e Y, enquanto a matriz recebe linha e coluna. Uma célula livre tem `NO_COLOR` na matriz de cores, mas deve ser desenhada com a cor de fundo do retângulo, não com zero.

Substitua `bInitBoard()` pela implementação abaixo (renomeando-a para refletir seu contrato de retorno):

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
void vDrawBoard(const STRUCT_BOARD *pstBoard);
int bIsPieceOnBoard(const STRUCT_PIECE *pstPiece);
```

O novo `main()` fornecido adiante já utiliza o nome atualizado.

### A.2 — Organizar os contratos dos módulos

Em `include/piece.h`, remova a declaração de `bIsPieceOnBoard()` e acrescente as quatro declarações abaixo, retirando-as de `include/tetris.h`:

```c
int iGetPieceMaxX(const STRUCT_PIECE *pstPiece);
int iGetPieceMaxY(const STRUCT_PIECE *pstPiece);
int iGetPieceMinX(const STRUCT_PIECE *pstPiece);
int iGetPieceMinY(const STRUCT_PIECE *pstPiece);
```

Transfira a definição completa de `bCanPlacePiece()` de `src/tetris.c` para `src/board.c`, sem alterar seu corpo. Preserve `bIsPieceOnBoard()` em `board.c` e os quatro auxiliares de extremos em `tetris.c`. O BOARD continua responsável pela validade espacial.

Em `src/tetris.c`, remova integralmente `iInitNext()` e retire sua declaração de `include/tetris.h`. A função não é mais utilizada e não inicializa `iRotationSize`.

Em `src/tetris.c` e `include/tetris.h`, substitua a assinatura de `vErasePiece()` por:

```c
void vErasePiece(const STRUCT_BOARD *pstBoard,
                 const STRUCT_PIECE *pstPiece);
```

Na definição, mantenha o corpo existente. `const PSTRUCT_BOARD` qualificava o ponteiro, não a estrutura apontada.

Em `src/terminal_utils.c` e `include/terminal_utils.h`, substitua a assinatura de `iReadKey()` por `int iReadKey(void)`. Preserve o corpo já corrigido pelo aluno, incluindo o tratamento de `EINTR`.

### A.3 — Unificar a geração e o nascimento das peças

Em `src/tetris.c`, substitua `iGeneratePiece()` por:

```c
int iGeneratePiece(PSTRUCT_PIECE pstPiece, int iX, int iY)
{
  if(pstPiece == NULL) return -1;
  return iInitPiece(pstPiece, rand() % PIECE_COUNT, iX, iY);
}
```

A semente será inicializada uma única vez no `main()`. Reinicializá-la a cada peça pode repetir o mesmo primeiro resultado de `rand()` quando as chamadas ocorrem no mesmo segundo.

Acrescente em `src/tetris.c`, antes de `iPromoteNext()`:

```c
void vPositionSpawn(PSTRUCT_PIECE pstPiece)
{
  if(pstPiece == NULL) return;
  pstPiece->iX = (BOARD_WIDTH - pstPiece->iRotationSize) / 2;
  pstPiece->iY = 0;
}
```

Declare em `include/tetris.h`:

```c
void vPositionSpawn(PSTRUCT_PIECE pstPiece);
```

A peça inicial e as promovidas utilizarão a mesma regra. NEXT possui sua própria representação visual; suas coordenadas não determinam a posição de nascimento no BOARD.

### A.4 — Corrigir gravidade e promoção

Em `src/tetris.c`, substitua integralmente `iHandleGravity()`:

```c
int iHandleGravity(PSTRUCT_GAME pstGame)
{
  unsigned long ulNow;

  if(pstGame == NULL) return -1;
  if(pstGame->bGameOver) return 1;
  if(iGetTimeMs(&ulNow) != 0) return -1;

  if(ulNow - pstGame->ulLastGravity <
     pstGame->ulGravityInterval) return 0;

  pstGame->ulLastGravity = ulNow;
  return iStepDown(pstGame);
}
```

A referência temporal só muda quando o intervalo é atingido. Antes, era atualizada a cada consulta, impedindo normalmente que os 500 ms fossem acumulados. A atualização ocorre antes da descida para que uma promoção possa registrar um instante mais recente sem ser sobrescrita.

Substitua integralmente `iPromoteNext()`:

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

  if(iGeneratePiece(&pstGame->stNext, 0, 0) != 0)
    return -1;

  vDrawNext(&pstGame->stNext);
  vDrawPiece(&pstGame->stBoard, &pstGame->stPiece);

  if(iGetTimeMs(&ulNow) != 0) return -1;
  pstGame->ulLastGravity = ulNow;
  return 0;
}
```

A peça promovida deve aparecer imediatamente. O novo instante concede um intervalo completo de gravidade, inclusive quando a promoção ocorre pela tecla S. Preserve `iInitGravity()` e `iStepDown()` nesta parte.

### A.5 — Propagar os erros da descida manual

Em `iHandleInput()`, substitua a declaração:

```c
int iKey, bChanged = 0;
```

por:

```c
int iKey, iStep, bChanged = 0;
```

Substitua somente o caso `KEY_DOWN`:

```c
case KEY_DOWN:
  iStep = iStepDown(pstGame);
  if(iStep < 0) return -2;
  return 0;
```

A descida já realiza sua própria atualização visual. Game Over é sinalizado na estrutura; erro operacional deve ser propagado. Preserve os demais casos e o tratamento dos retornos de `iReadKey()`.

Em `vDrawInterface()`, substitua temporariamente `"P: PAUSAR"` por `"P: FUTURO"`. A pausa será implementada neste exercício.

### A.6 — Consolidar a inicialização e o encerramento

Substitua integralmente `src/main.c`:

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#include <terminal_utils.h>
#include <tetris.h>
#include <board.h>
#include <piece.h>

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
  if(iInitBoard(&stGame.stBoard)) goto cleanup;
  if(iGeneratePiece(&stGame.stPiece, 0, 0)) goto cleanup;
  vPositionSpawn(&stGame.stPiece);
  if(!bCanPlacePiece(&stGame.stBoard, &stGame.stPiece))
    goto cleanup;
  if(iGeneratePiece(&stGame.stNext, 0, 0)) goto cleanup;
  if(iInitKeyboard(&stOriginal)) goto cleanup;
  bKeyboardActive = 1;

  vDrawInterface();
  vDrawBoard(&stGame.stBoard);
  vDrawPiece(&stGame.stBoard, &stGame.stPiece);
  vDrawNext(&stGame.stNext);
  fflush(stdout);
  if(iInitGravity(&stGame) < 0) goto cleanup;

  while(!stGame.bGameOver) {
    iInput = iHandleInput(&stGame);
    if(iInput == -1) {
      iResult = 0;
      break;
    }
    if(iInput == -2) goto cleanup;
    if(stGame.bGameOver) break;

    iGravity = iHandleGravity(&stGame);
    if(iGravity < 0) goto cleanup;
    if(iGravity == 1) break;
    usleep(10000);
  }
  iResult = 0;

cleanup:
  if(bKeyboardActive && iRestoreKeyboard(&stOriginal))
    iResult = 1;
  vGotoXY(1, 28);
  vShowCursor(1);
  if(iResult)
    fprintf(stderr, "Falha na sessao interativa.\n");
  else if(stGame.bGameOver)
    printf("GAME OVER\n");
  fflush(stdout);
  vFreeRectList();
  return iResult;
}
```

A inicialização com `{0}` garante que `bGameOver` começa falso. A configuração do teclado passa a ser marcada imediatamente após o sucesso, inclusive se uma etapa posterior falhar. O relógio é iniciado após o desenho inicial. Q e Game Over são encerramentos normais; falhas operacionais retornam erro.

### A.7 — Validar antes de prosseguir

Compile com o Makefile atual. Não altere ainda a biblioteca de desenho nem a compilação incremental.

- [ ] Sem entrada, a peça desce aproximadamente a cada 500 ms.
- [ ] A/D/W continuam funcionando entre descidas; S utiliza a mesma operação da gravidade.
- [ ] O BOARD começa com 200 células livres e cores `NO_COLOR`; movimentar a peça ativa não altera essas matrizes.
- [ ] Os sete tipos preservam quatro células ocupadas; quatro rotações em espaço livre restauram a matriz original e O permanece inalterada.
- [ ] Uma peça I vertical com origem X = -2 e coluna local ocupada 2 é válida quando suas quatro células estão livres e dentro do BOARD; X = -3 é inválido.
- [ ] Com T em (3,14) e um bloco persistido em (4,16), a rotação horária e uma tentativa isolada de `bMovePiece(..., 0, 1)` são rejeitadas sem alterar a peça original. Com bloco apenas em (3,14), a configuração inicial é válida, pois a célula local (0,0) é vazia.
- [ ] A/D/W rejeitados não consolidam nem alteram a representação. Uma peça apoiada ainda pode mover-se ou girar se houver espaço, até uma tentativa de descida falhar.
- [ ] Uma peça consolidada ocupa exatamente quatro células nas coordenadas corretas, inclusive nas linhas 10 a 19.
- [ ] A próxima peça aparece imediatamente, e a anterior permanece consolidada com sua cor.
- [ ] Com O em (4,18) e BOARD vazio, uma descida rejeitada consolida exatamente (4,18), (5,18), (4,19), (5,19), com a cor de O.
- [ ] Com NEXT de tipo conhecido, a promoção preserva tipo, matriz, cor e dimensão lógica; a origem passa a Y=0 e X centralizado. Uma nova NEXT é gerada.
- [ ] Uma descida manual aceita e movimentos laterais ou rotações não reiniciam o relógio.
- [ ] Uma promoção manual ou automática concede um novo intervalo completo.
- [ ] O BOARD pode ser reconstruído sem perder blocos, cores ou fundo.
- [ ] Uma entrada bloqueada provoca Game Over sem sobrescrever blocos existentes.
- [ ] Q e Game Over retornam zero; falhas operacionais retornam valor diferente de zero. Simule temporariamente uma falha do relógio após configurar o teclado e uma falha de promoção; confira a propagação do erro e a restauração do terminal.
- [ ] Sem mudanças de estado, não há redesenho contínuo; linhas completas permanecem no BOARD.
- [ ] Compare `stty -g` antes e depois; o cursor deve voltar a aparecer.
- [ ] `./bin/main </dev/null` termina com retorno diferente de zero.

Utilize temporariamente sementes fixas e células de teste para reproduzir situações. Retire essas preparações da versão final. Linhas completas ainda devem permanecer no tabuleiro.

---

# FIM DAS ADEQUAÇÕES — INÍCIO DO EXERCÍCIO 9

## Objetivo

Completar o Tetris acrescentando remoção de linhas, pontuação, níveis, velocidade progressiva, atualização dos painéis, pausa, queda instantânea e apresentação final de Game Over. Preserve a separação entre estado lógico, desenho e ciclo de vida.

As interfaces abaixo são contratos de referência. Os fragmentos apresentados destacam conceitos essenciais, não constituem implementações completas.

## Parte B — Identificação e remoção de linhas completas

Em `board.h` e `board.c`, implemente:

```c
int bIsLineFull(const STRUCT_BOARD *pstBoard, int iRow);
int iClearFullLines(PSTRUCT_BOARD pstBoard);
```

A primeira função retorna 1 somente quando todas as dez células da linha estão ocupadas; ponteiro nulo ou linha inválida retorna 0. A segunda retorna a quantidade de linhas removidas (0 a BOARD_HEIGHT), ou -1 para ponteiro nulo. Não desenhe nessas funções.

Ao remover uma linha, desloque todas as linhas superiores uma posição para baixo, mantendo juntas as matrizes de ocupação e de cores. Zere a primeira linha e restaure suas cores para `NO_COLOR`.

```text
Antes               Depois
..XX......          ..........
.XYY......          ..XX......
XXXXXXXXXX          .XYY......
ZZZZ.ZZZZZ          ZZZZ.ZZZZZ
```

No exemplo, a última linha permanece intacta porque possui uma célula livre.

Uma estratégia simples é percorrer de baixo para cima. Quando uma linha é removida, examine novamente o mesmo índice, pois outra linha completa pode ter sido deslocada para ele. Não acesse uma linha negativa. Não mova a peça ativa nem NEXT durante essa operação.

Integre a remoção em `iStepDown()`, imediatamente após `vLockPiece()` e antes de `iPromoteNext()`. Se houver linhas removidas, reconstrua o BOARD com `vDrawBoard()`. A peça recém-consolidada agora pertence ao tabuleiro; não tente apagá-la separadamente. Propague erros pelo contrato existente.

Teste uma linha, duas linhas adjacentes, linhas separadas, quatro linhas e nenhuma linha. Verifique as cores e a limpeza do topo.

## Parte C — Pontuação e progressão

Acrescente em `STRUCT_GAME`:

```c
unsigned long ulScore;
unsigned long ulLines;
unsigned long ulLevel;
```

Inicialize pontuação e linhas com zero e nível com 1 antes do primeiro desenho. Utilize as seguintes regras simplificadas do projeto:

| Linhas removidas de uma vez | Pontos-base |
|---|---:|
| 1 | 100 |
| 2 | 300 |
| 3 | 500 |
| 4 | 800 |

Multiplique os pontos-base pelo nível anterior à remoção. Depois acumule as linhas e recalcule o nível: `1 + ulLines / 10`. Não atribua pontos a movimentos, rotações ou descidas nesta etapa. Em uma partida válida, uma consolidação elimina no máximo quatro linhas; trate contagens inesperadas como erro, sem indexar fora de uma tabela.

Implemente em `tetris.c` e declare em `tetris.h`:

```c
int iApplyClearedLines(PSTRUCT_GAME pstGame, int iLines);
```

Retorne zero no sucesso e -1 em parâmetros inválidos. Uma contagem zero não modifica o estado. Atualize a pontuação apenas uma vez por consolidação, após a remoção e antes da promoção. Para este projeto, considere contadores dentro da capacidade de `unsigned long`.

Exemplo: com nível 1 e nove linhas acumuladas, remover duas linhas acrescenta 300 pontos, totaliza onze linhas e promove o jogador ao nível 2.

## Parte D — Velocidade progressiva

Utilize o intervalo inicial de 500 ms, reduzindo 50 ms por nível adicional, até um mínimo de 100 ms.

| Nível | Intervalo |
|---|---:|
| 1 | 500 ms |
| 2 | 450 ms |
| 3 | 400 ms |
| 8 | 150 ms |
| 9 ou superior | 100 ms |

Implemente um auxiliar em `tetris.c` que calcule o intervalo a partir do nível. Limite o nível utilizado no cálculo antes da subtração para evitar underflow de tipos sem sinal. Atualize `ulGravityInterval` quando o nível mudar. Não chame `iInitGravity()` para isso, pois ela restabelece 500 ms.

A promoção continua reiniciando `ulLastGravity`, agora respeitando o intervalo atualizado. O `usleep(10000)` do game loop não deve mudar conforme o nível.

## Parte E — Atualização dos painéis

Implemente em `tetris.c` e declare em `tetris.h`:

```c
int iDrawScore(const STRUCT_GAME *pstGame);
```

Utilize `snprintf()` e `iDrawLine(PANEL_SCORE, ..., iLine)` para apresentar SCORE, LINES e LEVEL nas três linhas já existentes. Use `%lu` para os campos `unsigned long`. Verifique o retorno de `snprintf()` e a capacidade interna do painel (largura externa menos dois). Se o valor não couber, utilize uma indicação curta de limite, sem escrever sobre a moldura.

Retorne zero no sucesso e -1 na falha. Remova de `vDrawInterface()` as três chamadas que escrevem os valores fixos de SCORE, LINES e LEVEL, mantendo a moldura. Chame `iDrawScore()` no `main()` após desenhar a interface e após alterações de pontuação, propagando falhas pelo fluxo existente. Garanta `fflush(stdout)` após a atualização.

NEXT continua utilizando `vDrawNext()`. Não limpe a tela inteira e não redesenhe os painéis a cada iteração. O BOARD só precisa de reconstrução integral quando houver remoção de linhas ou necessidade explícita de restaurar sua representação.

## Parte F — Pausa

Acrescente `int bPaused;` a `STRUCT_GAME` e `#define KEY_PAUSE 'P'` em `tetris.h`. O campo começa em zero pela inicialização da Parte A.

Adapte `iHandleInput()` para que P alterne entre partida ativa e pausada. Q deve continuar funcionando durante a pausa. A/D/S/W e a queda instantânea devem ser ignoradas enquanto pausado. Não bloqueie o game loop esperando outra tecla.

Em `iHandleGravity()`, não execute descidas enquanto `bPaused` estiver ativo. Ao retomar, obtenha um novo instante monotônico e atribua-o a `ulLastGravity`, concedendo um intervalo completo sem acumular o tempo da pausa. Propague falhas de relógio como erro de entrada (-2).

Utilize o painel TITLE para apresentar `TETRIS - PAUSA` e restaurar `TETRIS` ao retomar, usando `iDrawCentered(PANEL_TITLE, ..., 1)` e `fflush(stdout)`. Atualize o painel somente quando o estado mudar. Substitua `P: FUTURO` por `P: PAUSAR`.

## Parte G — Queda instantânea

Acrescente `#define KEY_DROP ' '` em `tetris.h`. Utilize a barra de espaço para a queda instantânea. O painel CONTROLS possui seis linhas internas já ocupadas; aumente sua altura externa de 8 para 9 em `iCreateInterface()` e acrescente `ESPACO: QUEDA` na sétima linha. A última borda ficará na linha 27, portanto a linha 28 continua disponível para o encerramento.

Implemente:

```c
int iHardDrop(PSTRUCT_GAME pstGame);
```

Preserve a peça original para apagar sua representação. Mova uma cópia candidata para baixo enquanto `bMovePiece()` aceitar o deslocamento. Ao encontrar o limite, atualize a peça ativa para a última posição válida, apague a representação original e desenhe a posição final. Em seguida, utilize `iStepDown()` uma única vez para consolidar, remover linhas, atualizar pontuação e promover NEXT.

Não utilize repetidamente `iStepDown()` para procurar a posição final: a função pode consolidar e promover uma nova peça. Não crie uma segunda implementação das regras de consolidação. Se a peça já estiver apoiada, a queda instantânea deve consolidá-la imediatamente.

O contrato de retorno é o mesmo de `iStepDown()`. Em `iHandleInput()`, trate `KEY_DROP` como a tecla S quanto aos retornos, respeitando a pausa. Não atribua pontos extras à queda instantânea.

## Parte H — Game Over e integração final

Quando a peça promovida não puder nascer, preserve `bGameOver` e o BOARD consolidado. Não desenhe a peça inválida. Apresente `GAME OVER` centralizado no TITLE e mantenha os valores finais de SCORE, LINES e LEVEL visíveis.

Adapte o `main()` para realizar essa apresentação após o loop, antes do caminho comum de limpeza. O encerramento continua imediato, sem exigir uma tecla adicional; o terminal restaurado mantém a interface final visível. Uma falha de desenho deve ser tratada como erro operacional. Q não deve apresentar Game Over.

O fluxo de uma descida rejeitada deverá ser:

```text
Consolidar a peça ativa
    Identificar e remover linhas completas
    Atualizar pontuação, linhas, nível e intervalo
    Reconstruir BOARD se houve remoção
    Atualizar SCORE se houve alteração
    Promover NEXT
        Validar nascimento
        Se inválido: Game Over
        Se válido: gerar NEXT, desenhar e reiniciar relógio
```

Preserve o tratamento de erros e a restauração do terminal. Não acrescente reinício de partida, menu ou tratamento de sinais nesta etapa.

## Parte I — Compilação incremental

O Makefile atual inclui `clean` como dependência de `all`, e `diretorio` como dependência normal do executável. Isso provoca reconstruções desnecessárias. Preserve os diretórios `src`, `include`, `obj` e `bin`, o compilador GCC e os quatro objetos existentes.

Altere o Makefile para que:

- `make` compile apenas os objetos desatualizados e relinke quando necessário;
- os diretórios sejam criados antes das receitas que os utilizam, sem forçar recompilação (dependências order-only, `|`);
- `make clean` remova os produtos de compilação;
- alterações em headers provoquem recompilação dos objetos dependentes, utilizando `-MMD -MP` e inclusão dos arquivos `.d`;
- `make debug` utilize as flags de depuração existentes sem reutilizar objetos de release incompatíveis. Uma solução simples é executar uma limpeza seguida de um make recursivo com as flags de debug; documente que a volta ao release exige `make clean` antes de `make`, ou utilize diretórios separados.

Não utilize `clean` como dependência de `all`. Não coloque `diretorio` como dependência normal do executável. Valide também `make -j`.

## Parte J — Validação e entrega

- [ ] O comportamento validado na Parte A continua funcionando.
- [ ] Remover uma, duas, três ou quatro linhas preserva ocupação e cores das demais.
- [ ] Linhas adjacentes e não adjacentes são removidas sem saltar índices.
- [ ] As linhas superiores liberadas ficam vazias e com `NO_COLOR`.
- [ ] Pontuação, linhas e nível correspondem às regras, inclusive ao cruzar dez linhas.
- [ ] A velocidade aumenta até o limite de 100 ms, sem alterar a frequência de leitura do teclado.
- [ ] A pausa congela a partida, ignora ações de jogo e permite Q; retomar concede um intervalo completo.
- [ ] A queda instantânea respeita colisões, consolida uma única peça e promove NEXT uma única vez.
- [ ] Uma remoção de linhas ocorre antes da validação do nascimento da próxima peça.
- [ ] Game Over mantém o BOARD e a pontuação final, sem desenhar a peça inválida.
- [ ] Q, Game Over e falhas tratadas restauram o terminal e liberam recursos.
- [ ] Duas execuções consecutivas de `make` sem mudanças não recompilam nem relinkam; alterar um `.c` recompila somente seu objeto e relinka; alterar um header recompila seus dependentes.
- [ ] `make clean`, `make -j` e `make debug` funcionam conforme o contrato escolhido.

Use sementes fixas e configurações temporárias do BOARD para testar situações específicas. Retire-as da entrega. Compare `stty -g` antes e depois e confira os retornos do programa.

Entregue os fontes em `src/` e `include/`, com o Makefile atualizado. Registre um commit após concluir os testes.

## Fora do escopo

SRS, wall kicks, 7-bag, hold, ghost piece, lock delay adicional, persistência de recordes, menus, reinício da partida e tratamento de sinais. Não é necessário implementar regras oficiais de competição.

**Resultado esperado:** um Tetris funcional no terminal Linux, com interface persistente, motor de colisões, gravidade, consolidação, remoção de linhas, pontuação, progressão, pausa, queda instantânea e encerramento adequado.
