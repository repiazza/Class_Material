# V14-004 — Uma moldura de terminal é feita de texto

**Entrega** PREVIA_SEM_AUDIO · **Estado técnico** GERADO_OK

A solicitação para produzir o MP4 V14-004 após a aprovação da PR #57 selecionou a ficha correspondente no dossiê canônico v1.0. A ficha foi a fonte exclusiva do roteiro individual. Roteiro e montagem permanecem propostos. A execução é uma prévia experimental, sem homologação editorial presumida. Não havia gravação humana nem autorização de voz sintética.

A prévia abre no RPG composto, mostra linhas, bordas e preenchimento, e volta ao cabeçalho e aos painéis em estágios. Usou quadros estáticos do GIF nas posições do plano, sem prometer a cadência da animação original. Os títulos e chamadas de leitura ficam fora do recorte das fontes. A vista Unicode usa a tabela de caracteres. O trecho restrito do exemplo em C sobre literais de caractere ficou fora do enquadramento. O gabarito associado sustenta o uso de cadeias UTF-8 na ficha selecionada.

- [Roteiro individual](../../editorial/roteiros/14-004_Roteiro_Individual.docx) e [plano de montagem](../../editorial/montagens/14-004_Montagem.json).
- [Mapa espacial 0.2](https://github.com/repiazza/Class_Material/blob/848ae39/14_Terminal_IO/14_Mapa_Espacial.json). Duas regiões adicionadas sem alterar as anteriores. O recorte inicial de primitivas atingia texto vizinho e o de estilos cortava a esquerda das amostras. As caixas finais preservam os elementos básicos e a tabela de caracteres. [Projeções estáticas em 9:16](evidencias/regioes.jpg).
- [Amostras S01–S04](evidencias/video-1.jpg), [S05–S07](evidencias/video-2.jpg) e [amostras antes e depois de cada corte](evidencias/cortes.jpg). A inspeção confirma ordem, integridade dos recortes, legibilidade dos títulos e ausência de quadros intermediários inesperados nas amostras.
- FFprobe confirmou H.264 progressivo, 1080 × 1920, 30 fps, 1.710 quadros, 57 s, yuv420p e nenhum stream de áudio. Os sete inícios correspondem aos pontos de corte do plano. FFmpeg decodificou o arquivo inteiro sem erro. Foram conferidos os hashes das fontes, a abertura e a estrutura do roteiro, a reconciliação --check e a suíte de 52 testes.
- MP4 para o visualizador do workspace em `/workspace/artifacts/V14-004/V14-004.mp4`, com 1.335.575 bytes. SHA-256 `df024fcd5539fec3cf7137bf3db9092360df587650d4e2deaaa6c84ea634f93c`. As entradas, os tempos e os hashes das evidências estão no [manifesto](V14-004_Manifesto.json).

A gravação humana, a validação da sincronia e o SRT final pertencem à etapa seguinte. O Git contém somente os artefatos de projeto para revisão humana.
