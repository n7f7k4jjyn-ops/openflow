# Critérios objetivos de aceite

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

1. A interface aprovada é renderizada com dados reais; botão de execução fica **dentro do Studio**.
2. Evento cadastrado e salvo reaparece após reinício; selecionar evento na Agenda V07 gera uma prévia correta sem gravar PSD final.
3. Originais e MASTER preservados por SHA-256; foto original, recorte transparente e opção aprovada são itens distintos.
4. PSD final contém grupos, máscaras, textos editáveis, fotos reais, logos e B2B corretos e pode ser reaberto em Photopea/Photoshop.
5. A GERAL montada permite revisão e aprovação explícita por revisão; só após aprovação gerar individuais/capa/stories.
6. Prévia repetida não cria versões PSD nem amplia número de arquivos; geração explícita idempotente em mesmo `jobId/revisionId`.
7. Edição de vídeo permite cortes, transições, legenda e saídas horizontais/verticais; MP4 produzido e decodificado no FFmpeg local, não apenas links.
8. Google Drive prova ID de upload, checksum e leitura/reabertura antes de remover temporários.
9. n8n reutilizado para automações existentes; nenhum fluxo duplicado ou cobrança de IA.
10. Testes unitários + integração + frontend + PSD + vídeo + segurança + limites RAM/disco passam; parecer visual e aprovação do usuário explícitos.
**Estado atual:** nenhum aceite end-to-end provado. HTTP 200, build TS e presença de componentes não satisfazem esses critérios.
