# Lacunas do NOVO Studio (não confundir com funções perdidas do Local)

> [Separação obrigatória](16_SCOPE_BOUNDARIES.md).

| Módulo | Estado observado | Ação |
|---|---|---|
| Canvas visual, sidebar, galeria | código presente | manter, testar UI real |
| Editor de imagem | componente presente | revisar capacidade concreta |
| Timeline vídeo | componente presente, export abre links | conectar renderização MP4 real |
| Cortes, efeitos, transições, legendas | escopo NOVO, sem teste E2E | aproveitar motores maduros, implementar lacunas |
| Fila | `useState` React | integrar fila/worker persistentes |
| Botão executar dentro do Studio | contrato não demonstrado | vincular ação a n8n/jobs existentes |
| Google Drive | acervo/conector possíveis, E2E não testado | integrar com credenciais próprias |
| SnapOtter | reaproveitamento como serviço genérico a investigar | não importar integração CFSL |
| OpenClaw/agentes | agentes cadastrados, provider não disponível | não fingir IA executável |
| Segurança | backend contém segredo literal/JWT default | corrigir antes de publicar |

**Não são funcionalidades do NOVO:** Agenda V07, SMART, SKY/LAND, B2B, cadastro de eventos V02, PSD GERAL/INDIVIDUAL Verdant, parecer ZIKA e checklist CFSL.
