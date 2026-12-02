# 14_Terminal_IO — Exercício 5

## Tetris no terminal — Consolidação da biblioteca e construção da interface

### Objetivo

Iniciar um projeto de Tetris em C, reutilizando a Terminal Utils desenvolvida nos exercícios anteriores. Ao final, teremos uma interface estática, os sete tetraminós representados em matrizes e a capacidade de desenhá-los em posições determinadas.

A Parte A é uma atividade orientada de manutenção: aplique os contratos e ajustes fornecidos exatamente como especificados. A partir da Parte B, a implementação volta a ser responsabilidade do aluno, respeitando os contratos estabelecidos. Não implemente ainda teclado, rotação, gravidade, colisões entre peças, eliminação de linhas ou pontuação dinâmica.

## Parte A — Consolidação da Terminal Utils

Utilize os seus arquivos `terminal_utils.c` e `terminal_utils.h` mais recentes (a versão com `STRUCT_RECT_LIST`, `iCreateRect` e `pstGetRect`). Preserve uma cópia da versão anterior. Não substitua a lista encadeada por outra estrutura.

### A.1 — Coordenadas e dimensões

A implementação atual de `vGotoXY` envia X como linha e Y como coluna. Adotaremos X como coluna e Y como linha em toda a biblioteca. O terminal utiliza coordenadas iniciadas em 1 e a sequência ANSI recebe linha antes de coluna.

Substitua as três funções abaixo:

```c
void vGotoXY(int iX, int iY)
{
  if(iX < 1 || iY < 1) return;
  printf("%s%d;%d%s", ANSI_PREFIX_INIT, iY, iX, CUR_LINE_END);
}

void vDrawHLine(int iX, int iY, int iWidth)
{
  int ii;
  if(iX < 1 || iY < 1 || iWidth <= 0) return;
  vGotoXY(iX, iY);
  for(ii = 0; ii < iWidth; ii++)
    printf("%s", BOX_HORIZONTAL);
}

void vDrawVLine(int iX, int iY, int iHeight)
{
  int ii;
  if(iX < 1 || iY < 1 || iHeight <= 0) return;
  if(iHeight - 1 > INT_MAX - iY) return;
  for(ii = 0; ii < iHeight; ii++){
    vGotoXY(iX, iY + ii);
    printf("%s", BOX_VERTICAL);
  }
}
```

Inclua `<limits.h>` no fonte. Acrescente também a `vDrawHLine` a validação `if(iWidth - 1 > INT_MAX - iX) return;` após a primeira validação. A largura e a altura dos retângulos passam a incluir ambas as bordas. Um retângulo 8 × 5 tem interior 6 × 3; sua última coluna é X + 7 e sua última linha é Y + 4. Exigiremos pelo menos 3 × 3 para retângulos registrados, pois todos possuem interior utilizável.

Revise todas as chamadas antigas: não basta alterar `vGotoXY` isoladamente. Na aplicação RPG, troque a ordem dos argumentos que seguiam a convenção antiga e acrescente duas unidades às alturas anteriormente internas.

### A.2 — Cores: uma única fonte de valores

Hoje os campos de cor dos retângulos são inteiros, mas as macros de cor são strings. Não utilize enum como origem de uma macro textual: o pré-processador não conhece o valor de um enumerador.

Substitua as definições de cores do header pelo bloco abaixo. Preserve os nomes textuais existentes, inclusive `CIAN`, para compatibilidade. O cast para `const char *` garante o tipo esperado nas chamadas variádicas.

```c
#define COLOR_FG_BLACK   30
#define COLOR_FG_RED     31
#define COLOR_FG_GREEN   32
#define COLOR_FG_YELLOW  33
#define COLOR_FG_BLUE    34
#define COLOR_FG_MAGENTA 35
#define COLOR_FG_CYAN    36
#define COLOR_FG_WHITE   37
#define COLOR_BG_BLACK   40
#define COLOR_BG_RED     41
#define COLOR_BG_GREEN   42
#define COLOR_BG_YELLOW  43
#define COLOR_BG_BLUE    44
#define COLOR_BG_MAGENTA 45
#define COLOR_BG_CYAN    46
#define COLOR_BG_WHITE   47
#define NO_COLOR 0
#define ANSI_STRINGIFY(x) #x
#define ANSI_EXPAND(x) ANSI_STRINGIFY(x)
#define TCOLOR_BLACK ((const char *)ANSI_EXPAND(COLOR_FG_BLACK))
#define TCOLOR_RED ((const char *)ANSI_EXPAND(COLOR_FG_RED))
#define TCOLOR_GREEN ((const char *)ANSI_EXPAND(COLOR_FG_GREEN))
#define TCOLOR_YELLOW ((const char *)ANSI_EXPAND(COLOR_FG_YELLOW))
#define TCOLOR_BLUE ((const char *)ANSI_EXPAND(COLOR_FG_BLUE))
#define TCOLOR_MAGENTA ((const char *)ANSI_EXPAND(COLOR_FG_MAGENTA))
#define TCOLOR_CIAN ((const char *)ANSI_EXPAND(COLOR_FG_CYAN))
#define TCOLOR_WHITE ((const char *)ANSI_EXPAND(COLOR_FG_WHITE))
#define BGCOLOR_BLACK ((const char *)ANSI_EXPAND(COLOR_BG_BLACK))
#define BGCOLOR_RED ((const char *)ANSI_EXPAND(COLOR_BG_RED))
#define BGCOLOR_GREEN ((const char *)ANSI_EXPAND(COLOR_BG_GREEN))
#define BGCOLOR_YELLOW ((const char *)ANSI_EXPAND(COLOR_BG_YELLOW))
#define BGCOLOR_BLUE ((const char *)ANSI_EXPAND(COLOR_BG_BLUE))
#define BGCOLOR_MAGENTA ((const char *)ANSI_EXPAND(COLOR_BG_MAGENTA))
#define BGCOLOR_CIAN ((const char *)ANSI_EXPAND(COLOR_BG_CYAN))
#define BGCOLOR_WHITE ((const char *)ANSI_EXPAND(COLOR_BG_WHITE))
```

`COLOR_BG_GREEN` é o inteiro 42; `BGCOLOR_GREEN` é a string "42". Não passe um inteiro para uma função variádica que lê `const char *`. Preserve `ANSI_END` como `((const char *)0)` e os atributos textuais já existentes.

Substitua os validadores e a função de cor textual e acrescente a função numérica:

```c
static int bValidFG(int iColor)
{
  return iColor >= COLOR_FG_BLACK && iColor <= COLOR_FG_WHITE;
}

static int bValidBG(int iColor)
{
  return iColor >= COLOR_BG_BLACK && iColor <= COLOR_BG_WHITE;
}

int bIsTColor(const char *pszColor)
{
  return pszColor != NULL && strlen(pszColor) == 2 &&
         pszColor[0] == '3' && pszColor[1] >= '0' && pszColor[1] <= '7';
}

int bIsBGColor(const char *pszColor)
{
  return pszColor != NULL && strlen(pszColor) == 2 &&
         pszColor[0] == '4' && pszColor[1] >= '0' && pszColor[1] <= '7';
}

void vSetColor(int iColor)
{
  if(bValidFG(iColor) || bValidBG(iColor))
    printf("\033[%dm", iColor);
}

void vPrintColor(const char *pszColor)
{
  if(bIsTColor(pszColor) || bIsBGColor(pszColor))
    printf("\033[%sm", pszColor);
}
```

Declare `void vSetColor(int iColor);` no header. `NO_COLOR` indica ausência de resultado nas consultas, não uma cor válida. Para restaurar atributos utilize `ANSI_RESET`. Os validadores rejeitam, por exemplo, "42abc", que `atoi` aceitaria parcialmente.

### A.3 — Propriedade e validade dos retângulos

Mantenha as estruturas existentes. Torne `gstRectList` estática e inicializada com `{ NULL, NULL }`. Remova `vFreeRect`: liberar um nó sem desvinculá-lo deixa ponteiros inválidos. A lista é proprietária de todos os nós. O ponteiro devolvido por `pstGetRect` é emprestado para consulta, não deve ser alterado nem liberado pelo consumidor e deixa de ser válido quando a lista é liberada.

Substitua as funções de inicialização e liberação:

```c
void vFreeRectList(void)
{
  PSTRUCT_RECT pstWork = gstRectList.pstFirst;
  PSTRUCT_RECT pstNext;
  while(pstWork != NULL){
    pstNext = pstWork->pstNext;
    free(pstWork);
    pstWork = pstNext;
  }
  gstRectList.pstFirst = gstRectList.pstLast = NULL;
}

void vInitRectList(void)
{
  vFreeRectList();
}
```

Declare ambas com `(void)` no header. A inicialização pode ser repetida e descarta a lista anterior corretamente. Não chame `vInitRectList` durante a montagem de painéis.

Em `iCreateRect`, substitua a declaração com alocação imediata pelo seguinte início, mantendo o restante da inicialização e encadeamento original:

```c
PSTRUCT_RECT pstNew;

if(iType <= 0 || iX < 1 || iY < 1 ||
   iWidth < 3 || iHeight < 3 ||
   !bValidBG(iBGColor) || !bValidFG(iTColor)) return 1;
if(iWidth - 1 > INT_MAX - iX || iHeight - 1 > INT_MAX - iY)
  return 1;
if(pstGetRect(iType) != NULL) return 1;
pstNew = malloc(sizeof(STRUCT_RECT));
if(pstNew == NULL) return -1;
```

Retornos: 0 sucesso, 1 parâmetro inválido ou identificador duplicado, -1 falha de alocação. Em caso de falha a lista permanece intacta. Mantenha `pstGetRect` como está. Nas consultas de cor, faça uma única busca:

```c
int iGetBGColor(int iType)
{
  PSTRUCT_RECT pstRect = pstGetRect(iType);
  return pstRect != NULL ? pstRect->iBGColor : NO_COLOR;
}

int iGetTColor(int iType)
{
  PSTRUCT_RECT pstRect = pstGetRect(iType);
  return pstRect != NULL ? pstRect->iTColor : NO_COLOR;
}
```

### A.4 — Preenchimento livre e preenchimento de painéis

Não registre um retângulo para cada bloco de uma peça. Acrescente uma primitiva genérica que preenche uma área sem bordas, sem alocação e sem depender da lista. A aplicação será responsável por garantir que a área caiba no terminal.

```c
void vFillArea(int iX, int iY, int iWidth, int iHeight, int iBGColor)
{
  int iRow, iCol;
  if(iX < 1 || iY < 1 || iWidth <= 0 || iHeight <= 0 ||
     !bValidBG(iBGColor)) return;
  if(iWidth - 1 > INT_MAX - iX || iHeight - 1 > INT_MAX - iY)
    return;
  printf("%s", ANSI_RESET);
  vSetColor(iBGColor);
  for(iRow = 0; iRow < iHeight; iRow++){
    vGotoXY(iX, iY + iRow);
    for(iCol = 0; iCol < iWidth; iCol++) putchar(' ');
  }
  printf("%s", ANSI_RESET);
}

void vFillRect(int iType)
{
  PSTRUCT_RECT pstRect = pstGetRect(iType);
  if(pstRect == NULL) return;
  vFillArea(pstRect->iX + 1, pstRect->iY + 1,
            pstRect->iWidth - 2, pstRect->iHeight - 2,
            pstRect->iBGColor);
}
```

Declare `vFillArea` no header. Os laços percorrem deslocamentos a partir de zero, não coordenadas absolutas. A função escreve exatamente largura × altura espaços e não modifica a lista. `vFillRect` preenche somente o interior; naturalmente apaga textos anteriores dentro dele, portanto preencha antes de escrever os textos.

### A.5 — Molduras

Substitua `vDrawBox`. A cor de texto registrada será também a cor da moldura; seu fundo será o fundo padrão do terminal. A função não preenche o interior.

```c
void vDrawBox(int iType)
{
  PSTRUCT_RECT pstRect = pstGetRect(iType);
  int iX, iY, iW, iH;
  if(pstRect == NULL) return;
  iX = pstRect->iX;
  iY = pstRect->iY;
  iW = pstRect->iWidth;
  iH = pstRect->iHeight;
  printf("%s", ANSI_RESET);
  vSetColor(pstRect->iTColor);
  vGotoXY(iX, iY);
  printf("%s", BOX_TOP_LEFT);
  vDrawHLine(iX + 1, iY, iW - 2);
  vGotoXY(iX + (iW - 1), iY);
  printf("%s", BOX_TOP_RIGHT);
  vDrawVLine(iX, iY + 1, iH - 2);
  vDrawVLine(iX + (iW - 1), iY + 1, iH - 2);
  vGotoXY(iX, iY + (iH - 1));
  printf("%s", BOX_BOTTOM_LEFT);
  vDrawHLine(iX + 1, iY + (iH - 1), iW - 2);
  vGotoXY(iX + (iW - 1), iY + (iH - 1));
  printf("%s", BOX_BOTTOM_RIGHT);
  printf("%s", ANSI_RESET);
}
```

As primitivas de linha herdam os atributos ativos; a moldura define e restaura seus próprios atributos. Preserve os glifos Unicode existentes, assumindo um terminal UTF-8 em que cada glifo de moldura ocupa uma coluna.

### A.6 — Escrita dentro de painéis

Uma linha interna é numerada de 1 a `iHeight - 2`. O texto deve caber em `iWidth - 2` colunas. Para evitar resíduos, escreva toda a largura interna, incluindo espaços à direita. Nesta etapa, textos delimitados aceitam somente ASCII imprimível (32 a 126); isso permite medir a largura com `strlen` sem confundir bytes UTF-8 e colunas.

Substitua as duas funções pelo seguinte conjunto:

```c
static int bTextFits(const char *pszText, int iWidth)
{
  const unsigned char *p;
  if(pszText == NULL || iWidth <= 0) return 0;
  if(strlen(pszText) > (size_t)iWidth) return 0;
  for(p = (const unsigned char *)pszText; *p; p++)
    if(*p < 32 || *p > 126) return 0;
  return 1;
}

static int iDrawText(int iType, const char *pszText, int iLine,
                     int bCentered)
{
  PSTRUCT_RECT pstRect = pstGetRect(iType);
  int iWidth, iLen, iLeft, ii;
  if(pstRect == NULL) return 1;
  iWidth = pstRect->iWidth - 2;
  if(iLine < 1 || iLine > pstRect->iHeight - 2 ||
     !bTextFits(pszText, iWidth)) return 1;
  iLen = (int)strlen(pszText);
  iLeft = bCentered ? (iWidth - iLen) / 2 : 0;
  vGotoXY(pstRect->iX + 1, pstRect->iY + iLine);
  printf("%s", ANSI_RESET);
  vSetColor(pstRect->iBGColor);
  vSetColor(pstRect->iTColor);
  for(ii = 0; ii < iLeft; ii++) putchar(' ');
  printf("%s", pszText);
  for(ii = 0; ii < iWidth - iLeft - iLen; ii++) putchar(' ');
  printf("%s", ANSI_RESET);
  return 0;
}

int iDrawLine(int iType, const char *pszText, int iLine)
{
  return iDrawText(iType, pszText, iLine, 0);
}

int iDrawCentered(int iType, const char *pszText, int iLine)
{
  return iDrawText(iType, pszText, iLine, 1);
}
```

A função auxiliar é privada (`static`). Retorno 1 significa que nada foi escrito. Uma string vazia limpa a linha interna sem tocar nas bordas. Não use `vClearLine` para limpar uma linha de painel.

### A.7 — Consolidação das funções de impressão

As funções abaixo continuam disponíveis para outros projetos. Substitua as implementações indicadas. As funções variádicas recebem somente argumentos `const char *`, terminados por `ANSI_END`. Use as macros fornecidas, não inteiros ou `NULL` sem tipo. O texto é dado literal, nunca uma string de formato. Atributos desconhecidos são ignorados.

```c
static void vApplyAttr(const char *pszAttr)
{
  if(bIsTColor(pszAttr) || bIsBGColor(pszAttr))
    vPrintColor(pszAttr);
  else if(strcmp(pszAttr, BOLD_TEXT) == 0 ||
          strcmp(pszAttr, DIM_TEXT) == 0 ||
          strcmp(pszAttr, ITALIC_TEXT) == 0 ||
          strcmp(pszAttr, UNDERLINE_TEXT) == 0 ||
          strcmp(pszAttr, INVERTION_TEXT) == 0 ||
          strcmp(pszAttr, TAXED_TEXT) == 0)
    printf("%s", pszAttr);
}

void vPrintFormatted(const char *pszText, ...)
{
  va_list args;
  const char *pszAttr;
  if(pszText == NULL) return;
  printf("%s", ANSI_RESET);
  va_start(args, pszText);
  while((pszAttr = va_arg(args, const char *)) != ANSI_END)
    vApplyAttr(pszAttr);
  va_end(args);
  printf("%s%s", pszText, ANSI_RESET);
}

void vPrintCentered(const char *pszText, int iWidth, ...)
{
  va_list args;
  const char *pszAttr;
  int iLen, iLeft, ii;
  if(!bTextFits(pszText, iWidth)) return;
  iLen = (int)strlen(pszText);
  iLeft = (iWidth - iLen) / 2;
  printf("%s", ANSI_RESET);
  va_start(args, iWidth);
  while((pszAttr = va_arg(args, const char *)) != ANSI_END)
    vApplyAttr(pszAttr);
  va_end(args);
  for(ii = 0; ii < iLeft; ii++) putchar(' ');
  printf("%s", pszText);
  for(ii = 0; ii < iWidth - iLen - iLeft; ii++) putchar(' ');
  printf("%s", ANSI_RESET);
}

void vPrintLine(const char *pszText, int bNewLine)
{
  if(pszText == NULL) return;
  printf("%s", pszText);
  if(bNewLine) putchar('\n');
}

void vPrintSeparator(char cChar, int iWidth)
{
  int ii;
  if(iWidth <= 0 || cChar < 32 || cChar > 126) return;
  for(ii = 0; ii < iWidth; ii++) putchar(cChar);
  putchar('\n');
}

void vPrintProgress(int iPercent)
{
  if(iPercent < 0) iPercent = 0;
  if(iPercent > 100) iPercent = 100;
  printf("Progresso: %3d%%\r", iPercent);
  fflush(stdout);
}

void vPrintBar(int iValue, int iMax, int iWidth, const char *pszColor)
{
  int iFull, ii;
  if(!bIsBGColor(pszColor) || iMax <= 0 || iWidth <= 0) return;
  if(iWidth > 100) iWidth = 100;
  if(iValue < 0) iValue = 0;
  if(iValue > iMax) iValue = iMax;
  iFull = (int)(((double)iValue / iMax) * iWidth);
  printf("%s[", ANSI_RESET);
  vPrintColor(pszColor);
  for(ii = 0; ii < iFull; ii++) putchar(' ');
  printf("%s", ANSI_RESET);
  for(ii = iFull; ii < iWidth; ii++) putchar(' ');
  putchar(']');
}
```

`vPrintCentered` escreve exatamente a largura solicitada sem quebra de linha, preservando o comportamento da versão mais recente. A barra conserva o limite de 100 células internas, mas não precisa alocar memória. A substituição de `snprintf` em `vPrintProgress` também permite compilar em C89. O flush permanece nessa função de progresso, mas não nas primitivas de desenho: o consumidor decide quando apresentar um quadro completo.

### A.8 — Separação da aplicação anterior e revisão do header

Retire `vUpdateHP`, `vUpdateStatus` e as macros `RECT_TYPE_TITLE`, `TITLE_BOX_INITX`, `FIRST_COL`, `STATUS_BOX_INITX`, `HP_BOX_INITX` e `HP_BOX_COL` da biblioteca. Preserve-as, se necessário, no projeto RPG, adaptando suas coordenadas e usando escrita delimitada para evitar resíduos. Não são responsabilidades genéricas da Terminal Utils.

Mantenha as funções de cursor existentes (`vShowCursor`, `vSaveCursor`, `vRestoreCursor`, `vClearLine`, `vClearScreen`). Em `vClearScreen`, emita `ANSI_RESET` antes de limpar a tela, para não herdar um fundo anterior. Mantenha os protótipos das funções genéricas e acrescente os novos já indicados. Organize as funções auxiliares estáticas antes de suas utilizações. Não exponha a lista global no header.

As operações gráficas que aplicam atributos próprios terminam em reset (estado padrão, não restauração de um estado arbitrário anterior). O cursor permanece na posição resultante da escrita; não há preservação automática. A aplicação deve utilizar posicionamento explícito. Não implementaremos clipping ou detecção de tamanho do terminal nesta etapa: use uma janela suficientemente grande.

### A.9 — Validação obrigatória antes do Tetris

Crie temporariamente um programa de teste independente. Compile com `gcc -std=c89 -pedantic -Wall -Wextra -Wformat=2 -I. teste_terminal.c terminal_utils.c -o teste_terminal`. Utilize um terminal Linux com UTF-8.

Execute os seguintes casos, verificando os resultados antes de prosseguir:

| Operação | Resultado esperado |
|---|---|
| `vGotoXY(15,4)` seguido de texto | Coluna 15, linha 4; sequência `ESC[4;15H` |
| Registrar painel 1 em (5,3), 8 × 5, fundo azul, texto branco | Cantos em (5,3), (12,3), (5,7), (12,7); interior 6 × 3 |
| `vDrawBox(1)` e `vFillRect(1)` | Bordas preservadas, interior azul |
| `iDrawLine(1,"ABCDEF",1)` e depois `iDrawLine(1,"OK",1)` | `OK` seguido de quatro espaços azuis |
| `iDrawCentered(1,"AB",2)` | Dois espaços, AB, dois espaços; fundo uniforme |
| Texto com 7 caracteres, linha 0 ou 4, texto nulo ou com quebra de linha | Retorno 1, nenhuma alteração |
| `vFillArea(20,5,2,1,COLOR_BG_MAGENTA)` | Dois espaços roxos, sem registro de painel |
| Criar painel 1 novamente, criar painel 2 com dimensão 2 ou cor inválida | Retorno 1, lista intacta |
| `vPrintFormatted("100% OK",TCOLOR_GREEN,ANSI_END)` | Texto literal, sem interpretação de `%` |
| Validar `NULL`, "42abc", "42" | Respectivamente inválido, inválido, fundo válido |
| Barra com 0, 50 e 100 de um máximo 100 e largura 10 | 0, 5 e 10 espaços coloridos |
| Liberar lista duas vezes, recriar painel 1 e liberar novamente | Sem falha; consultas após liberação retornam NULL ou NO_COLOR |

Verifique também o painel mínimo 3 × 3, com exatamente uma célula interna. Ao terminar, restaure atributos, mostre o cursor e faça `fflush(stdout)`. Se disponível, execute o teste com Valgrind para verificar acessos inválidos e vazamentos. Não prossiga com falhas conhecidas.

## Parte B — Organização do projeto

Crie um novo diretório, sem alterar o projeto RPG original:

```text
tetris/
├── main.c
├── tetris.c
├── tetris.h
├── terminal_utils.c
├── terminal_utils.h
└── Makefile
```

Copie a biblioteca consolidada. `tetris.c` contém a representação e apresentação do jogo; `main.c` organiza a demonstração; `tetris.h` expõe os contratos do jogo. A biblioteca não inclui `tetris.h` e não conhece peças ou regras. Utilize o Makefile abaixo (as linhas de receita começam com TAB):

```makefile
CC = gcc
CFLAGS = -std=c89 -pedantic -Wall -Wextra -Wformat=2 -I.
OBJ = main.o tetris.o terminal_utils.o

tetris: $(OBJ)
	$(CC) $(OBJ) -o $@

main.o: main.c tetris.h terminal_utils.h
tetris.o: tetris.c tetris.h terminal_utils.h
terminal_utils.o: terminal_utils.c terminal_utils.h

.PHONY: clean
clean:
	rm -f $(OBJ) tetris
```

## Parte C — Interface estática

Defina no header do jogo:

```c
#define BOARD_WIDTH 10
#define BOARD_HEIGHT 20
#define CELL_WIDTH 2

typedef enum ENUM_PANEL {
  PANEL_TITLE = 1,
  PANEL_BOARD,
  PANEL_NEXT,
  PANEL_SCORE,
  PANEL_CONTROLS
} ENUM_PANEL;

int iCreateInterface(void);
void vDrawInterface(void);
```

Utilize a seguinte disposição de referência (coordenadas do terminal, dimensões externas):

| Painel | X | Y | Largura | Altura | Fundo | Texto/moldura |
|---|---:|---:|---:|---:|---|---|
| TITLE | 2 | 2 | 43 | 3 | Azul | Branco |
| BOARD | 2 | 5 | 22 | 22 | Preto | Ciano |
| NEXT | 25 | 5 | 20 | 8 | Preto | Magenta |
| SCORE | 25 | 13 | 20 | 6 | Preto | Amarelo |
| CONTROLS | 25 | 19 | 20 | 8 | Preto | Verde |

Use um terminal de pelo menos 46 colunas × 29 linhas. O tabuleiro tem interior de 20 caracteres × 20 linhas, representando 10 × 20 células lógicas. Cada célula usa dois espaços coloridos consecutivos.

`iCreateInterface` registra os cinco painéis uma única vez. Retorne 0 se todos forem criados, diferente de zero caso contrário; em caso de falha libere a lista parcial. `vDrawInterface` desenha e preenche os painéis e escreve seus títulos e valores iniciais. Use as funções da biblioteca, não sequências ANSI duplicadas no jogo.

O painel TITLE contém TETRIS centralizado; NEXT contém o título na primeira linha interna; SCORE contém SCORE, 000000, LINES: 0 e LEVEL: 1; CONTROLS contém CONTROLES, A/D: Mover, W: Girar, S: Descer, P: Pausar, Q: Sair. Os controles são apenas ilustrativos neste exercício.

## Parte D — Representação das peças

Utilize matrizes 4 × 4, indexadas a partir de zero. Um 1 representa uma célula ocupada; um 0 representa ausência de bloco. Cada peça contém exatamente quatro valores 1. As matrizes abaixo são fornecidas para que o foco seja sua utilização, não sua descoberta.

```c
#define PIECE_SIZE 4

typedef enum ENUM_PIECE {
  PIECE_I = 0, PIECE_O, PIECE_T, PIECE_S,
  PIECE_Z, PIECE_J, PIECE_L, PIECE_COUNT
} ENUM_PIECE;

typedef struct STRUCT_PIECE {
  int iMatrix[PIECE_SIZE][PIECE_SIZE];
  int iX;
  int iY;
  int iColor;
} STRUCT_PIECE, *PSTRUCT_PIECE;
```

Em `tetris.c`, utilize os modelos abaixo, na mesma ordem da enumeração:

```c
static const int gaiPieces[PIECE_COUNT][PIECE_SIZE][PIECE_SIZE] = {
  {{0,0,0,0},{1,1,1,1},{0,0,0,0},{0,0,0,0}}, /* I */
  {{0,1,1,0},{0,1,1,0},{0,0,0,0},{0,0,0,0}}, /* O */
  {{0,1,0,0},{1,1,1,0},{0,0,0,0},{0,0,0,0}}, /* T */
  {{0,1,1,0},{1,1,0,0},{0,0,0,0},{0,0,0,0}}, /* S */
  {{1,1,0,0},{0,1,1,0},{0,0,0,0},{0,0,0,0}}, /* Z */
  {{1,0,0,0},{1,1,1,0},{0,0,0,0},{0,0,0,0}}, /* J */
  {{0,0,1,0},{1,1,1,0},{0,0,0,0},{0,0,0,0}}  /* L */
};

static const int gaiColors[PIECE_COUNT] = {
  COLOR_BG_CYAN, COLOR_BG_YELLOW, COLOR_BG_MAGENTA,
  COLOR_BG_GREEN, COLOR_BG_RED, COLOR_BG_BLUE, COLOR_BG_WHITE
};
```

A peça L será branca, pois a paleta ANSI básica não possui laranja. A cor é independente da forma. Implemente:

```c
int iInitPiece(PSTRUCT_PIECE pstPiece, int iType, int iX, int iY);
```

Valide ponteiro e tipo (0 até `PIECE_COUNT - 1`); retorne 1 sem alterar a estrutura em caso de erro. Em caso de sucesso copie a matriz escolhida (por laços ou `memcpy`), atribua cor e posição e retorne 0. Os modelos são imutáveis: alterações futuras devem ocorrer somente na cópia da peça. A posição representa a origem da matriz no tabuleiro, não necessariamente o primeiro bloco ocupado. Não precisamos armazenar o tabuleiro como matriz de ocupação ainda.

## Parte E — Desenho de células e peças

### E.1 — Conversão de coordenadas

O jogo utiliza coordenadas lógicas iniciadas em zero. A biblioteca utiliza coordenadas do terminal iniciadas em um. Consulte o painel BOARD com `pstGetRect` e converta:

```text
Xterminal = Xpainel + 1 + Xlogico * CELL_WIDTH
Yterminal = Ypainel + 1 + Ylogico
```

Com o painel em (2,5), a célula (0,0) começa em (3,6); a célula (3,4) começa em (9,10); a última célula (9,19) começa em (21,25) e ocupa também a coluna 22. A borda direita permanece na coluna 23.

Implemente `void vDrawCell(int iX, int iY, int iColor);`. Valide os limites lógicos antes da conversão, verifique a existência do painel e utilize `vFillArea` com largura 2 e altura 1. Não registre um retângulo por célula.

### E.2 — Desenho da matriz

Implemente `void vDrawPiece(const STRUCT_PIECE *pstPiece);`.

Percorra as quatro linhas e quatro colunas. Para cada valor 1, desenhe a célula em `(pstPiece->iX + iCol, pstPiece->iY + iRow)`, com a cor da peça. Ignore os zeros: eles não representam espaços a serem apagados. Um ponteiro nulo não produz saída. Para esta demonstração, aceite origens não negativas dentro do tabuleiro e posições previamente escolhidas de modo que todos os blocos ocupados caibam nele; `vDrawCell` protege os limites. Não implemente ainda a validação de colisão de uma peça inteira.

Exemplo: a peça T na origem (3,4) ocupa (4,4), (3,5), (4,5), (5,5). Alterar a origem para (5,8) não altera a matriz, apenas as posições resultantes.

### E.3 — Próxima peça

Implemente `void vDrawNext(const STRUCT_PIECE *pstPiece);`. Reutilize a mesma representação matricial, mas não chame `vDrawCell`, pois ela desenha especificamente no tabuleiro. Consulte PANEL_NEXT e desenhe os blocos diretamente com `vFillArea`. Reserve a primeira linha interna para o título; centralize a área de 8 caracteres × 4 linhas correspondente à matriz abaixo dele. Ignore as coordenadas X e Y da peça nesse painel. Antes de desenhar, limpe somente essa área de prévia com o fundo do painel, preservando título e bordas. Um ponteiro nulo não produz saída.

## Parte F — Integração e demonstração

No `main`, inicialize a lista, registre os painéis e trate falhas. Limpe a tela uma vez, esconda o cursor, desenhe a interface e inicialize as peças. Demonstre os sete modelos em posições válidas e sem sobreposição, por exemplo:

| Peça | Origem lógica X | Origem lógica Y |
|---|---:|---:|
| I | 0 | 0 |
| O | 6 | 0 |
| T | 0 | 4 |
| S | 6 | 4 |
| Z | 0 | 8 |
| J | 6 | 8 |
| L | 3 | 12 |

Inicialize uma peça adicional para NEXT. Faça `fflush(stdout)` após concluir o desenho. A demonstração é estática: não utilize laços de animação nem simule gravidade. Posicione o cursor abaixo da interface, restaure os atributos, mostre o cursor e aguarde Enter com `getchar()` (modo canônico normal). Libere a lista e finalize. Em qualquer caminho de erro, libere os recursos e restaure o terminal caso tenha alterado sua apresentação.

Faça um segundo teste com a peça T em outra posição válida (pode ser outra execução). Confirme que sua forma não muda e que as molduras e painéis permanecem intactos. Não é necessário apagar a posição anterior nesta etapa; o próximo exercício tratará da atualização entre estados.

## Critérios de conclusão

- Parte A aplicada conforme os contratos fornecidos e validada isoladamente.
- Projeto compilável pelo Makefile, sem avisos com as opções indicadas.
- Biblioteca independente das regras e estruturas do Tetris.
- Cinco painéis registrados, sem criação de nós por bloco.
- Sete modelos com quatro células ocupadas cada, sem modificar os modelos originais.
- Conversão correta de coordenadas e representação de cada célula por dois espaços coloridos.
- Prévia NEXT independente da posição lógica da peça no tabuleiro.
- Nenhuma escrita sobre as bordas, recursos liberados e terminal restaurado ao final.

Entregue os seis arquivos do projeto e, separadamente, o programa de validação da Parte A. A disposição e as cores da interface podem variar, desde que os limites e contratos sejam respeitados. A liberdade de implementação das Partes B a F não se estende aos contratos consolidados da Parte A.

No Exercício 6, utilizaremos esta base para movimentar e rotacionar peças, mantendo a Terminal Utils como infraestrutura de apresentação. A entrada de teclado será acrescentada posteriormente como uma nova capacidade da biblioteca.
