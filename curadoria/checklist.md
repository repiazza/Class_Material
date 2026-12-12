# Checklist de curadoria

## Escopo e origem

Registro inicial consolidado na Etapa 07 a partir das Etapas 03–06C e da deliberação humana da Etapa 05. Módulo auditado: `01_Logica_e_Raciocinio`. Os IDs originais 01–14 são preservados; a chave estável usa `M01-XX` para evitar colisões futuras.

A auditoria examinou oito PNGs, quatro GIFs (todos os 14 quadros) e dois Markdown. Classificação relatada: A para a inspeção de conteúdo. A qualidade de uma edição gráfica posterior exige validação própria e aprovação humana.

P1: erro demonstrado; P2: ambiguidade relevante; P3: melhoria opcional ou investigação. Aprovação conceitual não autoriza execução. Ausência de manifestação significa PENDENTE. Nenhuma proposta foi rejeitada na deliberação registrada.

## Limites de execução e integração

- Proposta 08: execução autorizada na Etapa 06A e commit exclusivo autorizado na Etapa 07. A deliberação atual da Etapa 08 autoriza publicar esse commit e abrir PR; merge permanece sob decisão humana.
- Propostas 01/02: apenas protótipo temporário autorizado na Etapa 06C; nenhuma substituição do original foi autorizada.
- Propostas 04/05/07: aprovadas conceitualmente, sem autorização de implementação.
- Propostas 03/06/09/10/11: pendentes; não executar.
- Propostas 12/13/14: preservação aprovada; não constituem autorização de edição.
- Na Etapa 07, este checklist e `AGENTS.md` foram autorizados apenas para criação. A deliberação atual da Etapa 08 autoriza atualizá-los, criar um commit específico e publicá-lo em PR junto à proposta 08. A restrição anterior de não comitar governança foi superada por essa autorização.

O protótipo 01/02 foi criado em `/tmp/modulo01-candidata/`, fora do checkout. Preservação técnica relatada: PNG RGB 1312 × 1199, 9.856 pixels alterados, zero fora das máscaras [240,611,413,630) e [634,1098,934,1121). Classificação B: diferenças de tipografia e espaçamento requerem ajustes. O original contém bloco caBX com marcador C2PA; a candidata não o transfere e não possui proveniência C2PA válida demonstrada. O usuário não conseguiu visualizar as imagens na interface; entrega visual e aprovação humana continuam pendentes. Arquivos temporários não são registros duráveis nem devem ser incluídos no Git.

## M01-01 — observação original 01

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problemas_condicoes4.png (relativos ao módulo).
- **Classificação:** Erro.
- **Evidência:** No segundo exemplo NOT, a frase diz “é falso” enquanto apresenta p = F e ¬p = V.
- **Correção ou ação proposta:** Trocar “é falso” por “é verdadeiro”, mantendo os resultados simbólicos.
- **Prioridade:** P1.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Corrigir contradição textual na operação NOT.
- **Autorização de execução:** Somente protótipo temporário autorizado; substituição do PNG NÃO autorizada.
- **Estado da implementação:** Protótipo produzido fora do checkout; original não modificado.
- **Estado da validação:** Comparação técnica demonstrada; qualidade visual classificada B pelo agente. Inspeção e aprovação visual humanas pendentes por falha de disponibilização.
- **Estado da integração Git:** Não integrado; nenhuma alteração gráfica commitada. Não incluir o protótipo.

## M01-02 — observação original 02

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problemas_condicoes4.png (relativos ao módulo).
- **Classificação:** Erro.
- **Evidência:** O resumo informa “Quando inverte o valor da proposição” na coluna “Quando é verdadeiro” de NOT.
- **Correção ou ação proposta:** Usar “Quando a proposição de entrada é falsa”.
- **Prioridade:** P1.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Corrigir a definição da condição de verdade de NOT.
- **Autorização de execução:** Somente protótipo temporário autorizado; substituição do PNG NÃO autorizada.
- **Estado da implementação:** Protótipo produzido fora do checkout; original não modificado.
- **Estado da validação:** Comparação técnica demonstrada; qualidade visual classificada B pelo agente. Inspeção e aprovação visual humanas pendentes por falha de disponibilização.
- **Estado da integração Git:** Não integrado; nenhuma alteração gráfica commitada. Não incluir o protótipo.

## M01-03 — observação original 03

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problemas_condicoes4.png (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** p significa “Está chovendo” em NOT/AND e “Não está chovendo” na coluna OR.
- **Correção ou ação proposta:** Revisar conjuntamente os símbolos, expressões e cabeçalhos para manter a consistência; nenhuma alteração autorizada.
- **Prioridade:** P2.
- **Estado da deliberação:** PENDENTE.
- **Justificativa humana:** A alteração dos símbolos exige revisão conjunta da imagem para preservar a consistência das expressões e tabelas.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-04 — observação original 04

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problemas_condicoes2.png; logica_booleana3.png (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** O exemplo da chuva apresenta quatro linhas com p, q e r, enquanto a contagem com três entradas livres apresenta oito.
- **Correção ou ação proposta:** Explicitar que r é resultado determinado no exemplo da chuva e variável livre no exemplo de contagem.
- **Prioridade:** P2.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Diferenciar entradas independentes de resultados derivados.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-05 — observação original 05

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** logica_booleana3.png (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** O texto diz que duas variáveis assumem “4 valores” e três “8 valores”; as tabelas representam combinações.
- **Correção ou ação proposta:** Substituir por quatro e oito combinações, mantendo cada variável com dois valores.
- **Prioridade:** P2.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Corrigir a terminologia referente às combinações de valores.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-06 — observação original 06

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problema_condicoes.png; problemas_condicoes2.png; problemas_condicoes5.png; logica_booleana.png (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** No modelo da chuva, possuir guarda-chuva basta para sair sem se molhar; uso e eficácia estão implícitos.
- **Correção ou ação proposta:** Avaliar a inclusão de uma premissa curta na apresentação inicial, sem alterar tabelas.
- **Prioridade:** P2.
- **Estado da deliberação:** PENDENTE.
- **Justificativa humana:** Avaliar se a explicitação das hipóteses acrescenta clareza suficiente para justificar a alteração.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-07 — observação original 07

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** logica_booleana.png (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** A introdução associa a representação 1/0 à definição de lógica booleana; a implementação é resumida como estados elétricos ligado/desligado.
- **Correção ou ação proposta:** Distinguir valores lógicos, representação 1/0 e níveis físicos de sinais, preservando a ponte didática para computação.
- **Prioridade:** P2.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Distinguir lógica booleana, representação binária e implementação física.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-08 — observação original 08

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** exercicio.md; gabarito.md (relativos ao módulo).
- **Classificação:** Ambiguidade.
- **Evidência:** “Acesso livre” ainda exige uma condição; o solicitante e o caráter alternativo das políticas não estavam suficientemente delimitados.
- **Correção ou ação proposta:** Apresentar políticas alternativas A/B para um aluno solicitante e harmonizar os nomes no exercício e gabarito, sem ampliar o escopo.
- **Prioridade:** P2.
- **Estado da deliberação:** APROVADA.
- **Justificativa humana:** Esclarecer o contexto do exercício, preservando seu objetivo e suas respostas.
- **Autorização de execução:** Execução autorizada na Etapa 06A; commit exclusivo autorizado na Etapa 07.
- **Estado da implementação:** IMPLEMENTADA nos dois Markdown autorizados; contexto de aluno solicitante e políticas A/B harmonizado.
- **Estado da validação:** VALIDADA na Etapa 06A e novamente antes do commit: questões correspondentes, respostas e critérios preservados; expressões e tabelas idênticas; git diff --check passou.
- **Estado da integração Git:** Commit local criado: `def2abf391bb985847b4fd08edb1e77102a0d610` — `docs(modulo-01): esclarece politicas de acesso no exercicio`. Somente exercicio.md e gabarito.md; 18 inserções e 18 exclusões. Publicação em branch e abertura de PR autorizadas na Etapa 08; merge não autorizado. O registro de operações abaixo distingue autorização de realização.

## M01-09 — observação original 09

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** exercicio.md (relativos ao módulo).
- **Classificação:** Lacuna de cobertura avaliativa, não defeito do objetivo atual.
- **Evidência:** O exercício avalia AND/OR; não avalia diretamente NOT, XOR ou expressões compostas presentes no módulo.
- **Correção ou ação proposta:** Manter o escopo atual. Não ampliar somente para abranger todo o módulo; eventual revisão exige deliberação específica.
- **Prioridade:** P3.
- **Estado da deliberação:** PENDENTE.
- **Justificativa humana:** Não ampliar o exercício apenas para abranger todo o módulo. Preservar seu escopo atual.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-10 — observação original 10

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** p_xor_q.gif; logica_booleana2.png (relativos ao módulo).
- **Classificação:** Lacuna de articulação pedagógica.
- **Evidência:** O GIF XOR é correto, mas a síntese estática não compara explicitamente OR e XOR no caso de duas entradas verdadeiras.
- **Correção ou ação proposta:** Considerar futuramente comparação breve OR/XOR; não ampliar o exercício nem modificar o GIF.
- **Prioridade:** P3.
- **Estado da deliberação:** PENDENTE.
- **Justificativa humana:** Comparação OR/XOR é opcional e não constitui correção necessária.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-11 — observação original 11

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** Todos os PNGs e GIFs do módulo 01 (relativos ao módulo).
- **Classificação:** Melhoria.
- **Evidência:** PNGs têm vários painéis e GIFs avançam a cada três segundos; não houve teste com estudantes ou dispositivos específicos.
- **Correção ou ação proposta:** Investigar legibilidade e ritmo com o público antes de alterar diagramação ou duração.
- **Prioridade:** P3.
- **Estado da deliberação:** PENDENTE.
- **Justificativa humana:** Alterações de legibilidade e ritmo dependem de evidências adicionais.
- **Autorização de execução:** Execução não autorizada.
- **Estado da implementação:** NÃO IMPLEMENTADA.
- **Estado da validação:** Evidência da auditoria registrada; nenhuma versão corrigida implementada ou validada.
- **Estado da integração Git:** Sem alteração a integrar.

## M01-12 — observação original 12

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** problemas_condicoes5.png; logica_booleana.png; logica_booleana2.png (relativos ao módulo).
- **Classificação:** Ponto positivo.
- **Evidência:** Colunas intermediárias e representações V/F e 1/0 permitem acompanhar e conferir o cálculo.
- **Correção ou ação proposta:** Manter as explicações intermediárias e a correspondência V/F–1/0.
- **Prioridade:** Preservação.
- **Estado da deliberação:** APROVADA — PRESERVAÇÃO.
- **Justificativa humana:** Manter as explicações intermediárias e a correspondência V/F–1/0.
- **Autorização de execução:** Preservação aprovada; sem autorização de alteração própria.
- **Estado da implementação:** Preservação mantida; nenhuma edição própria necessária.
- **Estado da validação:** Característica examinada na auditoria inicial; preservada nas alterações da proposta 08.
- **Estado da integração Git:** Sem alteração própria a integrar; não confundir preservação com execução de correção.

## M01-13 — observação original 13

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** not_p.gif; p_and_q.gif; p_or_q.gif; p_xor_q.gif (relativos ao módulo).
- **Classificação:** Ponto positivo.
- **Evidência:** Todos os 14 quadros foram inspecionados: NOT 2, AND 4, OR 4 e XOR 4; os resultados estão corretos.
- **Correção ou ação proposta:** Manter os GIFs e suas demonstrações.
- **Prioridade:** Preservação.
- **Estado da deliberação:** APROVADA — PRESERVAÇÃO.
- **Justificativa humana:** Manter os GIFs e suas demonstrações.
- **Autorização de execução:** Preservação aprovada; sem autorização de alteração própria.
- **Estado da implementação:** Preservação mantida; nenhuma edição própria necessária.
- **Estado da validação:** Característica examinada na auditoria inicial; preservada nas alterações da proposta 08.
- **Estado da integração Git:** Sem alteração própria a integrar; não confundir preservação com execução de correção.

## M01-14 — observação original 14

- **Módulo:** `01_Logica_e_Raciocinio`.
- **Arquivo(s):** gabarito.md (relativos ao módulo).
- **Classificação:** Ponto positivo.
- **Evidência:** Aceita identificadores alternativos, diferentes ordens das linhas e tabela conjunta; apresenta justificativas e erros frequentes.
- **Correção ou ação proposta:** Manter a flexibilidade dos critérios de correção.
- **Prioridade:** Preservação.
- **Estado da deliberação:** APROVADA — PRESERVAÇÃO.
- **Justificativa humana:** Manter a flexibilidade dos critérios de correção do gabarito.
- **Autorização de execução:** Preservação aprovada; sem autorização de alteração própria.
- **Estado da implementação:** Preservação mantida; nenhuma edição própria necessária.
- **Estado da validação:** Característica examinada na auditoria inicial; preservada nas alterações da proposta 08.
- **Estado da integração Git:** Sem alteração própria a integrar; não confundir preservação com execução de correção.

## Próxima auditoria

Módulos 02–10: não auditados integralmente nesta etapa. Leituras pontuais anteriores para estabelecer relações não equivalem a auditoria. Iniciar apenas após autorização, um módulo por vez, com inspeção real de cada material, evidências localizadas, avaliação de exercícios/gabaritos e recomendações submetidas à deliberação humana. Nenhuma sequência pedagógica obrigatória é inferida da numeração.

## Etapa 08 — autonomia operacional e publicação

- **Deliberação vigente:** a implementação de um conjunto aprovado abrange verificações, correção de problemas técnicos introduzidos, commits, organização de branches, push e abertura de PR, salvo restrição explícita. Aprovação conceitual isolada continua sem autorizar edição. Merge não é automático.
- **Estado remoto verificado:** PR #1 integrado à main no commit `85186373c1059a923efdbcf2dd9a2778a379b7aa`, incluindo inventário e README. Esse avanço é conhecido e não impede a publicação atual.
- **Histórico preservado:** commit da proposta 08 `def2abf391bb985847b4fd08edb1e77102a0d610`; sem rebase, force-push ou reescrita.
- **Escopo de publicação:** proposta 08 nos dois Markdown e commit separado de `AGENTS.md` e deste checklist. Nenhum PNG, GIF ou protótipo será incluído.
- **Estado operacional ao preparar o commit:** governança atualizada e validada; commit, push e abertura de PR autorizados e ainda não concluídos nesse ponto. Os resultados posteriores serão informados na conversa e no PR; esta autorização não é evidência de execução.
- **Pendências preservadas:** 01/02 sem aprovação visual humana ou substituição do original; 04/05/07 aprovadas conceitualmente sem implementação autorizada; 03/06/09/10/11 pendentes; 12/13/14 preservação.
- **Próximo controle humano:** revisão do PR e decisão sobre integração. Não iniciar novas alterações pedagógicas nesta etapa.


## Retroalimentação — capítulo 02 / reavaliação da PR #13

Base de governança consultada: `origin/main` no commit `e89cc0b`; `AGENTS.md` (blob `fbfd71129bd4f4cf869d0b8d2abc839dff4509e8`) e `curadoria/protocolo_retroalimentacao.md` (blob `3b07e05e4420a971c56acf2b949a0f775e9151dc`, estado declarado: protocolo operacional sujeito à homologação humana). Não se atribui número de versão inexistente. Aplicação expressamente solicitada pelo responsável humano nesta tarefa. Classificações D/P/V/G conforme o protocolo; o registro anterior permanece histórico.

Escopo autorizado: correções documentais objetivas mínimas no catálogo 02, registro neste checklist e publicação em PR independente. Nenhuma edição dos originais, mapas, dossiês, vocabulário, inventário ou governança normativa foi autorizada. A PR #13 permanece uma entrega espacial válida em avaliação, não automaticamente homologada.

As evidências abaixo remetem ao [relatório da PR #13](https://github.com/repiazza/Class_Material/blob/8bba787/02_Sistemas_de_Numeracao/evidencias_mapa_espacial/autoauditoria.md). Os 12 hashes dos originais foram reconferidos com o JSON dessa PR e permanecem iguais. Houve nova abertura dos originais questionados e dos seis quadros do GIF signed_unsigned; a inspeção anterior dos demais originais permanece aplicável a esses mesmos binários. Não se realizou nova auditoria geral do acervo.

### M02-RF-001 — PNG confundido documentalmente com exemplo do GIF

- **Classe:** D — divergência documental objetiva.
- **Capítulo / artefato:** `02_Sistemas_de_Numeracao/02_Catalogo_Semantico.docx`.
- **Responsável pela origem:** curadoria documental do catálogo.
- **Evidência:** Registro 10, `signed_unsigned.png`: o painel central mostra 1010, 10/−6, quatro bits; painel inferior direito contém declarações C e ressalva do modelo. Não há terminal nem exemplo 11111111 nesse PNG. O exemplo 255/−1 e o terminal aparecem em `signed_unsigned.gif`. A correspondência com o GIF é demonstrada; a causa histórica da troca é hipótese.
- **Antes:** Conteúdo apresentado: Contrasta tipos inteiros com e sem sinal em C e demonstra que a mesma sequência de bits pode representar números diferentes. Ilustra a leitura de 11111111 como 255 em unsigned e −1 em signed de 8 bits.
- **Depois:** Conteúdo apresentado: Contrasta interpretações com e sem sinal e demonstra que a mesma sequência de bits pode representar números diferentes. Ilustra a leitura de 1010 como 10 em unsigned e −6 em signed, em complemento de dois, no modelo didático de quatro bits; relaciona a interpretação aos tipos inteiros em C.
- **Antes:** Representação e exemplos: Trechos de código, representação visual de oito bits e saída de terminal.
- **Depois:** Representação e exemplos: Diagramas de quatro bits com setas, cálculo com peso negativo do MSB, tabelas comparativas de valores e faixas, e declarações signed char e unsigned char acompanhadas da ressalva do modelo didático de quatro bits.
- **Impacto / dependências:** As sete regiões desse PNG na PR #13 já descrevem o original correto; preservá-las. Palavras-chave byte/tipos C continuam sustentadas pelas notas sobre char e contexto real de oito bits; glossário e índice reverso não mudam. V02-005 do dossiê 02 atribui ao PNG o exemplo 11111111 e duas saídas; precisa de revisão documental delimitada antes de usar essa atribuição em roteiro/produção, sem alteração automática nesta tarefa.
- **Estado da deliberação:** APROVADA, no conjunto de correções documentais objetivas expressamente autorizado nesta solicitação; aprovação da integração permanece humana.
- **Autorização de implementação:** autorizada exclusivamente para descrição fiel do original, sem alteração pedagógica.
- **Implementação e validação:** correção aplicada; DOCX íntegro e reaberto, demais parágrafos e componentes preservados. Coordenadas e originais sem alteração.
- **Integração Git:** mudança preparada para commit e PR documental próprios; hashes/links de publicação serão informados na conversa e na descrição da PR. Este registro não presume publicação ou merge.

### M02-RF-002 — Comparação não exibida sobre quantidade e máximo

- **Classe:** D — divergência documental objetiva.
- **Capítulo / artefato:** `02_Sistemas_de_Numeracao/02_Catalogo_Semantico.docx`.
- **Responsável pela origem:** curadoria documental do catálogo.
- **Evidência:** Registro 05, `combinacao_bits.png`: fórmulas 2¹, 2², 2³, 2ⁿ, tabelas e conclusão de duplicação. Não há comparação explícita entre quantidade 2ⁿ e máximo 2ⁿ−1. Retirada somente a atribuição visual não sustentada; a distinção matemática continua válida em outros contextos.
- **Antes:** Conteúdo apresentado: Apresenta o crescimento do número de combinações de n bits pela expressão 2ⁿ. Exemplifica os casos de 1, 2 e 3 bits, chegando à fórmula geral e distinguindo quantidade de combinações de valor máximo.
- **Depois:** Conteúdo apresentado: Apresenta o crescimento do número de combinações de n bits pela expressão 2ⁿ. Exemplifica os casos de 1, 2 e 3 bits, chegando à fórmula geral e mostrando que cada bit adicional duplica o número de combinações.
- **Impacto / dependências:** As seis regiões desse arquivo descrevem contagem e duplicação corretamente e são preservadas. O dossiê V02-002 atribui essa distinção ao registro 05; exige revisão dessa atribuição, sem descartar a narrativa ou o candidato. Glossário/índice reverso não afetados.
- **Estado da deliberação:** APROVADA, no conjunto de correções documentais objetivas expressamente autorizado nesta solicitação; aprovação da integração permanece humana.
- **Autorização de implementação:** autorizada exclusivamente para descrição fiel do original, sem alteração pedagógica.
- **Implementação e validação:** correção aplicada; DOCX íntegro e reaberto, demais parágrafos e componentes preservados. Coordenadas e originais sem alteração.
- **Integração Git:** mudança preparada para commit e PR documental próprios; hashes/links de publicação serão informados na conversa e na descrição da PR. Este registro não presume publicação ou merge.

### M02-RF-003 — Progressão do GIF não altera os valores dos objetos

- **Classe:** D — divergência documental objetiva.
- **Capítulo / artefato:** `02_Sistemas_de_Numeracao/02_Catalogo_Semantico.docx`.
- **Responsável pela origem:** curadoria documental do catálogo.
- **Evidência:** Registro 11, `signed_unsigned.gif`, quadros 0–5: no quadro 0 a linha signed ainda não mostra os bits; no quadro 1 surge −1; quadro 2 compara os padrões; quadros 3 e 4 acrescentam 255 e −1 ao terminal; quadro 5 sintetiza. Os valores não mudam: há apresentação progressiva.
- **Antes:** Conteúdo apresentado: Compara a interpretação dos mesmos oito bits como unsigned e signed. Ao longo da animação, a representação binária permanece igual, mas o resultado numérico com sinal muda conforme a interpretação em complemento de dois.
- **Depois:** Conteúdo apresentado: Compara dois objetos de oito bits: unsigned char com valor 255 e signed char com valor −1, no modelo de complemento de dois. A animação apresenta progressivamente as representações, iguais a 11111111 quando ambas estão exibidas, destaca as linhas de código e acrescenta as saídas unsigned: 255 e signed: -1 ao terminal; os valores dos objetos não mudam.
- **Impacto / dependências:** As três regiões desse GIF mantêm vínculos semânticos corretos; caixas e evidências permanecem válidas. A descrição corrigida não remove o defeito de texto do quadro 2 (M02-RF-005). Glossário e índice reverso não afetados.
- **Estado da deliberação:** APROVADA, no conjunto de correções documentais objetivas expressamente autorizado nesta solicitação; aprovação da integração permanece humana.
- **Autorização de implementação:** autorizada exclusivamente para descrição fiel do original, sem alteração pedagógica.
- **Implementação e validação:** correção aplicada; DOCX íntegro e reaberto, demais parágrafos e componentes preservados. Coordenadas e originais sem alteração.
- **Integração Git:** mudança preparada para commit e PR documental próprios; hashes/links de publicação serão informados na conversa e na descrição da PR. Este registro não presume publicação ou merge.

### M02-RF-004 — Peso da posição 3 em msb_lsb.png

- **Classe:** P — inconsistência pedagógica do original; prioridade P1.
- **Capítulo / arquivo:** `02_Sistemas_de_Numeracao/msb_lsb.png`, linha Peso, coluna posição 3, aproximadamente x=575–670, y=400–505.
- **Evidência:** rótulo `2⁴` e valor `16` repetem a posição 4. Pela regra posicional já declarada no material, posição 3 tem `2³ = 8`. Conferência direta do original; evidência na PR #13, região `byte_extremos` e painel 19.
- **Responsável pela origem:** curadoria pedagógica e edição do PNG.
- **Proposta mínima:** substituir exclusivamente `2⁴` por `2³` e `16` por `8` na célula da posição 3; preservar tabela, demais valores, posições e setas. Não editar agora.
- **Impacto / dependências:** regiões `integral` e `byte_extremos`; demais regiões não são defeituosas por consequência automática. Defeito é P, não G: o recorte preserva exatamente o conteúdo errado da fonte.
- **Estado da deliberação:** PENDENTE. Autorização de implementação: NÃO concedida para o PNG. Implementação: não realizada.
- **Após eventual aprovação e edição:** conferir célula e preservação das demais áreas, atualizar SHA-256/dimensões no mapa, verificar caixas afetadas e renderizar/reinspecionar suas projeções. Rever descrição do catálogo apenas se a alteração exigir; não regenerar todo o mapa.

### M02-RF-005 — Texto encoberto no original signed_unsigned.gif

- **Classe:** P — defeito do original; prioridade P2.
- **Capítulo / arquivo:** `02_Sistemas_de_Numeracao/signed_unsigned.gif`, quadro de índice 2 (passo 3 de 6), faixa explicativa inferior esquerda, aproximadamente y=645–680; encobrimento à direita pelo painel do terminal em x≈815.
- **Evidência:** frase legível até “Os dois objetos apresentam o mesmo padrão de 8 bits neste mo…”; o restante já está encoberto no original completo. Os quadros 0–5 foram reabertos. [Quadro original registrado na PR #13](https://github.com/repiazza/Class_Material/blob/8bba787/02_Sistemas_de_Numeracao/evidencias_mapa_espacial/original_signed_unsigned_quadro02.png).
- **Responsável pela origem:** geração/edição da animação original.
- **Encaminhamento:** submeter à aprovação a redisposição da frase dentro do painel (por exemplo, quebra de linha), preservando os demais elementos e estados. Não completar o texto oculto por conjectura: recuperar o texto integral na fonte editável ou deliberar a redação antes da edição.
- **Impacto / dependências:** regiões `integral` e `codigo_contexto`; `bits_terminal` não recebe automaticamente o defeito do painel esquerdo. Classificação P, não falha do enquadramento.
- **Estado da deliberação:** PENDENTE. Autorização de implementação: NÃO concedida para o GIF. Implementação: não realizada.
- **Após eventual aprovação e edição:** verificar todos os estados alterados, duração/ordem/loop, integridade da frase e painéis, hash e dimensões; atualizar metadados do mapa e renderizar/reinspecionar apenas regiões afetadas, recalculando caixas somente se o leiaute mudar.

### M02-RF-006 — Ressalvas visuais previstas, sem bloqueio espacial

- **Classe:** V — observações aceitas pela política de preservação.
- **Arquivos / ocorrências:** visões `integral` dos 12 materiais; `tabela_nibble` de sistemas_representacao_numerica2.png; `ideia_principal` de combinacao_bits.png; `definicao`/`explicacao_resumo` de msb_lsb.png; `reta_nibble` e fragmento lateral em `linguagem_c` de signed_unsigned2.png; pequenas margens dos painéis contíguos. IDs e evidências estão no relatório da PR #13.
- **Evidência e justificativa:** unidades horizontais e quadros inteiros preservam contexto; margens e resíduo de painel vizinho evitam perda de títulos, texto ou relações. Visão geral reduzida não promete leitura detalhada de cada painel. O fragmento lateral de linguagem C decorre de contorno irregular; um corte mais justo removeria conteúdo principal.
- **Responsável:** curadoria espacial; nenhuma intervenção corretiva necessária nestes casos.
- **Estado da deliberação:** APROVADA — PRESERVAÇÃO, conforme instrução expressa de preservar os acertos e não refazer recortes por estética. Não equivale à homologação integral da PR #13.
- **Ação / impacto:** manter coordenadas e projeções; não classificar V como pendência impeditiva. A amostragem temporal dos GIFs continua sendo limite de cobertura declarado, não defeito geométrico demonstrado. As ocorrências P dos mesmos arquivos continuam independentes.

### M02-RF-007 — Defeitos de exportação/recorte já corrigidos na PR #13

- **Classe:** G para as duas bordas cortadas; a colisão de nomes das evidências foi falha técnica de rastreabilidade, não defeito dos originais.
- **Arquivos / regiões:** contagem_0_a_15.gif / `contagem_e_calculo`; contagem_0_a_15_hexa.gif / `tres_representacoes`; evidência `integral` de signed_unsigned.png colidia com a do GIF.
- **Evidência / correção existente:** caixas ampliadas de [32,225,1325,826] para [30,220,1370,835], reexportadas e reinspecionadas na PR #13; nomes finais incluem extensão png/gif. Comparações antes/depois e validação pixel a pixel estão no relatório dessa PR. Não se reintroduziu nem repetiu a correção.
- **Responsável:** curadoria espacial / exportação de evidências.
- **Estado da deliberação:** APROVADA — PRESERVAÇÃO do trabalho corrigido, conforme solicitação atual; integração/homologação global da PR #13 continuam humanas.
- **Implementação / revalidação:** correção técnica concluída na PR #13, commit `8bba787`. Nenhum defeito G remanescente demonstrado nesta reavaliação. Coordenadas e evidências não alteradas nesta PR documental.

### M02-RF-008 — Glifos sobrepostos na lista hexadecimal

- **Classe:** P — possível defeito de acabamento do original, sem decisão pedagógica automática; prioridade P3.
- **Arquivo / evidência:** sistemas_representacao_numericas.png, painel “Outros sistemas numéricos”, linha hexadecimal: glifos próximos de 5/6 aparecem sobrepostos/duplicados no próprio original, conforme laudo da PR #13. Não é corte causado pelo mapa.
- **Responsável / encaminhamento:** curadoria geradora do PNG; investigar a fonte gráfica para confirmar a redação e necessidade de ajuste. Não escolher correção por suposição.
- **Impacto:** regiões `integral` e `outros_sistemas`; preservar caixas. Não bloqueia a integração do mapa; exige atenção se essa lista for usada para ensino dos símbolos.
- **Estado da deliberação:** PENDENTE; edição do original não autorizada e não executada.

### Conclusão da reavaliação da PR #13

As 67 regiões e seus vínculos foram confrontados com as descrições atuais/corrigidas e os mesmos binários originais. Mudaram quatro parágrafos de três registros do catálogo, sem alteração de nomes, etiquetas, glossário ou índice reverso. Os sete IDs de signed_unsigned.png, seis de combinacao_bits.png e três de signed_unsigned.gif continuam descrevendo as unidades efetivamente presentes; as coordenadas não dependem dos exemplos incorretamente atribuídos pelo catálogo. A PR #13 e seus 113 arquivos permanecem byte a byte intocados nesta execução.

As quatro pendências anteriormente contadas no relatório espacial são duas ocorrências P em quatro regiões (M02-RF-004 e 005), não quatro defeitos geométricos. O relatório e o campo de confiança do JSON da PR #13 são registros históricos dessa autoauditoria; este checklist fornece a classificação por origem sem apagar evidências ou afirmar que os originais foram corrigidos. As observações V não impedem integração. Recomenda-se que a revisão humana possa aprovar/integrar a entrega espacial independentemente das correções P e da PR documental, mantendo tais limites explícitos. Isso não libera o uso pedagógico de uma célula incorreta ou de texto encoberto nem declara GERADO_OK de produção audiovisual.

Revalidação atual: pré-integração da correção documental, limitada à semântica e integridade. Após aprovação/integração desta PR, conferir que o catálogo publicado contém estes quatro parágrafos e retomar os derivados realmente afetados; não reconstruir mapas/dossiês por padrão. V02-002 e V02-005 permanecem sinalizados para revisão das atribuições documentais, sem edição nesta execução. Não foi identificado roteiro individual existente do capítulo 02 a atualizar.


## M01-AV-001 — Dependência espacial ausente no piloto V01-003

- **Ocorrência de revisão:** V01-003-REV-001; preparação da montagem, S01–S05, sem timestamps efetivos de vídeo.
- **Camada / gravidade:** AV-T — dependência de entrada / BLOQUEANTE no pré-voo; não é defeito D/P/V/G de um artefato existente.
- **Base / evidência:** main cdb7036; árvore remota/local e histórico local consultados não contêm mapa espacial do capítulo 01. Existe somente 02_Mapa_Espacial.json. Os quatro originais e o roteiro V01-003 estão disponíveis.
- **Responsável / encaminhamento:** disponibilização da fonte espacial vigente, com revisão verificável; depois a produção resolve os IDs das regiões. Não criar mapa substituto ou alterar originais sem autorização.
- **Estado da deliberação:** PENDENTE quanto à fonte espacial; execução experimental já autorizada pelo pedido humano, sem homologação editorial implícita.
- **Autorização / implementação:** preparação, validação documental e publicação autorizadas. Preservados cinco takes literais em plano PENDENTE_REVISAO, manifesto e relatório. Nenhum segmento renderizado; nenhum MP4, WAV ou SRT gerado.
- **Retomada:** obter o mapa 01 e conferir IDs/hashes antes de renderizar; completar produção, inspeção e acesso ao vídeo sem refazer o roteiro. Não declarar GERADO_OK nesta condição.
- **Rastreabilidade:** editorial/montagens/01-003_Montagem.json e videos/V01-003/V01-003_Relatorio.md; commit/PR serão informados na entrega. Este registro não presume integração.


### Retomada do piloto V01-003 após a PR #16

Continuidade de M01-AV-001 / V01-003-REV-001: dependência espacial RESOLVIDA pela integração humana do mapa 01 na PR #16. O registro anterior é o histórico do pré-voo, não o estado corrente da fonte. Falas, cinco takes e estimativa inicial de 70 s preservados; plano completado e produção REFERENCIA efetivamente renderizada com 77,224 s. Nenhum original, mapa, roteiro ou dossiê foi alterado.

- **V01-003-REV-002 / AV-M:** painel conjunto P/Q/R pequeno na primeira exportação. Correção de montagem autorizada executada: cartões homologados individuais e três cláusulas literais no trecho da nomeação; demais clipes preservados. SRT/tempos atualizados e saída completa revalidada. Estado técnico: CORRIGIDA E REINSPECIONADA, sem presumir homologação humana.
- **V01-003-REV-003 / AV-T, BLOQUEANTE de entrega:** MP4, WAV e SRT reais preservados em /workspace/artifacts/V01-003. Uploads GitHub via gh e POST oficial recusados com HTTP 401; zero assets. Rascunho vazio removido, sem publicação. Não há URL acessível do vídeo. Encaminhamento: disponibilização de canal de entrega com upload autenticado funcional. Estado de deliberação: PENDENTE; não solicitar tokens na conversa nem publicar em outro serviço por iniciativa própria.
- **V01-003-REV-004 / inspeção, BLOQUEANTE para validação integral:** métricas de sinal, correlação AAC/PCM, quadros e fronteiras verificados; escuta perceptiva e sincronismo fino não executados na interface. Encaminhamento: revisão auditiva do MP4 efetivo após disponibilização. Estado de deliberação: PENDENTE; não declarar narração/legendas homologadas.
- **Estado da execução:** PENDENTE_REVISAO, não GERADO_OK. Relatório e manifesto: videos/V01-003/. Continuidade na mesma branch e PR #15; publicação documental autorizada, merge não realizado.


## Capítulo 03 — ocorrências da autoauditoria espacial

Mapeamento autorizado do capítulo completo; originais e documentos editoriais preservados. Registros abaixo não autorizam correções das fontes nem homologam o mapa. Evidências e associação às regiões: [autoauditoria](../03_Operacoes_Bitwise/evidencias_mapa_espacial/autoauditoria.md). O histórico anterior permanece inalterado.

### M03-P-001 — P — PENDENTE

- **Arquivo / regiões:** bitwise_not.png; interpretacao; complemento_dois.
- **Evidência:** A coluna signed do painel 4 mostra um glifo ~ antes de 11; o painel 5 também imprime 1111 0101₂ = ~11₁₀, enquanto sua própria conta conclui -11. O sinal do valor negativo fica ambíguo/incorreto na fonte.
- **Proposta / encaminhamento:** Submeter à revisão gráfica/pedagógica a distinção de til e sinal de menos; não substituir o PNG nesta etapa.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Pode afetar a futura escolha de painéis para V03-003; a região exemplo_8_bits continua geometricamente válida. Não se modifica roteiro nem se decide montagem.
- **Confiança:** alta para a divergência gráfica, média para intenção do glifo.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-002 — P — PENDENTE

- **Arquivo / regiões:** mascara_bitwise3.png; valor_original; aplicacao_xor.
- **Evidência:** O original 0xAC=10101100 tem bits 2 e 1 em 1 e 0, mas o painel 2 afirma 1 e 1. O painel 4 desenha resultado 10100000; 0xAC XOR 0x06 é 10101010 (0xAA), conforme o terminal e a legenda do próprio painel 6.
- **Proposta / encaminhamento:** Revisar coerência dos bits, agrupamentos e resultado na fonte, após deliberação. Preservar o recorte e o terminal correto.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Restringe reutilização não qualificada desses dois painéis em propostas sobre alternância, incluindo V03-007.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-003 — P — PENDENTE

- **Arquivo / regiões:** mascara_bitwise4.png; desligar_and_not.
- **Evidência:** No painel de desligar o bit 2, a linha Depois (&) desenha 00001110, mas informa decimal 10/0x0A e afirma ter zerado o bit 2. Com 00001010 & 11111011 o padrão esperado é 00001010.
- **Proposta / encaminhamento:** Submeter a linha binária inconsistente à correção do original; não alterar por recorte.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Afeta demonstrações de limpeza, como o suporte de V03-006, sem invalidar os demais painéis.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-004 — P — PENDENTE

- **Arquivo / regiões:** get_bits.png; outros_exemplos.
- **Evidência:** Na tabela do painel 5, a linha Bit único usa p=2 e n=1 e informa resultado 2/0x02; um campo de um bit só pode resultar em 0 ou 1, e o bit 2 de 0xB2 é 0. A mesma linha contém um dígito 2 dentro do desenho dos bits.
- **Proposta / encaminhamento:** Encaminhar revisão da tabela e de seus desenhos, preservando o PNG e as demais regiões nesta etapa.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Afeta eventual seleção desse quadro em V03-008; não confundir com defeito geométrico.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-005 — P — PENDENTE

- **Arquivo / regiões:** get_bits2.png; getbits.gif; Regiões que incluem a expressão e a construção da máscara; GIF em todos os quadros com código.
- **Evidência:** A expressão em C usa ~(~0 << n), sem sufixo unsigned no literal. Em implementações de complemento de dois, ~0 é int negativo; o deslocamento à esquerda de valor signed negativo tem comportamento indefinido em C11/C17. O retorno unsigned não torna unsigned os intermediários. O PNG afirma que ~0 já gera o valor na largura do tipo unsigned.
- **Proposta / encaminhamento:** Deliberar a revisão do código/texto quanto a tipo sem sinal e limites válidos; não executar código nem substituir silenciosamente expressões.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Não reutilizar como código C portátil validado; pode repercutir em V03-008. O mapa preserva integralmente o que está na fonte.
- **Confiança:** alta para o risco sob C11/C17; nenhuma versão C foi executada/certificada.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-006 — P — PENDENTE

- **Arquivo / regiões:** get_bits2.png; getbits.gif; ordem_apresentada; calculo_posicao; operacao_e_resultado; outras regiões que exibem a sequência.
- **Evidência:** O PNG rotula uma sequência de subexpressões como Ordem de avaliação (precedência) e diz que p+1-n é avaliado primeiro; o GIF apresenta ordem fixa por precedência. Precedência/parentetização não estabelecem essa ordem geral entre os operandos de &.
- **Proposta / encaminhamento:** Deliberar distinção entre ordem didática de apresentação e ordem de avaliação da linguagem, sem modificar os arquivos nesta PR.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** A produção futura deve preservar a ressalva já presente na proposta V03-008; a geometria não corrige a afirmação do original.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-P-007 — P — PENDENTE

- **Arquivo / regiões:** getbits.gif; integral.
- **Evidência:** O cabeçalho informa 2,5 s por etapa, mas cada um dos dez quadros tem duração codificada de 3000 ms: ciclo de 30 s.
- **Proposta / encaminhamento:** Encaminhar discrepância texto/temporização ao responsável pelo GIF; usar os tempos codificados se futuramente autorizado reproduzir a animação.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Afeta sincronismo futuro, sem demandar alteração das caixas espaciais.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.

### M03-D-001 — D — PENDENTE

- **Arquivo / regiões:** mascara_bitwise.png / registro no 03_Catalogo_Semantico.docx; objetivo; mascara; aplicacao; exemplo_c.
- **Evidência:** O registro afirma uso de AND para consultar o estado de um bit e construção por posição. O PNG efetivo exemplifica preservação dos quatro bits inferiores com 0x0F: 0xAD & 0x0F = 0x0D, não uma consulta de posição única.
- **Proposta / encaminhamento:** Proposta documental mínima para deliberação: antes — Demonstra o uso de AND para consultar o estado de um bit; depois — Demonstra o uso de AND para preservar os quatro bits menos significativos de um valor de oito bits, zerando os demais com a máscara 0x0F. Ajustar também a referência visual à máscara do nibble, em vez de atribuir construção por posição ao exemplo. Não alterar catálogo/glossário nesta PR.
- **Responsável pela origem:** curadoria documental para D; autoria/curadoria do material para P, com decisão humana antes de editar.
- **Impacto e derivados:** Reavaliar apenas referências que dependam dessa descrição, por exemplo a função proposta dessa mídia em V03-005; demais fontes do candidato podem sustentar o teste de bit. Preservar regiões espacialmente válidas.
- **Confiança:** alta.
- **Deliberação:** PENDENTE; não há aprovação conceitual presumida nem autorização para corrigir fonte. Autorizados apenas o mapeamento e seu registro.
- **Rastreabilidade:** branch curadoria/mapa-espacial-capitulo-03; artefatos nesta PR de mapeamento, commit informado na entrega. Revalidação futura restrita às fontes/regiões e derivados efetivamente afetados; geometrias válidas preservadas.


## V03-003 — revisão da referência audiovisual experimental

### V03-003-REV-001 — AV-S / inspeção — PENDENTE

- **Escopo / autorização:** montagem e execução experimental explicitamente autorizadas após aprovação humana da PR #20. Cinco takes e falas preservados. Não autoriza correções das fontes ou homologação editorial.
- **Segmentos / intervalo:** S01 a S05, MP4 0–91,833333 s; plano medido em PCM até 91,848 s.
- **Evidência:** MP4 com voz pt-BR real, SRT provisório por blocos medidos, decodificação integral e métricas aprovadas; 12 quadros examinados visualmente e 22 amostras de fronteiras comparadas. Escuta perceptiva e playback contínuo não executados pelo agente, sem ferramenta disponível nesta interface.
- **Gravidade:** impedimento para alegar inspeção audiovisual integral; não impede disponibilizar a referência experimental já produzida.
- **Responsável / encaminhamento:** revisão humana de pronúncia, dígitos, ritmo e sincronismo fino no MP4 entregue, preservando os artefatos válidos. Não ressintetizar ou renderizar preventivamente.
- **Estado:** PENDENTE_REVISAO; aprovação/seleção do roteiro e aprovação da PR técnica não homologam automaticamente a voz ou o vídeo. Sem falha de entrega: link real /workspace/artifacts/V03-003/V03-003.mp4, com orientação Salvar vídeo como...; confirmação de download não exigida.
- **Fontes:** M03-P-001 evitada por seleção de regiões válidas, sem alterar/corrigir o original; demais M03 fora dos materiais escolhidos. Decisões e pendências anteriores preservadas.
- **Rastreabilidade:** editorial/montagens/03-003_Montagem.json; videos/V03-003/V03-003_Manifesto.json e V03-003_Relatorio.md; branch audiovisual/piloto-v03-003, commit/PR informados na entrega. Revalidar somente derivados afetados se revisão exigir correção autorizada.

## Experimento integrado do capítulo 04

### P04-001 — P — PENDENTE

- **Origem / evidência:** `04_Argumentos_CommandLine/strtok_execucao_tokens.gif`, quadro 3, aos 9 s. A primeira tokenização já representa todos os delimitadores como `\0`; chamadas sucessivas de `strtok` substituem cada delimitador quando alcançado, não todos na primeira chamada. Evidência preservada em `04_Argumentos_CommandLine/evidencias_mapa_espacial/P04-001-strtok-quadro03.png`.
- **Encaminhamento:** avaliar a evolução intermediária do GIF na camada do original. Nenhuma alteração pedagógica autorizada ou executada. Confiança alta; estado final não implica correção da evolução intermediária.
- **Impacto / preservação:** não participa de V04-004. Mapa, dossiê e demais fontes preservados; eventual revalidação futura restrita aos derivados afetados.
- **Rastreabilidade:** `04_Argumentos_CommandLine/04_Autoauditoria_Mapa.md`; branch `audiovisual/experimento-integrado-capitulo-04`. Registro não altera decisões humanas anteriores.

### V04-004-REV-001 — AV-S / inspeção — PENDENTE

- **Autorização:** experimento integrado, excepcional, com escolha de um candidato somente após salvar o dossiê. Selecionado V04-004 de `editorial/dossies/04_Dossie_Editorial.docx`, versão 1.0; candidato e roteiro permanecem PROPOSTO.
- **Limitação:** inspeção visual por quadros e fronteiras e validações técnicas não substituem escuta perceptiva contínua. Sem ferramenta de reprodução auditiva para o agente nesta interface; pronúncia, naturalidade e sincronismo fino da referência ficam PENDENTE_REVISAO.
- **Encaminhamento:** revisar humanamente o MP4 já entregue; não ressintetizar nem regenerar artefatos válidos preventivamente. SRT provisório medido sobre as amostras da síntese local.
- **Rastreabilidade:** `editorial/montagens/04-004_Montagem.json`, `videos/V04-004/V04-004_Manifesto.json` e `V04-004_Relatorio.md`; mesma branch do experimento. Não representa homologação editorial ou autorização de merge.

## Motor 3 — primeiro núcleo de finalização

### M3-V04-ASR-001 — AV-S / transcrição — PENDENTE

- **Autorização:** implementação e testes do primeiro núcleo; V04-004 como referência. Não autoriza alterações dos originais ou merge.
- **Evidência:** backend local faster-whisper base executado sobre o áudio sintético anterior; trocas textuais e palavra `o` com início=fim em 50,74 s. Resultado preservado em `videos/V04-004/execucoes/M3-B-asr-sintetico/transcricao.json`. Não representa gravação humana.
- **Conduta:** temporização inválida recusada; nenhum vídeo/SRT gerado com esse ASR. Bloqueio reproduzido por transcrição preservada em `M3-B-bloqueio-final`; não foram inventados tempos ou cadastradas equivalências para forçar aprovação.
- **Estado e impacto:** Marco A demonstrado. Marco B humano/autônomo não concluído; responsável confirmou que ainda não há gravação humana. Teste controlado por enunciados sintéticos não substitui essa demonstração.
- **Encaminhamento:** avaliar transcrição e associação com a futura gravação humana, preservando o núcleo, as fontes e as renderizações válidas. Reformulações desconhecidas e ressalvas não confirmadas permanecem pendentes; sem correção silenciosa da fala.
- **Rastreabilidade:** `videos/motor3/RELATORIO.md`, testes e evidências; branch `audiovisual/motor3-nucleo`. Estados e decisões anteriores preservados.

## Pilotos do protocolo de catalogação semântica — capítulos 04 e 13

Implementação do protocolo e pilotos autorizados. Os registros abaixo são encaminhamentos **PENDENTES**, sem aprovação conceitual ou autorização para modificar fontes, catálogos vigentes ou inventário. O novo catálogo é experimental. Não se repetiu a certificação visual nem se alteraram decisões anteriores.

Fontes: checkout `725b9f4`; hashes abaixo. Evidência é o original identificado por painel/região; laudos e catálogos completos estão fora do Git em `/workspace/artifacts/catalogacao-pilotos-04-13/`. P04-001 foi novamente observada em `strtok_execucao_tokens.gif`, quadro 3, aos 9 s, e permanece no registro original, sem novo ID ou mudança de estado.

### C04-P-001 — P — PENDENTE

- **Arquivo:** `04_Argumentos_CommandLine/argc_argv.png`.
- **Fonte SHA-256:** `7b386a4262cae06b6c3afc8d903c47cadfc9c09a661076d179a538466d7ead7b`.
- **Evidência:** Painel 6 afirma que argc é sempre pelo menos 1. Em C argc pode ser zero; o exemplo com argc=4 permanece válido.
- **Encaminhamento proposto:** Deliberar a qualificação da frase, preservando exemplo e vetor.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C04-P-002 — P — PENDENTE

- **Arquivo:** `04_Argumentos_CommandLine/cmdline_standard.png`.
- **Fonte SHA-256:** `a92a62d71527e5b91dc528953693dda3a97a708a8980fdc69b9d162eab70489e`.
- **Evidência:** Painel 7 declara char *pszArg = "--limite=100" e passa esse literal a strtok. A função tenta modificar o objeto literal, comportamento indefinido em C.
- **Encaminhamento proposto:** Deliberar uso de buffer modificável no exemplo, sem implementar a troca.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C04-P-003 — P — PENDENTE

- **Arquivo:** `04_Argumentos_CommandLine/conversao_argumentos.png`.
- **Fonte SHA-256:** `cd2734f7c1e363c11ff7fc3883d1c0842e6a3e21d91fc7db77feb8960b509feb`.
- **Evidência:** Painel 3 declara long iA,iB, mas as conversões de argv[1] e argv[2] atribuem a iA. O printf utiliza iB sem inicialização; as saídas desenhadas não validam esse código.
- **Encaminhamento proposto:** Deliberar revisão da segunda atribuição e verificar apenas os derivados que usam esse código.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C04-P-004 — P — PENDENTE

- **Arquivo:** `04_Argumentos_CommandLine/envp.png`.
- **Fonte SHA-256:** `0c71ea001364d5c1c3db280afa5c050162edc5433d39a5b11e82990996fb660a`.
- **Evidência:** Painel 2 chama argc, argv e envp de vetores; argc é inteiro escalar na própria assinatura.
- **Encaminhamento proposto:** Deliberar ajuste da frase que distingue contagem e vetores, sem alterar o original nesta etapa.
- **Impacto:** médio. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C04-D-001 — D — PENDENTE

- **Documento afetado:** `04_Argumentos_CommandLine/04_Catalogo_Semantico.docx`, registro `resumo2.png`.
- **Antes:** “Estrutura C, fluxo argumento → ambiente → padrão, exemplos de execução, validação e representação dos campos configurados em memória.”
- **Depois proposto:** “Estrutura C, aplicação dos valores na ordem padrão → ambiente → argumentos, com maior prioridade dos argumentos, exemplos de execução, validação e representação dos campos configurados em memória.”
- **Arquivo:** `04_Argumentos_CommandLine/resumo2.png`.
- **Fonte SHA-256:** `cb8319c8cdb9179042817ed708921ba2738335582a065e2d2a7ca2be40b487c0`.
- **Evidência:** Registro vigente diz fluxo argumento → ambiente → padrão; painéis 2 e 3 mostram atribuição padrão → ambiente → argv, com argumentos de maior prioridade.
- **Encaminhamento proposto:** Proposta documental: distinguir ordem de aplicação padrão→ambiente→argumentos da prioridade argumentos→ambiente→padrão. Catálogo vigente preservado.
- **Impacto:** médio. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C04-D-002 — D — PENDENTE

- **Documento afetado:** `04_Argumentos_CommandLine/04_Catalogo_Semantico.docx`, registro `typedef.jpeg`.
- **Antes:** “Quadros com struct, typedef struct, alias para ponteiro, comparação de declarações, exemplo de função e diagrama de memória.”
- **Depois proposto:** “Quadros com struct e typedef struct, comparação de nomes de tipos, campos, parâmetros e funções pela convenção apresentada; declarações de ponteiros e exemplo de alocação com malloc.” A revisão da etiqueta `estrutura de configuração` permanece proposta separada dentro desta ocorrência, por falta de suporte nesse arquivo.
- **Arquivo:** `04_Argumentos_CommandLine/typedef.jpeg`.
- **Fonte SHA-256:** `394dbc1fceb051bdc4a3bfef8ea5ae18d901e514bd01e549b361e0b908f0b6c3`.
- **Evidência:** Registro vigente menciona alias para ponteiro e diagrama de memória. Original mostra alias de estrutura, declarações de ponteiros e anotações de nomes/alocação; não mostra typedef de ponteiro. Etiqueta estrutura de configuração não é sustentada nesse arquivo específico.
- **Encaminhamento proposto:** Propor descrição das convenções, alias de estrutura e alocação efetivamente mostrados; reavaliar somente a etiqueta sem suporte. Nenhuma correção aplicada.
- **Impacto:** médio. **Confiança:** alta para a ausência de typedef de ponteiro; média para a revisão da etiqueta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-001 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/gcc_preprocessor.png`.
- **Fonte SHA-256:** `41183592c998362bc4f429c7f94cab321e783743fb6129e284028589629196a6`.
- **Evidência:** Painel -D usa -DUSE_LOG=1, mas o código testa #ifdef USELOG. São identificadores distintos.
- **Encaminhamento proposto:** Deliberar harmonização do nome da macro, sem alterar o PNG.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-002 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/gcc_preprocessor.png`.
- **Fonte SHA-256:** `41183592c998362bc4f429c7f94cab321e783743fb6129e284028589629196a6`.
- **Evidência:** Caixa do painel -I afirma busca apenas nos diretórios padrão sem -I. #include com aspas também pesquisa o diretório do arquivo corrente antes dos demais caminhos pertinentes.
- **Encaminhamento proposto:** Deliberar qualificação da busca conforme forma de inclusão, sem alterar a imagem.
- **Impacto:** médio. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-003 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/make2.png`.
- **Fonte SHA-256:** `716fb52e3f669c84ff25fee070aaa2389a13dda04cf7c62a055f7e07bd834618`.
- **Evidência:** Quadro Outros exemplos úteis apresenta clean: sem pré-requisitos e receita rm -f $^. Nesse contexto $^ é vazio; os objetos mencionados na legenda não estão listados.
- **Encaminhamento proposto:** Deliberar exemplo de limpeza coerente com a regra exibida; não executar limpeza nem mudar a fonte.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-004 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/make4.png`.
- **Fonte SHA-256:** `021965ccac7ce7f3fff42e7cd8da834a6d079138ec303728e9905f6bd2eaf1ca`.
- **Evidência:** Árvore põe os fontes em src/, enquanto o Makefile usa %.o: %.c, sem src/ ou VPATH. A regra genérica é válida em outro arranjo, mas não demonstra localizar esses fontes.
- **Encaminhamento proposto:** Deliberar consistência entre árvore e pré-requisito da regra.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-005 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/make7.png`.
- **Fonte SHA-256:** `2800f6a1d5a2d75934efdfb3b6dd30f504c767bc434e06bc65716877402820a8`.
- **Evidência:** Código dito completo tem -MMD -MP, mas não inclui os .d nem cria obj/bin. Após touch include/calc.h, terminal recompila só calc.o, embora o grafo associe calc.h também a main.c. Gabarito B contém -include e criação de diretórios.
- **Encaminhamento proposto:** Deliberar revisão localizada da completude e do terminal; preservar imagem, gabaritos e demais artefatos até autorização.
- **Impacto:** alto. **Confiança:** alta.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-006 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/make_scripts.png`.
- **Fonte SHA-256:** `fc4988ddb347e4224ea473450d61f1358c61e82d2d36387bd98862ae6c1229ad`.
- **Evidência:** Scripts trocam CONFIG/CFLAGS, mantêm obj/bin e chamam make all. O trecho não declara dependência da configuração; mudar flags isoladamente não garante reconstruir objetos, apesar da sequência desenhada.
- **Encaminhamento proposto:** Deliberar tratamento da mudança de configuração ou qualificação do exemplo; não introduzir outro sistema de build nesta tarefa.
- **Impacto:** alto. **Confiança:** alta para o trecho mostrado; regras estão abreviadas.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

### C13-P-007 — P — PENDENTE

- **Arquivo:** `13_Compilacao_Makefile/gcc_flags2.png`.
- **Fonte SHA-256:** `577ae9aa90d670545f2480e2314d8d242cbbf192dc97febf68953bcebc91f00e`.
- **Evidência:** Painel biblioteca estática diz não depender de outros arquivos para rodar. Isso não garante que o executável inteiro deixe de depender de outras bibliotecas compartilhadas.
- **Encaminhamento proposto:** Avaliar qualificação para o vínculo estático específico, preservando o contraste .a/.so.
- **Impacto:** médio. **Confiança:** alta para a limitação técnica; média para a leitura pretendida da frase.
- **Responsável / limites:** curadoria documental para D; autoria/curadoria pedagógica para P. Preservar materiais e derivados válidos; avaliar apenas dependências efetivamente afetadas. Registro não autoriza implementação.

## Capítulo 14 — ocorrências encaminhadas durante a preparação editorial

### C14-P-001 — P — APROVADA

- **Arquivo:** [cursor_restore.png](../14_Terminal_IO/cursor_restore.png). Versão anterior à correção.
- **Evidência:** na seção de demonstração, a seta marca a posição ao lado de “Início...”. O trecho em C emite uma quebra de linha antes da sequência de salvamento. O mesmo descompasso aparece na vista integral do [painel espacial histórico](https://github.com/repiazza/Class_Material/blob/28be3de/14_Terminal_IO/evidencias_mapa_espacial/painel-3.jpg).
- **Impacto e encaminhamento:** a imagem pode servir para discutir salvamento e restauração com ressalva, mas os quadros não devem ser exibidos como traço literal do trecho. Implementação autorizada e validada. A seta foi substituída pela posição explícita do cursor na segunda linha, e a sobrescrita preserva seu sufixo.

### C14-P-002 — P — APROVADA

- **Arquivo:** [unicode_ascii_utf8.png](../14_Terminal_IO/unicode_ascii_utf8.png). Versão anterior à correção.
- **Evidência:** a saída ilustrada indica seis bytes para “lição”. Em UTF-8, l, i e o ocupam um byte cada; ç e ã, dois cada. A ficha de unicode_ascii_utf8_2.png sustenta o total de sete.
- **Impacto e encaminhamento:** V14-005 usa o exemplo que documenta sete bytes. Implementação autorizada e validada. A tabela e a saída agora mostram os sete bytes.

## Capítulo 14 — Projeto Tetris

### C14-P-003 — P — APROVADA

- **Fonte:** [tetris2.gif na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/tetris2.gif), quadros 4 e 5. A grade mostra três células para I e duas para O. O exercício 5 define ambas com quatro células em matrizes de capacidade 4 × 4.
- **Impacto e encaminhamento:** a figura não serve como referência dos dois modelos. Encaminhar à autoria a revisão das formas ou dos rótulos. A ficha registra a ressalva. Sem autorização para modificar o original.
- **Implementação validada:** I e O têm quatro células verificadas no raster de tetris2.gif, Q4 e Q5. Publicação sujeita à revisão da PR.

### C14-P-004 — P — APROVADA

- **Fonte:** [tetris4.png na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/tetris4.png), quadros 4–6. A cópia rotulada de (1,0) exige destino (0,1) pela fórmula exibida. A marcação aparece em (0,0) e os estados seguintes não recompõem a permutação esperada.
- **Impacto e encaminhamento:** para demonstrar a permutação, usar [tetris5.gif](../14_Terminal_IO/tetris5.gif). Encaminhar revisão das matrizes e do formato à autoria. O arquivo com sufixo .png contém GIF89a. Sem alteração do original.
- **Implementação validada:** Os seis quadros da permutação foram revalidados. O caminho atual é [tetris_rotacao_matriz.gif](../14_Terminal_IO/tetris_rotacao_matriz.gif). A migração precedeu a alteração binária, com hash idêntico. Publicação sujeita à revisão da PR.

### C14-P-005 — P — APROVADA

- **Fonte:** [tetris6.gif na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/tetris6.gif), quadros 2–4. A orientação rotulada 90° muda de lado entre quadros 2 e 3 e o desenho rotulado 180° muda entre quadros 3 e 4.
- **Impacto e encaminhamento:** a sequência não sustenta comparação matricial exata. Usar [tetris7.gif](../14_Terminal_IO/tetris7.gif) e os exemplos do gabarito 6. Encaminhar a revisão dos rótulos e matrizes à autoria.
- **Implementação validada:** tetris6.gif usa o mesmo estado inicial e fecha quatro giros horários, com quatro células em cada orientação. Publicação sujeita à revisão da PR.

### C14-P-006 — P — APROVADA

- **Fonte:** [terminal_non_blocking.gif na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/terminal_non_blocking.gif), quadros 4–6. O trecho usa getchar em sondagens vazias e depois mostra uma tecla. No cenário ilustrado, a leitura de zero bytes pode marcar EOF no stream e impedir novas leituras bem-sucedidas sem limpar o indicador.
- **Impacto e encaminhamento:** usar o contrato de read do gabarito 7 para a explicação de sondagens repetidas. Encaminhar à autoria a decisão entre explicitar clearerr e demonstrar read.
- **Implementação validada:** Os exemplos usam read; PTY confirmou ausência, retomada e distinção de retornos. Publicação sujeita à revisão da PR.

### C14-P-007 — P — APROVADA

- **Fonte:** [terminal_keymap.png na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/terminal_keymap.png). A tabela inclui espaço para queda instantânea, chama S de descida mais rápida e descreve Q, enquanto o switch ilustrado só lista a/d/s/w. A leitura retorna -1 tanto para ausência quanto para erro e usa char.
- **Impacto e encaminhamento:** separar mapeamento ilustrativo do contrato do exercício 7, em que S desce uma célula, espaço fica fora e Q encerra. Para bytes e retornos, usar a referência de gabarito7.md. Encaminhar à autoria a adequação dos exemplos.
- **Implementação validada:** O código e o mapa de teclas seguem o exercício 7; PTY demonstrou a distinção entre ausência, erro, NUL e byte 255. Publicação sujeita à revisão da PR.

### C14-P-008 — P — APROVADA

- **Fonte:** [tetris5.png na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/tetris5.png). A legenda refere movimento por coordenadas, mas a comparação visual mostra orientações diferentes. [tetris4.gif na revisão auditada](https://github.com/repiazza/Class_Material/blob/b3fcb71/14_Terminal_IO/tetris4.gif) ilustra retorno em Y de 4 para 2 em um só quadro.
- **Impacto e encaminhamento:** usar tetris3.gif para demonstrar deslocamentos unitários sem rotação. Encaminhar à autoria a explicitação dos dois tipos de transformação e do salto ilustrativo.
- **Implementação validada:** tetris5.png preserva a orientação na translação e tetris4.gif usa sete estados com deltas unitários. Publicação sujeita à revisão da PR.

### C14-P-009 — P — APROVADA

- **Fonte:** revisão `3581057` do capítulo 14, com prioridade para as seis mídias adicionadas após o Exercício 8.
- **Evidência:** há descontinuidade de ocupação, cores e posições em sequências de movimento, redesenho, consolidação e remoção. As prévias de etapas futuras misturam regras do exercício vigente com controles e indicadores ainda indefinidos.
- **Implementação validada:** `tetris3.gif`, `tetris7.png`, `tetris8.gif`, `tetris14.gif`, `tetris15.gif`, `tetris16.gif`, `tetris17.gif`, `tetris18.gif`, `tetris9.png` e `tetris10.png` foram ajustados. A verificação decodificou os 44 quadros modificados. A remoção de linhas, a pontuação, o nível e a pausa aparecem como exemplos posteriores ao Exercício 8. Publicação sujeita à revisão da PR.


### C14-P-010 — P — APROVADA

- **Escopo da deliberação:** A01–A05, A07–A14, A16–A17, A19–A20 do laudo na base `28be3de`. A16 abrange dois GIFs. As ocorrências A04 e A19 correspondem também a C14-P-001 e C14-P-002.
- **Implementação:** código, estado de saída e cursor foram alinhados nas demonstrações. A entrada canônica explicita a liberação da linha e o consumo sucessivo dos bytes. As molduras usam cadeias UTF-8. O título da composição foi recomposto e a demonstração de coordenadas identifica as duas colunas físicas. Nos dois GIFs de promoção, a peça I ocupa a segunda linha interna de NEXT.
- **Rastreabilidade:** a versão corrente do mapa atualiza os hashes de três mídias. Os recortes de primitivas e da tabela Unicode usados por V14-004 são idênticos em pixels aos históricos. O painel espacial anterior permanece evidência histórica. A PR #65 foi rejeitada por regressão visual. A reexecução parte dos originais da main e preserva as barras, os indicadores, as referências espaciais e os quadros de síntese. Publicação sujeita à revisão da nova PR.

### C14-P-011 — P — APROVADA — PRESERVAÇÃO

- **Ocorrência A15:** [tetris.png](../14_Terminal_IO/tetris.png). A visão de projeto usa intencionalmente a pausa e o placar como funcionalidades futuras.

### C14-P-012 — P — PENDENTE

- **Ocorrência A18:** [tetris8.png](../14_Terminal_IO/tetris8.png). A decisão entre visão conceitual e representação do Exercício 8 foi adiada.

## GOV-15-01 — Consolidação da governança após o capítulo 15

- **Evidência:** Oito pacotes homologados nas PRs [#68](https://github.com/repiazza/Class_Material/pull/68), [#69](https://github.com/repiazza/Class_Material/pull/69) e [#71 a #76](https://github.com/repiazza/Class_Material/pulls?q=is%3Apr+is%3Amerged+%22Cap%C3%ADtulo+15%22), com reconciliação de referências na [PR #70](https://github.com/repiazza/Class_Material/pull/70).
- **Proposta:** Explicitar a concepção delegada, a revisão humana, o planejamento integrado e os cuidados de interpretação e recorte nos documentos vigentes. A matriz de rastreabilidade acompanha a PR de consolidação.
- **Estado da deliberação:** PENDENTE.
- **Autorização de execução:** Investigação, alterações documentais propostas e publicação em PR para homologação humana.
