# Fluxo original recuperado e transformação controlada

**Investigação:** 12/12/2026; somente leitura do runtime, código GitHub, relatórios e documentos disponibilizados. **Não homologado**. Repositório alvo: `n7f7k4jjyn-ops/openflow`; `main=ae7b217ed93e60b5305c15d40da7c68397e7b406`; `connect-flow-studio-3.1=6a1860437c092aa91bc1e075cb071aa9584f60b7`. Host `/opt/connect-flow-studio`: remoto `ibuildstuffwithai/openflow.git`, `main/ae7b217`, sem alterações locais no `git status --porcelain`; serviço `connect-flow-studio` ativo, HTTP 200 interno frontend/backend e domínio hostingersite. **Esse host ainda é OpenFlow genérico, não o produto Studio recuperado.**

## Original — confirmado por documentação de motor, não por teste atual
```mermaid
flowchart LR
 A["Cadastro / agenda oficial"] --> B["Evento + SKY/LAND/B2B"]
 B --> C["IDs Drive de fotos, logos e matriz"]
 C --> D["Recorte e seleção de retratos reais"]
 D --> E["Revisão PSD de trabalho"]
 E --> F["Composição GERAL editável"]
 F --> G["Prévia sem exportação final"]
 G --> H{"Aprovação humana da revisão"}
 H -->|Mudanças| E
 H -->|Aprovado| I["Gerar derivados solicitados"]
 I --> J["Motion/vídeo opcional"]
 J --> K["Validar PSD/video e entregar Drive"]
```
## Fluxo atual da instalação OpenFlow (comprovado parcialmente)
```mermaid
flowchart LR
 U["React Flow: web/src/App.tsx"] --> L["localStorage / estados React"]
 U --> P["fal.ai (rotas comerciais no código, desativar para este projeto)"]
 A["backend/main.py FastAPI"] --> S["SQLite openflow.db"]
 B["server/app/main.py"] --> M["Workflow CRUD em memória"]
 C["api/index.py"] --> T["SQLite /tmp, outro backend"]
 U -. "Não integrado comprovadamente" .-> A
 U -. "Sem renderizador local ligado" .-> R["PSD / FFmpeg / SnapOtter"]
```
## Pontos de ruptura
**R1:** não há contrato único de UI → API para Studio PSD/Agenda. **R2:** backend fragmentado. **R3:** branch 3.1 não contém código de integração (apenas docs+SQL). **R4:** motor Windows/Drive não foi portado/testado no Linux. **R5:** não há pipeline real de exportação de vídeo: callback abre URLs em nova aba.
## Fluxo WebApp alvo (não implementado)
```mermaid
flowchart LR
 U["Painel OpenFlow com botão interno"] --> API["API autenticada + revisão"]
 API --> N["n8n automação de dados/IDs"]
 API --> Q["Fila segura de jobs"]
 Q --> P["Worker PSD + recorte local"]
 Q --> V["Worker FFmpeg local"]
 P --> REV["Prévia/PSD de trabalho"]
 REV --> AP["Aprovação humana"]
 AP --> V
 AP --> DR["Drive outputs versionados"]
```
**Contrato importante:** PREVIEW_GERAL não grava PSD final, PREVIEW_SELECTION não multiplica pastas; somente GENERATE_SELECTED/GerAR tudo autorizado gera saídas.

## Arquitetura original — recuperação documental
```mermaid
flowchart TB
 P["Painel Node local"] --> W["Worker Studio V02 / VERDANT_STUDIO"]
 W --> E["studio-core + ag-psd + canvas"]
 W --> A["Fontes, fotos e PSD MASTER"]
 E --> C["PSD de trabalho + prévia"]
 C --> F["Revisão/aprovação humana"]
 F --> R["PSDs finais + PNG + FFmpeg Motion"]
 R --> D["Arquivos/Drive"]
```
## Pontos de ruptura — transição incompleta
```mermaid
flowchart TB
 OLD["Motor histórico no V02 / MOTION_ENGINE"] -. "Não portado" .-> NEW["OpenFlow React UI"]
 NEW --> M["state React/localStorage"]
 NEW -. "Sem contrato Studio 3.1" .-> API["FastAPI fragmentada"]
 API --> S["SQLite (backend/main.py)"]
 API --> T["memória server/app"]
 API --> U["SQLite temporário api/index.py"]
 OLD -. "Dependências Windows e PSD" .-> WP["worker Linux ausente"]
```
## Comunicação dos módulos — contrato alvo ainda não implantado
```mermaid
sequenceDiagram
 participant O as Operador/UI
 participant API as API autenticada
 participant N as n8n
 participant L as Worker local PSD/Video
 participant G as Drive
 O->>API: cadastrar evento / salvar revisão
 API->>N: resolver IDs e agenda
 N-->>API: manifesto de IDs (sem binários)
 O->>API: executar prévia
 API->>L: job de prévia não destrutiva
 L-->>API: hash e URL temporária
 API-->>O: prévia + pendências
 O->>API: aprovar revisão
 API->>L: job geração selecionada
 L->>G: artefatos versionados
 G-->>API: IDs + checksums
 API-->>O: status e links
```
