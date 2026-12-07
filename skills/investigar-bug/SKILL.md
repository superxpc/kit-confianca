---
name: investigar-bug
description: Use quando houver um bug, erro, lentidão ou comportamento inesperado. Proíbe chutar a causa, exige reproduzir o problema e ler o código antes de propor qualquer correção.
---

# Investigar bug com evidência

O erro mais caro de um agente é chutar a causa com muita confiança. Esta skill troca palpite por prova.

## Proibido

- Propor correção antes de reproduzir o problema.
- Dizer "provavelmente é X" sem ter lido o código de X.
- Corrigir vários palpites de uma vez "para garantir".
- Declarar resolvido sem rodar a reprodução de novo.

## Procedimento

1. **Descreva o sintoma** exatamente: o que acontece, o que era esperado, onde, com quais dados.
2. **Reproduza.** Escreva os passos mínimos (ou um teste automatizado) que fazem o bug aparecer. Guarde a evidência (erro, log, print, trace).
   - Não conseguiu reproduzir? Pare e diga isso. Liste o que tentou e o que falta (dados, ambiente, versão).
3. **Leia o código do caminho real.** Siga a execução a partir da entrada (rota, clique, comando) até o ponto do erro. Anote arquivos e linhas.
4. **Formule hipóteses** e, para cada uma, a evidência que a confirmaria ou descartaria.
5. **Teste uma hipótese por vez**: log, breakpoint, teste isolado, trace de CPU/memória para lentidão. Descarte com evidência, não com intuição.
6. **Corrija a causa**, não o sintoma. A correção deve ser a menor possível.
7. **Prove a correção**: rode a reprodução do passo 2 e mostre que agora passa. Se possível, transforme a reprodução em teste automatizado que fica no projeto.
8. **Pergunte se vai voltar.** Se este tipo de bug pode se repetir, use a skill `promover-correcao`.

## Relatório

```
Sintoma: ...
Reprodução: <passos ou teste> -> <evidência>
Causa: <arquivo:linha e explicação, com a evidência que confirmou>
Hipóteses descartadas: <hipótese -> por que foi descartada>
Correção: ...
Prova: <reprodução rodada de novo -> evidência>
```

## Lentidão e desempenho

Para "está lento", meça antes e depois (tempo, trace de CPU, snapshot de memória). Sem medida antes e depois não existe "ficou mais rápido".
