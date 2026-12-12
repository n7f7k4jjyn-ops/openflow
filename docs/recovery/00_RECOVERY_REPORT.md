# Recuperação do NOVO Connect Flow Studio — diagnóstico corrigido

> **CORREÇÃO DE ESCOPO — 12/12/2026.** Este documento trata **exclusivamente do NOVO CONNECT FLOW STUDIO**, WebApp de edição/automação de imagens e vídeos baseado na instalação limpa do OpenFlow. O **Connect Flow Studio Local WebApp** (tarefa `CFSL-MESTRE-001`) é outro projeto, com desenvolvimento e decisões próprias. **Agenda V07, SMART ARTIST LAYOUT, cadastro V02 → agenda, composições SKY/LAND, matrizes Verdant e produção específica de flyers não são requisitos do NOVO Studio.** O histórico anterior que os tratou como escopo do NOVO Studio foi erro de classificação, não decisão aprovada. Integrações com nomes iguais (Drive, n8n, SnapOtter e eventualmente Photopea) não autorizam importar módulos, dados ou fluxos de um produto para outro. Histórico original de Git é preservado; esta correção prevalece na branch de recuperação. 

## Evidência verificada em 12/12/2026
- VPS `/opt/connect-flow-studio`: upstream `ibuildstuffwithai/openflow.git`, branch `main`, HEAD `ae7b217ed93e60b5305c15d40da7c68397e7b406`, `git status --porcelain` vazio, serviço ativo, frontend e backend HTTP 200 (n8n SSH, execução **33**).
- Fork `n7f7k4jjyn-ops/openflow`: `main=ae7b217` e `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Comparação: quatro commits adicionais, somente **3 arquivos de documentação e 1 SQL**. Nenhuma integração funcional no código de UI/backend nessa branch.
- `web/src/App.tsx`: React Flow, assets no `localStorage` e chamadas a serviços fal.ai no código. `TimelineEditor.tsx` existe, porém `onExportVideo` abre URLs em janela (não renderiza MP4). `GenerationQueue.tsx` é estado React; persistência/worker remoto não demonstrados.
- `server/app/api/workflows.py` mantém workflows em memória; `backend/main.py` e `api/index.py` têm configurações SQLite distintas. `api/index.py` contém segredo literal/provider e fallback JWT: **risco de segurança**, não exibir valores.
- Agente n8n `peFF25x0LgewlgOY` consultado e tentativa real de execução falhou (`agent_misconfigured`: faltam modelo e credencial). **Não habilitar IA paga.**

## Resultado
**Instalação limpa preservada e código localizado; não existe ainda comprovação de versão NOVO Studio integrada.** A investigação anterior misturou requisitos do Studio Local, criando documentação incorreta. Esta revisão separa explicitamente os produtos, sem mexer na instalação.

**Concepção do NOVO Studio:** painel WebApp OpenFlow para trabalhar com imagens, fluxos visuais e edição de vídeos, incluindo cortes, transições, efeitos, legendas e formatos horizontais/verticais, automação e processamento em fila; integração com Drive, n8n e agentes existentes, sem IA paga automática. Os requisitos a implementar não se tornam funcionais só porque a interface exibe botões.

**Pertence somente ao Studio Local:** fluxo evento cadastrado → Agenda V07, biblioteca SMART, matriz PSD oficial Verdant, regras artísticas SKY/LAND, contrato `CFSL-MESTRE-001`. Não transportar essas exigências nem suas homologações para o novo projeto.

**Causa raiz imediata comprovada:** branch 3.1 é documental, enquanto runtime é OpenFlow upstream `main`. **Bloqueios adicionais:** backend fragmentado, fila/MP4 não demonstrados, conexão com processamento SnapOtter e Drive não comprovada e riscos de segurança.

**Última versão funcional do novo Studio:** ainda não há snapshot implementado para homologação; última base HTTP ativa e registrada é OpenFlow `ae7b217`. Não confundir sucesso HTTP com produto concluído.

**Situação:** investigação e separação de escopos documentadas; código do produto, deployment, bancos e serviços preservados. **Sem alterações estruturais ou publicação.**
