# V14-003 — O personagem perdeu vida. Por que a tela inteira não mudou?

**Entrega** REFERENCIA · **Estado técnico** GERADO_OK · **Avaliação editorial** pendente

A produção experimental e a voz sintética em português brasileiro foram autorizadas após a aprovação documental da PR #60. A [montagem](../../editorial/montagens/14-003_Montagem.json) parte da locução corrida do [roteiro individual v1.0](../../editorial/roteiros/14-003_Roteiro_Individual.docx). O roteiro, a prévia anterior V14-004, os originais e as regiões existentes foram preservados.

## Montagem e tempos

Piper, voz pt_BR-faber-medium, sintetizou localmente as 14 frases literais, com fator de duração 1,12 na própria síntese. A montagem adicionou 1 s de abertura para observar a vida cheia e pausas digitais de 190 ms entre frases no mesmo segmento e 290 ms ao fim dos segmentos falados, além de até um quadro de arredondamento por segmento. Não houve aceleração, corte ou reescrita da locução. A sequência ficou em **54,3 s**, 8,7 s abaixo da estimativa de 63 s do roteiro.

| Cena | Estimativa do roteiro | Intervalo medido na montagem |
|---|---:|---:|
| C01 · contraste entre vida cheia e dano | 0–14 s | 0–15,20 s |
| C02 · coordenadas e posições reservadas | 14–30 s | 15,20–28,17 s |
| C03 · atualização localizada e moldura | 30–50 s | 28,17–43,80 s |
| C04 · recuperação | 50–63 s | 43,80–54,30 s |

Foram usados quatro quadros estáticos do GIF em ordem, separados pelas vistas da grade e das regiões, sem reproduzir a cadência original da animação. O [mapa espacial v0.3](https://github.com/repiazza/Class_Material/blob/0960134/14_Terminal_IO/14_Mapa_Espacial.json) acrescenta somente a região da grade do RPG. O [recorte projetado](evidencias/projecao-grade-rpg.jpg) conserva títulos, eixos, dimensões e legenda. A fala usa o esquema para localizar os campos, com o GIF como representação de estados simulados. O esquema e o GIF não são apresentados como execução do mesmo layout.

## Validação e reprodução

- MP4 H.264 progressivo, 1080 × 1920, 30 fps, 1.629 quadros, AAC mono de 22.050 Hz. FFmpeg decodificou os dois streams integralmente. FFprobe confirmou duração de 54,3 s em ambos e os sete inícios de segmento.
- Conferência visual das [amostras S01–S04](evidencias/video-1.jpg), [S05–S07](evidencias/video-2.jpg) e dos [seis cortes](evidencias/cortes.jpg). O recorte mantém sua proporção e os estados de dano e recuperação correspondem às falas associadas.
- A conferência temporal verificou sinal AAC sem saturação em todos os intervalos por frase, a partir dos limites do PCM. Não houve escuta contínua validada. Prosódia, pronúncia e sincronia perceptiva permanecem para avaliação humana. Não há legenda incorporada nem SRT final.
- [Manifesto](V14-003_Manifesto.json) com hashes, versões e intervalos efetivos. O MP4 de 4.541.328 bytes está em `/workspace/artifacts/V14-003/V14-003.mp4`, SHA-256 `1631d05118565cd8a16415ad8120d5f6fa55b7bea094f4df4f61d6931a48c7a3`. O WAV de referência também está no workspace, fora do Git.

Para reproduzir a referência a partir do WAV preservado, execute na raiz: `python videos/V14-003/renderizar.py --audio /workspace/artifacts/V14-003/V14-003_Audio_Referencia.wav --saida /tmp/V14-003.mp4`. O script verifica as fontes por hash e reutiliza a voz gravada no WAV.
