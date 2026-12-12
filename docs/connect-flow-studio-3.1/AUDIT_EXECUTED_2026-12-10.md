> **ARQUIVO HISTÓRICO — NÃO É O ESCOPO ATUAL DO NOVO CONNECT FLOW STUDIO.** Este documento (10/12/2026) registrou auditorias e propostas relacionadas a motores de PSD de festas, V02, ZIKA e matrizes históricas. Em 12/12/2026 o proprietário confirmou que **Agenda V07, SMART ARTIST LAYOUT, cadastro V02→agenda, SKY/LAND, matrizes Verdant e regras de flyers pertencem ao projeto separado Studio Local WebApp (CFSL-MESTRE-001)**, não à instalação limpa OpenFlow do NOVO Studio. Conservar o texto original apenas como evidência histórica, sem executá-lo como backlog nem importar seus bancos, dados, contratos ou workflows. [Fronteiras de escopo aprovadas](../recovery/16_SCOPE_BOUNDARIES.md).

# Connect Flow Studio 3.1 — Executed audit findings
Date: 2026-12-10
Scope: recovered VERDANT_STUDIO engine source, panel worker/routes/production, existing test files, PSD pipeline and Skyland matrix reference.

## User acceptance contract
- Preview renders GERAL proof only, never creates final PSD outputs or multiplies output folders.
- Editing/updating a working PSD replaces the same versioned working file atomically, not another PSD per preview.
- Official Skyland organization is the structural reference for matrix and output folder hierarchy.
- Gerar tudo remains an explicit user-selected action with formats/categories/materials; never an implicit side effect of preview.
- One canonical editable matrix/master per project revision; outputs are derived artifacts only after explicit selection and approval.
- Original Drive IDs and source matrices remain immutable.

## Tests actually performed
1. Downloaded and inspected CommonJS sources: studio-core, studio-pipeline, studio-layouts, studio-composition, studio-motion, studio-psd-compat, plus panel routes, worker, production, server, photo-catalog, refine and organize.
2. Ran Node 22 syntax checks on 17 recovered module/script/test files. All syntax checks passed.
3. Executed npm test: failed immediately because package.json defines placeholder command echo Error: no test specified && exit 1.
4. Executed node --test tests/*.test.cjs: 10 suites discovered, all 10 failed at module load because @napi-rs/canvas was not installed. npm ci timed out. This is a dependency/environment blocker, not a test assertion failure.
5. Historical report records 33 passing tests, but those results were not reproduced in this run.

## Confirmed code findings
### A. Preview/generation coupling in CLI
- studio-pipeline.cjs accepts --preview, but this flag is passed to motion renderer as reduced video resolution. It does not mean preview only.
- For still-art jobs, pipeline calls makeLayouts(...).generate(...).
- studio-layouts.cjs loops every selected job and calls saveDoc() to write PSDS/<name>.psd and ARTES_FINAIS/<name>.png, then creates _PREVIA_ARTES.jpg.
- Therefore CLI --preview still creates PSD+PNG outputs. This directly violates preview-only if users interpret --preview as preview.
### B. Panel preview/proof distinction
- Worker action preview renders a GERAL thumbnail to .painel/previa.png and returns before generation.
- Production action proof writes a working draft PSD to .painel/<source-basename> and a PNG trabalho.png, then creates selected proof PNGs under .painel/previews/PECA_<index>.png and LAMINA_SELECIONADOS.jpg. It does not call final saveDoc for each selected material while proof=true.
- Repeated proof calls reuse the same draft PSD path and overwrite it; preview pieces are cleaned by filename pattern before re-render. Safer than final generation, but still creates a PSD during proof, violating strict PNG-only preview.
### C. Output organization
- production.outputFor(file) derives final output directory from source PSD basename.
- Final generation creates PSDS and ARTES_FINAIS but no Skyland-style nested category structure in inspected production.cjs.
- studio-layouts.cjs has category labels 01_CAPA_E_CONTRACAPA, 02_FEED_GERAL, 03_FEED_INDIVIDUAIS, 04_STORIES_GERAIS, 05_STORIES_INDIVIDUAIS, 06_FACEBOOK and 07_E_HOJE, but actual PSD/PNG outputs are written to two flat top-level folders.
### D. Master matrix handling
- CLI resolves PSD from cfg.psd or --psd; it does not enforce a separately versioned universal Studio V2 master.
- cfg.outputPrefix derives from PSD filename. Output identity depends on source filename rather than stable project/revision ID.
- Panel production.cjs uses cfg.psd and outputFor(file), again binding output folder to source basename.
- This is not a safe master/revision contract. Implement stable project ID + revision ID, and store master Drive file ID separately from working PSD ID.
### E. Skyland reference
- Drive archive contains 20260912_Skyland Sáb_Matriz.psd (894,237,377 bytes) inside Arquivos Matriz; user identified its organization as desired model.
- A compressed 7z artifact was materialized, but no 7z extractor is installed in audit runtime, so its internal folder tree and PSD layer structure have not yet been inspected. Do not claim the Skyland hierarchy is fully reverse-engineered.

## Required corrective design
1. Separate PREVIEW_GERAL (one PNG/JPG proof; zero PSD writes, zero final outputs), PREVIEW_SELECTION (selected low-resolution proof PNGs + one contact sheet; zero PSD writes), and GENERATE_SELECTED / GENERATE_ALL (only selected artifacts).
2. --preview must be preview-only. Low-resolution motion preview must use a distinct flag such as --motion-preview.
3. Remove saveDoc(draft,...) from proof path. Read PSD in memory and render proof images; no temporary PSD necessary.
4. Introduce immutable master template identity (template_id + version + Drive file ID) and working revision identity (project_id + revision_id). Preview updates overwrite one fixed preview image per revision atomically; never append PSDs.
5. Create outputs under stable project/revision folder using Skyland hierarchy, after hierarchy is inspected. Repeated generation updates same artifact paths for same selection/version, with manifest and hash. Preserve older approved revisions.
6. Regression test: run preview twice; assert zero PSD files created, same preview path, no growth in output file count, source PSD hash unchanged.
7. Test selection generation, generate-all, repeated update/overwrite semantics, one-track and two-track layouts, output hierarchy, editable PSD reopen, and motion decode.
8. Fix package.json test script to node --test tests/*.test.cjs, restore dependencies from package-lock and include all panel modules required by tests.

## Release blockers
- Full runtime tests blocked until npm dependencies can be installed.
- Skyland archive contents not yet inspected.
- Actual Photopea browser roundtrip and 4K PSD/video generation not re-executed.
- No VPS deployment or production file changed by this audit.