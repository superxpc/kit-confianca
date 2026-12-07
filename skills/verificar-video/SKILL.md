---
name: verificar-video
description: Use antes de dizer que um vídeo gerado ou editado está pronto. Extrai quadros e metadados com ffmpeg/ffprobe, confere duração, formato 9:16, legenda, áudio e aparência de rosto ou produto contra o roteiro, e responde PASSOU, FALHOU ou BLOQUEADO com prints.
---

# Verificar vídeo

"O render terminou" não prova que o vídeo ficou bom. Vídeo de IA erra muito: mãos deformadas, rosto que muda, legenda cortada, áudio estourado. Esta é a versão de `verificar-entrega` para vídeo.

## Ferramentas

`ffprobe` e `ffmpeg`. Se não estiverem instalados, o veredito é BLOQUEADO, com o comando de instalação.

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
4. **Quadros:** extraia um quadro por cena (pelo tempo do roteiro) e uma folha de contato.

   ```bash
   mkdir -p verificacao
   ffmpeg -ss 00:00:03 -i video.mp4 -frames:v 1 verificacao/cena01.png
   ffmpeg -i video.mp4 -vf "fps=1,scale=270:-1,tile=6x4" -frames:v 1 verificacao/contato.png
   ```

5. **Olhe cada quadro** e confira contra o roteiro:
   - o que deveria aparecer aparece (pessoa, produto, texto, logo);
   - rosto consistente entre cenas, sem deformação;
   - mãos e dedos normais;
   - produto com forma, cor e rótulo corretos;
   - texto e legenda legíveis, sem erro de ortografia, dentro da área segura (sem ficar atrás dos botões da rede social, nas bordas de cima e de baixo);
   - nada estranho no fundo (objetos derretendo, texto sem sentido).
6. **Legenda sincronizada:** em 2 ou 3 pontos, compare o tempo da fala com o tempo da legenda (arquivo .srt ou quadros). Atraso perceptível (mais de uns 0,3 s) é falha.
7. **Dê o veredito.**

## Formato do veredito

```
VEREDITO: PASSOU | FALHOU | BLOQUEADO
Arquivo: <nome>
Técnico: duração 00:00:32 (alvo 30-35) OK | 1080x1920 OK | 30 fps OK | áudio -14,2 LUFS OK
Cenas:
  1 (0-3 s) gancho com rosto - OK - verificacao/cena01.png
  2 (3-8 s) produto na mão - FALHOU: dedos deformados - verificacao/cena02.png
Legenda: sincronizada OK | dentro da margem: FALHOU na cena 4
Não verificado: <o que ficou de fora>
```

## Regras

- Nunca declare PASSOU sem ter olhado os quadros.
- Toda falha aponta o quadro que a mostra.
- Falha que aparece pela segunda vez vai para a skill `promover-correcao` (vira regra fixa no prompt ou item do checklist).
