# Matriz de recursos — NOVO Studio

> [Fronteiras definitivas](16_SCOPE_BOUNDARIES.md). O Studio Local CFSL-MESTRE-001 **não** é dependência desta matriz.

| Funcionalidade | Evidência na base OpenFlow | Estado | Encaminhamento |
|---|---|---|---|
| Canvas/workflows | `web/src/App.tsx` e APIs | PRESENTE / E2E não provado | manter e testar |
| Galeria/arquivos | `GalleryView.tsx`, `localStorage` | PARCIAL | persistência real |
| Edição de imagem | `ImageEditor.tsx` | NÃO HOMOLOGADA | aproveitar e testar |
| Timeline de vídeo | `TimelineEditor.tsx` | PARCIAL | aprimorar |
| Cortes/transições/legendas/efeitos | recurso solicitado | NÃO INTEGRADO | renderer local |
| Exportar vídeo MP4 | callback abre URLs | NÃO IMPLEMENTADO como export | FFmpeg, teste decode |
| Botão interno executar tarefa | navegação/ações UI existentes | E2E NÃO PROVADO | integrar ao backend |
| Fila | `GenerationQueue.tsx` em React state | PARCIAL | job persistente |
| n8n e Drive | infraestrutura existente | integração NOVO NÃO PROVADA | conectar sem duplicar |
| OpenClaw/agentes | processos/Skills inventariados, sem provider | BLOQUEIO IA | manter sem custo |
| SnapOtter genérico | fonte histórica, integração NOVO não verificada | NÃO INTEGRADO | auditar interface própria |
| Segurança backend | segredos hardcoded/JWT fallback | RISCO | corrigir antes de publicar |

**Exclusão explícita:** não classificar como perdidas no NOVO Agenda V07, SMART, matrícula PSD de festas, cadastro V02, SKY/LAND, ZIKA ou testes CFSL.
