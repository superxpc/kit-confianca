---
name: verificar-entrega
description: Use antes de dizer que uma tarefa está pronta, corrigida ou funcionando. Roda o app ou os testes de verdade e responde PASSOU, FALHOU ou BLOQUEADO, sempre com evidência (log, print, trace).
---

# Verificar entrega

"Compilou" não é prova. "Terminei" não é prova. Só conta o que foi executado e observado.

## Quando usar

- Antes de escrever "pronto", "corrigido", "funciona" ou abrir um PR.
- Depois de qualquer mudança que alguém vai usar: tela, endpoint, script, comando.
- Quando alguém pergunta "está funcionando?".

## Procedimento

1. **Defina o que é sucesso** em uma ou duas frases observáveis, antes de rodar qualquer coisa.
   Exemplo: "Ao clicar em Salvar, a lista mostra o item novo e não aparece erro no console."
2. **Encontre o caminho** no mapa de funcionalidades (skill `mapa-de-funcionalidades`), se existir. Se não existir, leia o código da rota/tela antes de chutar seletores.
3. **Rode de verdade**, do jeito que o usuário usaria:
   - app web: abra no navegador (Playwright, Chrome DevTools ou o que o projeto tiver), clique, preencha, observe;
   - API: faça a requisição real e guarde a resposta;
   - CLI/script: execute com entradas reais;
   - biblioteca: rode os testes e, se faltar teste para o caso, escreva um.
4. **Colete evidência** que outra pessoa possa conferir sem rodar de novo: saída do comando, print da tela, trecho do log, trace, código de status HTTP.
5. **Prefira scripts guardados** a comandos improvisados. Se você vai repetir a verificação, salve o script dentro da pasta da skill ou do projeto (por exemplo `scripts/verificar-*.sh`), para que ele não mude a cada sessão.
6. **Dê o veredito** no formato abaixo.

## Formato do veredito

```
VEREDITO: PASSOU | FALHOU | BLOQUEADO
O que foi verificado: <critério de sucesso>
Como: <comando, script ou passos>
Evidência: <saída, caminho do print, trecho do log>
Observações: <o que NÃO foi verificado>
```

- **PASSOU**: todos os critérios observados, com evidência.
- **FALHOU**: algum critério não foi atendido. Mostre o que apareceu no lugar do esperado.
- **BLOQUEADO**: não foi possível verificar (falta credencial, ambiente não sobe, dependência fora do ar). Diga exatamente o que bloqueou e o que seria necessário. BLOQUEADO nunca vira PASSOU por suposição.

## Regras

- Nunca declare PASSOU com base em leitura de código, raciocínio ou "deve funcionar".
- Se só parte foi verificada, diga qual parte. Verificação parcial não é PASSOU total.
- Verificação prova que **funciona**, não que o código é **bom** nem **rápido**. Desempenho e qualidade pedem métricas próprias.
- Se o resultado foi FALHOU, não tente "consertar e declarar" na mesma frase: corrija, rode de novo, traga nova evidência.
