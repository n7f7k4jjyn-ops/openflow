# Arquitetura do WebApp recuperado — PROPOSTA sujeita à validação

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

**Base:** reaproveitar a UI/canvas/timeline OpenFlow existente onde a interação for comprovada. **Não** instalar outro Studio nem V02 completo. API autenticada única para projetos, eventos, revisões, assets e jobs, começando da persistência mínima compatível com o runtime verificado; não ativar PostgreSQL/Redis apenas porque há SQL em Git. Processamento pesado no computador local, VPS coordena tarefas e fornece interface.

```mermaid
flowchart TD
 B["Navegador: OpenFlow UI + botão interno"] --> A["API Studio autenticada"]
 A --> DB["Novo estado mínimo: projeto/revisão/aprovação/job"]
 A --> N["n8n existente: automações e Drive IDs"]
 A --> F["Fila de trabalho"]
 F --> L["Worker local: ag-psd/canvas + SMART + SnapOtter"]
 F --> V["Worker local: FFmpeg, Motion, legendas"]
 L --> P["PSD editável / prévias versionadas"]
 V --> R["MP4/mídia validada"]
 P --> H{"Aprovação humana"}
 H -->|Aprovado| D["Google Drive: originais imutáveis + saída versionada"]
 R --> D
```
**Contratos:** `projectId`, `revisionId`, `templateId`, `eventKey`, `weekKey`, `slotId`, `driveFileId`, `originalDriveFileId`, `sha256`, `approvalId`, `jobId`. `PREVIEW_GERAL` e `PREVIEW_SELECTION` nunca criam PSD final; `GENERATE_SELECTED` exige aprovação exata.

**Segurança:** autenticação backend, segredo apenas em armazenamento protegido, limite de RAM/temp, checksums, sanitização de arquivos e URLs, idempotência do botão, nunca enviar binários pesados via payload n8n. **Sem IA paga.** Nada disso é declarado implementado.
