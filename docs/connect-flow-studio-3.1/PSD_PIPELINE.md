> **ARQUIVO HISTÓRICO — NÃO É O ESCOPO ATUAL DO NOVO CONNECT FLOW STUDIO.** Este documento (10/12/2026) registrou auditorias e propostas relacionadas a motores de PSD de festas, V02, ZIKA e matrizes históricas. Em 12/12/2026 o proprietário confirmou que **Agenda V07, SMART ARTIST LAYOUT, cadastro V02→agenda, SKY/LAND, matrizes Verdant e regras de flyers pertencem ao projeto separado Studio Local WebApp (CFSL-MESTRE-001)**, não à instalação limpa OpenFlow do NOVO Studio. Conservar o texto original apenas como evidência histórica, sem executá-lo como backlog nem importar seus bancos, dados, contratos ou workflows. [Fronteiras de escopo aprovadas](../recovery/16_SCOPE_BOUNDARIES.md).

# Connect Flow Studio 3.1 — PSD production pipeline

## Decision: use the two Drive locations for different purposes

- Canonical matrix source: MATRIZES (https://drive.google.com/drive/u/5/folders/1Ky7mUfsrQcHnyyO0kg7w0OHJwWqCQvIw). It contains the Frenetika PSD, backup, PNG preview, matrix-fill guide, and ASSETS folder with base background, Conthrax font, Verdant logo and agenda audio.
- Historical reference archive: Arquivos Matriz (https://drive.google.com/drive/u/5/folders/19_xa9FXgvb_sGFyLaGS0MlsqUMLJNzjH). It contains dated event matrices for Skyland Saturday, Agenda, Start Me Up Thursday and Ressaka Sunday. These are reference examples, not the universal master.
- Never move or overwrite either source folder. Preserve original Drive IDs.

## Authoritative standards

Apply both documents together:
1. Studio V2 official PSD/event standard (00_PADRAO_OFICIAL_PSD_E_EVENTOS_V2, 2026-11-28).
2. ZIKA operational supplement (ZIKA — Complemento operacional v1.0, 2026-12-09).

The ZIKA supplement extends, and does not replace, Studio V2. Required layer groups:
00_CONFIG, 01_BACKGROUND, 02_CENARIO, 03_LOGO_EVENTO, 04_LOGO_VERDANT, 05_DATA_HORA, 06_INFO_EVENTO, 07_ARTISTAS_GERAL, 08_ARTISTAS_GRUPOS, 09_ARTISTAS_INDIVIDUAIS, 10_CAMADAS_APOIO, 11_TEXTOS_FIXOS, 12_EXPORT_HELPERS.

Every real artist slot is its own editable group with original-photo reference, cutout, mask, rim light, editable name, order and visibility. B2B participants remain associated with one presentation slot but retain independent photo layers. Use Conthrax SemiBold; do not silently substitute fonts. Keep official party and Verdant logos as separate replaceable layers. Use FUNDO_NEUTRO_SUBSTITUIR until an artistic background is selected. A neutral background is a working base, never approval.

## Important inspection finding

The current MATRIZ_FRENETIKA_4K.psd in MATRIZES is a real layered Photoshop file, 3072×3840 (4:5), approx. 83.4 MB. Its text layers include configuration fields for date, opening/closing time, SKY/LAND colors and promotions; separate SKY/LAND/Geral content; eight photo-pending slots; Frenetika and Verdant logo layers; editable lineup, title, date/time and footer text.

This is a useful concrete matrix and its assets/guide are valuable. It is Frenetika-specific and its layer naming/structure is not the Studio V2 00_CONFIG–12_EXPORT_HELPERS contract. Do not silently relabel or repurpose this PSD as the universal V2 master. Build a V2-compliant master as a new version, using this file as a reference and preserving it unchanged.

The matrix-fill guide describes an older generator path (GERAR_STUDIO.cjs / GERAR_DO_PSD.cmd) and an older 3 · GERAL / SKY / LAND schema. It describes 44 PNG/PSD pairs and three videos for that legacy generator. The current Drive folders do not contain the complete generator source, so its code must be recovered from the original Studio package/backup before it can be integrated or claimed as verified. Do not port undocumented behavior by guessing.

## One canonical end-to-end PSD workflow

1. Select event/project — read the official agenda source in read-only mode. Resolve event key, date, hours, pista and confirmed artist lineup. AUSENTE is a technical marker, not cancellation.
2. Resolve source assets — retrieve official Drive IDs for each artist original/cutout, party-logo variant, Verdant logo, font and background. Preserve source IDs. Missing assets become explicit pending markers; never fabricate names, faces or logos.
3. Create working revision — copy the selected master into a versioned project PSD; never edit a MASTER or historical PSD in place.
4. Pre-mount GERAL — insert all available real DJ cutouts, names, pista assignment, boxes, confirmed data and logos; build independent artist groups and maintain editable text/masks. Use the neutral replaceable background when no approved creative background exists.
5. Validate structure — check exact layer contract, font availability, dimensions/profile, slot count, missing photos/logos, names vs agenda, B2B grouping, masks, safe areas and preview render. Validation may return READY_WITH_PENDENCIES; it must not turn pending items into approval.
6. Creative proposals — only when creative intervention is requested, generate two genuinely independent proposals from the prepared GERAL. Keep the base revision intact. Without a creative request, retain the prepared standard model; do not create needless variants.
7. Manual review — show preview and editable PSD reference. Statuses: PENDENTE_SELECAO, PENDENTE_REVISAO, APROVADO. Only explicit user approval records an approval for that exact revision/proposal.
8. PSD final generation — run the recovered and validated PSD generator against the approved revision. Generate requested editable PSD outputs and matching previews; re-open each PSD and verify dimensions, editable text, groups, linked/embedded assets, masks and hashes. Do not treat flattened PNGs as PSD deliverables.
9. Motion — separate downstream job. Use approved PSD as source; retain layer separation; generate an AE script/config only when requested and validate the render. Motion is not a substitute for editable PSD.
10. Pixel/export — enqueue only after approval. The database enforces that an export job references an explicit approved decision for the exact revision. Store heavy outputs in Drive, persist only metadata/IDs/status/hash in PostgreSQL.

## Status and safety rules

- PENDENTE_SELECAO: source/logo/background/recut choice unresolved.
- PENDENTE_REVISAO: PSD mounted and validated enough for human review.
- APROVADO: explicit user approval only.
- A build, successful PSD render, standard template, or no creative intervention is never an approval.
- No publish, Pixel queue, original overwrite, Drive move, or destructive action without explicit authorization.
- Do not store PSD binaries in PostgreSQL or n8n execution payloads. Use Drive IDs and short-lived processing references.
- Keep source matrix, event archive and generated output logically separate.

## Release gate for Studio 3.1

Do not call the PSD pipeline production-ready until all are true:
- New V2-compliant master exists and has a documented layer manifest.
- Generator source is recovered, reviewed, tested and integrated.
- One sample event is mounted with real assets and editable text.
- Validation catches a missing photo/logo/font and reports it without inventing data.
- Output PSD reopens successfully and passes structural checks.
- Approval is bound to an exact revision/proposal; export is blocked without it.
- Drive writeback preserves source IDs and stores new outputs separately.
