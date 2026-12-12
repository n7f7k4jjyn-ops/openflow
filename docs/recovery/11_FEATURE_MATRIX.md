# Matriz de rastreabilidade funcional

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

| Funcionalidade | Local histórico | WebApp atual | Estado | Ação |
|---|---|---|---|---|
| Cadastro de evento | V02 funcional por relato/histórico | não integrado | NÃO MIGRADA | portar contrato seletivo |
| Agenda V07 | PSD e agenda V02 documentados | não integrado | NÃO MIGRADA | fonte→matriz→preview |
| PSD GERAL | código histórico `studio-layouts.cjs` | ausente no OpenFlow | NÃO MIGRADA | adaptar worker |
| Recorte fotos | SnapOtter/PR31 documentados | workflow ausente na instância n8n novo | NÃO MIGRADA | recuperar contrato/instância |
| SMART artist | referência histórica | não presente na árvore OpenFlow | NÃO MIGRADA | importar lógica compatível |
| PSD editável | ag-psd/canvas histórico, limites conhecidos | não gerado | NÃO MIGRADA | round-trip real |
| Individuais/Motion | motor histórico | não conectado | NÃO MIGRADA | derivar da GERAL aprovada |
| Timeline | não é motor original | componente React com cortes UI | PARCIAL | conectar renderizador |
| Exportar MP4 | FFmpeg Windows histórico | links em nova aba | QUEBRADA como export real | integrar worker FFmpeg |
| Canvas Fluxos | OpenFlow React Flow | arquivo e UI presentes | PARCIAL | validar execução DAG |
| Workflow CRUD | memória + SQLite fragmentados | endpoints presentes | PARCIAL | API durável única |
| Fila | scripts históricos | `useState` no frontend | PARCIAL | jobs persistentes |
| Drive, revisões | V02 documentado | sem E2E | NÃO MIGRADA | OAuth/IDs/checksum |
| Segurança | autenticação V02 | JWT default e provider literal | NÃO HOMOLOGADA | remediar antes de publicar |
| Agentes | OpenClaw cadastrados | nenhum provider autenticado | BLOQUEADA | automação determinística |
