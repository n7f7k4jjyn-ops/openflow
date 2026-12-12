# Estado real do NOVO Studio

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

## Host e Git
`/opt/connect-flow-studio` no servidor Linux: `origin=https://github.com/ibuildstuffwithai/openflow.git`, `main`, HEAD `ae7b217...`, `git status --porcelain` vazio; frontend localhost:8080 HTTP 200, backend 8000/health HTTP 200, `connect-flow-studio.service` ativo; domínio hostingersite HTTP 200. `free -m`: 7940 MiB RAM total, 5698 MiB disponíveis; disco raiz ~96GB, 85GB livres. Confirmados no workflow SSH #33 em 12/12.
## GitHub
`n7f7k4jjyn-ops/openflow` é o fork, público, `main=ae7b217...`, `connect-flow-studio-3.1=6a186043...`. Branch 3.1 tem 4 commits extras: `database/migrations/001_studio_31_initial.sql` + 3 Markdown; nenhuma alteração funcional na UI/API do fork frente à main.
## Aplicação
- **FUNCIONAL COMPROVADO:** processos HTTP, Git limpo, estrutura React/Vite e FastAPI, TS/build Vite isolado em inspeções anteriores.
- **IMPLEMENTAÇÃO PARCIAL:** canvas, filas em memória React, timeline, gallery, workflows.
- **SEM TESTE E2E:** login/persistência/execução de workflow real, PSD editável, video render, Drive e SnapOtter.
- **RISCOS:** código com API key literal, JWT default, CORS amplo; ESLint 9 sem configuração (execução #32).
## Conexões auxiliares
n8n novo em `agente.connectscope.com.br`, SSH funcional. OpenClaw com agentes cadastrados e Skills, **zero providers autenticados**. Agente n8n `peFF25x0LgewlgOY` não executa (faltam modelo/credencial). Workflow SSH #33 executou recuperação factual em leitura.
## Contexto que não deve ser misturado
`studio.connectscope.com.br` fica HTTP 403 por política; `scopedeal/CONNECT_FLOW_STUDIO_V2` contém produto legado para *referência seletiva*, não é repo nem runtime do novo Studio. O produto `Studio Local CFSL-MESTRE-001` é projeto independente, fora do escopo.
