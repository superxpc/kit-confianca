---
name: roteiro-de-cenas
description: Use antes de gerar ou editar um vídeo para escrever o roteiro cena a cena (tempo, o que deve aparecer, texto, áudio e critério de aceite), que serve de mapa para gerar e para conferir o resultado com a skill verificar-video.
---

# Roteiro de cenas

É o mapa de funcionalidades do vídeo. Sem ele, ninguém sabe o que conferir, e "ficou bom" vira opinião.

## Onde fica

Ao lado do vídeo: `<nome-do-video>.roteiro.md`.

## Formato

```markdown
# <Título do vídeo>

- Formato: 9:16, 1080x1920
- Duração alvo: 30 a 35 s
- Plataforma: Reels / TikTok / Shorts
- Personagem ou produto de referência: <imagem de referência, descrição fixa>
- Regras fixas: <regras vindas de promover-correcao, ex.: "sem close em mãos">

| Cena | Tempo | O que aparece | Texto na tela / legenda | Áudio | Critério de aceite |
|---|---|---|---|---|---|
| 1 | 0-3 s | Rosto olhando para a câmera, fundo claro | "Você está fazendo isso errado" | Voz + música baixa | Rosto igual à referência, texto dentro da área segura |
| 2 | 3-8 s | Produto na mesa, rótulo visível | — | Voz | Rótulo legível e correto |
```

## Procedimento

1. Comece pelo objetivo do vídeo e pela duração.
2. Divida em cenas de 2 a 6 segundos. A primeira cena (gancho) tem no máximo 3 segundos.
3. Para cada cena, escreva um **critério de aceite observável num quadro parado**. "Bonito" não é critério; "produto ocupa pelo menos metade da tela" é.
4. Copie para "Regras fixas" todas as regras já promovidas para os seus vídeos.
5. Use o roteiro para gerar o vídeo e, depois, entregue o mesmo roteiro para a skill `verificar-video`.

## Regras

- Se o vídeo mudar na edição, atualize o roteiro, senão a verificação confere a coisa errada.
- Não coloque dados privados de clientes no roteiro.
