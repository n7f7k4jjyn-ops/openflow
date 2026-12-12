# FRONTEIRAS DEFINITIVAS — NOVO STUDIO x STUDIO LOCAL WEBAPP
**Data:** 12/12/2026. **Status:** classificação de escopo corrigida pelo proprietário. **Prioridade:** este arquivo prevalece sobre interpretações anteriores em documentos de recuperação desta branch.

## 1. NOVO CONNECT FLOW STUDIO — ESTE REPOSITÓRIO
- Produto: **novo WebApp** baseado em instalação limpa do OpenFlow 3.1 existente na VPS/Hostinger, URL de testes `educated-silver-herring-52.hostingersite.com`.
- Plataforma/interface: workspace, canvas visual de workflows, biblioteca/galeria de mídias, edição de **imagens e vídeos**, timeline, cortes, transições, efeitos, legendas, formatos horizontais (YouTube) e verticais; prévia, execução em fila e exportações reais.
- Integrações de produto: n8n para automações existentes, OpenClaw para agentes (somente quando configurados), Drive para arquivos, botão **Executar tarefa dentro do painel**, possibilidade de recorte de fotos por motor/serviço útil do SnapOtter **como capacidade genérica** — sem transportar o projeto local.
- Execução: serviços essenciais na VPS; processamento pesado local na máquina, para economizar RAM da VPS. **IA paga desativada**, sem publicação automática, sem SaaS inventado.
- **Estado comprovado:** runtime em `/opt/connect-flow-studio`, Git `ibuildstuffwithai/openflow` main `ae7b217`, serviço e endpoints HTTP 200, working tree limpa (n8n SSH execução #33); fork `n7f7k4jjyn-ops/openflow`, main `ae7b217`, branch 3.1 `6a186043` com só 3 Markdown e 1 SQL. Produtos finais não homologados.

## 2. CONNECT FLOW STUDIO LOCAL WEBAPP — PROJETO DIFERENTE, NÃO É ESCOPO DESTE REPOSITÓRIO
- **ID da tarefa:** `CFSL-MESTRE-001`. Documento fornecido: `TAREFA_MESTRE_CONNECT_FLOW_STUDIO_LOCAL.md`. Evoluiu de aplicação Node.js no Windows para **WebApp sem VPS própria**.
- **Funcionalidades exclusivas:** cadastro de eventos do V02; **Agenda semanal V07 e troca apenas de fundo**; **SMART ARTIST LAYOUT**, presets, biblioteca de composições aprovadas, posicionamento artistas/B2B, PSD GERAL/INDIVIDUAL de festas, SKY/LAND e regras ZIKA de flyers.
- **Arquivos/fontes locais:** `C:\Users\Account\Documents\ChatGPT\New project`, `layout.mjs`, `composition-constraints.mjs`, `studio-weekly-agenda.cjs`, matrizes V07, PSDs oficiais e inventário CFSL. Testes e status CFSL não contam como homologação do NOVO.
- O Studio Local pode usar **Drive, n8n, SnapOtter, galeria e Photopea** em integrações próprias. A coincidência de serviços **não unifica projetos ou dados**. Nenhum desenvolvedor deve inferir que a presença desses nomes transfere requisitos do Local para o NOVO.
- **Não alterar, arquivar nem deslocar** o trabalho do Studio Local por causa desta correção: somente separar a documentação do NOVO.

## 3. MATRIZ DE DECISÃO
| Elemento | NOVO OpenFlow | LOCAL CFSL | Ação |
|---|---|---|---|
| Instalação VPS OpenFlow, React Flow/canvas | **Sim** | Não | MANTER NOVO |
| Galeria de mídias / editor imagem e vídeo | **Sim** | Galeria específica de layouts também existe | CONTRATOS DISTINTOS |
| Timeline, YouTube, cortes, transições, legendas, render FFmpeg | **Sim** | Não é requisito central recuperado | MANTER NOVO |
| Botão de executar job no painel / filas | **Sim** | Pode ter ações próprias | IMPLEMENTAR NO NOVO |
| n8n, Google Drive | **Sim** | **Sim** | ACESSO/FLUXOS ISOLADOS |
| SnapOtter (recorte genérico, condicionado a auditoria) | **Possível, pedido do NOVO** | **Sim, integração CFSL** | APROVEITAR SERVIÇO, NÃO PRODUTO |
| Photopea e manipulação PSD genérica | Somente se exigidos para edição de imagem | **Sim** | NÃO IMPORTAR PIPELINE CFSL |
| Cadastro eventos V02 → Agenda V07 | **Não** | **Sim** | EXCLUIR NOVO |
| SMART ARTIST LAYOUT, layouts artistas | **Não** | **Sim** | EXCLUIR NOVO |
| Matrizes Verdant, SKY/LAND, ZIKA flyers, B2B | **Não** | **Sim** | EXCLUIR NOVO |
| CFSL-MESTRE-001, seus testes/logs e projeto Windows | **Não** | **Sim** | PRESERVAR SEPARADO |

## 4. REGRAS DE RETOMADA
1. Nenhuma alteração em código do NOVO para atender requisito exclusivo do LOCAL; não misturar repositórios, credenciais, PSDs, bancos, Drive IDs, agentes ou histórico de testes.
2. Documentos históricos `docs/connect-flow-studio-3.1/*` são **fontes de auditoria de uma direção antiga misturada**, não ordens de implementação; preservar seu conteúdo por rastreabilidade, mas não executar suas propostas de PSD Verdant/PostgreSQL/Redis por padrão.
3. Corrigir descrições em `docs/recovery` e arquivos da raiz antes de orientar agentes. Priorizar inspeção dos fluxos e módulos OpenFlow que já existem.
4. Não configurar modelos pagos, não publicar e não mudar a instalação/VPS até autorização específica.
