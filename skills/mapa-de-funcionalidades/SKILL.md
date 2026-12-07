---
name: mapa-de-funcionalidades
description: Use para criar ou atualizar o mapa que liga cada funcionalidade do projeto à tela ou rota, aos seletores, atalhos, pré-condições e arquivos responsáveis, para que o agente encontre o caminho sem se perder.
---

# Mapa de funcionalidades

Um agente que não sabe onde fica cada coisa fica "se debatendo": chuta seletores, abre arquivos errados, inventa rotas. O mapa é o guia de navegação do projeto.

## Onde fica

`docs/MAPA.md` na raiz do projeto (ou o caminho que o projeto já usar). Um arquivo só, em markdown.

## Formato de cada entrada

```markdown
## <Nome da funcionalidade, como o usuário chama>

- Rota / tela: /configuracoes/perfil
- Como chegar: menu do avatar > "Perfil"
- Atalhos: Ctrl+, abre configurações
- Seletores: [data-testid="perfil-salvar"], [data-testid="perfil-nome"]
- Pré-condições: usuário logado; conta com e-mail confirmado
- Arquivos: src/telas/Perfil.tsx, src/api/perfil.ts
- Como verificar: salvar o nome e conferir que o cabeçalho mostra o nome novo
- Última conferência: 2026-12-07
```

Use os campos que fizerem sentido. Em um projeto sem interface (API, CLI), troque "rota/tela" por endpoint ou comando, e "seletores" por parâmetros.

## Criar o mapa

1. Liste as funcionalidades a partir do código (rotas, menus, comandos), não de memória.
2. Para cada uma, abra o arquivo responsável e confirme rota e seletores no código atual.
3. Prefira seletores estáveis (`data-testid`, `aria-label`) a classes de CSS. Se não houver nenhum estável, anote isso como pendência.
4. Preencha "Como verificar" com um teste curto que a skill `verificar-entrega` consiga executar.

## Manter o mapa

- Toda mudança que cria, renomeia ou remove tela, rota, seletor ou arquivo listado deve atualizar o mapa no mesmo PR.
- Quando uma verificação falhar porque o mapa estava errado, corrija o mapa primeiro e registre a data em "Última conferência".
- Entrada sem conferência há muito tempo: confira antes de confiar.

## Regras

- O mapa ajuda a achar o caminho, mas **não substitui ler o código atual**. Em caso de conflito, o código vence e o mapa é corrigido.
- Nada de dados privados no mapa: sem senhas, tokens, e-mails de clientes ou caminhos da sua máquina.
