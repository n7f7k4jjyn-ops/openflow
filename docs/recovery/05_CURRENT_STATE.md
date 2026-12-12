# Estado atual — NOVO Connect Flow Studio

> ESCOPO CORRIGIDO: [16_SCOPE_BOUNDARIES.md](16_SCOPE_BOUNDARIES.md). Não contabilizar testes ou funções do Studio Local.

**Evidência executada em 12/12/2026:** SSH via n8n execução 33. `/opt/connect-flow-studio` aponta para `ibuildstuffwithai/openflow.git`, branch `main`, commit `ae7b217ed93e60b5305c15d40da7c68397e7b406`, sem alterações locais; serviço, frontend HTTP 200, backend HTTP 200 e site de testes HTTP 200. Isso comprova disponibilidade, não edição/render real.

**GitHub:** `n7f7k4jjyn-ops/openflow` main `ae7b217`; branch `connect-flow-studio-3.1` commit `6a186043`; diferença de quatro commits: 3 relatórios Markdown e 1 SQL, nenhum código funcional integrado.

**Presente em código, sem homologação E2E:** React Flow, editor de imagem, timeline de vídeo, galeria, fila React e backends FastAPI. Callback vídeo abre URLs, não produz MP4. Persistências são fragmentadas (SQLite/memória). `api/index.py` inclui segredos de desenvolvimento e falhas de configuração a corrigir.

**Bloqueios:** processamento de vídeo e imagem real, botão de execução integrado a n8n/fila, Drive E2E, SnapOtter genérico e segurança não comprovados; agente n8n atual falhou ao executar por ausência de modelo e credencial. Sem IA paga ativa.

**Fora deste projeto:** V07, SMART, flyer Verdant/ZIKA, fluxo cadastro V02, Qwen/llama do CFSL e seus testes.
