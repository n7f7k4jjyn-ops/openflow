# Rastreamento de funcionalidades perdidas/não migradas

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

**Atenção semântica:** sem teste de última versão local, classificamos `NÃO MIGRADA / NÃO VERIFICADA`, e não `PERDIDA` quando falta prova de existência anterior.

| Recurso | Origem recuperada | Novo WebApp | Classificação |
|---|---|---|---|
| Formulário cadastro evento → agenda | V02 documentado | OpenFlow genérico sem integração | NÃO MIGRADA |
| Agenda V07, grupos PSD | motores V02/Drive | nenhuma ponte end-to-end comprovada | NÃO MIGRADA |
| Render PSD editável | ag-psd/canvas V02 | ausência de motor acoplado | NÃO MIGRADA |
| Recorte SnapOtter | workflow PR31 da outra instância | não encontrado n8n novo | NÃO MIGRADA |
| SMART ARTIST LAYOUT | histórico de código | não executado na base nova | NÃO MIGRADA |
| GERAL aprovada → individuais | motores V02 | sem produção real E2E | NÃO MIGRADA |
| Motion FFmpeg | código histórico | callback timeline não renderiza | NÃO MIGRADA |
| Revisão / aprovação humana | convenções V02 | schema SQL desenhado, não aplicado | PARCIAL |
| Drive ID/checksum/entrega | V02/Drive | vínculo novo não testado | NÃO MIGRADA |
| Canvas React Flow | OpenFlow | frontend presente | PARCIAL |
| Persistência de workflows | server em memória / outros SQLite | divergente | PARCIAL |
| IA local | previsto | nenhum provider autenticado | NÃO VERIFICADA |
