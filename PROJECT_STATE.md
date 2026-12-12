# NOVO Connect Flow Studio — memória persistente

**Data do checkpoint:** 12/12/2026 (Brasil). **Escopo:** recuperação documental sem alterações funcionais/deploy. **Alvo:** WebApp limpo baseado em OpenFlow, **NÃO** Studio Local.

**Evidência Git:** fork `n7f7k4jjyn-ops/openflow`, `main ae7b217ed93e60b5305c15d40da7c68397e7b406`, `connect-flow-studio-3.1 6a1860437c092aa91bc1e075cb071aa9584f60b7`. `main...3.1` tem só três relatórios e uma migração SQL; não há código de integração novo. Serviço VPS em `/opt/connect-flow-studio` = `ibuildstuffwithai/openflow` `main ae7b217`, `git status` limpo (execução SSH n8n #33).

**Regras inegociáveis:** preservar original e matriz/rostos, reutilizar V02/SMART/SnapOtter seletivamente, processamento pesado local, não habilitar IA paga, não publicar sem aprovação. Antes de qualquer modificação funcional, usuário valida visão recuperada. Agente n8n atual sem provedor/credencial; não fingir execução cognitiva.

**Recuperação completa:** `docs/recovery/00_RECOVERY_REPORT.md` a `15_NEXT_SESSION.md`.

## Concluído com evidência
- Branch de documentação de recuperação criada sem mexer em produção.
- Diagnóstico SSH #33: frontend, backend e domínio hostingersite HTTP 200, serviço ativo, Git limpo; VPS RAM 7.9GiB e disco ~85GB livres.
- Auditoria de diferenças GitHub: branch 3.1 = 4 commits apenas docs+schema.
## Em andamento
- Recuperação do contrato do motor PSD/Agenda e imagem/vídeo (documental).
## Bloqueado
- IA agente com modelo/credencial ausentes (sem IA paga); último checkout Windows/PSD real não acessado; Drive E2E não testado.
## Próxima entrega
- Validação humana da visão recuperada antes de alterações estruturais.
