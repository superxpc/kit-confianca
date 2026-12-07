---
name: promover-correcao
description: Use quando a mesma correção, comentário de revisão ou falha aparece pela segunda vez. Sobe a correção de camada, transformando-a em regra de lint, teste, CI, arquitetura ou regra fixa de prompt, para que ela não dependa de alguém lembrar.
---

# Promover correção

Correção que fica só no chat volta na próxima sessão. Se você fez o mesmo comentário duas vezes, ele precisa subir de camada.

## As camadas (da mais forte para a mais fraca)

1. **Arquitetura**: o padrão ruim fica impossível de escrever (tipos, fronteiras de módulos, um único lugar para cada coisa).
2. **Análise estática e CI**: regra de lint, checagem do compilador, teste que quebra o build.
3. **Regras, skills e bots de revisão**: ajudam, mas o agente pode ignorar.
4. **Guia de estilo e revisão humana**: bom para achar lacunas, não escala.

Sempre tente a camada mais forte que for viável.

## Procedimento

1. **Registre a repetição.** Mantenha `docs/correcoes-repetidas.md` com: data, o que se repetiu, onde apareceu. Na segunda ocorrência, siga em frente.
2. **Descreva o padrão** de forma que uma máquina reconheça: "chamar X sem Y", "importar de A dentro de B", "legenda passando da margem".
3. **Escolha a camada** mais forte viável:
   - dá para tornar impossível pela estrutura do código? camada 1;
   - dá para detectar automaticamente? escreva a regra de lint, o teste ou o script de CI (camada 2);
   - só dá para descrever? crie ou atualize uma skill ou regra do projeto (camada 3).
4. **Prove que a regra pega o problema**: rode-a num exemplo com o erro (deve falhar) e num exemplo correto (deve passar). Guarde os dois.
5. **Limpe o existente**: corrija as ocorrências atuais ou registre a lista para limpeza, para a regra não nascer desligada.
6. **Atualize o registro** com a camada escolhida e o link para a regra.

## Exemplos

- Revisão pediu duas vezes para não usar `useEffect` para buscar dados → regra de ESLint que proíbe o padrão, com mensagem que aponta o jeito certo.
- Código do processo principal importado na interface → checagem do grafo de imports no CI.
- Agente escreve comentários para justificar gambiarras → regra que bloqueia comentários novos ou exige justificativa no PR.
- Vídeo gerado com legenda cortada duas vezes → checagem automática da margem da legenda na skill `verificar-video` e regra fixa no prompt de geração.
- Mãos deformadas em duas gerações → item obrigatório no checklist de quadros e instrução fixa no prompt (por exemplo, enquadrar sem mãos em close).

## Regras

- Regra sem mensagem de erro clara é ignorada. Diga o que fazer, não só o que é proibido.
- Não promova o que aconteceu uma vez só. Duas ocorrências é o gatilho.
