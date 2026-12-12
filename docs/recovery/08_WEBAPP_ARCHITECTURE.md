# Arquitetura proposta — SOMENTE NOVO Studio

> Escopo corrigido: [NOVO x LOCAL](16_SCOPE_BOUNDARIES.md). Não incluir Agenda V07, SMART, matriz Verdant, ZIKA nem fluxo de cadastro V02.

**Manter:** UI/canvas/timeline/galeria OpenFlow existente, API autenticada, n8n com workflows disponíveis, Drive e OpenClaw quando provedor permitido existir. Não criar editor de vídeo inteiro do zero; usar tecnologia madura e render FFmpeg local para operações pesadas, com fila e resposta de status. **IA paga desligada.**

```mermaid
flowchart TD
 U["OpenFlow: workspace, editor de imagem e vídeo"] --> A["API única / autenticação"]
 A --> N["n8n: fluxos já existentes"]
 A --> Q["Fila de jobs com status persistente"]
 Q --> I["Worker local de imagem e recorte"]
 Q --> V["Worker local FFmpeg: cortes, efeitos, legendas"]
 I --> P["Prévia, revisão e aprovação"]
 V --> P
 P --> D["Drive: arquivos versionados"]
```

**Contratos técnicos ainda a validar:** jobId/revisionId, origem do arquivo, hash, etapa, estado, duração/formatos de vídeo, IDs do Drive, idempotência e autorização de execução. Serviços n8n/Drive/SnapOtter eventualmente comuns aos dois projetos **devem ter contratos, pastas e workflows separados**. Não copiar dados do CFSL.

**Pendências de decisão:** API canônica entre três variantes, persistência mínima suficiente, autenticação, forma da fila e capacidade real de worker local; não instalar PostgreSQL/Redis por inércia.
