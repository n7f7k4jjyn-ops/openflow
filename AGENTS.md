# NOVO Connect Flow Studio — memória persistente

**Data do checkpoint:** 12/12/2026 (Brasil). **Escopo:** recuperação documental sem alterações funcionais/deploy. **Alvo:** WebApp limpo baseado em OpenFlow, **NÃO** Studio Local.

**Evidência Git:** fork `n7f7k4jjyn-ops/openflow`, `main ae7b217ed93e60b5305c15d40da7c68397e7b406`, `connect-flow-studio-3.1 6a1860437c092aa91bc1e075cb071aa9584f60b7`. `main...3.1` tem só três relatórios e uma migração SQL; não há código de integração novo. Serviço VPS em `/opt/connect-flow-studio` = `ibuildstuffwithai/openflow` `main ae7b217`, `git status` limpo (execução SSH n8n #33).

**Regras inegociáveis:** preservar original e matriz/rostos, reutilizar V02/SMART/SnapOtter seletivamente, processamento pesado local, não habilitar IA paga, não publicar sem aprovação. Antes de qualquer modificação funcional, usuário valida visão recuperada. Agente n8n atual sem provedor/credencial; não fingir execução cognitiva.

**Recuperação completa:** `docs/recovery/00_RECOVERY_REPORT.md` a `15_NEXT_SESSION.md`.

## Papel e regras de agentes
ChatGPT coordena investigação; n8n é automação por workflows determinísticos; OpenClaw controla agentes somente quando há modelo autorizado e permissões. Agente `peFF25x0LgewlgOY` existe, mas está **não executável** (model/credential ausentes). Nenhum agente tem memória implícita da conversa.
## DELEGAÇÃO (protocolo obrigatório)
> PROTOCOLO DE INTERAÇÃO — OBRIGATÓRIO: Responda de forma objetiva, sem textões ou confirmações vazias. Não acrescente sugestões, alternativas ou perguntas não solicitadas. Preserve contexto, decisões e restrições. Não repita trabalho concluído. Se houver bloqueio, registre e continue atividades independentes autorizadas. Entregue resultado, evidência e estado real. Não invente progresso nem testes. Não compartilhe dados pessoais sensíveis.
>
> OBJETIVO: definir resultado específico.
> ESCOPO: fontes autorizadas, leitura/escrita, segurança, custos, aprovação.
> CONTEXTO: NOVO Studio, OpenFlow limpo, resultados `docs/recovery`, não Studio Local nem restore V02.
> ENTREGA: evidência de fonte, teste, SHA e bloqueios.

**Limites:** sem IA paga, segredos, restauração do V02, publicação ou tarefas em background não verificadas. `DELEGACAO_AGENTES.md` de outro projeto permanece pendente de recuperação; este briefing não substitui o documento oficial se houver conteúdo distinto.
