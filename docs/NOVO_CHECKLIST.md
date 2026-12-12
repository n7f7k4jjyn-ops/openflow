# NOVO Connect Flow Studio 3.1 • checklist mestre

12/12/2026 · EM ANDAMENTO · Desenvolvimento em dev/novo-job-20261212. Base ae7b217, recuperação 0b9f650, commits 1b58f11, ddd4c27 e 24ddfeb. A implantação na VPS continua no código de origem. Não publicar nem mesclar.

| Frente | Estado | Entrega e evidência |
|---|---|---|
| A | CONCLUÍDO | SSH manual #38, somente leitura. /opt/connect-flow-studio em main ae7b217, limpo, upstream original. Studio e Caddy ativos pelo systemd. n8n em Docker com rótulo Compose. Porta interna 8000, título OpenFlow API, rotas /health, /projects e /auth/login compatíveis com backend/main.py. /api/health e /studio/jobs ausentes ali. |
| A | EM ANDAMENTO | Vite reescreve /api apenas em desenvolvimento. Confirmar configuração Caddy, processo do OpenClaw e recuperação de backups. Histórico de backup #11, #8 e #5 bem-sucedido, sem restauração nova. #34 apontou ESLint ausente na VPS. Configuração corrigida na branch. |
| A | BLOQUEADO | Removidas chaves fixas e geração paga do caminho serverless na branch. JWT_SECRET de pelo menos 32 caracteres obrigatório nos dois backends revisados. Verificar revogação e rotação dos valores históricos pelo proprietário antes de publicar. Nenhuma chave testada ou alterada externamente. |
| B | CONCLUÍDO | Galeria → prévia → envio opcional ao Photopea → comparação → aprovação. PNG importado manualmente também passa por revisão. Chromium com iframe simulado e imagem sintética, original preservado. |
| B | BLOQUEADO | Photopea externo não homologado. Certificado recusado pelo Chromium neste ambiente, acesso ao armazenamento do iframe também falhou em teste separado. Não desativar verificação TLS. SnapOtter sem contrato localizado no repositório ou entre os repositórios conectados por nome. |
| C | CONCLUÍDO | web/media_smoke.py no build. FFmpeg WebAssembly local, corte inicial, P&B, sobreposição com dissolução, PNG, faixa WAV, som do vídeo e legenda. H.264/AAC 1280×720 e 720×1280, 36 quadros cada, decodificação integral e pixel central vermelho [253,0,0] após transição. |
| C | PENDENTE | Projetos longos, persistência dos clipes após fechar, retomada de renders interrompidos, fila durável de render, revisão visual e auditiva. Limites atuais do navegador de 24 clipes, 180 MB e cinco minutos. O download local é independente do job de validação. |
| D | CONCLUÍDO | Pasta privada independente na conta scope. Prova sintética de 82 bytes enviada, baixada e comparada byte a byte. SHA-256 9864f7f0160757f553d9ab52d3037cfe4d2af4ab72904a6885c9d0b6e5c3c5f7. |
| D | CONCLUÍDO | n8n real em modo manual pelo conector. #35 detectou ciclo. #36 e #37 retornaram validação. #39 e #40 criaram arquivos com retorno visual inconclusivo. Corrigidos espera e compartilhamento de stdin no teste. #41 job 48e0befaa8ef48f989638052fd8dd26e comprovou login pela UI, POST 202, reinício, reserva, n8n, Drive, resultado 200 e link no painel com ID idêntico ao arquivo privado. Download conferido. #42 job 7c01523760f94c34806e27015bec9355 sem comprovante, painel atualizado e nenhum arquivo para esse ID. |
| D | BLOQUEADO | A conexão usada no teste depende do conector manual. Não há credencial httpHeaderAuth disponível no n8n. O webhook de homologação está inativo, sem autenticação e não pode ser exposto. Sem agendamento ou instalação na VPS. |
| D | PENDENTE | Drive para mídias e originais, verificação de idempotência em falhas após escrita no Drive e contrato de transporte permanente. Só comprovantes de topologia foram gravados pelo fluxo. |
| E | CONCLUÍDO | 14 testes Python de autenticação, CORS, fila, credenciais, repetição, expiração, isolamento, integridade do resultado e acesso ao comprovante. Build, lint e testes em navegador detalhados acima. |
| E | PENDENTE | Homologação do ambiente privado conectado, restauração isolada, estabilidade sob carga, revisão das permissões, comparação com interface aprovada e aceite humano. |

## Próximo ponto de integração

Provisionar somente em homologação uma rota privada autenticada para o fluxo de validação existente, com autorização específica antes de qualquer ativação. Confirmar que chamadas sem credencial são recusadas antes de testar um job válido. Evitar caminhos públicos, tokens no frontend e uso das credenciais de backup como autenticação do webhook. Manter auditorias e backups originais sem edição. O modo --watch do dispatcher existe no código e não foi instalado ou iniciado como serviço.

O Studio em desenvolvimento usa a API pelo mesmo domínio em /api. O proxy Vite remove o prefixo para o backend local. POST /studio/jobs contém contagem, conexões numéricas e preferência de comprovante por usuário, sem mídia, prompts ou tokens de terceiros. GET /studio/jobs/latest mostra a última validação do usuário. A reserva via POST /studio/claim vence em 60 segundos. O consumidor mantém a reserva local, chama o n8n e devolve o resultado a POST /studio/jobs/{id}/result. A API recalcula a topologia antes de aceitar. STUDIO_JOBS=1 habilita as tabelas adicionais no SQLite existente. STUDIO_QUEUE_TOKEN e JWT_SECRET devem ser independentes, aleatórios e exclusivos do ambiente.

## Reprodução somente em ambiente descartável

Python 3.10+, SQLite 3.35+, dependências backend/requirements.txt, pytest, Playwright Python, Chromium em /usr/bin/chromium, FFmpeg e FFprobe, Node 22+. Portas locais 3000 e 8000 livres. Os testes do navegador geram arquivos temporários e bloqueiam tráfego externo por padrão.

```sh
(cd web && npm ci && npm run lint && npm run build)
python -m pytest -q backend/test_studio_jobs.py backend/test_studio_security.py integrations/n8n/test_dispatch.py
node integrations/n8n/check.cjs
python integrations/n8n/browser_smoke.py
python web/media_smoke.py
python web/photopea_smoke.py
```

O modo STUDIO_MANUAL_N8N=1 imprime CANVAS. Enviar apenas o JSON sintético ao gatilho Receber canvas de teste pelo conector manual. Retornar o JSON do último nó em até 52 segundos. STUDIO_TEST_DRIVE=1 solicita um arquivo real na pasta privada. PHOTOPEA_LIVE=1 requer acesso externo ao editor para teste sintético. Não usar mídia privada em testes. A reprodução local padrão não comprova comunicação externa.

Reversão de desenvolvimento por git revert dos commits específicos na branch isolada. Nenhuma migração na VPS. Os dois rascunhos de diagnóstico e validação permanecem inativos. Não houve delegação a agentes. O arquivo original DELEGACAO_AGENTES.md e o checklist de apoio não estavam disponíveis. Manter o Studio Local e os backups fora desta área de dados.
