# Checklist de desbloqueio do NOVO Studio

> [ESCOPO CORRETO — NOVO versus LOCAL](16_SCOPE_BOUNDARIES.md). Não inclui Agenda V07, SMART, cadastro V02, ZIKA ou CFSL.

**Concluído e com evidência:** inspeção do fork/base, VPS OpenFlow upstream (n8n SSH execução #33), comparação main vs 3.1 (apenas 3 docs e 1 SQL), diagnóstico vídeo/backend, separação documental dos dois projetos.

**Pendente e não homologado:** validar interface aprovada, reconciliar backend/autenticação, integrar botão executar e fila n8n persistente, recorte genérico, editor de vídeo e export MP4, Drive por IDs, testes segurança/FFmpeg e aprovação humana.

**Bloqueios:** agente n8n sem modelo/credencial; provider pago proibido. Backend contém segredos hardcoded/fallback JWT. Não resolver restaurando Studio Local.

**Segurança:** manter main, VPS e produção intocados; código futuro em branch isolada com testes e rollback; publicação somente autorizada.
