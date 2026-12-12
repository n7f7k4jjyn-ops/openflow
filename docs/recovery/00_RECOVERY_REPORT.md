# Relatório executivo de recuperação do NOVO Connect Flow Studio

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

## Conclusões verificadas
1. A ideia recuperada é um **Studio criativo integrado**: entrada de evento → dados, artistas/recortes, matriz PSD editável → composição GERAL → revisão/aprovação humana → derivados e vídeos → entrega Google Drive. WebApp é a transformação autorizada, não um SaaS genérico.
2. O serviço da VPS está ativo, mas executa o OpenFlow upstream da origem `ibuildstuffwithai/openflow`. `studio.connectscope.com.br` permanece intencionalmente restrito (HTTP 403), e o site `educated-silver-herring-52.hostingersite.com` respondeu HTTP 200. Disponibilidade de HTTP **não comprova Studio completo**.
3. Comparação GitHub **main...connect-flow-studio-3.1**: branch 3.1 está quatro commits à frente, apenas **três documentos Markdown de auditoria + um SQL de desenho de banco**; não contém integração de código PSD, SnapOtter, vídeo ou painel. Essa é a causa comprovada mais imediata da falta de funcionalidades no deploy.
4. O código genérico oferece React Flow, timeline visual, API FastAPI e armazenamento local/navegador; `server/app/api/workflows.py` usa memória, `backend/main.py` usa SQLite, `api/index.py` outro SQLite. Não há backend unificado ou pipeline PSD/vídeo operacional demonstrado.
5. Os motores históricos V02/VERDANT_STUDIO têm **código e resultados históricos**, mas ainda não foram acoplados nem validados na base limpa; mantê-los **seletivos**, sem restaurar infraestrutura antiga.
6. O agente n8n `Connect Flow — Coordenação Técnica TDAH` foi localizado, mas a tentativa real de executá-lo falhou com `agent_misconfigured` (faltam modelo e credencial). Não ativar IA paga. Recuperação em leitura por workflow SSH n8n: execução #33 bem-sucedida.
7. Segurança: `api/index.py` contém segredos de desenvolvimento/chave de provider literal, CORS amplo. **Não copiar ou publicar esse backend** sem remediação autorizada. Valores secretos foram omitidos.
8. **Última versão integralmente funcional do antigo Studio:** NÃO IDENTIFICADA com testes atuais. Históricos reportam 33 testes do motor, mas não foram reproduzidos no Linux; não equivalem a homologação.
## Estado
**CONFIRMADO:** base OpenFlow ativa, Git limpo na VPS, branch 3.1 documental, SSH/n8n operacional, docs históricos disponíveis. **PARCIAL:** interface e backend genéricos. **NÃO MIGRADO:** cadeia PSD, recorte, Agenda V07, aprovação e render de vídeo. **NÃO VERIFICADO:** checkout Windows, PSD real reaberto, Drive write, aprovação visual. **BLOQUEADO:** agente autônomo sem provider.
## Regra de recuperação
Continuar a partir da **instalação limpa existente**, conservar `main`/V02 intactos e documentar nesta branch separada. Primeiro fixar visão original e contrato; **nenhuma mudança funcional, migração, modelo pago ou deploy antes da validação do usuário**.
## Fontes
`MISSAO_02_AUDITORIA.zip`, `CONTINUIDADE_INSTALACAO_LIMPA_STUDIO_ATUALIZADA.md`, `Auditoria-Connect-Flow-Studio.md`, histórico de GitHub (10/12), inspeção SSH n8n #33 em 12/12, `docs/connect-flow-studio-3.1/*`.
