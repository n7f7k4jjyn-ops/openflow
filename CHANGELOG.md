# NOVO Connect Flow Studio — memória persistente

**Data do checkpoint:** 12/12/2026 (Brasil). **Escopo:** recuperação documental sem alterações funcionais/deploy. **Alvo:** WebApp limpo baseado em OpenFlow, **NÃO** Studio Local.

**Evidência Git:** fork `n7f7k4jjyn-ops/openflow`, `main ae7b217ed93e60b5305c15d40da7c68397e7b406`, `connect-flow-studio-3.1 6a1860437c092aa91bc1e075cb071aa9584f60b7`. `main...3.1` tem só três relatórios e uma migração SQL; não há código de integração novo. Serviço VPS em `/opt/connect-flow-studio` = `ibuildstuffwithai/openflow` `main ae7b217`, `git status` limpo (execução SSH n8n #33).

**Regras inegociáveis:** preservar original e matriz/rostos, reutilizar V02/SMART/SnapOtter seletivamente, processamento pesado local, não habilitar IA paga, não publicar sem aprovação. Antes de qualquer modificação funcional, usuário valida visão recuperada. Agente n8n atual sem provedor/credencial; não fingir execução cognitiva.

**Recuperação completa:** `docs/recovery/00_RECOVERY_REPORT.md` a `15_NEXT_SESSION.md`.

- **12/12/2026 — Recuperação documental isolada:** verificado `main` e `connect-flow-studio-3.1`, runtime upstream no host via n8n #33, inventário de fontes e falhas, decisão de preservar instalação limpa, documentos `docs/recovery/00..15`. **Sem código de produto modificado e sem deploy**.
- **10/12/2026 — Histórico anterior:** quatro commits de documentos/schema na 3.1; arquivo `docs/connect-flow-studio-3.1/AUDIT_EXECUTED_2026-12-10.md` relata testes históricos limitados, não homologação atual.
