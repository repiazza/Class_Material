# Exercício 7 — Controle interativo das peças

**Capítulo 14 — Terminal I/O | Projeto Tetris | Linux**

Utilize como ponto de partida o projeto desenvolvido no Exercício 6 (checkpoint `619dd520`, do repositório Daraki164/tetris). Nesta etapa, vamos consolidar as transformações das peças e acrescentar a leitura interativa do teclado à biblioteca `terminal_utils`.

## Parte A — Adequações e consolidação do Exercício 6

As alterações desta parte são fornecidas diretamente. Aplique-as antes de iniciar o conteúdo novo.

### A.1 — Contextualização dos testes

A implementação atual já apresenta avanços importantes: validação do tipo da peça, cópia da matriz com `sizeof`, coordenadas lógicas iniciadas em zero, dimensões externas dos retângulos e desenho do painel NEXT.

Durante os testes de rotação, `vClearScreen()` permitiu observar cada orientação isoladamente. O `usleep()` permitiu acompanhar a sequência, e o `fflush(stdout)` acrescentado a `vFillArea()` garante que a saída seja encaminhada ao terminal antes da espera. São recursos válidos para a demonstração. Entretanto, na aplicação interativa, precisamos preservar os painéis e apagar somente a representação anterior da peça.

Mantenha o `fflush(stdout)` atual e o Makefile sem alterações. A otimização da compilação será tratada ao final do projeto.

### A.2 — Apagamento da peça

Em `include/tetris.h`, acrescente:

```c
void vErasePiece(const STRUCT_PIECE *pstPiece);
```

Em `src/tetris.c`, implemente:

```c
void vErasePiece(const STRUCT_PIECE *pstPiece)
{
  int iRow;
  int iCol;
  int iBGColor;

  if(pstPiece == NULL) return;
  if(pstGetRect(PANEL_BOARD) == NULL) return;

  iBGColor = iGetBGColor(PANEL_BOARD);

  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol])
        vDrawCell(pstPiece->iX + iCol,
                  pstPiece->iY + iRow,
                  iBGColor);
}
```

O apagamento utiliza as coordenadas e a matriz **anteriores à transformação**. Apenas as células ocupadas são preenchidas com a cor de fundo do tabuleiro. Esta solução é suficiente enquanto não houver blocos consolidados.

### A.3 — Separação entre transformação e desenho

Atualmente, `vMovePiece()` altera as coordenadas e chama `vDrawPiece()`, enquanto `vRotatePiece()` altera apenas a matriz. Uniformize as responsabilidades: ambas devem modificar somente o estado lógico.

Substitua `vMovePiece()` por:

```c
void vMovePiece(PSTRUCT_PIECE pstPiece, int iDX, int iDY)
{
  if(pstPiece == NULL) return;

  pstPiece->iX += iDX;
  pstPiece->iY += iDY;
}
```

O desenho e o apagamento serão coordenados pelo código que utiliza essas funções. Essa separação facilitará a validação de movimentos no próximo exercício.

### A.4 — Capacidade física versus dimensão lógica

A fórmula implementada para a rotação horária está correta:

```c
aiDest[iCol][PIECE_SIZE - 1 - iRow] =
  pstPiece->iMatrix[iRow][iCol];
```

Entretanto, `PIECE_SIZE` representa a capacidade de armazenamento (4 × 4), e não necessariamente a região de rotação. Uma peça T deve girar em uma região 3 × 3, cujo centro coincide com uma célula. Em 4 × 4, o centro fica entre quatro células, provocando deslocamento em relação ao eixo pretendido.

```text
T original       Rotação 4 x 4    Rotação 3 x 3
. T . .          . . T .          . T . .
T T T .          . . T T          . T T .
. . . .          . . T .          . T . .
. . . .          . . . .          . . . .
```

As três matrizes utilizam a mesma capacidade física. A diferença está na região sobre a qual aplicamos a transformação.

| Peça | Largura inicial ocupada | Altura inicial ocupada | Região de rotação |
|---|---:|---:|---:|
| I | 4 | 1 | 4 × 4 |
| O | 2 | 2 | 2 × 2 |
| T, S, Z, J, L | 3 | 2 | 3 × 3 |

Em vez de armazenar coordenadas de pivô ou enumerar os tipos em um `switch`, vamos calcular a maior dimensão ocupada na matriz inicial. A região será ancorada na origem da matriz, conforme a convenção descrita a seguir. Não estamos implementando o sistema oficial SRS.

### A.5 — Dimensão lógica da rotação

Acrescente `iRotationSize` à estrutura existente em `include/tetris.h`:

```c
typedef struct STRUCT_PIECE {
  int iMatrix[PIECE_SIZE][PIECE_SIZE];
  int iX;
  int iY;
  int iColor;
  int iRotationSize;
  ENUM_PIECE eType;
} STRUCT_PIECE, *PSTRUCT_PIECE;
```

Em `src/tetris.c`, antes de `iInitPiece()`, acrescente a função interna:

```c
static int iCalcRotationSize(const STRUCT_PIECE *pstPiece)
{
  int iRow, iCol;
  int iMinRow = PIECE_SIZE, iMinCol = PIECE_SIZE;
  int iMaxRow = -1, iMaxCol = -1;
  int iWidth, iHeight;

  if(pstPiece == NULL) return 0;

  for(iRow = 0; iRow < PIECE_SIZE; iRow++)
    for(iCol = 0; iCol < PIECE_SIZE; iCol++)
      if(pstPiece->iMatrix[iRow][iCol]) {
        if(iRow < iMinRow) iMinRow = iRow;
        if(iRow > iMaxRow) iMaxRow = iRow;
        if(iCol < iMinCol) iMinCol = iCol;
        if(iCol > iMaxCol) iMaxCol = iCol;
      }

  if(iMaxRow < 0) return 0;

  iWidth = iMaxCol - iMinCol + 1;
  iHeight = iMaxRow - iMinRow + 1;

  return (iWidth > iHeight) ? iWidth : iHeight;
}
```

A função identifica os extremos ocupados e calcula a maior dimensão. A matriz vazia retorna zero. O cálculo determina o tamanho, não o pivô de uma figura arbitrária: as matrizes iniciais precisam respeitar a região de rotação ancorada na origem.

Em `iInitPiece()`, imediatamente após o `memcpy()` existente, acrescente:

```c
pstPiece->iRotationSize = iCalcRotationSize(pstPiece);
if(pstPiece->iRotationSize < 2 ||
   pstPiece->iRotationSize > PIECE_SIZE)
  return 1;
```

Preserve o restante da inicialização. O tamanho é calculado uma única vez e permanece constante durante a vida da peça. Não normalize nem desloque os blocos após cada rotação.

### A.6 — Adequação de vRotatePiece()

Substitua a função atual pela versão abaixo. O algoritmo original foi preservado; somente os limites da transformação foram modificados.

```c
void vRotatePiece(PSTRUCT_PIECE pstPiece)
{
  int iRow;
  int iCol;
  int iSize;
  int aiDest[PIECE_SIZE][PIECE_SIZE] = {{0}};

  if(pstPiece == NULL) return;

  iSize = pstPiece->iRotationSize;
  if(iSize < 2 || iSize > PIECE_SIZE) return;

  for(iRow = 0; iRow < iSize; iRow++)
    for(iCol = 0; iCol < iSize; iCol++)
      aiDest[iCol][iSize - 1 - iRow] =
        pstPiece->iMatrix[iRow][iCol];

  memcpy(pstPiece->iMatrix, aiDest,
         sizeof(pstPiece->iMatrix));
}
```

A matriz temporária continua tendo capacidade 4 × 4 e começa zerada. Assim, as células externas à região lógica permanecem vazias.

### A.7 — Adequação das matrizes iniciais

No checkpoint atual, a peça O ocupa as colunas 1 e 2. Se rotacionarmos apenas a região 2 × 2 ancorada em (0,0), parte da peça ficará fora da região. Por isso, substitua somente a entrada correspondente à peça O em `gaiPieces`:

```c
{{1,1,0,0},{1,1,0,0},{0,0,0,0},{0,0,0,0}}, /* O */
```

As outras seis matrizes já respeitam suas regiões: I em 4 × 4 e T, S, Z, J, L em 3 × 3. Preserve-as. A peça O agora permanece inalterada naturalmente ao girar, sem condição especial por tipo.

### A.8 — Atualização localizada

A sequência de atualização passa a ser:

```c
vErasePiece(&st_T);
vMovePiece(&st_T, 1, 0);
vDrawPiece(&st_T);
```

Para a rotação:

```c
vErasePiece(&st_T);
vRotatePiece(&st_T);
vDrawPiece(&st_T);
```

Não utilize `vClearScreen()` entre transformações. A limpeza inicial do terminal continua válida. Não apague a peça depois de modificar sua matriz ou coordenadas, pois nesse momento a representação anterior já não poderá ser identificada pelo estado atual.

### A.9 — Validação antes do teclado

No `main.c`, preserve a inicialização da interface, os tratamentos de erro e a liberação dos recursos. Substitua a sequência de testes atual pelo trecho abaixo, imediatamente após `vDrawInterface()`. Inicialize `st_T` em `(3, 4)` para manter a demonstração dentro do tabuleiro.

```c
vDrawPiece(&st_T);
usleep(500000);

vErasePiece(&st_T);
vMovePiece(&st_T, 1, 0);
vDrawPiece(&st_T);
usleep(500000);

vErasePiece(&st_T);
vMovePiece(&st_T, 0, 1);
vDrawPiece(&st_T);
usleep(500000);

vErasePiece(&st_T);
vRotatePiece(&st_T);
vDrawPiece(&st_T);
usleep(500000);
```

Remova a sequência anterior de `vSaveCursor()`/`vRestoreCursor()` e limpezas integrais; o desenho já utiliza coordenadas absolutas. Ao encerrar, posicione o cursor em uma linha abaixo da interface, restaure sua visibilidade e libere a lista de retângulos.

Repita o teste para os sete tipos. Confirme que cada peça conserva quatro células ocupadas, que quatro rotações consecutivas restauram a matriz original, que a peça O não muda e que as coordenadas `iX` e `iY` não são alteradas pela rotação. Verifique também que os painéis permanecem intactos e não existem rastros.

---

# FIM DAS ADEQUAÇÕES — INÍCIO DO EXERCÍCIO 7

## Objetivo

Permitir que o usuário controle uma peça ativa por meio do teclado, sem pressionar Enter e sem interromper o fluxo do programa quando nenhuma tecla estiver disponível.

## Parte B — Configuração do terminal

Estenda `terminal_utils.c` e `terminal_utils.h` com funções para iniciar e encerrar o modo de entrada interativa. Sugestão de interface:

```c
int iInitKeyboard(void);
int iRestoreKeyboard(void);
```

Utilize `<termios.h>` e `<unistd.h>`. Obtenha os atributos originais com `tcgetattr(STDIN_FILENO, ...)` e preserve uma cópia durante toda a sessão. Modifique uma segunda estrutura, desabilitando `ICANON` e `ECHO`, e configure `VMIN = 0` e `VTIME = 0` em `c_cc`. Aplique a configuração com `tcsetattr()` e `TCSANOW`.

A inicialização e a restauração devem retornar zero em caso de sucesso e um valor diferente de zero em caso de falha. Verifique os retornos das operações. Não sobrescreva a configuração original em uma segunda inicialização enquanto o modo interativo estiver ativo. A restauração deve recuperar os atributos originais, não uma configuração presumida. Preserve a configuração dos demais atributos.

## Parte C — Leitura sem bloqueio

Implemente uma função genérica na biblioteca:

```c
int iReadKey(void);
```

Contrato sugerido:

| Retorno | Significado |
|---|---|
| 0 a 255 | Byte recebido |
| -1 | Nenhum byte disponível |
| -2 | Erro de leitura |

Utilize `read(STDIN_FILENO, ...)`, um `unsigned char` para receber o byte e `ssize_t` para o retorno da leitura. Uma leitura de um byte representa sucesso; zero indica ausência de dados neste modo; um retorno negativo deve ser tratado como erro, podendo repetir a leitura em caso de `EINTR` (`<errno.h>`).

Não utilize `getchar()` para esta implementação: além do buffering de `stdio`, a condição de EOF pode persistir no stream. Não é necessário configurar `O_NONBLOCK` para obter a leitura imediata com `VMIN = 0` e `VTIME = 0` em modo não canônico.

A biblioteca não deve conhecer teclas específicas do Tetris. Configure o terminal uma vez antes do loop, não a cada leitura.

## Parte D — Mapeamento das ações

Na aplicação, interprete os bytes recebidos conforme a tabela:

| Tecla | Ação |
|---|---|
| A | Mover uma coluna à esquerda |
| D | Mover uma coluna à direita |
| S | Mover uma linha para baixo |
| W | Rotacionar 90° no sentido horário |
| Q | Encerrar o programa |

Aceite as letras minúsculas correspondentes. Ignore outras teclas. A pausa anunciada no painel ainda não precisa ser implementada; retire temporariamente sua indicação ou deixe claro que será disponibilizada futuramente.

## Parte E — Integração interativa

Substitua a demonstração automatizada por um loop de entrada. Preserve a interface estática e desenhe a peça inicial em uma posição válida. A cada iteração, leia o teclado, interprete a ação e, quando necessário, execute a sequência de apagamento, transformação e redesenho estudada na Parte A.

Quando nenhuma tecla estiver disponível, o programa deve continuar ativo sem redesenhar a peça desnecessariamente. Utilize uma pequena espera, por exemplo `usleep(10000)`, para evitar um loop de espera consumindo continuamente a CPU. Não mantenha os intervalos de 500 ms da demonstração anterior.

Para esta etapa, mantenha a peça dentro de uma região segura de teste. Caso deseje permitir movimentos até as bordas, utilize uma verificação simples das células ocupadas da posição candidata antes de aceitar a transformação; não é necessário construir uma matriz de ocupação nem um motor de colisões. A proteção de `vDrawCell()` contra coordenadas inválidas protege a interface, mas não impede que a peça lógica saia do tabuleiro.

A tecla Q deve terminar o loop sem transformar a peça. Erros de leitura também devem conduzir ao encerramento adequado. Em ambos os casos, restaure os atributos do terminal, a visibilidade do cursor, posicione-o abaixo da interface e libere os recursos. Se ocorrer uma falha após configurar o terminal, execute igualmente a restauração. Não é exigido tratamento de sinais nesta etapa; a garantia de restauração solicitada refere-se aos caminhos normais e de erro tratados pelo programa.

## Parte F — Validação e entrega

Realize os seguintes testes:

- [ ] A peça inicial e os painéis são apresentados corretamente.
- [ ] A, D e S deslocam a peça exatamente uma célula lógica por ação, sem Enter.
- [ ] W realiza a rotação horária; quatro rotações restauram a matriz original.
- [ ] A peça O permanece inalterada ao rotacionar.
- [ ] Não há rastros nem apagamento integral da interface durante as ações.
- [ ] Teclas desconhecidas não modificam a peça.
- [ ] Na ausência de entrada, o programa permanece responsivo e não redesenha continuamente.
- [ ] Q encerra o programa e restaura o terminal, inclusive o eco e o modo de entrada originais.
- [ ] Os caminhos de erro tratados liberam os recursos e restauram o terminal quando necessário.

Para verificar a restauração, compare a saída de `stty -g` antes e depois de uma execução normal do programa, no mesmo terminal.

Entregue os fontes atualizados no repositório, preservando a organização `src/`, `include/` e o Makefile existente. Registre um commit após concluir os testes.

## Fora do escopo

Não implemente gravidade, colisões com blocos consolidados, consolidação de peças, geração automática de novas peças, queda instantânea, pausa, remoção de linhas ou pontuação. Esses conteúdos serão abordados nas próximas etapas.

**Resultado esperado:** uma peça controlável pelo teclado em uma interface persistente, com transformações lógicas separadas do desenho e configuração do terminal restaurada ao encerrar.
