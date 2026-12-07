---
name: jardineiro-do-codigo
description: Use periodicamente ou antes de uma fase de muito trabalho com agentes para procurar dívida técnica, padrões duplicados e jeitos diferentes de fazer a mesma coisa, e propor um único caminho pavimentado para cada padrão.
---

# Jardineiro do código

O código é a memória do agente: ele copia o que encontra. Se existem três jeitos de buscar dados, ele vai inventar o quarto. O jardineiro arranca o mato antes que se espalhe.

## Procedimento

1. **Inventário de padrões.** Para cada tipo de tarefa comum (buscar dados, tratar erro, validar formulário, registrar log, estilizar componente, acessar banco), procure no código quantos jeitos diferentes existem. Use busca no código, não memória.
2. **Escolha o caminho pavimentado** de cada padrão: o mais simples, mais usado ou mais seguro. "O caminho mais curto é o melhor caminho."
3. **Liste a dívida** em `docs/jardim.md`:

   ```
   ## <padrão>
   - Caminho pavimentado: <como fazer, com arquivo de exemplo>
   - Variações encontradas: <arquivo:linha>, ...
   - Risco: <o que dá errado se o agente copiar a variação>
   - Ação: migrar | apagar | promover regra
   ```

4. **Procure também:** código morto, comentários que justificam gambiarras, valores com mais de um dono, arquivos enormes que misturam responsabilidades, fronteiras violadas (módulo importando o que não devia).
5. **Proponha a limpeza em PRs pequenos** (skill `pr-atomico`), um padrão por vez.
6. **Impeça a volta**: para cada padrão limpo, avalie uma regra automática (skill `promover-correcao`).

## Regras

- Não reescreva tudo. Em código antigo com convenções fortes, faça melhorias pontuais.
- Primeiro estanque o sangramento (regra que impede novas ocorrências), depois limpe as antigas.
- Toda remoção precisa de verificação (skill `verificar-entrega`) mostrando que nada quebrou.
