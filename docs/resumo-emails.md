# Resumo automático de emails (06h · 12h · 18h)

Este repositório inclui um agente que **resume seus emails** e envia o resumo
por **DM no Slack**, três vezes ao dia.

- Definição do agente: [`.claude/agents/resumo-emails.md`](../.claude/agents/resumo-emails.md)
- Entrega: DM no Slack para o próprio Alvaro (`U0971GKFXAR`)
- Fuso: **America/Sao_Paulo**
- Contas: todas as contas Gmail conectadas (hoje: `alvaro@sobremesaideias.com.br`;
  inclui `alvaropachecojrx@gmail.com` automaticamente assim que ela for conectada)

## Como agendar (3 gatilhos por dia)

O agendamento recorrente **não é criado por dentro da sessão** — ele é
configurado como **Scheduled trigger** no app web do Claude Code
(<https://code.claude.com/docs/en/claude-code-on-the-web>).

Crie **3 agendamentos**, todos apontando para este repositório, com os
horários **06:00**, **12:00** e **18:00** (America/Sao_Paulo).

> Dica: se o app pedir um cron, use `0 6 * * *`, `0 12 * * *` e `0 18 * * *`
> com timezone America/Sao_Paulo.

### Prompt recomendado (autossuficiente)

Use **este prompt** no agendamento. Ele não depende do subagente existir na
branch da sessão — todas as instruções estão embutidas, então funciona sempre:

```
Resuma meus emails e me envie o resultado por DM no Slack (usuário U0971GKFXAR).

1. Fuso de referência: America/Sao_Paulo. Defina a janela conforme a hora atual:
   ~06h → desde 18h de ontem; ~12h → desde 06h de hoje; ~18h → desde 12h de hoje;
   qualquer outra hora → últimas 6 horas. Converta o corte para epoch e busque
   no Gmail com `in:inbox after:<epoch>`.
2. Faça isso em TODAS as contas de email (Gmail) conectadas; agrupe por conta.
   Leia o corpo (get_thread) só dos emails importantes que o assunto não esclarece.
3. Monte um resumo curto em português, por conta, com 3 seções:
   🔴 Requer ação/resposta (prazos, reuniões, pagamentos, contratos)
   🔵 Informativos relevantes
   ⚪ Baixa prioridade (newsletters/promos: só contagem + exemplos)
   Nunca inclua códigos de verificação ou dados sensíveis no resumo.
4. Envie UMA única mensagem via slack_send_message para channel_id U0971GKFXAR
   e me devolva o link. NÃO envie nem responda nenhum email (somente leitura).
```

### Alternativa: usar o subagente `resumo-emails`

Se preferir o prompt curto `Use o agente resumo-emails ...`, o arquivo
[`.claude/agents/resumo-emails.md`](../.claude/agents/resumo-emails.md) precisa
existir **na branch em que o agendamento roda** (normalmente `main`). Subagentes
são descobertos por branch; se o arquivo só estiver numa branch de feature, a
sessão agendada acusa "agente não encontrado". Garanta que ele esteja mesclado
na branch usada pelos agendamentos.

## Incluir a segunda conta (Gmail pessoal)

Para que `alvaropachecojrx@gmail.com` entre no resumo, conecte essa conta como
integração de Gmail no Claude Code. Não é preciso editar o agente: ele já busca
em **todas** as contas de email conectadas e agrupa o resumo por conta.

## O que o resumo traz

Para cada conta, o resumo separa os emails em:

- 🔴 **Requer ação / resposta** — prazos, reuniões, pagamentos, contratos
- 🔵 **Informativos relevantes**
- ⚪ **Baixa prioridade** — newsletters/promoções (apenas contagem + exemplos)

O agente é **somente leitura** de email — ele nunca envia nem responde emails;
apenas posta o resumo no Slack.
