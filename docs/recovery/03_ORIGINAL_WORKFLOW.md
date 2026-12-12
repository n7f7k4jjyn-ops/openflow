# Fluxo operacional recuperado do NOVO Studio

> **CORREÇÃO DE ESCOPO — 12/12/2026.** Este documento trata **exclusivamente do NOVO CONNECT FLOW STUDIO**, WebApp de edição/automação de imagens e vídeos baseado na instalação limpa do OpenFlow. O **Connect Flow Studio Local WebApp** (tarefa `CFSL-MESTRE-001`) é outro projeto, com desenvolvimento e decisões próprias. **Agenda V07, SMART ARTIST LAYOUT, cadastro V02 → agenda, composições SKY/LAND, matrizes Verdant e produção específica de flyers não são requisitos do NOVO Studio.** O histórico anterior que os tratou como escopo do NOVO Studio foi erro de classificação, não decisão aprovada. Integrações com nomes iguais (Drive, n8n, SnapOtter e eventualmente Photopea) não autorizam importar módulos, dados ou fluxos de um produto para outro. Histórico original de Git é preservado; esta correção prevalece na branch de recuperação. 

## Fluxo NOVO pretendido (não homologado)
```mermaid
flowchart LR
 A["Abrir workspace OpenFlow"] --> B["Selecionar material / fluxo"]
 B --> C["Carregar imagens, vídeos e assets"]
 C --> D["Editar / cortes / recortes / transições / legendas"]
 D --> E["Prévia no painel"]
 E --> F{"Aprovação do usuário"}
 F -->|Ajustar| D
 F -->|Aprovar e executar| G["Fila/worker local de mídia"]
 G --> H["Validar imagem / MP4"]
 H --> I["Entregar arquivos no Drive"]
```
## Arquitetura atual verificada
```mermaid
flowchart TB
 UI["OpenFlow React/Vite"] --> LS["localStorage e state React"]
 UI --> FAL["Rotas fal.ai existentes no código (não usar IA paga)"]
 API["FastAPI: implementações múltiplas"] --> SQ["SQLite em locais diferentes"]
 API --> MEM["Workflows em memória"]
 UI -. "Conexão E2E não comprovada" .-> API
 UI -. "MP4 real não comprovado" .-> VIDEO["FFmpeg/worker local"]
```
## Ponto de ruptura entre intenção e implementação
```mermaid
flowchart TD
 PLAN["Novo Studio: edição integrada"] --> GAP["Branch 3.1: docs + SQL apenas"]
 GAP --> RUN["Runtime VPS: upstream main"]
 RUN --> UI["Interface OpenFlow ativa"]
 UI -. "não implementado/homologado" .-> JOBS["Fila persistente + editor/export mídia"]
```
## Fluxo técnico seguro alvo
```mermaid
flowchart LR
 UI["Painel OpenFlow / botão interno"] --> API["API autenticada"]
 API --> N["n8n: fluxos existentes, via IDs"]
 API --> W["Fila persistente de jobs"]
 W --> IMG["Worker local: imagens/recorte"]
 W --> VID["Worker local: FFmpeg/transições/legendas"]
 IMG --> P["Prévia, revisão humana"]
 VID --> P
 P -->|aprovar| D["Google Drive / saídas versionadas"]
```
## Separação de domínios
```mermaid
flowchart LR
 NEW["NOVO STUDIO: workspace e edição de mídia"] --> SH["Serviços comuns com contratos separados"]
 LOCAL["STUDIO LOCAL: V02 + SMART + V07"] --> SH
 SH --> D["Drive / n8n / eventualmente SnapOtter"]
 NEW -. "Não importar workflow de evento" .-> LOCAL
```
## Comunicação dos módulos NOVO
```mermaid
sequenceDiagram
 participant U as Usuário
 participant P as OpenFlow
 participant A as API segura
 participant N as n8n
 participant W as Worker local
 participant D as Drive
 U->>P: Editar e executar tarefa
 P->>A: Requisição com jobId
 A->>N: Acionar automação existente (se aplicável)
 A->>W: Enfileirar processamento de mídia
 W-->>A: Estado, prévia, hash
 A-->>P: Acompanhamento e resultado
 U->>P: Aprovar exportação
 A->>D: Arquivo validado e versionado
```
**Fora de escopo:** diagramas anteriores V02→V07 e SKY/LAND foram movidos conceitualmente para o projeto Studio Local. Não usar esses fluxos na implementação NOVO.
