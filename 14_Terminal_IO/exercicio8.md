# Exercício 8 — Motor do jogo: colisões, consolidação e gravidade

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Utilize como ponto de partida o checkpoint [`6abb44d0447c9f69f463d847550b4b9d1cff4137`](https://github.com/Daraki164/tetris/commit/6abb44d0447c9f69f463d847550b4b9d1cff4137) do repositório Daraki164/tetris. Os materiais de referência são 14.54 a 14.61 do Class_Material.

## Parte A — Adequações e consolidação do Exercício 7

A implementação atual já apresenta uma rotação genérica, cálculo da dimensão lógica, identificação dos extremos ocupados, leitura interativa e uma primeira validação por meio de uma peça de trabalho. Vamos preservar esses avanços. Aplique integralmente as alterações abaixo antes de iniciar o conteúdo novo. Nesta parte ainda não haverá gravidade nem blocos consolidados.

### A.1 — Corrigir a leitura do teclado

Em `src/terminal_utils.c`, substitua `iReadKey()` pela implementação abaixo. O arquivo já inclui `<errno.h>` e `<unistd.h>`.

```c
int iReadKey(void)
{
  unsigned char ucByte;
  ssize_t iRead;

  do {
    iRead = read(STDIN_FILENO, &ucByte, 1);
  } while(iRead == -1 && errno == EINTR);

  if(iRead == 1) return (int)ucByte;
  if(iRead == 0) return -1;
  return -2;
}
```

Em `include/terminal_utils.h`, substitua a declaração por `int iReadKey(void);`.

A versão anterior repetia qualquer erro e retornava `ucByte` mesmo quando nenhum byte havia sido recebido. Com `VMIN = 0` e `VTIME = 0`, o retorno zero é normal. Somente uma interrupção por `EINTR` deve provocar nova tentativa. O contrato é: 0 a 255 = byte recebido; -1 = nenhuma entrada; -2 = erro. Preserve `iInitKeyboard()` e `iRestoreKeyboard()` com a configuração original mantida pelo chamador; não reinicialize o teclado durante a sessão.

### A.2 — Padronizar as peças

Em `src/main.c`, renomeie todas as ocorrências de `st_T` para `stPiece` e `stNext_T` para `stNext`. Substitua a chamada `iInitNext(&stNext, PIECE_S, 2, 4)` por `iInitPiece(&stNext, PIECE_S, 2, 4)`.

Remova a definição de `iInitNext()` de `src/tetris.c` e sua declaração de `include/tetris.h`. A função duplicava a inicialização e não preenchia `iRotationSize`. NEXT é uma peça comum, não um tipo distinto. Preserve `iInitPiece()`, `iCalcRotationSize()`, as sete matrizes e suas cores.

Em ambos os arquivos, altere a assinatura de `vDrawNext()` para:

```c
void vDrawNext(const STRUCT_PIECE *pstPiece);
```

Na definição, mantenha o corpo existente. `const PSTRUCT_PIECE` qualificava o ponteiro, não a estrutura apontada. O desenho não deve modificar a peça.

### A.3 — Tornar os limites independentes da interface

Em `src/tetris.c` e `include/tetris.h`, altere o parâmetro das quatro funções `iGetPieceMinX`, `iGetPieceMaxX`, `iGetPieceMinY` e `iGetPieceMaxY` para `const STRUCT_PIECE *pstPiece`. Preserve seus corpos.

Substitua `bIsPieceOnBoard()` pela versão abaixo e declare-a em `include/tetris.h`.

```c
int bIsPieceOnBoard(const STRUCT_PIECE *pstPiece)
{
  int iMinX, iMaxX, iMinY, iMaxY;

  if(pstPiece == NULL) return 0;

  iMinX = pstPiece->iX + iGetPieceMinX(pstPiece);
  iMaxX = pstPiece->iX + iGetPieceMaxX(pstPiece);
  iMinY = pstPiece->iY + iGetPieceMinY(pstPiece);
  iMaxY = pstPiece->iY + iGetPieceMaxY(pstPiece);

  if(iMinX < 0 || iMaxX >= BOARD_WIDTH) return 0;
  if(iMinY < 0 || iMaxY >= BOARD_HEIGHT) return 0;
  return 1;
}
```

Esta função pressupõe uma peça inicializada por `iInitPiece()`, com quatro células ocupadas. A origem da matriz pode ser negativa se todas as células ocupadas permanecerem dentro do tabuleiro. Não confunda a capacidade 4 × 4 com a região efetivamente ocupada.

Em `iCreateInterface()`, substitua apenas a criação do BOARD por:

```c
if(iCreateRect(BOARD, 2, 5,
               BOARD_WIDTH * CELL_WIDTH + 2,
               BOARD_HEIGHT + 2,
               COLOR_BG_BLACK, COLOR_FG_CYAN))
  return 1;
```

As dimensões lógicas determinam o retângulo, e não o contrário. O leiaute continua com 22 × 22 caracteres externos.

### A.4 — Uniformizar movimentação e rotação

Substitua `vMovePiece()` e `vRotatePiece()` em `src/tetris.c` pelas funções abaixo. Remova os protótipos antigos e declare os novos em `include/tetris.h`.

```c
int bMovePiece(PSTRUCT_PIECE pstPiece, int iDX, int iDY)
{
  STRUCT_PIECE stWorkPiece;

  if(pstPiece == NULL) return 0;
  stWorkPiece = *pstPiece;
  stWorkPiece.iX += iDX;
  stWorkPiece.iY += iDY;
  if(!bIsPieceOnBoard(&stWorkPiece)) return 0;
  *pstPiece = stWorkPiece;
  return 1;
}

int bRotatePiece(PSTRUCT_PIECE pstPiece)
{
  STRUCT_PIECE stWorkPiece;
  int iRow, iCol, iSize;
  int aiDest[PIECE_SIZE][PIECE_SIZE] = {{0}};

  if(pstPiece == NULL) return 0;
  iSize = pstPiece->iRotationSize;
  if(iSize < 2 || iSize > PIECE_SIZE) return 0;

  stWorkPiece = *pstPiece;
  for(iRow = 0; iRow < iSize; iRow++)
    for(iCol = 0; iCol < iSize; iCol++)
      aiDest[iCol][iSize - 1 - iRow] =
        pstPiece->iMatrix[iRow][iCol];

  memcpy(stWorkPiece.iMatrix, aiDest,
         sizeof(stWorkPiece.iMatrix));
  if(!bIsPieceOnBoard(&stWorkPiece)) return 0;
  *pstPiece = stWorkPiece;
  return 1;
}
```

A movimentação já utilizava uma cópia candidata, mas não informava se havia sido aceita. A rotação alterava diretamente a matriz, podendo deixar células fora do tabuleiro. Agora ambas retornam 1 quando aceitas e 0 quando rejeitadas, sem alterar a peça original na rejeição. A atribuição de estruturas copia também a matriz interna. Preserve a fórmula de rotação e a dimensão lógica calculada na inicialização. Nesta etapa, os deslocamentos utilizados são unitários.

### A.5 — Corrigir o tratamento de entrada e a atualização visual

Substitua integralmente `iHandleInput()` em `src/tetris.c`:

```c
int iHandleInput(PSTRUCT_PIECE pstPiece)
{
  STRUCT_PIECE stPrevious;
  int iKey, bChanged = 0;

  if(pstPiece == NULL) return -2;
  iKey = iReadKey();
  if(iKey == -1) return 0;
  if(iKey == -2) return -2;

  stPrevious = *pstPiece;
  switch(toupper(iKey)) {
    case KEY_LEFT:
      bChanged = bMovePiece(pstPiece, -1, 0);
      break;
    case KEY_RIGHT:
      bChanged = bMovePiece(pstPiece, 1, 0);
      break;
    case KEY_DOWN:
      bChanged = bMovePiece(pstPiece, 0, 1);
      break;
    case KEY_ROTATE:
      bChanged = bRotatePiece(pstPiece);
      break;
    case KEY_QUIT:
      return -1;
    default:
      break;
  }

  if(bChanged) {
    vErasePiece(&stPrevious);
    vDrawPiece(pstPiece);
  }
  return 0;
}
```

O retorno -2 não é um argumento válido para `toupper()`. Trate os retornos negativos antes da conversão. A função retorna 0 para continuar, -1 para sair por Q e -2 para erro. O estado anterior deve ser preservado até o desenho: apagar antes da validação provocava atualizações desnecessárias nas ações rejeitadas. Uma rotação aceita da peça O pode redesenhar a mesma figura, sem prejuízo funcional.

### A.6 — Consolidar o encerramento

Em `vDrawInterface()`, substitua a linha `P: PAUSAR` por `P: FUTURO`. A pausa ainda não está implementada.

Substitua `src/main.c` pelo código abaixo. Ele reúne as alterações anteriores e mantém a demonstração com tipos fixos.

```c
#include <stdio.h>
#include <unistd.h>
#include <terminal_utils.h>
#include <tetris.h>

int main(void)
{
  STRUCT_TERMIOS stOriginal;
  STRUCT_PIECE stPiece, stNext;
  int iInput, iResult = 1;
  int bKeyboardActive = 0;

  vShowCursor(0);
  vClearScreen();

  if(iCreateInterface()) goto cleanup;
  if(iInitPiece(&stPiece, PIECE_T, 3, 4)) goto cleanup;
  if(iInitPiece(&stNext, PIECE_S, 2, 4)) goto cleanup;
  if(iInitKeyboard(&stOriginal)) goto cleanup;
  bKeyboardActive = 1;

  vDrawInterface();
  vFillRect(PANEL_BOARD);
  vDrawPiece(&stPiece);
  vDrawNext(&stNext);
  fflush(stdout);

  while(1) {
    iInput = iHandleInput(&stPiece);
    if(iInput == -1) {
      iResult = 0;
      break;
    }
    if(iInput == -2) break;
    usleep(10000);
  }

cleanup:
  if(bKeyboardActive && iRestoreKeyboard(&stOriginal))
    iResult = 1;
  vGotoXY(1, 28);
  vShowCursor(1);
  fflush(stdout);
  vFreeRectList();
  if(iResult)
    fprintf(stderr, "Falha na sessao interativa.\n");
  return iResult;
}
```

O rótulo `cleanup` concentra a liberação dos recursos em todos os caminhos tratados. A configuração original só é restaurada quando a inicialização foi bem-sucedida. A falha de restauração é comunicada como erro. Não precisamos salvar/restaurar a posição do cursor: o desenho usa coordenadas absolutas, e a linha 28 fica abaixo dos painéis atuais. O preenchimento inicial garante que o interior do BOARD tenha a cor de fundo definida.

### A.7 — Validar antes de prosseguir

Compile com o Makefile atual. Preserve o `fflush(stdout)` de `vFillArea()` e não faça otimizações de compilação nesta etapa.

- [ ] Sem entrada, a peça permanece imóvel e o programa responde ao teclado.
- [ ] A/D/S respeitam os limites; W não permite rotação para fora do tabuleiro.
- [ ] Quatro rotações em região livre restauram a matriz inicial; O permanece inalterada.
- [ ] Uma ação rejeitada não altera a peça nem apaga sua representação.
- [ ] NEXT aparece corretamente; Q encerra com retorno zero.
- [ ] Compare `stty -g` antes e depois da execução; o cursor deve voltar a aparecer.
- [ ] `./bin/main </dev/null` termina com retorno diferente de zero.

---

# FIM DAS ADEQUAÇÕES — INÍCIO DO EXERCÍCIO 8

## Objetivo

Transformar a demonstração interativa em um motor de Tetris capaz de manter blocos consolidados, validar movimentos e rotações, gerar peças, aplicar gravidade e renovar a peça ativa até que não haja espaço para uma nova peça. Linhas completas ainda não serão removidas.

As interfaces abaixo definem os contratos de referência. Implemente seus corpos utilizando os conhecimentos anteriores. Os fragmentos apresentados destacam apenas os conceitos essenciais; não constituem funções completas.

## Parte B — Estado da partida e organização dos módulos

**Referências: 14.54 e 14.55.**

Introduza um módulo `board.c`/`board.h` para concentrar as operações do tabuleiro. Mantenha `main.c` como responsável pelo ciclo de vida e game loop, `tetris.c` pelas peças, comandos e regras da partida, e `terminal_utils.c` pela biblioteca genérica.

Para evitar dependência circular entre headers, crie `include/piece.h` contendo `PIECE_SIZE`, `ENUM_PIECE` e `STRUCT_PIECE` (transfira as declarações existentes, sem duplicá-las). Utilize include guards. `board.h` inclui `piece.h` e `terminal_utils.h`; `tetris.h` inclui `board.h`. Mova `BOARD_WIDTH`, `BOARD_HEIGHT` e `CELL_WIDTH` para `board.h`. Acrescente somente `$(OBJ_DIR)/board.o` à lista `OBJS` do Makefile; a revisão da compilação incremental fica para o Exercício 9.

Em `board.h`, utilize:

```c
typedef struct STRUCT_BOARD {
  int aiMatrix[BOARD_HEIGHT][BOARD_WIDTH];
  int aiColor[BOARD_HEIGHT][BOARD_WIDTH];
  PSTRUCT_RECT pstRect;
} STRUCT_BOARD, *PSTRUCT_BOARD;

int iInitBoard(PSTRUCT_BOARD pstBoard);
```

A matriz de ocupação contém 0 para célula livre e 1 para célula consolidada. A matriz de cores contém `NO_COLOR` para células livres e a cor de fundo ANSI da peça para células ocupadas. Ambas começam zeradas. `pstRect` referencia o retângulo BOARD já criado pela interface; obtenha-o uma única vez na inicialização e verifique se existe. A lista continua sendo proprietária do retângulo: não o libere individualmente nem utilize o ponteiro após `vFreeRectList()`.

Em `tetris.h`, acrescente a estrutura da partida:

```c
typedef struct STRUCT_GAME {
  STRUCT_BOARD stBoard;
  STRUCT_PIECE stPiece;
  STRUCT_PIECE stNext;
  unsigned long ulLastGravity;
  unsigned long ulGravityInterval;
  int bGameOver;
} STRUCT_GAME, *PSTRUCT_GAME;
```

Os campos temporais representam milissegundos. Inicialize todos os campos antes de utilizá-los. Migre as peças individuais do `main()` para `stGame`. A configuração POSIX do terminal permanece fora da partida. `iInitBoard()` retorna zero no sucesso e valor diferente de zero na falha. Não introduza pontuação, nível ou pausa nesta estrutura ainda.

## Parte C — Representação do tabuleiro persistente

**Referências: 14.54 e 14.55.**

A peça ativa existe somente em `stPiece`. As matrizes do BOARD representam exclusivamente os blocos consolidados. Desenhar uma peça não significa persistir suas células.

Adapte as interfaces de desenho, transferindo `vDrawCell()` para `board.c` e mantendo `vDrawPiece()` e `vErasePiece()` em `tetris.c`:

```c
void vDrawCell(const STRUCT_BOARD *pstBoard,
               int iX, int iY, int iColor);
void vDrawBoard(const STRUCT_BOARD *pstBoard);
void vDrawPiece(const STRUCT_BOARD *pstBoard,
                const STRUCT_PIECE *pstPiece);
void vErasePiece(const STRUCT_BOARD *pstBoard,
                 const STRUCT_PIECE *pstPiece);
```

`vDrawBoard()` pertence a `board.c`. Deve reconstruir o interior do tabuleiro a partir das matrizes, desenhando células livres com a cor de fundo e ocupadas com sua cor persistida. Preserve as bordas e os painéis. A conversão de coordenadas continua sendo:

```c
iTerminalX = pstBoard->pstRect->iX + 1 + iX * CELL_WIDTH;
iTerminalY = pstBoard->pstRect->iY + 1 + iY;
```

Verifique os limites antes de acessar matrizes ou desenhar. `vDrawPiece()` representa somente as células ocupadas da peça. `vErasePiece()` deve restaurar o conteúdo persistente nas coordenadas anteriores (cor do bloco consolidado ou fundo), sem alterar as matrizes. Utilize o ponteiro armazenado, sem procurar o retângulo a cada célula.

A atualização normal continuará localizada. `vDrawBoard()` serve para inicialização, testes e reconstrução da representação; não deve ser chamada continuamente no game loop. NEXT continua usando seu próprio painel e não escreve no BOARD.

## Parte D — Motor de colisões

**Referências: 14.56, 14.57 e 14.58.**

Transfira `bIsPieceOnBoard()` para `board.c`, mantendo as funções de extremos em `tetris.c` e declarando-as em `piece.h`. Acrescente em `board.h`:

```c
int bIsPieceOnBoard(const STRUCT_PIECE *pstPiece);
int bCanPlacePiece(const STRUCT_BOARD *pstBoard,
                   const STRUCT_PIECE *pstPiece);
```

O BOARD deve determinar se uma configuração candidata pode ocupar o espaço lógico, independentemente de ela resultar de movimento, rotação ou nascimento de uma peça. Uma configuração é válida quando todas as suas células ocupadas estão dentro dos limites e nenhuma coincide com uma célula persistida.

O núcleo da correspondência entre as matrizes é:

```c
iX = pstPiece->iX + iCol;
iY = pstPiece->iY + iRow;
/* Somente para uma célula ocupada da peça e após validar limites: */
if(pstBoard->aiMatrix[iY][iX]) return 0;
```

Não acesse a matriz do BOARD antes de garantir os limites. Ignore os zeros da matriz da peça, inclusive quando a origem estiver fora do tabuleiro. Considere peças corretamente inicializadas; ponteiros nulos devem ser rejeitados. A validação não altera estado nem desenha.

Evolua as funções da Parte A para:

```c
int bMovePiece(const STRUCT_BOARD *pstBoard,
               PSTRUCT_PIECE pstPiece, int iDX, int iDY);
int bRotatePiece(const STRUCT_BOARD *pstBoard,
                 PSTRUCT_PIECE pstPiece);
```

Preserve o mecanismo de cópia candidata e substitua a validação exclusiva de limites pela validação completa. Ambas retornam 1 na aceitação e 0 na rejeição. Não consolidam peças nem desenham. Uma transformação rejeitada mantém todos os atributos originais. Não implemente wall kicks (deslocamentos compensatórios durante rotação).

Para testar isoladamente, prepare temporariamente algumas células persistidas com cores válidas. Verifique movimentos laterais, descidas e rotações que encontram essas células, inclusive quando o retângulo envolvente da peça intercepta um bloco, mas suas células ocupadas não. Remova a preparação artificial da versão final.

## Parte E — Geração randômica

**Referência: 14.61 (complemento textual).**

Implemente em `tetris.c`:

```c
int iGeneratePiece(PSTRUCT_PIECE pstPiece, int iX, int iY);
```

A função deve reutilizar `iInitPiece()` e retornar seu resultado. O tipo é selecionado no intervalo dos sete tipos existentes:

```c
rand() % PIECE_COUNT
```

Utilize `<stdlib.h>` e `<time.h>`. Inicialize a semente uma única vez no início da aplicação com `srand((unsigned int)time(NULL));`. Para testes reproduzíveis, utilize temporariamente uma semente fixa. Repetições consecutivas de um tipo são permitidas.

Gere `stPiece` e `stNext` na inicialização. Depois disso, somente NEXT será gerada aleatoriamente. Para a peça ativa, adote Y = 0 e centralize horizontalmente a região de rotação: `(BOARD_WIDTH - iRotationSize) / 2`. A dimensão é conhecida após inicializar a peça; as coordenadas de NEXT não determinam seu desenho no painel. Verifique a validade da peça inicial e trate falhas de inicialização.

## Parte F — Consolidação, promoção e descida

**Referências: 14.55 e 14.61.**

### F.1 — Persistência

Em `board.c`, implemente:

```c
void vLockPiece(PSTRUCT_BOARD pstBoard,
                const STRUCT_PIECE *pstPiece);
```

O contrato exige uma peça ativa válida e inicializada. Persista somente suas quatro células ocupadas, nas coordenadas da última configuração válida, mantendo os blocos anteriores. O núcleo da persistência de uma célula é:

```c
pstBoard->aiMatrix[iY][iX] = 1;
pstBoard->aiColor[iY][iX] = pstPiece->iColor;
```

Não persista a configuração candidata rejeitada. A operação não precisa apagar ou redesenhar a peça: sua representação já coincide com as células que passam a pertencer ao BOARD. Não remova linhas completas.

### F.2 — Promoção da próxima peça

Em `tetris.c`, implemente:

```c
int iPromoteNext(PSTRUCT_GAME pstGame);
```

A próxima peça deve assumir a identidade da peça ativa por atribuição entre estruturas:

```c
pstGame->stPiece = pstGame->stNext;
```

A peça promovida deve receber as coordenadas iniciais definidas na Parte E, conservar tipo, matriz, cor e dimensão de rotação, e ser validada contra o BOARD. Caso não exista espaço, sinalize `bGameOver` e não desenhe a peça inválida. Caso exista espaço, gere uma nova NEXT, atualize o painel e apresente a nova peça ativa. Não apague a peça recém-consolidada. O relógio da gravidade deverá ser reiniciado na promoção bem-sucedida (Parte G).

Contrato: 0 = promoção bem-sucedida; 1 = fim normal da partida por falta de espaço; -1 = erro operacional. Não confunda falha de geração com Game Over.

### F.3 — Operação compartilhada de descida

Implemente:

```c
int iStepDown(PSTRUCT_GAME pstGame);
```

Uma descida aceita move a peça exatamente uma linha e atualiza sua representação localizada. Uma descida rejeitada consolida a peça na posição anterior e promove NEXT. O retorno segue o contrato de `iPromoteNext()`, sendo zero também para uma descida aceita. A função pressupõe uma partida válida e em execução.

A tecla S e a gravidade deverão compartilhar essa operação. A/D/W rejeitados não consolidam a peça. A peça apoiada sobre outra ou sobre o fundo permanece ativa até uma tentativa de descida falhar. Não crie uma condição de consolidação apenas por detectar contato abaixo da peça.

Valide inicialmente a operação por meio da tecla S, sem gravidade. Confirme que a peça consolidada permanece visível e que a próxima aparece na entrada do tabuleiro.

## Parte G — Gravidade e controle temporal

**Referências: 14.59 e 14.60.**

O game loop continuará processando o teclado com uma pequena espera de aproximadamente 10 ms. A gravidade possui seu próprio intervalo, inicialmente 500 ms. Não utilize uma espera de 500 ms dentro do loop nem conte iterações como medida de tempo.

Utilize o relógio monotônico POSIX. Para que o foco permaneça no motor, fornecemos o auxiliar de obtenção do tempo. Acrescente em `tetris.c` (com `<time.h>`):

```c
static int iGetTimeMs(unsigned long *pulTime)
{
  struct timespec stTime;

  if(pulTime == NULL) return 1;
  if(clock_gettime(CLOCK_MONOTONIC, &stTime) == -1)
    return 1;

  *pulTime = (unsigned long)stTime.tv_sec * 1000UL +
             (unsigned long)stTime.tv_nsec / 1000000UL;
  return 0;
}
```

O relógio monotônico não depende de ajustes do horário civil. A diferença entre valores `unsigned long` permite medir intervalos curtos mesmo na passagem pelo limite do tipo. Utilize o ambiente GCC/Linux atual; não altere o padrão de compilação nesta etapa.

Implemente em `tetris.c`:

```c
int iInitGravity(PSTRUCT_GAME pstGame);
int iHandleGravity(PSTRUCT_GAME pstGame);
```

A inicialização estabelece o intervalo de 500 ms e registra o instante inicial. Retorna zero no sucesso e -1 no erro. A função de tratamento consulta o tempo a cada iteração e utiliza a condição essencial:

```c
ulNow - pstGame->ulLastGravity >= pstGame->ulGravityInterval
```

Quando o intervalo for atingido, realize uma única tentativa de descida por meio de `iStepDown()`. Atualize a referência temporal para não repetir a mesma atuação. Não execute uma sequência de descidas atrasadas em uma única iteração. Retorne 0 para continuar, 1 para fim da partida e -1 para erro. Uma promoção bem-sucedida deve registrar um novo instante, inclusive quando provocada pela tecla S; não sobrescreva esse instante com uma leitura anterior à promoção. Movimentos laterais, rotações e descidas manuais aceitas não reiniciam o intervalo.

Entre duas atuações da gravidade, o jogador continua podendo movimentar e girar a peça, mesmo quando ela estiver apoiada. Se uma ação liberar espaço abaixo, a próxima descida poderá ser aceita. Não implemente um temporizador adicional de consolidação (lock delay).

## Parte H — Integração do game loop

**Referências: 14.59 e 14.61.**

Adapte `iHandleInput()` para receber `PSTRUCT_GAME pstGame`. Preserve o tratamento dos bytes e das falhas da Parte A. A/D/W utilizam as transformações validadas pelo BOARD e a atualização localizada; S utiliza `iStepDown()`. O contrato de entrada permanece 0 para continuar, -1 para Q e -2 para erro. Se S causar Game Over, preserve `bGameOver` e retorne 0; se causar erro operacional, retorne -2.

O `main()` continua responsável pela inicialização, pelo game loop e pelo encerramento. Inicialize a interface antes do BOARD, prepare a partida e as peças, configure o teclado, desenhe a interface e o estado inicial e inicialize o relógio antes de entrar no loop. O fluxo conceitual é:

```text
Enquanto a partida estiver ativa:
    Processar entrada
    Se houver encerramento, erro ou Game Over, terminar o loop
    Processar gravidade
    Se houver erro ou Game Over, terminar o loop
    Realizar uma pequena espera
```

O desenho ocorre nas operações que alteram a representação, não continuamente. Não limpe a tela a cada iteração. Preserve o caminho comum de limpeza da Parte A e distinga erro de encerramento normal. Q e Game Over são encerramentos normais; falhas de leitura, relógio, inicialização ou restauração são erros. Uma mensagem simples de fim de partida abaixo da interface é suficiente; a apresentação definitiva ficará para o próximo exercício.

## Parte I — Validação e entrega

Realize testes progressivos. Utilize tipos fixos, sementes fixas ou matrizes de teste temporárias para reproduzir situações específicas; a versão entregue deve iniciar com geração randômica e BOARD vazio.

- [ ] O BOARD inicia vazio e a peça ativa não modifica suas matrizes durante movimentos.
- [ ] Os sete tipos mantêm quatro células e respeitam os limites em todas as orientações.
- [ ] Margens vazias da matriz não provocam colisões falsas.
- [ ] Movimentos e rotações rejeitados preservam a peça e os blocos consolidados.
- [ ] A gravidade atua sem entrada e não impede o processamento do teclado.
- [ ] A peça apoiada pode girar ou mover-se lateralmente quando houver espaço.
- [ ] A/D/W rejeitados não consolidam; S ou gravidade rejeitados consolidam exatamente quatro células na última posição válida.
- [ ] A consolidação conserva as cores e os blocos anteriores, sem rastros.
- [ ] NEXT é promovida com seus atributos intactos e uma nova NEXT é gerada e desenhada.
- [ ] Uma promoção manual ou automática concede um intervalo completo antes da próxima descida automática.
- [ ] Linhas completas permanecem no BOARD.
- [ ] Uma peça que não cabe na entrada provoca Game Over sem sobrescrever blocos existentes.
- [ ] Q, Game Over e caminhos de erro tratados restauram o terminal e liberam recursos.
- [ ] A interface permanece estável e não há redesenho contínuo na ausência de alterações.

Compare `stty -g` antes e depois das execuções. Verifique também o retorno do programa e a visibilidade do cursor. Para testar falhas operacionais, utilize temporariamente retornos de erro controlados, sem incorporar infraestrutura de testes obrigatória ao motor.

Entregue os fontes em `src/` e `include/`, com o Makefile atualizado apenas para incorporar o novo módulo. Registre um commit após concluir os testes.

## Fora do escopo — Exercício 9

Identificação e remoção de linhas completas, deslocamento das linhas superiores, pontuação, níveis, velocidade progressiva, pausa, apresentação definitiva de Game Over, queda instantânea, refinamento dos painéis e otimização do Makefile. Não implemente SRS, 7-bag ou lock delay adicional.

**Resultado esperado:** um motor funcional que permite controlar peças enquanto caem, consolida blocos com suas cores, renova a peça ativa a partir de NEXT e encerra corretamente quando não há espaço para continuar. O tabuleiro é a autoridade sobre a validade espacial; o game loop permanece no `main()`.
