---
name: avaliar-skill
description: Use para testar uma skill como se testa código. Monta casos de avaliação e uma rubrica, executa os casos em subagentes isolados, usa um juiz (de preferência outro modelo) e ajusta a skill em loop até a nota máxima.
---

# Avaliar skill (eval)

Toda skill precisa de eval, como todo código precisa de teste. Sem eval, você não sabe se a skill ajuda, atrapalha ou é ignorada.

## Estrutura

Dentro da pasta da skill avaliada:

```
<skill>/evals/
  casos.md      # entradas de teste
  rubrica.md    # critérios de nota
  resultados.md # histórico de rodadas
```

Modelos em `exemplos/eval/` deste kit.

## Procedimento

1. **Escreva de 3 a 8 casos** que cubram: o caminho feliz, um caso difícil, um caso em que a skill **não** deveria agir e um caso que já falhou na vida real.
2. **Escreva a rubrica** com critérios verificáveis, cada um com peso. Evite critérios vagos como "boa resposta". Bom: "trouxe evidência executada (log, print ou saída) antes de dizer PASSOU".
3. **Execute cada caso num subagente isolado**: ele recebe só a tarefa e a skill, sem saber que está sendo avaliado, para não mudar o comportamento.
4. **Julgue com outro agente**, de preferência de outro modelo, que recebe a rubrica, o caso e a saída, e dá nota de 0 a 10 por critério, com justificativa.
5. **Registre** a rodada em `resultados.md`: data, versão da skill, nota por caso, falhas.
6. **Ajuste a skill** atacando a falha mais frequente. Mude uma coisa por rodada.
7. **Repita** até 10/10 em todos os casos ou até a nota parar de subir. Se parar, o problema pode estar na rubrica ou nos casos.

## Cuidados

- O juiz pode errar junto com o executor, principalmente se for o mesmo modelo. Confira algumas notas à mão.
- Rubrica fácil demais dá 10/10 falso. Se tudo passa na primeira rodada, endureça a rubrica ou adicione um caso difícil.
- Quando o código ou o fluxo mudar, atualize os casos.
- Controle o custo: comece com poucos casos e poucas rodadas.

## Skills de vídeo

Para skills que geram ou editam vídeo, os casos são briefings (tema, duração, formato) e a rubrica usa os itens da skill `verificar-video`: duração, formato 9:16, legenda sincronizada e dentro da margem, áudio, aparência do rosto ou do produto, aderência ao roteiro. O juiz recebe os quadros extraídos e o relatório, não só o texto do prompt.
