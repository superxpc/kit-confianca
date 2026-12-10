---
name: verificar-video
description: Use antes de dizer que um vídeo gerado ou editado está pronto. Extrai quadros e metadados com ffmpeg/ffprobe, confere duração, formato 9:16, legenda, áudio e aparência de rosto ou produto contra o roteiro, e responde PASSOU, FALHOU ou BLOQUEADO com prints.
---

# Verificar vídeo

"O render terminou" não prova que o vídeo ficou bom. Vídeo de IA erra muito: mãos deformadas, rosto que muda, legenda cortada, áudio estourado. Esta é a versão de `verificar-entrega` para vídeo.

## Ferramentas

`ffprobe`, `ffmpeg` e, para o detector de bips, `python3` com `numpy`. Se não estiverem instalados, o veredito é BLOQUEADO, com o comando de instalação.

## Procedimento

1. **Leia o roteiro** (skill `roteiro-de-cenas`) para saber o que cada cena deve mostrar. Sem roteiro, use o briefing e diga que a conferência foi parcial.
2. **Metadados técnicos:**

   ```bash
   ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate -of json video.mp4
   ```

   Confira: duração dentro do alvo, largura x altura (9:16 = 1080x1920, ou o formato pedido), taxa de quadros, existência de faixa de áudio.
3. **Áudio:** meça o volume.

   ```bash
   ffmpeg -i video.mp4 -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input Integrated|Input True Peak"
   ```

   Alvo comum para redes sociais: cerca de -14 LUFS integrado e pico abaixo de -1 dBTP. Procure também silêncio onde deveria ter fala (`silencedetect`).
4. **Bips da narração (ElevenLabs):** a voz gerada no ElevenLabs às vezes sai com um bip curto (~0,06 a 0,2 s, ~670 Hz) no meio da fala. Rode o detector no vídeo final (ele extrai o áudio do mp4 sozinho) e, se tiver, também no áudio da narração antes da mixagem:

   ```bash
   python3 skills/verificar-video/scripts/detectar-bips.py video.mp4 [narracao.wav ...]
   ```

   Saída `LIMPO` (código 0) ou `BIP` (código 1) com o tempo de cada bip e o trecho a refazer. Código 2 = não deu para ler o áudio (BLOQUEADO).

   **Se achar bip, o veredito é FALHOU.** Conserto obrigatório, só no ponto da falha:
   1. Ache a frase/cena da narração que contém o tempo do bip (pelo roteiro ou pelos tempos de cada trecho do TTS).
   2. Gere de novo no ElevenLabs só aquela frase/cena, com a mesma voz e as mesmas configurações. Não refaça a narração inteira.
   3. Rode o detector no trecho novo antes de usar; se ainda tiver bip, gere de novo.
   4. Troque o trecho na narração com fade curto (10-20 ms) nas duas emendas, corte o estalo do fim do TTS e ouça as junções.
   5. Remonte o vídeo e rode o detector de novo no mp4 final. Repita até sair `LIMPO`.

5. **Frases repetidas na narração:** quando um trecho da narração é regerado e trocado, a emenda pode ficar com uma frase dita duas vezes (aconteceu num vídeo publicado). Rode no longo **e** em cada vertical, no mp4 final:

   ```bash
   python3 skills/verificar-video/scripts/detectar-frases-repetidas.py --recortes verificacao/repeticoes video.mp4 [vertical.mp4 ...]
   ```

   Funciona sem internet e sem transcrição: compara cada pedaço de 1,6 s de fala com os 25 s seguintes e aceita a 2a vez dita em outro ritmo (outra geração do TTS). Testado num caso real: frase duplicada na emenda de um trecho regerado, achada em 0:35.6-0:38.4 = 0:38.6-0:41.1. Saída `LIMPO`, `VERIFICAR` (aviso, código 0) ou `REPETIDA` (código 1), com o tempo da 1a e da 2a vez.

   - **`REPETIDA` = veredito FALHOU.** Ache no roteiro a frase daquele tempo, tire a 2a ocorrência (ou regere o trecho no ElevenLabs) com fade curto (10-20 ms) nas emendas, remonte e rode de novo até sair `LIMPO`.
   - **`VERIFICAR`:** confira no roteiro se a repetição é de propósito (bordão, "os que... os que..."). Se não for, trate como `REPETIDA`.

6. **Quadros:** extraia um quadro por cena (pelo tempo do roteiro) e uma folha de contato.

   ```bash
   mkdir -p verificacao
   ffmpeg -ss 00:00:03 -i video.mp4 -frames:v 1 verificacao/cena01.png
   ffmpeg -i video.mp4 -vf "fps=1,scale=270:-1,tile=6x4" -frames:v 1 verificacao/contato.png
   ```

7. **Olhe cada quadro** e confira contra o roteiro:
   - o que deveria aparecer aparece (pessoa, produto, texto, logo);
   - rosto consistente entre cenas, sem deformação;
   - mãos e dedos normais;
   - produto com forma, cor e rótulo corretos;
   - texto e legenda legíveis, sem erro de ortografia, dentro da área segura (sem ficar atrás dos botões da rede social, nas bordas de cima e de baixo);
   - nada estranho no fundo (objetos derretendo, texto sem sentido).
8. **Legenda sincronizada:** em 2 ou 3 pontos, compare o tempo da fala com o tempo da legenda (arquivo .srt ou quadros). Atraso perceptível (mais de uns 0,3 s) é falha.
9. **Dê o veredito.**

## Formato do veredito

```
VEREDITO: PASSOU | FALHOU | BLOQUEADO
Arquivo: <nome>
Técnico: duração 00:00:32 (alvo 30-35) OK | 1080x1920 OK | 30 fps OK | áudio -14,2 LUFS OK
Bips ElevenLabs: LIMPO | BIP em 0:17.75 e 0:42.78 (trechos refeitos: cena 3, cena 7)
Frases repetidas: LIMPO | REPETIDA 0:36.40-0:38.80 = 0:38.90-0:41.20 (2a vez removida)
Cenas:
  1 (0-3 s) gancho com rosto - OK - verificacao/cena01.png
  2 (3-8 s) produto na mão - FALHOU: dedos deformados - verificacao/cena02.png
Legenda: sincronizada OK | dentro da margem: FALHOU na cena 4
Não verificado: <o que ficou de fora>
```

## Regras

- Nunca declare PASSOU sem ter olhado os quadros.
- Nunca declare PASSOU com `REPETIDA` no detector de frases repetidas, em nenhum dos vídeos (longo e verticais).
- Nunca declare PASSOU com o detector de bips apontando `BIP` no vídeo final. Bip se conserta refazendo só aquele trecho da narração, nunca com corte seco ou abaixando o volume.
- Toda falha aponta o quadro que a mostra.
- Falha que aparece pela segunda vez vai para a skill `promover-correcao` (vira regra fixa no prompt ou item do checklist).
