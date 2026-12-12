# NOVO Studio 3.1 • checklist mestre de desenvolvimento
12/12/2026 · Base ae7b217, recuperação 0b9f650. Sem deploy ou homologação.

| Frente | Estado | Evidência e limite |
|---|---|---|
| A | EM ANDAMENTO | Fork e referências conferidos. Site de testes carregou OpenFlow, GET /api/health retornou HTML 404. SSH n8n #34 confirmou serviço systemd, frontend, backend e TypeScript. ESLint 9 falhou por falta de configuração na VPS e passou na branch com o novo arquivo. Proxy, Docker, SHA atual e backups ainda precisam de confirmação. Confirmar o processo que atende 8000 antes de integrar. backend/main.py é candidato pelos contratos de login e projetos. |
| B | CONCLUÍDO | Dois controles de execução no App usam a validação do canvas em desenvolvimento. Chave literal removida do App e geração individual bloqueada. |
| B | PENDENTE | Photopea, galeria, cópia de trabalho, aprovação, SnapOtter. Revisar outros caminhos e segredos históricos antes de uso. |
| C | PENDENTE | FFmpeg fora do Studio codificou e decodificou H.264/AAC 640×360 e 360×640, 24 quadros cada. Timeline, processamento local e exportação real ainda sem integração comprovada. |
| D | CONCLUÍDO | Homologação manual de topologia. Fluxo RHwBGfvz0enmXvFn inativo. #35 detectou ciclo. #36 devolveu acyclic=true para 8c5f9744cf00470facd5e52fcbca3708 após clique no Chromium e reinício da API. Resultado HTTP 200 e PASS 8c5f9744 no painel local. |
| D | EM ANDAMENTO | Envio por conector em modo manual comprovado. dispatch.py testado com HTTP simulado. Sem conexão permanente, sem agenda. Drive próprio pendente. |
| E | CONCLUÍDO | Build, pytest, testes Node e Chromium local com API reiniciada e adaptador Node. Job 4b0ecc74, três nós e duas arestas. |
| E | PENDENTE | Automação privada contínua, segurança, recuperação completa, estabilidade, mídia, Drive e aceite humano. |

Sem delegação. DELEGACAO_AGENTES.md original e anexo de apoio indisponíveis.
Não usar o projeto Local. Sem modelo pago, publicação ou mudança na VPS.

## Reproduzir em checkout descartável

Python 3.10+, SQLite 3.35+, backend/requirements.txt, pytest, Playwright Python,
Chromium em /usr/bin/chromium e Node 22+. Liberar 3000 e 8000 no ambiente de teste.

```sh
(cd web && npm ci && npm run build)
python -m pytest -q backend/test_studio_jobs.py integrations/n8n/test_dispatch.py
node integrations/n8n/check.cjs
python integrations/n8n/browser_smoke.py
```

O teste usa usuário temporário, SQLite temporário, token de sessão injetado e
rede do navegador restrita aos dois endereços locais. Não testa login visual.
Sem STUDIO_JOBS=1 a API não registra a fila. JWT_SECRET e STUDIO_QUEUE_TOKEN
devem ser independentes e aleatórios, no mínimo 32 caracteres. Não expor a API.
Reversão no desenvolvimento por git revert do commit. Não apagar dados.

## Contrato em teste

POST /studio/jobs aceita count e edges numéricas com a sessão do Studio.
GET /studio/jobs/latest retorna a última validação por usuário, não por projeto.
Há uma tarefa ativa por usuário. Sem consumidor ela continua aguardando.
O consumidor privado usa Bearer exclusivo, POST /studio/claim e ignora resposta
nula. Para validate_canvas_v1, executar integrations/n8n/validate.js em Code
e enviar somente lease e acyclic a POST /studio/jobs/{id}/result em até 60 s.
Após expiração outra reserva é possível. API confere o resultado independentemente.
Não enviar token do usuário, URLs, prompts ou mídia. Testar com ID de execução n8n
e mesmo ID de job no painel antes de aceitar. Esta validação verifica apenas ciclos.

## Continuação de 12/12 • fronteira entre teste manual e automático

O teste STUDIO_MANUAL_N8N=1 python integrations/n8n/browser_smoke.py imprime
CANVAS depois do clique e do reinício. Em até 60 segundos, encaminhar o JSON
pelo conector em execução manual POST ao gatilho Receber canvas de teste do
fluxo RHwBGfvz0enmXvFn. A saída de Validar conexoes com id e acyclic volta
pela entrada padrão. A reserva e os tokens ficam no computador de teste.
O fluxo salvo adapta validate.js para ler o corpo e omitir a reserva.
A execução #36 usou essa ponte. O adaptador local continua como teste padrão.

O próximo passo é confirmar o processo da porta 8000 e o caminho privado do n8n.
Antes de usar dispatch.py, configurar autenticação Header Auth no gatilho de
teste com Authorization Bearer separado e confirmar rota privada HTTPS.
Não ativar o fluxo ou instalar agendamento na VPS. A rotina opcional lê
STUDIO_QUEUE_TOKEN, STUDIO_N8N_URL e STUDIO_N8N_TOKEN no ambiente do processo
local e trata uma reserva por chamada. Sem resposta válida, a reserva expira.
As cinco provas HTTP simuladas cobrem fila vazia, sucesso, ID divergente,
redirecionamento e tipo incorreto. Nenhuma delas comprova acesso de rede real.
O build, npm ci, npm run lint, quatro testes da API e teste local 351be8a7
passaram. Reversão por commit da branch. O rascunho no n8n segue inativo.
