# Mapa de funcionalidades (exemplo)

## Login
- Rota / tela: /entrar
- Seletores: [data-testid="login-email"], [data-testid="login-senha"], [data-testid="login-enviar"]
- Pré-condições: usuário de teste criado pelo script de seed
- Arquivos: src/telas/Entrar.tsx, src/api/sessao.ts
- Como verificar: entrar com o usuário de teste e conferir que a tela inicial mostra o nome dele
- Última conferência: 2026-12-07

## Exportar relatório
- Rota / tela: /relatorios
- Como chegar: menu lateral > "Relatórios"
- Atalhos: Ctrl+E
- Seletores: [data-testid="relatorio-exportar"]
- Pré-condições: usuário logado com pelo menos um relatório
- Arquivos: src/telas/Relatorios.tsx, src/servicos/exportar.ts
- Como verificar: exportar e conferir que o CSV tem cabeçalho e ao menos uma linha
- Última conferência: 2026-12-07
