# Plano de adaptação local → WebApp (sem migração destrutiva)

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

1. **Proteger:** manter upstream `main`, fork `main`, V02, Drive e runtime sem writes; branch isolada documental atual.
2. **Fixar identidade:** usuário valida fluxo original, interface aprovada e família de saídas antes de reescrever UI.
3. **Escolher API canônica:** confrontar `backend/main.py`, `server/app/main.py`, `api/index.py`, guardar testes e descartar somente caminhos comprovadamente redundantes.
4. **Especificar jobs:** entrada só com IDs/manifestos e políticas de preview vs geração; botão no painel, status persistido e autenticação.
5. **Reaproveitar geradores:** recuperar núcleo PSD/SMART/SnapOtter/FFmpeg com mínimos adaptadores POSIX e seleção/integração local.
6. **Conectar Drive:** manter originais, versão e SHA-256; provar download→render→upload→download e reabertura.
7. **Testar equivalente:** dois tipos de evento, uma única pista, B2B, quatro matrizes/eventos reais, PSD reaberto, múltiplos formatos e video MP4 decodificado.
8. **Segurança/QA:** remover credenciais de fonte após autorização de rotação, testar CORS/JWT/CSRF, idempotência, recurso local e regressão.
9. **Homologar:** aprovação visual humana; deploy somente por instrução explícita.
**Rollback:** cada mudança funcional em branch própria, snapshots de diff/manifesto e um commit base fixo; nunca reescrever/taguear `main` sem confirmação.
