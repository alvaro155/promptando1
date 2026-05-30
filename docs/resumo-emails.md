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

Crie **3 agendamentos**, todos apontando para este repositório e branch, com os
horários **06:00**, **12:00** e **18:00** (America/Sao_Paulo) e usando o mesmo
prompt abaixo:

```
Use o agente resumo-emails para resumir meus emails recebidos na janela atual
e me enviar o resumo por DM no Slack.
```

> Dica: se o app pedir um cron, use `0 6 * * *`, `0 12 * * *` e `0 18 * * *`
> com timezone America/Sao_Paulo.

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
