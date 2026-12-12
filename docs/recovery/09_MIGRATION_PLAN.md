# Continuidade da instalação limpa — NÃO migração Studio Local

> [Escopo corrigido](16_SCOPE_BOUNDARIES.md). **Base é OpenFlow instalado na VPS, sem restaurar V02.**

1. Preservar checkout atual, estado Git, serviço e dados; usar branch documental isolada até validar interface e arquitetura.
2. Confirmar elementos realmente funcionais de canvas, galeria, image editor e timeline, distinguindo mocks de operações reais.
3. Revisar e consolidar uma API canônica com autenticação e jobs; não criar serviço novo sem lacuna comprovada.
4. Integrar **botão Executar tarefa no painel** e n8n usando workflows existentes e fila sem IA paga.
5. Integrar processamento genérico de imagem/recorte, inclusive SnapOtter se compatível, sem copiar fluxo do CFSL.
6. Adaptar a timeline já existente a render FFmpeg real (cortes, transições, legendas, efeitos, vídeo YouTube/vertical), mantendo operações intensivas locais.
7. Integrar Drive com pastas/IDs/checksum da aplicação NOVA, sem misturar acervo do Studio Local.
8. Testar persistência, autenticação, build, mídia real, recuperação, limites RAM/disco, segurança, rollback e aprovação visual.
9. Publicar somente com autorização explícita.

**Não migrar:** cadastro V02→Agenda V07, SMART, V07 PSD, sistemas SKY/LAND/ZIKA e tarefas CFSL.
