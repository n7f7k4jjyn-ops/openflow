# Causas raiz — NOVO Connect Flow Studio

> [Escopo correto](16_SCOPE_BOUNDARIES.md). Falta da Agenda V07/SMART/CFSL **não é bloqueio** deste projeto.

**B1 Crítico — versão 3.1 não implementada:** GitHub main...3.1 mostra apenas 3 documentos e 1 SQL a mais. Não há integração nova da interface no fork.

**B2 Alto — runtime upstream:** VPS `/opt/connect-flow-studio` usa `ibuildstuffwithai/openflow` main `ae7b217`, não uma release integrada do NOVO.

**B3 Alto — backends divergentes:** `server/app/api/workflows.py` em memória; `backend/main.py` usa SQLite local; `api/index.py` usa SQLite temporário. Persistência/protocolos precisam de revisão.

**B4 Crítico — segredos/configuração:** provider literal e JWT fallback/CORS em `api/index.py`. Remediar com autorização e canal seguro; não divulgar segredos.

**B5 Alto — vídeo:** `web/src/App.tsx` callback `onExportVideo` abre URLs, não renderiza MP4. Faltam worker FFmpeg, cortes/transições/legendas testados.

**B6 Alto — automação:** botão interno/fila/Drive/recorte SnapOtter genérico sem teste ponta a ponta; agente n8n não executável por ausência de modelo+credencial, IA paga permanece off.

**Verificação necessária:** build/QA da interface, integração de jobs, mídia final real, status persistente e limites VPS; tudo preservando instalação existente.
