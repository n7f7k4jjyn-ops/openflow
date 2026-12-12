# Arquitetura — contexto NOVO Studio, não Studio Local

> ESCOPO CORRIGIDO: ver [16_SCOPE_BOUNDARIES.md](16_SCOPE_BOUNDARIES.md). Agenda V07, SMART, cadastro V02, modelos de flyer Verdant, ZIKA e contrato CFSL-MESTRE-001 são exclusivamente do Studio Local WebApp.

**Nova aplicação:** base OpenFlow React/Vite+FastAPI com canvas, galeria, timeline e workflows. VPS dá acesso à interface e orquestra serviços; processamento pesado de mídia deve usar worker local quando viável. n8n, OpenClaw e Drive são integrações do NOVO com contratos independentes dos do Local.

**Contexto histórico excluído do desenho:** os arquivos `studio-core.cjs`, `studio-weekly-agenda.cjs`, `ag-psd`, matrizes PSD e regras artísticas SKY/LAND pertencem ao sistema anterior/Local, não são uma arquitetura obrigatória do Novo.

**Verificação:** checkout da VPS usa upstream OpenFlow `main ae7b217`; não há renderer multimídia final homologado. Não escolher PostgreSQL/Redis por existir SQL de planejamento; nenhuma migração foi aprovada.
