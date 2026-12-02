# Gabarito 6 — Movimentação e rotação dos tetraminós

## Orientação ao professor

Este gabarito acompanha o `exercicio6.md`, baseado no commit `d579ddee` do projeto Daraki164/tetris. Apresenta uma resposta de referência para as partes B a F e critérios para avaliar a implementação efetivamente entregue. Não constitui uma exigência de reprodução literal dos fontes.

A Parte A do enunciado já fornece as adequações obrigatórias. Não é necessário reproduzi-las aqui: verifique seu checklist antes de avaliar as funcionalidades novas. Em particular, a origem lógica deve ser zero, as dimensões dos retângulos devem incluir as bordas e NEXT deve ser independente de BOARD. Se esses contratos ainda estiverem incorretos, corrija-os antes de atribuir um defeito ao algoritmo de movimento ou rotação.

Classificação adotada:

- **Imprescindível:** comportamento ou contrato necessário para a continuidade do projeto. Sua violação constitui erro.
- **Aceitável:** implementação alternativa que preserva os contratos e resultados.
- **Recomendação:** melhoria de legibilidade, organização ou eficiência; não constitui erro isoladamente.

Os exemplos assumem as funções e macros consolidadas no enunciado. São trechos integráveis, não um projeto completo substituto do trabalho do aluno.

---

## B — Movimentação lógica

### Resposta de referência

Em `tetris.h`:

```c
void vMovePiece(PSTRUCT_PIECE pstPiece, int iDX, int iDY);
```

Em `tetris.c`:

```c
void vMovePiece(PSTRUCT_PIECE pstPiece, int iDX, int iDY)
{
  if(pstPiece == NULL) return;

  pstPiece->iX += iDX;
  pstPiece->iY += iDY;
}
```

A posição representa a origem da matriz da peça no tabuleiro, não a posição do cursor. O deslocamento é relativo. A conversão para caracteres permanece em `vDrawCell()`.

### Avaliação

| Situação | Classificação | Orientação de correção |
|---|---|---|
| Atualizar X e Y por deslocamentos relativos | Imprescindível | Conferir valores antes e depois da chamada. |
| Multiplicar X por `CELL_WIDTH` durante o movimento | Erro | Remover a conversão física da lógica; ela pertence ao desenho. |
| Alterar a matriz ou a cor ao mover | Erro | Restringir a alteração aos campos de posição. |
| Imprimir ou apagar dentro da operação lógica | Erro de separação | Transferir a apresentação para a rotina de atualização. |
| Usar funções separadas para cada direção | Aceitável | Desde que representem deslocamentos lógicos equivalentes. |
| Retornar código de sucesso em vez de `void` | Aceitável | Preservar o tratamento de ponteiro nulo. |

Teste: partir de `(3,4)`, aplicar `(1,0)`, `(0,1)` e `(-1,0)`. Os resultados são `(4,4)`, `(4,5)` e `(3,5)`. A matriz, o tipo e a cor devem permanecer iguais. Os deslocamentos utilizados são pequenos e válidos; não se exige validação de colisões nesta etapa.

---

## C — Rotação dos tetraminós

### C.1 — Tipo associado à peça

Acrescentar à estrutura existente, após a declaração de `ENUM_PIECE`:

```c
typedef struct STRUCT_PIECE {
  int iMatrix[PIECE_SIZE][PIECE_SIZE];
  int iX;
  int iY;
  int iColor;
  ENUM_PIECE eType;
} STRUCT_PIECE, *PSTRUCT_PIECE;
```

Em `iInitPiece()`, após validar o índice e inicializar a peça:

```c
pstPiece->eType = (ENUM_PIECE)iType;
```

O tipo deve acompanhar a peça durante toda a sua existência. Não deve ser inferido pela cor, nem pela matriz atual.

### C.2 — Resposta de referência

Em `tetris.h`:

```c
void vRotatePiece(PSTRUCT_PIECE pstPiece);
```

Em `tetris.c` (com `<string.h>` disponível):

```c
void vRotatePiece(PSTRUCT_PIECE pstPiece)
{
  int aiDest[PIECE_SIZE][PIECE_SIZE] = {{0}};
  int iN, iRow, iCol;

  if(pstPiece == NULL) return;
  if(pstPiece->eType < PIECE_I ||
     pstPiece->eType >= PIECE_COUNT) return;
  if(pstPiece->eType == PIECE_O) return;

  iN = (pstPiece->eType == PIECE_I) ? 4 : 3;

  for(iRow = 0; iRow < iN; iRow++)
    for(iCol = 0; iCol < iN; iCol++)
      aiDest[iCol][iN - 1 - iRow] =
        pstPiece->iMatrix[iRow][iCol];

  memcpy(pstPiece->iMatrix, aiDest, sizeof(aiDest));
}
```

A matriz temporária impede a destruição de valores ainda não lidos. Para T, S, Z, J e L, somente a região superior esquerda 3 × 3 é rotacionada; o restante permanece zero. I utiliza 4 × 4. O não sofre transformação. A posição lógica, a cor e o tipo não são modificados.

### C.3 — Matrizes esperadas

Cada grupo separado por `/` representa uma linha da matriz 4 × 4. A tabela parte das matrizes iniciais do repositório. A rotação é horária.

| Peça | 0° | 90° | 180° | 270° |
|---|---|---|---|---|
| I | `0000/1111/0000/0000` | `0010/0010/0010/0010` | `0000/0000/1111/0000` | `0100/0100/0100/0100` |
| O | `0110/0110/0000/0000` | `0110/0110/0000/0000` | `0110/0110/0000/0000` | `0110/0110/0000/0000` |
| T | `0100/1110/0000/0000` | `0100/0110/0100/0000` | `0000/1110/0100/0000` | `0100/1100/0100/0000` |
| S | `0110/1100/0000/0000` | `0100/0110/0010/0000` | `0000/0110/1100/0000` | `1000/1100/0100/0000` |
| Z | `1100/0110/0000/0000` | `0010/0110/0100/0000` | `0000/1100/0110/0000` | `0100/1100/1000/0000` |
| J | `1000/1110/0000/0000` | `0110/0100/0100/0000` | `0000/1110/0010/0000` | `0100/0100/1100/0000` |
| L | `0010/1110/0000/0000` | `0100/0100/0110/0000` | `0000/1110/1000/0000` | `1100/0100/0100/0000` |

Em I, as orientações 0° e 180° são horizontais, mas ocupam linhas diferentes; 90° e 270° são verticais, em colunas diferentes. Isso é consequência do centro escolhido, não um erro. Não se deve normalizar a matriz deslocando os blocos para o canto superior esquerdo após cada rotação.

### C.4 — Avaliação e diagnóstico

| Situação | Classificação | Como orientar a correção |
|---|---|---|
| Rotacionar todas as peças em 4 × 4 | Erro | Escolher a região de acordo com o tipo. |
| Rotacionar I em 3 × 3 | Erro | Utilizar os quatro índices de cada dimensão. |
| Deslocar O durante a rotação | Erro | Preservar sua matriz e posição. |
| Sobrescrever a matriz durante a leitura sem algoritmo seguro | Erro | Usar matriz temporária ou permutação correta por ciclos. |
| Produzir rotação anti-horária | Erro para a operação solicitada | Conferir a transformação de `(linha,coluna)` para `(coluna,N-1-linha)`. |
| Perder ou acrescentar blocos | Erro | Contar os valores 1 e verificar todos os elementos. |
| Alterar X/Y para compensar a rotação | Erro nesta etapa | Preservar a origem lógica; wall kicks não fazem parte do exercício. |
| Usar `switch`, funções auxiliares ou rotação in-place correta | Aceitável | Conferir todas as orientações, não apenas o retorno após quatro chamadas. |
| Utilizar estados precomputados | Parcialmente aceitável | Pode produzir o resultado correto, mas não demonstra a transformação de matrizes exigida em C.2; solicitar também o algoritmo. |

Se a peça T girar para o lado errado, teste inicialmente uma única célula: `(0,1)` deve ir para `(1,2)` na região 3 × 3. Se o resultado possuir quatro blocos mas a forma estiver incorreta, compare as matrizes intermediárias com a tabela. Quatro rotações que retornam à origem não provam, isoladamente, que o algoritmo está correto.

---

## D — Apagamento e atualização visual

### Resposta de referência

Em `tetris.h`:

```c
void vErasePiece(const STRUCT_PIECE *pstPiece);
```

Em `tetris.c`:

```c
void vErasePiece(const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol, iBGColor;

  if(pstPiece == NULL) return;
  iBGColor = iGetBGColor(PANEL_BOARD);
  if(iBGColor == NO_COLOR) return;

  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol])
        vDrawCell(pstPiece->iX + iCol,
                  pstPiece->iY + iRow, iBGColor);
}
```

A função percorre a representação anterior, utiliza a mesma conversão de coordenadas de `vDrawPiece()` e restaura a cor de fundo do tabuleiro. Não altera a peça.

Exemplo de atualização:

```c
vErasePiece(&stPiece);
vMovePiece(&stPiece, 1, 0);
vDrawPiece(&stPiece);
fflush(stdout);
```

Para rotacionar, substituir a chamada de movimento por `vRotatePiece(&stPiece)`.

Uma alternativa igualmente válida é guardar `STRUCT_PIECE stAnterior = stPiece;`, atualizar a peça ativa, apagar `stAnterior` e desenhar a nova peça. A atribuição entre estruturas copia também a matriz incorporada.

### Avaliação

| Situação | Classificação | Como orientar a correção |
|---|---|---|
| Apagar a peça depois de alterar sua posição, sem guardar o estado anterior | Erro | Apagar antes da alteração ou preservar uma cópia completa. |
| Apagar usando a matriz já rotacionada | Erro | Utilizar a orientação anterior. |
| Apagar com preto fixo | Erro de contrato | Obter a cor de fundo de BOARD. Testar com fundo diferente de preto. |
| Alterar permanentemente `iColor` para apagar | Erro | Passar a cor de fundo apenas à operação de desenho. |
| Limpar a tela inteira ou redesenhar todos os painéis a cada ação | Erro de escopo | Atualizar somente as células necessárias. |
| Apagar todo o interior de BOARD a cada ação | Resultado visual possível, mas inadequado ao objetivo | Restringir a atualização à representação anterior; não será suficiente quando houver blocos consolidados. |
| Usar uma rotina compartilhada de desenho com parâmetro de cor | Aceitável | Preservar as responsabilidades e o estado da peça. |
| Atualizar apenas as diferenças entre as células antigas e novas | Aceitável | Garantir que nenhuma célula antiga indevida permaneça visível. |

O apagamento por cor de fundo é correto neste exercício porque BOARD não possui blocos consolidados. Não exigir ainda restauração a partir de uma matriz de ocupação.

---

## E — Demonstração automatizada

### Exemplo de integração

O exemplo abaixo pode substituir o demonstrador de `main.c` após a Parte A e a implementação das funções anteriores. Não é necessário que o aluno reproduza a mesma sequência de chamadas ou os mesmos auxiliares, desde que demonstre os comportamentos solicitados.

```c
#include <stdio.h>
#include <unistd.h>
#include <terminal_utils.h>
#include <tetris.h>

static void vPresent(const STRUCT_PIECE *pstPiece)
{
  vDrawPiece(pstPiece);
  fflush(stdout);
  sleep(1);
}

static void vMoveDemo(PSTRUCT_PIECE pstPiece, int iDX, int iDY)
{
  vErasePiece(pstPiece);
  vMovePiece(pstPiece, iDX, iDY);
  vPresent(pstPiece);
}

static void vRotateDemo(PSTRUCT_PIECE pstPiece)
{
  vErasePiece(pstPiece);
  vRotatePiece(pstPiece);
  vPresent(pstPiece);
}

int main(void)
{
  STRUCT_PIECE stPiece, stNext;
  int iType, ii, iRet = 1;
  const int aiTypes[] = {
    PIECE_I, PIECE_O, PIECE_S, PIECE_Z, PIECE_J, PIECE_L
  };

  vClearScreen();
  vShowCursor(0);
  vInitRectList();
  if(iCreateInterface()) goto cleanup;
  vDrawInterface();

  if(iInitPiece(&stPiece, PIECE_T, 3, 4)) goto cleanup;
  if(iInitPiece(&stNext, PIECE_I, 0, 0)) goto cleanup;
  vDrawNext(&stNext);
  vPresent(&stPiece);

  vMoveDemo(&stPiece, 1, 0);
  vMoveDemo(&stPiece, 0, 1);
  vRotateDemo(&stPiece);
  vMoveDemo(&stPiece, -1, 0);
  for(ii = 0; ii < 3; ii++) vRotateDemo(&stPiece);
  vErasePiece(&stPiece);

  if(iInitPiece(&stNext, PIECE_O, 0, 0)) goto cleanup;
  vDrawNext(&stNext);

  for(iType = 0; iType < (int)(sizeof(aiTypes) / sizeof(aiTypes[0]));
      iType++) {
    if(iInitPiece(&stPiece, aiTypes[iType], 3, 4)) goto cleanup;
    vPresent(&stPiece);
    for(ii = 0; ii < 4; ii++) vRotateDemo(&stPiece);
    vErasePiece(&stPiece);
  }

  iRet = 0;
cleanup:
  printf("%s", ANSI_RESET);
  vShowCursor(1);
  vGotoXY(1, 28);
  fflush(stdout);
  vFreeRectList();
  return iRet;
}
```

A linha 28 está abaixo dos painéis definidos na Parte A. O exemplo pressupõe um terminal suficientemente grande para a interface. Se o aluno alterar o leiaute, deverá adaptar a posição final do cursor. `sleep()` é utilizado apenas para tornar as etapas observáveis no Linux; não é gravidade.

### Estados esperados de T

| Etapa | X | Y | Orientação |
|---|---:|---:|---:|
| Inicial | 3 | 4 | 0° |
| Direita | 4 | 4 | 0° |
| Baixo | 4 | 5 | 0° |
| Rotação | 4 | 5 | 90° |
| Esquerda | 3 | 5 | 90° |
| Rotação | 3 | 5 | 180° |
| Rotação | 3 | 5 | 270° |
| Rotação | 3 | 5 | 0° |

O painel NEXT não deve acompanhar as mudanças de posição ou orientação da peça ativa. Deve ser possível trocar sua peça independentemente.

Aceitar sequências alternativas, funções auxiliares diferentes e outros intervalos perceptíveis. É imprescindível que todos os sete tipos sejam demonstrados, que a interface seja construída uma única vez, que não haja resíduos e que o programa encerre sem intervenção. Não exigir teclado, gravidade ou colisões.

---

## F — Testes e entrega

### F.1 — Teste lógico de referência

O professor pode utilizar este auxiliar em um programa de teste separado, sem inicializar a interface. O teste não depende do desenho do terminal.

```c
#include <string.h>
#include <tetris.h>

static int iTestPiece(int iType)
{
  STRUCT_PIECE stPiece, stOrig;
  int ii, iRow, iCol, iCount, iValue;

  if(iInitPiece(&stPiece, iType, 3, 4)) return 1;
  stOrig = stPiece;

  vMovePiece(&stPiece, 1, 0);
  if(stPiece.iX != 4 || stPiece.iY != 4) return 2;
  vMovePiece(&stPiece, -1, 0);
  if(stPiece.iX != 3 || stPiece.iY != 4 ||
     stPiece.iColor != stOrig.iColor ||
     stPiece.eType != stOrig.eType ||
     memcmp(stPiece.iMatrix, stOrig.iMatrix,
            sizeof(stPiece.iMatrix)) != 0) return 3;

  for(ii = 0; ii < 4; ii++) {
    vRotatePiece(&stPiece);
    iCount = 0;
    for(iRow = 0; iRow < PIECE_SIZE; iRow++)
      for(iCol = 0; iCol < PIECE_SIZE; iCol++) {
        iValue = stPiece.iMatrix[iRow][iCol];
        if(iValue != 0 && iValue != 1) return 4;
        iCount += iValue;
        if(iType != PIECE_I && iType != PIECE_O &&
           (iRow == 3 || iCol == 3) && iValue) return 5;
      }
    if(iCount != 4) return 6;
    if(stPiece.iX != stOrig.iX || stPiece.iY != stOrig.iY ||
       stPiece.iColor != stOrig.iColor ||
       stPiece.eType != stOrig.eType) return 7;
    if(iType == PIECE_O &&
       memcmp(stPiece.iMatrix, stOrig.iMatrix,
              sizeof(stPiece.iMatrix)) != 0) return 8;
  }

  if(memcmp(stPiece.iMatrix, stOrig.iMatrix,
            sizeof(stPiece.iMatrix)) != 0) return 9;
  return 0;
}
```

Executar para os índices de `PIECE_I` até `PIECE_COUNT - 1`. Retorno zero indica aprovação nesses testes. Complementar obrigatoriamente com a comparação das orientações intermediárias da tabela C.3, pois o teste acima não distingue, por exemplo, rotação horária de anti-horária. Testar também deslocamento vertical, ponteiros nulos e os índices inválidos da Parte A. Comparar campos e matrizes, não a representação binária da estrutura inteira, que pode conter padding.

### F.2 — Roteiro de avaliação visual

| Teste | Resultado imprescindível | Diagnóstico em caso de falha |
|---|---|---|
| Origem `(0,0)` e extremo `(9,19)` | Células dentro da moldura | Rever conversão lógica/física. |
| Movimento com sobreposição parcial | Apenas quatro blocos atuais | Conferir ordem de apagamento e desenho. |
| Rotação de T e I | Forma e posição conforme C.3 | Separar erro de matriz de erro de apresentação. |
| Rotação de O | Aparência invariável | Conferir identificação do tipo. |
| Fundo de BOARD diferente de preto | Apagamento restaura o fundo | Rever obtenção da cor do painel. |
| Troca de NEXT | Título, moldura e quatro blocos preservados | Conferir limpeza interna e espaçamento horizontal. |
| Encerramento | Cursor visível, atributos restaurados e lista liberada | Conferir caminhos de sucesso e erro. |
| Compilação | `make clean && make` e compilação incremental | Conferir dependências e contratos da Parte A. |

### F.3 — Checklist de aprovação

- [ ] Adequações obrigatórias da Parte A verificadas.
- [ ] Movimento relativo independente do terminal.
- [ ] Tipo armazenado e inicializado corretamente.
- [ ] Rotação horária correta para os sete tipos.
- [ ] Quatro blocos preservados em cada orientação.
- [ ] Posição, cor e tipo preservados durante a rotação.
- [ ] Apagamento utiliza o estado anterior e a cor de fundo correta.
- [ ] Nenhum resíduo visual; painéis preservados.
- [ ] NEXT independente da peça ativa.
- [ ] Demonstração automatizada completa e encerramento correto.
- [ ] Fontes e Makefile entregues no repositório.

## Considerações finais ao professor

Avaliar primeiro os dados em memória e depois sua representação no terminal. Se a matriz estiver correta e a peça aparecer deslocada, o problema pertence à conversão de coordenadas, não à rotação. Se a matriz e as coordenadas estiverem corretas mas houver resíduos, investigar o estado utilizado no apagamento.

Não penalizar diferenças de nomes, organização interna, funções auxiliares ou estilo quando os contratos forem preservados. Solicitar correções pontuais nos erros imprescindíveis e preservar o restante da solução do aluno. Não antecipar o motor de colisões, a gravidade ou a entrada de teclado como critérios de aprovação.

O resultado desta etapa será a base para o Exercício 7: as operações lógicas já existentes passarão a ser acionadas por eventos de teclado, sem precisar reimplementar a movimentação ou a rotação.

**Nota de validação:** as matrizes da tabela foram calculadas e verificadas programaticamente quanto à quantidade de blocos e ao retorno após quatro rotações. Os trechos C são respostas de referência; não foram compilados ou executados em conjunto com o projeto do aluno. A avaliação definitiva deverá considerar os fontes efetivamente entregues.
