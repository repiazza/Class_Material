# Gabarito 7 — Controle interativo das peças

## Orientação ao professor

Este gabarito acompanha o `exercicio7.md`, baseado no checkpoint `619dd520` do projeto Daraki164/tetris. Apresenta uma implementação de referência para as partes B a F, não uma solução cuja reprodução literal seja obrigatória.

A Parte A do enunciado já fornece as adequações necessárias. Não as reproduziremos aqui. Antes de avaliar a entrada interativa, confirme que `vErasePiece()` utiliza o estado anterior, que movimento e rotação são operações exclusivamente lógicas, que `iRotationSize` é calculado na inicialização e que a matriz O foi ajustada. As sete peças devem conservar quatro células, retornar à matriz inicial após quatro rotações e preservar suas coordenadas ao girar. A interface não deve ser apagada entre ações.

Mantenha o Makefile e o `fflush(stdout)` existente. Não transforme otimizações adiadas em critérios de reprovação.

Classificação adotada:

- **Imprescindível:** requisito funcional ou contrato necessário à continuidade do projeto.
- **Aceitável:** solução alternativa que preserva os contratos e resultados.
- **Recomendação:** melhoria de organização, eficiência ou legibilidade, sem caráter obrigatório.
- **Erro:** comportamento incompatível com um requisito imprescindível.

Os trechos a seguir são integráveis aos fontes existentes; não substituem o projeto do aluno.

---

## B — Configuração do terminal

### B.1 — Resposta de referência

Acrescentar em `include/terminal_utils.h`:

```c
int iInitKeyboard(void);
int iRestoreKeyboard(void);
int iReadKey(void);
```

Em `src/terminal_utils.c`, acrescentar os includes e o estado privado da biblioteca:

```c
#include <termios.h>
#include <unistd.h>
#include <errno.h>

static struct termios gstOriginalTermios;
static int gbKeyboardActive = 0;
```

Uma possível implementação:

```c
int iInitKeyboard(void)
{
  struct termios stConfig;

  if(gbKeyboardActive) return 0;

  if(tcgetattr(STDIN_FILENO, &gstOriginalTermios) == -1)
    return 1;

  stConfig = gstOriginalTermios;
  stConfig.c_lflag &= ~(ICANON | ECHO);
  stConfig.c_cc[VMIN] = 0;
  stConfig.c_cc[VTIME] = 0;

  if(tcsetattr(STDIN_FILENO, TCSANOW, &stConfig) == -1)
    return 1;

  gbKeyboardActive = 1;
  return 0;
}

int iRestoreKeyboard(void)
{
  if(!gbKeyboardActive) return 0;

  if(tcsetattr(STDIN_FILENO, TCSANOW,
               &gstOriginalTermios) == -1)
    return 1;

  gbKeyboardActive = 0;
  return 0;
}
```

A configuração original e a configuração de trabalho são estruturas distintas. `ICANON` desabilitado permite receber bytes sem esperar Enter; `ECHO` desabilitado evita que as teclas apareçam sobre a interface. `VMIN = 0` e `VTIME = 0`, em modo não canônico, permitem que a leitura retorne imediatamente.

O estado ativo impede que uma segunda inicialização substitua a configuração original pela configuração já modificada. Na restauração, o estado só é desativado depois de uma operação bem-sucedida. Não se deve presumir que o terminal original tinha eco ou modo canônico habilitados.

### B.2 — Avaliação

| Situação | Classificação | Orientação de correção |
|---|---|---|
| Preservar os atributos originais e modificar uma cópia | Imprescindível | Conferir a ordem de `tcgetattr()` e `tcsetattr()`. |
| Desabilitar ICANON e ECHO, com VMIN e VTIME zerados | Imprescindível | Conferir os quatro atributos. |
| Verificar falhas de configuração e restauração | Imprescindível | Não prosseguir como se a configuração tivesse sido aplicada. |
| Sobrescrever a configuração original ao reinicializar | Erro | Proteger a inicialização repetida. |
| Restaurar apenas ICANON e ECHO por OR | Erro | Restaurar a estrutura original completa. |
| Usar uma estrutura de contexto em vez de variáveis estáticas | Aceitável | Preservar seu tempo de vida durante a sessão. |
| Recusar inicialização repetida em vez de retornar sucesso | Aceitável | Documentar o contrato e preservar a configuração original. |
| Criar funções auxiliares para repetir operações interrompidas | Recomendação | Não exigir uma infraestrutura adicional. |

Não exigir modo raw completo, `fcntl()`, tratamento de sinais ou suporte a Windows. O escopo é Linux e a configuração específica descrita no enunciado.

---

## C — Leitura sem bloqueio

### C.1 — Resposta de referência

Em `terminal_utils.c`:

```c
int iReadKey(void)
{
  unsigned char ucKey;
  ssize_t iRead;

  if(!gbKeyboardActive) return -2;

  do {
    iRead = read(STDIN_FILENO, &ucKey, 1);
  } while(iRead == -1 && errno == EINTR);

  if(iRead == 1) return (int)ucKey;
  if(iRead == 0) return -1;

  return -2;
}
```

| Retorno | Significado |
|---|---|
| 0 a 255 | Byte recebido, inclusive zero |
| -1 | Nenhum byte disponível |
| -2 | Erro de leitura ou sessão não inicializada |

A leitura de zero bytes, no terminal configurado desta maneira, representa ausência de entrada. Não interpretar esse retorno como a tecla de valor zero. O uso de `unsigned char` evita que bytes acima de 127 sejam confundidos com códigos negativos. `ssize_t` preserva o tipo de retorno de `read()`.

A biblioteca recebe bytes, não ações do jogo. Uma tecla especial pode produzir uma sequência de bytes; a interpretação dessas sequências não faz parte desta etapa.

### C.2 — Avaliação

| Situação | Classificação | Orientação de correção |
|---|---|---|
| Ler sem Enter e retornar imediatamente sem dados | Imprescindível | Conferir modo não canônico e parâmetros de leitura. |
| Distinguir byte recebido, ausência e erro | Imprescindível | Conferir o retorno antes de interpretar o byte. |
| Usar `getchar()` como substituto de `read()` | Erro frente ao enunciado | Rever buffering de stdio e persistência de EOF. |
| Configurar o terminal a cada leitura | Erro de responsabilidade | Inicializar uma vez por sessão. |
| Interpretar WASD dentro de `terminal_utils` | Erro de separação | Transferir as regras para a aplicação. |
| Retornar códigos simbólicos ou usar parâmetro de saída | Aceitável | Manter os três resultados distinguíveis e adaptar o chamador. |
| Repetir `read()` em EINTR ou tratá-lo como erro com encerramento adequado | Aceitável | Não interpretar uma leitura interrompida como byte válido. |

---

## D — Mapeamento das ações

### D.1 — Contrato esperado

| Entrada | Transformação |
|---|---|
| A / a | `vMovePiece(..., -1, 0)` |
| D / d | `vMovePiece(..., 1, 0)` |
| S / s | `vMovePiece(..., 0, 1)` |
| W / w | `vRotatePiece(...)` |
| Q / q | Encerrar sem transformar a peça |
| Outros bytes | Nenhuma ação |

Uma ação corresponde a uma célula lógica, independentemente de `CELL_WIDTH`. A repetição automática do teclado pode gerar vários bytes enquanto uma tecla é mantida pressionada; não exigir detecção de soltura de tecla.

O `switch` da Parte E exemplifica a interpretação. Aceitar `if/else`, tabela de ações ou funções auxiliares equivalentes. Não exigir enum de eventos, callbacks ou novo módulo.

No painel CONTROLS, retirar temporariamente a indicação de pausa ou identificá-la como futura. Não implementar pausa nesta etapa.

---

## E — Integração interativa

### E.1 — Uma região segura de teste

O enunciado permite limitar a movimentação a uma região segura, sem implementar o motor de colisões. Nesta resposta escolhemos manter toda a região quadrada de rotação dentro do tabuleiro. Isso é deliberadamente conservador: uma peça pode parar antes de seus blocos alcançarem a borda. Não é a regra definitiva do Tetris.

Em `main.c`, um auxiliar privado pode realizar essa verificação:

```c
static int bSafePosition(const STRUCT_PIECE *pstPiece)
{
  int iSize;

  if(pstPiece == NULL) return 0;
  iSize = pstPiece->iRotationSize;

  if(iSize < 2 || iSize > PIECE_SIZE) return 0;

  return pstPiece->iX >= 0 && pstPiece->iY >= 0 &&
         pstPiece->iX <= BOARD_WIDTH - iSize &&
         pstPiece->iY <= BOARD_HEIGHT - iSize;
}
```

Uma solução que verifica apenas as células ocupadas da posição candidata também é aceitável, inclusive se permitir que a origem da matriz fique fora do tabuleiro enquanto todos os blocos ocupados permanecerem dentro. Não exigir essa solução mais precisa agora.

### E.2 — Resposta de referência para main.c

O exemplo utiliza uma cópia candidata da peça. Como `STRUCT_PIECE` contém a matriz diretamente, a atribuição entre estruturas copia também seus elementos. A peça original continua disponível para o apagamento até que a transformação seja aceita.

```c
#include <terminal_utils.h>
#include <tetris.h>
#include <stdio.h>
#include <unistd.h>

/* Inserir bSafePosition() antes de main(). */

int main(void)
{
  STRUCT_PIECE stPiece, stCandidate;
  int iKey;
  int iResult = 1;
  int bRunning = 1;
  int bAction;

  if(iCreateInterface()) {
    vFreeRectList();
    return 1;
  }

  if(iInitPiece(&stPiece, PIECE_T, 3, 4)) {
    vFreeRectList();
    return 1;
  }

  if(iInitKeyboard()) {
    vFreeRectList();
    fprintf(stderr, "Falha ao configurar teclado.\n");
    return 1;
  }

  vShowCursor(0);
  vClearScreen();
  vDrawInterface();
  vDrawPiece(&stPiece);
  fflush(stdout);

  iResult = 0;

  while(bRunning) {
    iKey = iReadKey();

    if(iKey == -2) {
      iResult = 1;
      break;
    }

    if(iKey == -1) {
      usleep(10000);
      continue;
    }

    stCandidate = stPiece;
    bAction = 1;

    switch(iKey) {
      case 'a': case 'A':
        vMovePiece(&stCandidate, -1, 0);
        break;
      case 'd': case 'D':
        vMovePiece(&stCandidate, 1, 0);
        break;
      case 's': case 'S':
        vMovePiece(&stCandidate, 0, 1);
        break;
      case 'w': case 'W':
        vRotatePiece(&stCandidate);
        break;
      case 'q': case 'Q':
        bRunning = 0;
        bAction = 0;
        break;
      default:
        bAction = 0;
        break;
    }

    if(bAction && bSafePosition(&stCandidate)) {
      vErasePiece(&stPiece);
      stPiece = stCandidate;
      vDrawPiece(&stPiece);
      fflush(stdout);
    }
  }

  if(iRestoreKeyboard()) iResult = 1;

  /* Linha 27 e posteriores: abaixo da interface atual. */
  vGotoXY(1, 28);
  vShowCursor(1);
  fflush(stdout);
  vFreeRectList();

  if(iResult)
    fprintf(stderr, "Falha na sessao interativa.\n");

  return iResult;
}
```

O posicionamento final considera os painéis do checkpoint, cuja última linha é 26. Caso o aluno altere o leiaute, ajustar a posição ou calculá-la a partir dos retângulos. O exemplo preserva o `fflush()` de `vFillArea()`; o flush adicional garante a entrega das demais sequências de saída, inclusive a restauração do cursor.

O painel NEXT pode permanecer como na demonstração anterior. Não é necessário gerar uma próxima peça nesta etapa.

### E.3 — Liberdade de implementação

A cópia candidata é uma opção, não uma exigência. Também é possível verificar previamente se o deslocamento pretendido mantém a região segura e então apagar, transformar e desenhar diretamente a peça original. Para a rotação, a região quadrada segura permanece constante. A escolha deve ser avaliada pelo comportamento, não pela semelhança textual com o gabarito.

| Situação | Classificação | Orientação de correção |
|---|---|---|
| Construir a interface uma vez e preservar os painéis | Imprescindível | Retirar a limpeza integral de dentro do loop. |
| Apagar usando matriz e coordenadas anteriores | Imprescindível | Conferir a ordem das operações. |
| Manter a peça em região segura | Imprescindível | Não confundir clipping gráfico com validação lógica. |
| Copiar a peça candidata ou validar antes de alterar a original | Aceitável | Preservar a representação anterior até a aceitação. |
| Redesenhar continuamente sem entrada | Erro | Atualizar somente em resposta às ações pertinentes. |
| Usar uma espera curta quando não há dados ou a cada iteração | Aceitável | Evitar espera ocupada e latência perceptível. |
| Manter espera de 500 ms por ação | Erro se comprometer a responsividade | Reduzir a espera de teste. |
| Q ou erro de leitura encerra sem restaurar o terminal | Erro | Centralizar ou compartilhar a limpeza dos recursos. |
| Usar `goto cleanup`, função auxiliar ou retorno com limpeza explícita | Aceitável | Garantir todos os caminhos tratados. |
| Evitar redesenho quando O gira sem alteração | Recomendação | Não exigir comparação de matrizes a cada ação. |
| Calcular a posição final do cursor dinamicamente | Recomendação | Aceitar posição fixa coerente com o leiaute. |

Não exigir restauração após SIGKILL, Ctrl+C ou outros sinais nesta etapa. Se o aluno implementar tratamento adicional de sinais, avaliar separadamente, sem tornar isso condição de aprovação. Uma falha de `tcsetattr()` na restauração deve ser comunicada; não é possível garantir restauração quando o próprio sistema rejeita a operação.

---

## F — Validação e entrega

### F.1 — Roteiro de testes

Partindo da peça T em `(3,4)`, executar a sequência abaixo. A posição representa a origem lógica da matriz, não a posição de um bloco específico.

| Entrada | X | Y | Orientação |
|---|---:|---:|---|
| Inicial | 3 | 4 | 0° |
| d | 4 | 4 | 0° |
| S | 4 | 5 | 0° |
| a | 3 | 5 | 0° |
| W | 3 | 5 | 90° |
| w | 3 | 5 | 180° |
| w | 3 | 5 | 270° |
| w | 3 | 5 | 0° |
| x | 3 | 5 | 0° |
| Sem entrada | 3 | 5 | 0° |
| Q | — | — | Encerrado |

Primeira rotação horária esperada da peça T (capacidade física 4 × 4):

```text
0 1 0 0       0 1 0 0
1 1 1 0  -->  0 1 1 0
0 0 0 0       0 1 0 0
0 0 0 0       0 0 0 0
```

O retorno após quatro rotações não é suficiente para provar o sentido correto: verificar também a primeira orientação. Repetir com I e O, e conferir os demais tipos conforme a Parte A do enunciado.

### F.2 — Teste de restauração do terminal

No mesmo terminal Linux, executar:

```sh
antes=$(stty -g)
./bin/main
resultado=$?
depois=$(stty -g)
printf 'Retorno: %s\n' "$resultado"
if [ "$antes" = "$depois" ]; then
  echo 'Atributos restaurados'
else
  echo 'Atributos diferentes'
  stty "$antes"
fi
```

Encerrar o programa com Q. O retorno esperado é zero e as configurações devem ser idênticas. Conferir visualmente se o cursor está visível e se a digitação normal voltou a funcionar. `stty -g` não verifica a visibilidade do cursor nem os atributos ANSI de apresentação.

Para verificar a falha de inicialização, executar `./bin/main </dev/null`: `tcgetattr()` deve falhar por não receber um terminal, e o programa deve terminar com código diferente de zero. Para avaliar erro de leitura depois de uma inicialização bem-sucedida, pode-se utilizar uma versão temporária de teste que force `iReadKey()` a retornar -2 após a configuração. Não exigir mecanismos de injeção de falhas no projeto entregue. Conferir a restauração também nesse caminho.

### F.3 — Diagnóstico orientado

| Sintoma | Investigar primeiro |
|---|---|
| Só responde depois de Enter | ICANON e sucesso de tcsetattr(). |
| Teclas aparecem sobre o tabuleiro | ECHO e configuração aplicada. |
| Programa congela sem entrada | VMIN, VTIME e chamada de leitura. |
| Programa consome CPU continuamente sem entrada | Ausência de espera curta. |
| Movimento deixa rastros | Estado anterior utilizado por vErasePiece(). |
| Rotação desloca a figura indevidamente | iRotationSize e organização da matriz inicial. |
| Peça desaparece perto da borda | Validação lógica ausente; vDrawCell apenas limita desenho. |
| Painéis desaparecem | vClearScreen() dentro do loop. |
| Terminal permanece sem eco após Q | Configuração original sobrescrita ou restauração omitida. |
| Ações aparecem apenas depois de algum tempo | Buffer de saída e intervalos de espera. |

### F.4 — Checklist de aprovação

- [ ] Adequações da Parte A verificadas, sem exigir nova refatoração do Makefile.
- [ ] Configuração original preservada durante toda a sessão.
- [ ] Leitura imediata, sem Enter, sem eco e sem bloqueio.
- [ ] Ausência de entrada distinguida de byte válido e erro.
- [ ] WASD e Q aceitam maiúsculas e minúsculas.
- [ ] Movimento de uma célula lógica e rotação horária correta.
- [ ] Região segura respeitada; peça O invariável.
- [ ] Interface preservada e ausência de rastros.
- [ ] Teclas desconhecidas ignoradas e espera ociosa adequada.
- [ ] Encerramento normal e caminhos de erro tratados com limpeza de recursos.
- [ ] Atributos originais restaurados e cursor visível.
- [ ] Fontes atualizados e commit registrado no repositório.

## Considerações finais ao professor

Avaliar primeiro a biblioteca de entrada isoladamente, depois o mapeamento das ações e finalmente a integração gráfica. Não atribuir automaticamente um defeito visual ao teclado: as transformações e o desenho devem ser avaliados independentemente.

Preservar soluções próprias do aluno que cumpram os contratos. Solicitar alterações pontuais apenas quando houver erro funcional ou quebra de responsabilidade entre camadas. Não exigir colisões completas, gravidade, consolidação, pausa, pontuação ou otimização do Makefile. A região segura utilizada aqui é provisória e será substituída pela validação do motor no Exercício 8.

**Nota de validação:** os trechos são uma implementação de referência baseada no enunciado e nos fontes do checkpoint; não foram compilados nem executados em conjunto com o projeto do aluno. Os testes descritos constituem critérios de avaliação, não resultados de execução já obtidos.
