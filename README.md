# Kit Confiança

Skills em português para agentes de IA (Claude Code e similares) entregarem trabalho **com prova**, e não só com "pronto!".

A ideia central: **o gargalo não é o número de agentes, é a confiança.** Antes de escalar, o agente precisa entregar trabalho aceitável quando ninguém está olhando. Este kit transforma isso em procedimentos que o agente segue: rodar e mostrar evidência, saber onde fica cada coisa, não chutar a causa de bugs, transformar erros repetidos em regras e testar as próprias skills.

Funciona para código **e para vídeos gerados por IA**.

## As skills

### Base de confiança (comece por estas)

| Skill | O que faz |
|---|---|
| [`verificar-entrega`](skills/verificar-entrega/SKILL.md) | Roda o app ou os testes e responde **PASSOU**, **FALHOU** ou **BLOQUEADO**, sempre com evidência (log, print, trace). |
| [`mapa-de-funcionalidades`](skills/mapa-de-funcionalidades/SKILL.md) | Cria e mantém um mapa que liga cada função à tela, seletores, pré-condições e arquivos. |
| [`investigar-bug`](skills/investigar-bug/SKILL.md) | Proíbe chutar a causa: reproduz, lê o código, testa uma hipótese por vez e prova a correção. |

### Para subir o nível

| Skill | O que faz |
|---|---|
| [`promover-correcao`](skills/promover-correcao/SKILL.md) | Quando a mesma correção aparece duas vezes, transforma-a em regra de lint, teste, CI ou regra fixa de prompt. |
| [`avaliar-skill`](skills/avaliar-skill/SKILL.md) | Testa cada skill com casos e rubrica, um juiz de outro modelo e repete até a nota máxima. |
| [`jardineiro-do-codigo`](skills/jardineiro-do-codigo/SKILL.md) | Procura dívida técnica e padrões duplicados e propõe um único jeito de fazer cada coisa. |
| [`pr-atomico`](skills/pr-atomico/SKILL.md) | Divide o trabalho em PRs pequenos e separa quem escreve de quem verifica. |
| [`triagem-de-bugs`](skills/triagem-de-bugs/SKILL.md) | Recebe um relato, reproduz na versão relatada e na principal e diz se já foi corrigido. |

### Para vídeos gerados por IA

| Skill | O que faz |
|---|---|
| [`roteiro-de-cenas`](skills/roteiro-de-cenas/SKILL.md) | O "mapa" do vídeo: cada cena com tempo, o que deve aparecer e critério de aceite. |
| [`verificar-video`](skills/verificar-video/SKILL.md) | Extrai quadros e metadados com ffmpeg e confere duração, 9:16, legenda, áudio, rosto e produto, e detecta bips do ElevenLabs e frases repetidas na narração. Responde PASSOU/FALHOU/BLOQUEADO com prints. |

As skills `promover-correcao` e `avaliar-skill` também cobrem vídeo (por exemplo, "mãos deformadas duas vezes" vira regra fixa no prompt).

## Instalação

### Como plugin do Claude Code

```
/plugin marketplace add superxpc/kit-confianca
/plugin install kit-confianca@kit-confianca
```

### Copiando as pastas

Copie as pastas de `skills/` que quiser para:

- `~/.claude/skills/` (vale para todos os seus projetos), ou
- `.claude/skills/` dentro de um projeto (vale só para ele).

```bash
git clone https://github.com/superxpc/kit-confianca.git
cp -r kit-confianca/skills/* ~/.claude/skills/
```

Em outras ferramentas, use o conteúdo de cada `SKILL.md` como instrução ou regra do projeto.

## Exemplos

- [`exemplos/MAPA.md`](exemplos/MAPA.md): mapa de funcionalidades de um app fictício.
- [`exemplos/video-exemplo.roteiro.md`](exemplos/video-exemplo.roteiro.md): roteiro de cenas de um vídeo curto 9:16.
- [`exemplos/eval/`](exemplos/eval/): casos, rubrica e planilha de resultados para avaliar a skill `verificar-entrega`.

## Como começar

1. Comece pequeno e local: um agente, uma tarefa, você observando.
2. Instale as três skills da base e exija o veredito com evidência em toda entrega.
3. Cada vez que corrigir a mesma coisa duas vezes, use `promover-correcao`.
4. Quando uma skill for importante, escreva o eval dela.
5. Só então escale para mais agentes, de olho no custo por tarefa verificada.

## Crédito

Inspirado na palestra de **Lauren Tan** sobre confiança em agentes de IA ([vídeo](https://youtu.be/PaPpyQocMww)). As skills deste repositório foram escritas do zero, em português, a partir das ideias da palestra, e não copiam o material dela.

## Licença

[MIT](LICENSE). Use, adapte e compartilhe.
