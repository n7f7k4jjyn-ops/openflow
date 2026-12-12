> **ARQUIVO HISTÓRICO — NÃO É O ESCOPO ATUAL DO NOVO CONNECT FLOW STUDIO.** Este documento (10/12/2026) registrou auditorias e propostas relacionadas a motores de PSD de festas, V02, ZIKA e matrizes históricas. Em 12/12/2026 o proprietário confirmou que **Agenda V07, SMART ARTIST LAYOUT, cadastro V02→agenda, SKY/LAND, matrizes Verdant e regras de flyers pertencem ao projeto separado Studio Local WebApp (CFSL-MESTRE-001)**, não à instalação limpa OpenFlow do NOVO Studio. Conservar o texto original apenas como evidência histórica, sem executá-lo como backlog nem importar seus bancos, dados, contratos ou workflows. [Fronteiras de escopo aprovadas](../recovery/16_SCOPE_BOUNDARIES.md).

# Forensic review — historical VERDANT_STUDIO production engine

Review date: 2026-12-10
Scope: Google Drive folder VERDANT_STUDIO / MOTION_ENGINE, historical validation notes, module source files, PSD matrix guide and Studio V2/ZIKA standards.

## Executive decision

Adopt the existing VERDANT_STUDIO production engine as the reference implementation for PSD composition, still-image generation and motion rendering in Connect Flow Studio 3.1. Do not rewrite its rendering logic from scratch. Recover, isolate, test and adapt it behind OpenFlow's interface and a new PostgreSQL control plane.

This review confirms the presence of source code and historical validation records. It does not claim that the engine has been rebuilt or executed on the newly reinstalled VPS.

## Evidence found

The Drive MOTION_ENGINE contains:
- Modular CommonJS code: studio-core, studio-pipeline, studio-assets, studio-layouts, studio-composition, studio-motion, studio-matrix, studio-portraits, studio-presentation, studio-agenda, studio-agenda-data, studio-agenda-motion, studio-preserved-motion, studio-psd-compat, studio-fonts, studio-date, studio-names and studio-overview.
- Package dependencies: @napi-rs/canvas, ag-psd and sharp.
- A Windows FFmpeg binary at MOTION_ENGINE/bin/ffmpeg.exe.
- Nine test files: composition-refine, matrix, panel-workflow, pipeline, portrait-catalog, portrait-options, presentation-controls, psd-compat and single-track, plus other listed scripts.
- Specialized Frenetika V02–V09 scripts and recovery/composition scripts.
- Logs and historical validation notes.

Historical ANALISE_E_VALIDACAO.txt records progressive suites of 20, 24, 27 and 33 passing automated tests, plus real browser/Photopea workflows, Full HD PSD/PNG export, short Feed/Stories motion, 4K generation, decoding checks, photo upload, mask/position refinement and source-hash preservation. These are historical claims in the recorded report; rerun them on the new host before treating them as current release evidence.

The pipeline source shows:
- PSD, font, FFmpeg and audio prerequisite checks.
- Dry-run validation before generation.
- Generation split into still-art and motion phases.
- Manifest/resume support.
- PSD output reopening and composite pixel comparison in the core save path.
- Motion output metadata inspection and FFmpeg decode validation.
- Output organization into ARTES_FINAIS and PSDS.

The generic motion engine validates the timeline and adapts scene order to the tracks actually present. The Frenetika V09 is a separate event-specific implementation with music timing, artist entrance choreography, flash/strobe layers, Feed/Stories render jobs and CPU fallback.

## Critical gaps before production use on the clean VPS

1. The archived package.json has a placeholder test command that always exits with "no test specified"; the real test files need an explicit test runner/script restored.
2. The engine configuration points to Windows paths and ffmpeg.exe. Replace with a Linux FFmpeg installation and POSIX-safe paths; do not copy the Windows executable into the Linux VPS.
3. The historical engine uses a local filesystem project layout and a local output folder. Refactor storage access behind an adapter that resolves Drive IDs, downloads only the selected working PSD/assets to short-lived disk, and writes generated artifacts to a new Drive output folder. Preserve original Drive IDs and never overwrite source PSDs.
4. Current PSD compatibility code explicitly rejects some adjustment/effect/vector-mask and group-mask cases. Preserve these guardrails; report unsupported structures instead of flattening or silently dropping features.
5. Historical matrix schema (SKY/LAND/GERAL, older group names and 8 fixed artist slots) differs from Studio V2's official layer contract (00_CONFIG through 12_EXPORT_HELPERS). Build a schema adapter and versioned manifests; do not rename historical layers in-place or assume every party has two tracks/eight DJs.
6. Motion rendering and PSD generation must run as asynchronous jobs, not inside HTTP requests or n8n binary payloads. Use Redis queue/workers; persist job state, Drive IDs, manifests, checksums and logs in PostgreSQL.
7. The current V09 script is Frenetika-specific and hardcodes project paths, audio file, 35-second duration, timeline and event visuals. Keep as a named preset/reference only; do not make it the default for every event.
8. Secrets and provider credentials must be external environment/secret-manager references. No secrets in source or Git.

## Recommended Studio 3.1 architecture

- OpenFlow: UI, workspace, canvas, project navigation and user interaction.
- PostgreSQL: projects, workspaces, source asset references, matrix/template versions, revisions, artist slots, proposals, approvals, export jobs, workflow runs and audit events.
- Google Drive: permanent source and output storage; keep original files untouched and preserve their IDs.
- Redis: transient job queue and progress channel.
- PSD Engine Worker: recovered studio-core + studio-pipeline + assets/layouts/composition/matrix/portrait modules.
- Motion Worker: generic studio-motion first; event-specific V09 only as an opt-in preset.
- n8n: orchestration/integration only; do not store large PSD/video binaries in executions.
- Photopea: editing surface through its existing messaging integration; save edited bytes back to the versioned working revision, never to a source master.

## Canonical production contract

1. Read agenda/event data from the designated source in read-only mode.
2. Resolve artist identities, pista, B2B participants, official logos, font and source photo IDs.
3. Create a new working revision from a versioned matrix. Do not modify source master.
4. Pre-mount the GERAL with available real photos/cutouts, names, pistas, boxes, official logos, dates and footer. Use replaceable neutral background while no approved creative background exists.
5. Validate structure, fonts, dimensions, layer compatibility, missing assets and preview. Return explicit pending statuses; never invent.
6. When creative intervention is requested, generate two genuinely independent proposals from the mounted GERAL. Otherwise keep the standard base without forced alternatives.
7. Record explicit human approval against the exact revision/proposal.
8. Generate final editable PSDs and requested PNG/video outputs. Reopen PSDs, compare composites, validate text/layers/dimensions and decode videos.
9. Only after approval enqueue Pixel/export. Persist heavy outputs in Drive, metadata/checksums in PostgreSQL.
10. Keep Motion downstream and separate from PSD approval; motion scripts/configs are generated only when requested.

## Immediate recovery order

P0 — Recover the complete original MOTION_ENGINE folder and its dependency lockfile, tests, configs, assets and required project fixtures from Drive/backup. Do not use the tiny 174-byte GERAR_STUDIO.cjs launcher as the engine source.

P1 — Port runtime to Linux: Node version, npm ci, install FFmpeg, configure fonts, normalize paths, isolate environment configuration.

P2 — Restore automated tests and run unit suites. Reproduce one historical known-good Frenetika case and one single-track matrix case; compare output dimensions, PSD reopen/composite, audio, video decode and hashes.

P3 — Add Drive storage adapter and PostgreSQL job state. Do not move/copy the entire archive; fetch only referenced files needed for each job.

P4 — Add V2/ZIKA layer-schema adapter, preserving historical schemas and event-specific structures.

P5 — Integrate OpenFlow UI with real job APIs and progress; retain explicit manual approval gate.

## Release criteria

Do not call the engine production-ready until:
- Linux build and dependency installation pass.
- Automated tests execute and pass (not placeholder npm test).
- Known-good PSD case is regenerated and reopens with editable layers.
- Single-track and dual-track cases both pass.
- Missing photos, logos, fonts and unsupported masks are surfaced as blockers/pending states.
- Photopea save/reopen preserves the selected working revision.
- Motion outputs pass FFmpeg decode and audio validation.
- Drive outputs are versioned, source IDs preserved, and no original overwritten.
- Export job cannot be queued without approval for the exact revision.
