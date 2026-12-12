# NOVO Studio 3.1 • checklist mestre de desenvolvimento
12/12/2026 · Base ae7b217, recuperação 0b9f650. Sem deploy ou homologação.

| Frente | Estado | Evidência e limite |
|---|---|---|
| A | EM ANDAMENTO | Fork e referências conferidos. Site de testes carregou OpenFlow, GET /api/health retornou HTML 404. O serviço interno, proxy, Docker/systemd e backups seguem no checkpoint #33. Confirmar o processo que atende 8000 antes de integrar. backend/main.py é candidato pelos contratos de login e projetos. |
| B | CONCLUÍDO | Dois controles de execução no App usam a validação do canvas em desenvolvimento. Chave literal removida do App e geração individual bloqueada. |
| B | PENDENTE | Photopea, galeria, cópia de trabalho, aprovação, SnapOtter. Revisar outros caminhos e segredos históricos antes de uso. |
| C | PENDENTE | FFmpeg fora do Studio codificou e decodificou H.264/AAC 640×360 e 360×640, 24 quadros cada. Timeline, processamento local e exportação real ainda sem integração comprovada. |
| D | BLOQUEADO | Sete fluxos visíveis no n8n. O de Studio é manual e usa SSH. Preservar auditoria e backups. Identificar consumidor privado compatível ou preparar fluxo de homologação isolado. Drive próprio sem teste. |
| E | CONCLUÍDO | Build, pytest, testes Node e Chromium local com API reiniciada e adaptador Node. Job 4b0ecc74, três nós e duas arestas. |
| E | PENDENTE | n8n real, segurança, recuperação completa, estabilidade, mídia, Drive e aceite humano. |

Sem delegação. DELEGACAO_AGENTES.md original e anexo de apoio indisponíveis.
Não usar o projeto Local. Sem modelo pago, publicação ou mudança na VPS.

## Reproduzir em checkout descartável

Python 3.10+, SQLite 3.35+, backend/requirements.txt, pytest, Playwright Python,
Chromium em /usr/bin/chromium e Node 22+. Liberar 3000 e 8000 no ambiente de teste.

```sh
(cd web && npm ci && npm run build)
python -m pytest -q backend/test_studio_jobs.py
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
