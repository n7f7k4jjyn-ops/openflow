# Bloqueios e causas raiz

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

## B1 CRÍTICO — falta de integração funcional da branch 3.1
**Causa comprovada:** comparação `main...connect-flow-studio-3.1` retornou só três documentos e um schema SQL. **Afeta:** botão dentro do Studio, PSD, n8n, Drive e vídeo. **Correção sugerida:** depois da aprovação da visão, começar integração real em branch separada, com testes de contrato desde o primeiro patch; não simular deploy de uma branch documental.
## B2 ALTO — runtime não utiliza fork 3.1
**Evidência:** SSH origin upstream `ibuildstuffwithai/openflow`, branch main, SHA `ae7b217...` no host. **Afeta:** qualquer promessa de funcionalidades 3.1. **Verificação futura:** conferir build/artefato e commit no ambiente de homologação isolado, sem trocar serviço ativo antes de aceite.
## B3 ALTO — três backends/dados divergentes
**Evidência:** `server/app/api/workflows.py` dicionário `_workflows`; `backend/main.py` `sqlite:///./openflow.db`; `api/index.py` `sqlite:////tmp/openflow.db`. **Efeito:** estados não compartilham modelo de projetos, arquivos e jobs. **Correção:** fixar uma API canônica com justificativa; evitar novas camadas desnecessárias.
## B4 CRÍTICO — segurança/provider literal
**Evidência:** segredo do provider, JWT default e CORS permissivo em `api/index.py`. **Não expor valor.** **Correção:** revogar/rotacionar por canal seguro, remover fallback, configurar JWT obrigatório, CORS específico e CI de verificação de segredos antes de publicação.
## B5 ALTO — renderizadores ausentes do runtime
**Evidência:** módulos `server/app/nodes/image,text,video` e providers vazios; renderer V02 não localizado na árvore OpenFlow. **Correção:** isolar port de motor *já existente*, FFmpeg local, SDK e testes PSD e vídeo, sem achatamento.
## B6 MÉDIO — timeline exporta links e não MP4
**Evidência:** `web/src/App.tsx`, callback `onExportVideo` comenta MVP e abre URLs em janela. **Correção:** conectar worker FFmpeg e status real, não reescrever a timeline inteira.
## B7 ALTO — agente indisponível
**Evidência:** chamada real ao agente n8n `peFF25x0LgewlgOY` retornou `agent_misconfigured`, sem modelo/credential. **Correção:** nenhuma IA paga; até existir provider local autorizado, usar auditorias determinísticas sem fingir agente cognitivo.
## B8 ALTO — validação do antigo motor ainda incompleta
**Evidência:** auditoria 10/12: 10 suítes falham no carregamento por `@napi-rs/canvas` ausente, `npm test` placeholder; 33 testes apenas históricos. **Correção:** npm ci em ambiente seguro local e testes em arquivos reais; preservar masters.
## B9 INFORMAÇÃO AUSENTE — versão local original exata
**Evidência:** checkout Windows não disponibilizado à sessão; Drive contém fontes históricas, mas não prova identidade com versão instalada. **Correção:** obter hash/commit e fixture validado sem alterar original.
