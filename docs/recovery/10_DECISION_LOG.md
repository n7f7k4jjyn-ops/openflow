# Decisões consolidadas e divergências

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

| ID | Decisão | Origem | Estado |
|---|---|---|---|
| D01 | **Novo Studio WebApp** é o alvo, não Studio Local | instrução explícita recente | APROVADA |
| D02 | Base instalação limpa do OpenFlow; **não restaurar V02** | `CONTINUIDADE_INSTALACAO_LIMPA_STUDIO_ATUALIZADA.md` | APROVADA |
| D03 | Reutilizar apenas módulos, algoritmos e fluxos prontos úteis após auditoria | usuário | APROVADA |
| D04 | Preservar PSDs, rostos, logos e arquivos originais | relatórios+usuário | APROVADA |
| D05 | IA paga desligada; n8n para automação, OpenClaw só com execução real | usuário | APROVADA |
| D06 | Processamento pesado local; VPS não é worker PSD/video permanente | usuário | APROVADA |
| D07 | Não publicar nem alterar produção sem autorização específica | usuário | APROVADA |
| D08 | React/UI existente vs protótipos HTML finais | múltiplas referências visuais | PENDENTE confirmação do artefato exato aprovado |
| D09 | Escolher persistência PostgreSQL/Redis | existe schema SQL, **sem deployment demonstrado** | NÃO APROVADA |
| D10 | V02 como arquitetura integral central | recomendação antiga contradiz decisão D02 | REJEITADA |
| D11 | Transformar em SaaS/comercializar | não há pedido | NÃO AUTORIZADA |
| D12 | Primeiro relatório de recuperação antes de alterações estruturais | pedido atual | OBRIGATÓRIA |
