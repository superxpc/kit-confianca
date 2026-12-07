---
name: pr-atomico
description: Use ao planejar ou entregar uma mudança de código. Divide o trabalho em PRs pequenos, cada um com um único propósito e fácil de reverter, e separa quem escreve de quem verifica.
---

# PR atômico

PR grande esconde erro e é difícil de reverter. PR pequeno é revisado de verdade.

## Procedimento

1. **Liste as mudanças** necessárias antes de codar.
2. **Agrupe por propósito**, um propósito por PR. Sinais de que precisa dividir:
   - a descrição precisa de "e também";
   - mistura refatoração com mudança de comportamento;
   - mistura renomeação em massa com lógica nova;
   - passa de umas 300 linhas alteradas (fora arquivos gerados).
3. **Ordene** para que cada PR deixe o projeto funcionando sozinho. Se um depende de outro, diga isso na descrição.
4. **Escreva a descrição** de cada PR:

   ```
   Propósito: <uma frase>
   O que muda: <lista curta>
   Como foi verificado: <veredito da skill verificar-entrega, com evidência>
   Como reverter: <normalmente "reverter este PR">
   ```

5. **Separe quem escreve de quem verifica.** O agente que escreveu não é quem aprova. Use outro agente (de preferência com outro modelo ou outro contexto) ou uma pessoa para rodar `verificar-entrega` e revisar o diff.

## Regras

- Nada de "aproveitei e arrumei outra coisa". Outra coisa vai em outro PR.
- PR sem evidência de verificação não está pronto para revisão.
