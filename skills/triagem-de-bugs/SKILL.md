---
name: triagem-de-bugs
description: Use ao receber um relato de bug (de usuário, suporte ou alerta). Organiza o relato, reproduz em ambiente próprio, confere se a correção já está na branch principal e devolve um diagnóstico com evidência.
---

# Triagem de bugs

Muitos relatos são de versões antigas, duplicados ou faltam dados. A triagem separa isso antes de alguém gastar horas.

## Procedimento

1. **Organize o relato**: o que aconteceu, o que era esperado, passos, versão do app, ambiente (sistema, navegador, dispositivo), data, prints ou logs anexados. Liste o que falta.
2. **Procure duplicados** nas issues abertas e fechadas.
3. **Identifique a versão** em que o bug foi visto.
4. **Reproduza na versão relatada**, num ambiente isolado. Guarde a evidência.
5. **Reproduza na branch principal atual.**
   - Não reproduz na principal: procure no histórico (commits, PRs) o que corrigiu. Se achar, aponte o commit.
   - Reproduz na principal: siga com a skill `investigar-bug`.
6. **Classifique** e responda no formato abaixo.

## Formato

```
Relato: <resumo em uma frase>
Classificação: JÁ CORRIGIDO | CONFIRMADO | NÃO REPRODUZ | FALTAM DADOS | DUPLICADO
Versão relatada: ...  Reproduz? sim/não  (evidência)
Branch principal: ...  Reproduz? sim/não  (evidência)
Correção encontrada: <commit/PR, se JÁ CORRIGIDO>
Próximo passo: <atualizar versão | investigar-bug | pedir dados: ...>
Gravidade: alta | média | baixa  (por quê)
```

## Regras

- Não classifique como NÃO REPRODUZ sem ter tentado na versão relatada.
- Não peça ao usuário dados que você mesmo pode obter.
- Dados do usuário que vierem no relato (e-mail, documentos, tokens) não vão para issue pública.
