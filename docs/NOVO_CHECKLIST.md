# NOVO Connect Flow Studio 3.1 • checklist mestre

12/12/2026 · EM ANDAMENTO · Desenvolvimento em dev/novo-job-20261212. Base ae7b217, recuperação 0b9f650, commits 1b58f11, ddd4c27 24ddfeb, 3ab9ba9 e 0cb9d4d. A implantação na VPS continua no código de origem. Não publicar nem mesclar.

| Frente | Estado | Entrega e evidência |
|---|---|---|
| A | CONCLUÍDO | SSH manual #38, somente leitura. /opt/connect-flow-studio em main ae7b217, limpo, upstream original. Studio e Caddy ativos pelo systemd. n8n em Docker com rótulo Compose. Porta interna 8000, título OpenFlow API, rotas /health, /projects e /auth/login compatíveis com backend/main.py. /api/health e /studio/jobs ausentes ali. |
| A | CONCLUÍDO | Homologação temporária autorizada. #43 dependências e capacidade, #44 build isolado da revisão 0cb9d4d, #46 interface e API 200 em 127.0.0.1:18031, reserva anônima 403. Serviço transitório systemd cfs-hml-31, DynamicUser, CPU 45%, memória 420 MB, acesso restrito ao loopback e término automático após 7200 segundos. Estado e credenciais separados da produção. |
| A | EM ANDAMENTO | Vite reescreve /api apenas em desenvolvimento. Confirmar configuração Caddy, processo do OpenClaw e recuperação de backups. Histórico de backup #11, #8 e #5 bem-sucedido, sem restauração nova. #34 apontou ESLint ausente na VPS. Configuração corrigida na branch. |
| A | BLOQUEADO | Removidas chaves fixas e geração paga do caminho serverless na branch. JWT_SECRET de pelo menos 32 caracteres obrigatório nos dois backends revisados. Verificar revogação e rotação dos valores históricos pelo proprietário antes de publicar. Nenhuma chave testada ou alterada externamente. |
| B | CONCLUÍDO | Galeria → prévia → envio opcional ao Photopea → comparação → aprovação. PNG importado manualmente também passa por revisão. Chromium com iframe simulado e imagem sintética, original preservado. |
| B | BLOQUEADO | Photopea externo não homologado. Certificado recusado pelo Chromium neste ambiente, acesso ao armazenamento do iframe também falhou em teste separado. Não desativar verificação TLS. SnapOtter sem contrato localizado no repositório ou entre os repositórios conectados por nome. |
| C | CONCLUÍDO | web/media_smoke.py no build. FFmpeg WebAssembly local, corte inicial, P&B, sobreposição com dissolução, PNG, faixa WAV, som do vídeo e legenda. H.264/AAC 1280×720 e 720×1280, 36 quadros cada, decodificação integral e pixel central vermelho [253,0,0] após transição. |
| C | CONCLUÍDO | Na branch de desenvolvimento, Salvar timeline grava um arquivo local .cfs31 com mídia, cortes, efeitos, legenda e formato. O teste web/media_smoke.py fechou o Chromium e abriu em nova sessão os quatro clipes, sem depender de URLs da sessão anterior. Uma alteração de um byte foi rejeitada sem substituir a edição. O projeto recuperado gerou MP4 16:9 e 9:16 com 36 quadros, H.264 e AAC, decodificados integralmente. A recuperação é manual e exige salvar antes de sair. |
| C | PENDENTE | Projetos longos, retomada de renders interrompidos, fila durável de render, revisão visual e auditiva. Limites atuais do navegador de 24 clipes, 180 MB e cinco minutos. O download local é independente do job de validação. |
| D | CONCLUÍDO | Pasta privada independente na conta scope. Prova sintética de 82 bytes enviada, baixada e comparada byte a byte. SHA-256 9864f7f0160757f553d9ab52d3037cfe4d2af4ab72904a6885c9d0b6e5c3c5f7. |
| D | CONCLUÍDO | n8n real em modo manual pelo conector. #35 detectou ciclo. #36 e #37 retornaram validação. #39 e #40 criaram arquivos com retorno visual inconclusivo. Corrigidos espera e compartilhamento de stdin no teste. #41 job 48e0befaa8ef48f989638052fd8dd26e comprovou login pela UI, POST 202, reinício, reserva, n8n, Drive, resultado 200 e link no painel com ID idêntico ao arquivo privado. Download conferido. #42 job 7c01523760f94c34806e27015bec9355 sem comprovante, painel atualizado e nenhum arquivo para esse ID. |
| D | CONCLUÍDO | #47–49 provaram reserva e confirmação diretamente no servidor. #51 Chromium em homologação, #52 n8n autenticado por SSH, #53 confirmação do navegador. Job d1b014af523c4c6bad1a203e90fe08a4. O link exibido na tela foi comparado com a API e com o arquivo privado de mesmo ID no Drive. O JSON baixado contém somente a identificação do Studio, o job e o booleano de validação. Webhook desabilitado. Nenhum token ou reserva sai da VPS. |
| D | CONCLUÍDO | Teste automático autorizado em 12/12. #54 iniciou o navegador e clicou no painel. #55 iniciou por agendamento sem disparo manual, modo trigger, status success. #56 confirmou PASS para o mesmo job e link. O n8n foi despublicado ao terminar. Agenda e webhook desabilitados e estado inativo conferido. |
| D | PENDENTE | Manter desativada a operação contínua até decisão do proprietário. Não aplicar em produção por consequência do teste privado. |
| D | PENDENTE | Drive para mídias e originais, verificação de idempotência em falhas após escrita no Drive e contrato de transporte permanente. Só comprovantes de topologia foram gravados pelo fluxo. |
| E | CONCLUÍDO | 16 testes Python de autenticação, CORS, fila, credenciais, repetição, expiração, isolamento, integridade do resultado e acesso ao comprovante. Concorrência com 16 solicitações em cada fase, uma criação, reserva e confirmação aceitas por rodada. Snapshot SQLite sintético recuperado em outro diretório, integridade ok e ciclo processado sem mudar a origem. Build, lint e testes em navegador detalhados acima. |
| E | PENDENTE | Restauração do backup operacional em isolamento, estabilidade prolongada, revisão das permissões, comparação com interface aprovada e aceite humano. |

## Evidência do percurso automático

Revisão em teste 0cb9d4d. O navegador da prévia em loopback usou cadastro sintético e login pela interface. O clique em Executar tarefa com comprovante marcado recebeu HTTP 202 e criou o job f8256072444b42e4b273dce7364386e3. A execução n8n #55 começou às 16h13min54s de Brasília e terminou às 16h13min57s em 12/12/2026. Os 3,277 s medem apenas a execução do fluxo.

O consumidor reservou pela API com SSH e credencial exclusiva da fila. A automação validou as conexões, criou o arquivo privado e confirmou o resultado. A API validou o retorno e a tela exibiu o job como válido. O navegador comparou o link com o ID fornecido pela API. O conector Drive confirmou o mesmo ID, pasta, privacidade e conteúdo JSON no download. A consulta #56 confirmou também serviço original e Caddy ativos, nenhum arquivo alterado no checkout instalado e prévia limitada a 127.0.0.1.

O teste cobriu uma validação determinística de três nós. Não comprova edição externa, publicação, operação permanente nem render pelo n8n. A autorização de agendamento temporário já foi utilizada e encerrada. A aprovação final continua pendente.

## Próximo ponto de integração

Usar o caminho privado já testado. A área /opt/cfs-hml-31 contém a exportação isolada da branch, sem alterar o checkout /opt/connect-flow-studio. A prévia usa /var/lib/cfs-hml-31. O teste de navegador sintético integra o mesmo build e usa somente o loopback. #53 conferiu processos originais ativos e zero mudanças Git no checkout de produção. A prévia expira e não é habilitada no boot. A existência de código ou de um teste concluído não indica disponibilidade contínua.

O gatilho privado, quando disparado manualmente, usa a credencial SSH já existente. O comando fixo verifica o hash da ferramenta, lê os segredos apenas no servidor e recebe identificadores restritos. Não reativar o webhook antigo. Não transportar tokens para o n8n. O caminho HTTP do dispatcher é uma alternativa testada com simulação, sem instalação e sem credencial HTTP. As permissões atuais não incluem mudança na produção ou exposição pública.

O Studio em desenvolvimento usa a API pelo mesmo domínio em /api. O proxy Vite remove o prefixo para o backend local. POST /studio/jobs contém contagem, conexões numéricas e preferência de comprovante por usuário, sem mídia, prompts ou tokens de terceiros. GET /studio/jobs/latest mostra a última validação do usuário. A reserva via POST /studio/claim vence em 60 segundos. O consumidor mantém a reserva local, chama o n8n e devolve o resultado a POST /studio/jobs/{id}/result. A API recalcula a topologia antes de aceitar. STUDIO_JOBS=1 habilita as tabelas adicionais no SQLite existente. STUDIO_QUEUE_TOKEN e JWT_SECRET devem ser independentes, aleatórios e exclusivos do ambiente.

## Reprodução somente em ambiente descartável

Python 3.10+, SQLite 3.35+, dependências backend/requirements.txt, pytest, Playwright Python, Chromium em /usr/bin/chromium, FFmpeg e FFprobe, Node 22+. Portas locais 3000 e 8000 livres. Os testes do navegador geram arquivos temporários e bloqueiam tráfego externo por padrão.

```sh
(cd web && npm ci && npm run lint && npm run build)
python -m pytest -q backend/test_studio_jobs.py backend/test_studio_security.py integrations/n8n/test_dispatch.py
node integrations/n8n/check.cjs
python integrations/n8n/browser_smoke.py
python integrations/staging/smoke.py
python web/media_smoke.py
python web/photopea_smoke.py
```

O modo STUDIO_MANUAL_N8N=1 simula o transporte da ponte histórica das execuções #36 a #42. O webhook dessa versão está desabilitado. A evidência atual usa integrations/staging/qa/panel.cjs apenas durante teste coordenado na prévia privada. Esse teste cria usuário sintético e solicita um comprovante. PHOTOPEA_LIVE=1 requer acesso externo ao editor para teste sintético. Não usar mídia privada em testes. A reprodução local padrão não comprova comunicação externa.

Reversão de desenvolvimento por git revert dos commits específicos na branch isolada. Nenhuma migração na VPS. Preparação e auditoria são fluxos manuais e não devem ser publicados. Para interromper a prévia antes da expiração, parar somente a unidade temporária cfs-hml-31. Preservar dados e backups. Não houve delegação a agentes. O arquivo original DELEGACAO_AGENTES.md e o checklist de apoio não estavam disponíveis. Manter o Studio Local e os backups fora desta área de dados.
