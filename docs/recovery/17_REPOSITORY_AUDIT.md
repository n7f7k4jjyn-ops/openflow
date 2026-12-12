# Inventário e conservação do NOVO Studio — 12/12/2026
**Fonte:** inspeção GitHub `n7f7k4jjyn-ops/openflow` e SSH/n8n execução #33. **Não é teste visual E2E nem homologação.**

## Origem/branches
- Na VPS `/opt/connect-flow-studio`: remoto **`ibuildstuffwithai/openflow.git`**, branch `main`, SHA `ae7b217ed93e60b5305c15d40da7c68397e7b406`, `git status --porcelain` vazio. Serviço connect-flow-studio ativo; frontend `127.0.0.1:8080` HTTP 200, backend `127.0.0.1:8000/health` HTTP 200; site Hostinger de testes HTTP 200.
- No fork do usuário: `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Diferença confirmada de 4 commits / 4 arquivos (**3 docs + 1 SQL**), nenhuma implementação nova em src.
- A branch `recovery/novo-studio-evidencias-20261212` preserva o ponto da 3.1 e acrescenta apenas documentação de diagnóstico e separação de escopo; `main` e o host não foram alterados.

## Manter / adaptar / não trazer
| Caminho/tecnologia no repo | Evidência | Classificação NOVO |
|---|---|---|
| `web/src/App.tsx` | Canvas React Flow, galeria, integração fal.ai ainda presente | **MANTER** UI, **DESATIVAR** caminhos pagos e validar ações |
| `web/src/TimelineEditor.tsx` | Timeline visual; recebe callback export | **MANTER e ADAPTAR** editor, renderer real separado |
| `web/src/GenerationQueue.tsx` | fila React `useState`, sem durabilidade demonstrada | **ADAPTAR** com backend/jobs |
| `web/src/ImageEditor.tsx`, `GalleryView.tsx`, `VideoPreview.tsx` | arquivos presentes no Git | **AUDITAR** funcionalidade, preservar sem supor resultado |
| `server/app/api/workflows.py` | store `_workflows` em memória | **ADAPTAR**, revisar API canônica |
| `backend/main.py` | FastAPI + SQLite local | **REVISAR** antes de escolher base |
| `api/index.py` | SQLite em `/tmp`, chave literal provider, JWT fallback, CORS amplo | **ISOLAR E REMEDIAR** antes de deploy |
| `database/migrations/001_studio_31_initial.sql` | schema proposto em 3.1, não aplicado | **REFERÊNCIA HISTÓRICA**, não instalar banco por inércia |
| `docs/connect-flow-studio-3.1/*` | investiga motor VERDANT_STUDIO/PSD e matriz de flyers | **ARQUIVO HISTÓRICO**, NÃO requisitos do NOVO |

## Não levar do LOCAL
- `CFSL-MESTRE-001`, V02 `CONNECT_FLOW_STUDIO_V2`, `studio-weekly-agenda.cjs`, Agenda V07, SMART `layout.mjs`/`composition-constraints.mjs`, projetos PSD de flyers, templates Sky/Land, B2B e ZIKA como regras obrigatórias do NOVO.
- Serviços compartilháveis (n8n, Drive, SnapOtter/Photopea) devem ser integrados por APIs/autorização independentes, sem copiar dados ou fluxos CFSL.

## Falta investigar com evidência atual
- Interface exata aprovada contra build da Hostinger.
- Persistência, autenticação e execução reais, segurança do `api/index.py`.
- Integração do botão interno, n8n e worker local (sem IA paga).
- Pipeline de vídeo cortes/transições/legendas → arquivo MP4 real, validação de mídia.
- SnapOtter como operação genérica, e Drive E2E.
- Agentes OpenClaw: provider zero no teste; distinguir serviços/skills configurados de processos IA executáveis.

**Regra:** preservar código e runtime enquanto a visão corrigida é revisada; sem publicar automaticamente.
