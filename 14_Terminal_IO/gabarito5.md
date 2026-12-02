# 14_Terminal_IO — Gabarito 5

## Tetris no terminal — Interface e representação das peças

Este gabarito é uma referência de avaliação das Partes B a F do `exercicio5.md`, não uma implementação obrigatória. O aluno deve ser capaz de explicar suas escolhas e demonstrar os resultados. Não é necessário reproduzir uma solução linha por linha.

## 1. Parte B — Organização do projeto

Espera-se um projeto compilável com `make`, sem avisos com as opções indicadas no enunciado. O `main.c` organiza a demonstração, `tetris.c` implementa as funcionalidades do jogo e `tetris.h` expõe seus contratos.

**É aceitável:** utilizar funções auxiliares, separar responsabilidades em módulos adicionais e escolher nomes diferentes para variáveis internas, desde que os contratos públicos sejam mantidos e o Makefile acompanhe a organização.

**Não é aceitável:** concentrar toda a implementação no `main`, misturar regras do jogo com a biblioteca de apresentação ou depender de sequências ANSI duplicadas no código do jogo.

## 2. Parte C — Interface estática

O resultado deve apresentar cinco painéis: TITLE, BOARD, NEXT, SCORE e CONTROLS. A interface é criada uma única vez e pode ser desenhada utilizando os identificadores dos painéis.

O tabuleiro deve possuir 10 × 20 células lógicas. Como cada célula ocupa dois caracteres de largura e uma linha de altura, seu interior mede 20 × 20 caracteres e sua moldura mede 22 × 22.

Exemplo de organização (representação esquemática, não em escala):

```text
╭─────────────────────────────────────────╮
│                 TETRIS                  │
╰─────────────────────────────────────────╯
╭────────────────────╮ ╭──────────────────╮
│                    │ │       NEXT       │
│                    │ │                  │
│                    │ │                  │
│                    │ ╰──────────────────╯
│                    │ ╭──────────────────╮
│                    │ │ SCORE            │
│                    │ │ 000000           │
│                    │ │ LINES: 0         │
│                    │ │ LEVEL: 1         │
│                    │ ╰──────────────────╯
│                    │ ╭──────────────────╮
│                    │ │ CONTROLES        │
│                    │ │ A/D: Mover       │
│                    │ │ W: Girar         │
│                    │ │ S: Descer        │
│                    │ │ P: Pausar        │
│                    │ │ Q: Sair          │
│                    │ ╰──────────────────╯
│                    │
│                    │
╰────────────────────╯
```

**É aceitável:** alterar cores, alinhamentos e disposição dos painéis, usar funções auxiliares ou uma tabela de configuração para registrá-los. O terminal escolhido deve comportar a interface.

**Não é aceitável:** confundir dimensões lógicas com dimensões de terminal, reduzir o tabuleiro, sobrepor painéis, registrar novamente os mesmos painéis a cada desenho ou ignorar falhas de criação. `iCreateInterface()` deve retornar zero no sucesso e liberar a lista parcial em caso de falha.

## 3. Parte D — Representação dos tetraminós

As sete matrizes fornecidas no enunciado são os modelos iniciais. Cada uma contém exatamente quatro valores 1; os demais valores são zero. A cor e a posição são propriedades independentes da forma.

`iInitPiece()` deve copiar o modelo selecionado para uma instância independente, atribuir a cor e a origem recebida e retornar zero. A origem corresponde ao canto da matriz, não necessariamente a um bloco ocupado.

### Testes esperados

| Operação | Resultado |
|---|---|
| Inicializar cada tipo de I a L | Sete formas corretas, quatro blocos por forma |
| Inicializar T em (3,4) | Matriz T original, posição (3,4), cor magenta |
| Inicializar duas peças T | Instâncias independentes |
| Alterar uma célula de uma instância em teste isolado | Outra instância e modelo original permanecem intactos |
| Inicializar com tipo -1 ou PIECE_COUNT | Retorno 1, estrutura anterior intacta |
| Inicializar com ponteiro NULL | Retorno 1, sem acesso inválido |

**É aceitável:** copiar por `memcpy` ou por dois laços, utilizar funções auxiliares e armazenar instâncias em variáveis individuais ou em um vetor.

**Não é aceitável:** modificar os modelos originais, compartilhar uma matriz mutável entre peças, trocar linhas por colunas, substituir a representação matricial por desenhos fixos ou alterar a estrutura pública de modo incompatível com o enunciado. As matrizes iniciais fornecidas devem ser preservadas, inclusive seus zeros e posições internas, pois servirão de base à rotação no próximo exercício.

## 4. Parte E — Desenho das células e peças

### E.1 — Conversão de coordenadas

A origem lógica é (0,0); a origem do terminal começa em (1,1). A conversão deve considerar a posição real do painel e sua borda:

```text
Xterminal = Xpainel + 1 + Xlogico * CELL_WIDTH
Yterminal = Ypainel + 1 + Ylogico
```

Para o painel de referência em (2,5):

| Célula lógica | Posição inicial no terminal | Colunas ocupadas |
|---|---|---|
| (0,0) | (3,6) | 3 e 4 |
| (3,4) | (9,10) | 9 e 10 |
| (9,19) | (21,25) | 21 e 22 |

A borda direita está na coluna 23 e a inferior na linha 26. Teste também (-1,0), (10,0), (0,-1) e (0,20): nenhuma dessas posições deve produzir desenho.

**É aceitável:** encapsular a conversão em uma função auxiliar ou utilizar uma primitiva compartilhada de desenho em regiões.

**Não é aceitável:** usar coordenadas fixas que deixem de funcionar quando o painel muda de posição, desenhar um único caractere por célula, registrar retângulos por bloco ou escrever fora dos limites lógicos. Se o painel não existir, não deve haver saída.

### E.2 — Desenho de uma peça

O algoritmo esperado percorre as quatro linhas e quatro colunas da matriz. Para cada valor 1, desenha uma célula em `(iX + iCol, iY + iRow)`, com a cor da peça. Os zeros não produzem saída.

Exemplo de T na origem (3,4):

```text
Matriz:       Coordenadas ocupadas:
0 1 0 0       (4,4)
1 1 1 0       (3,5) (4,5) (5,5)
0 0 0 0
0 0 0 0
```

Ao mudar a origem para (5,8), as posições passam a (6,8), (5,9), (6,9) e (7,9). A matriz permanece igual.

**É aceitável:** percorrer a matriz em qualquer ordem, desde que cada bloco seja desenhado corretamente; utilizar uma função auxiliar genérica para percorrer matrizes.

**Não é aceitável:** desenhar os zeros como espaços que apagam conteúdo, modificar a matriz durante o desenho, criar um algoritmo de desenho diferente para cada tipo de peça ou ignorar um ponteiro nulo. O desenho não deve alterar o estado lógico da peça.

Não se exige rejeição integral de uma peça parcialmente fora do tabuleiro: neste exercício, as origens de demonstração são válidas e a proteção individual das células é suficiente. Colisões serão tratadas posteriormente.

### E.3 — Prévia NEXT

A prévia reutiliza a matriz da peça, mas utiliza as coordenadas do painel NEXT. A origem lógica da peça no tabuleiro não interfere na prévia.

Para o painel de referência (25,5), com dimensões externas 20 × 8, o interior possui 18 colunas e 6 linhas. O título ocupa a primeira linha interna. A área da matriz mede 8 × 4 caracteres e pode começar em (31,7), centralizada horizontalmente e posicionada logo abaixo do título. Sobra uma linha interna abaixo da matriz; essa distribuição é aceitável.

Antes de desenhar outra peça, limpe apenas essa área de 8 × 4 com a cor de fundo do painel. Teste a substituição de I por O: não devem permanecer blocos da peça anterior. Teste a mesma peça com duas origens lógicas distintas: a prévia deve permanecer idêntica. Um ponteiro nulo não deve produzir saída.

**É aceitável:** compartilhar o algoritmo de percurso entre o tabuleiro e a prévia, desde que cada destino possua sua própria conversão de coordenadas. A linha interna excedente pode ficar acima ou abaixo da área da matriz, respeitando o título.

**Não é aceitável:** desenhar a prévia no tabuleiro, usar a origem lógica da peça para deslocá-la dentro de NEXT, apagar o título ou as bordas, deixar resíduos ou desenhar uma forma diferente da matriz fornecida.

## 5. Parte F — Integração e demonstração

A sequência esperada é: inicializar a lista, criar os painéis, tratar falhas, limpar a tela uma vez, esconder o cursor, desenhar a interface, inicializar e desenhar as sete peças, apresentar NEXT, concluir a saída com `fflush(stdout)`, posicionar o cursor abaixo da interface, restaurar atributos e visibilidade, aguardar Enter e liberar recursos.

As posições sugeridas no enunciado são válidas e não se sobrepõem. O aluno pode escolher outras posições, desde que todos os blocos estejam dentro do tabuleiro e as sete formas sejam distinguíveis. Uma demonstração adicional deve mostrar a peça T em outra posição sem alterar sua forma.

**É aceitável:** utilizar um vetor de sete instâncias e um laço para desenhá-las ou realizar chamadas individuais; fazer o segundo teste em outra execução; escolher outra peça para NEXT.

**Não é aceitável:** deixar recursos alocados, encerrar com o cursor oculto ou atributos ativos, escrever a mensagem de encerramento sobre a interface, ignorar erros de inicialização ou introduzir dependência de teclado não canônico para a demonstração.

Não se exige apagar a posição anterior da peça, implementar animação, gravidade, rotação, colisões, matriz de ocupação, eliminação de linhas ou pontuação dinâmica. Os textos de controles e pontuação são estáticos. Não confundir a ausência dessas funcionalidades com uma deficiência da entrega.

## 6. Checklist final de avaliação

- [ ] `make` compila sem avisos com as opções do enunciado.
- [ ] Os cinco painéis são registrados uma única vez e preservados.
- [ ] O tabuleiro representa 10 × 20 células, cada uma com dois caracteres de largura.
- [ ] As sete matrizes iniciais estão corretas e possuem quatro blocos cada.
- [ ] As instâncias são independentes e os modelos permanecem imutáveis.
- [ ] A inicialização rejeita tipos inválidos e ponteiros nulos conforme o contrato.
- [ ] A conversão de coordenadas funciona inclusive nos extremos do tabuleiro.
- [ ] O desenho percorre a matriz e ignora os zeros.
- [ ] NEXT é independente da posição lógica e não deixa resíduos.
- [ ] A demonstração exibe as sete peças sem sobreposição e mostra a T em outra posição válida.
- [ ] As molduras permanecem intactas e os recursos são liberados inclusive em caminhos de erro.
- [ ] O terminal é restaurado no encerramento.
- [ ] Os arquivos solicitados e o programa de validação separado foram entregues.

## 7. Considerações para continuidade

A solução não precisa ser visualmente idêntica à referência. O que importa é que a representação lógica seja independente do desenho e que os contratos públicos permaneçam utilizáveis no próximo exercício.

Uma interface bonita não compensa matrizes incorretas ou coordenadas inconsistentes. Da mesma forma, uma interface visualmente simples não deve ser penalizada se atender aos requisitos.

No Exercício 6, a posição e a matriz das peças passarão a ser modificadas. A implementação atual deverá permitir essa evolução sem substituir os modelos por desenhos fixos nem reescrever a interface inteira do projeto.
