# Arquitetura histórica e limites de comprovação

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

A arquitetura local **histórica** usa Node/CommonJS, ag-psd, @napi-rs/canvas, sharp, motores `studio-core.cjs`, `studio-pipeline.cjs`, `studio-layouts.cjs`, `studio-composition.cjs`, `studio-portraits.cjs`, `studio-motion.cjs` e FFmpeg.exe no Windows. Há PAINEL/server.cjs/worker.cjs, foto catálogo, revisão PSD e geração organizada por pastas PSDS e ARTES_FINAIS. Fonte: `docs/connect-flow-studio-3.1/ENGINE_RECOVERY_REVIEW.md`.

```mermaid
flowchart TB
 P["PAINEL Node local"] --> W["worker.cjs / APIs"]
 W --> E["studio-core / ag-psd / canvas"]
 E --> O["PSD / PNG / Motion (FFmpeg)"]
 W --> F["projeto PSD + fotos locais"]
 W --> D["Google Drive (sincronização, conforme módulo)"]
```
**Evidência e limites:** o relatório de 10/12 registrou 17 arquivos com sintaxe válida. `npm test` era placeholder; dez suítes não carregaram pela falta `@napi-rs/canvas` no ambiente de auditoria; 33 testes passados eram registros históricos, não reexecutados. Não há prova de último snapshot integralmente funcional. O algoritmo CLI `--preview` produzia PSD/PNG finais, defeito recuperado.

**Transformação prevista:** isolar o renderer em processo/worker local, converter dependências Windows/FFmpeg e caminhos fixos; API web apenas por identificadores, sem copiar código/credenciais/bancos legados em bloco.
