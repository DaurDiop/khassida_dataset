# Graph Report - khassida_dataset  (2026-12-14)

## Corpus Check
- 15 files · ~12,325 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 6)

## Summary
- 160 nodes · 204 edges · 15 communities (12 shown, 3 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7095d524`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- import_karamati.py
- build_api.py
- AGENTS.md — khassida_dataset
- steps
- Agent Collab Standards — v1.0
- Correzioni segmento per segmento
- 2. Struttura file per progetto
- MANUALE — khassida_dataset
- 2026-10.md
- 2026-12.md
- Philology Log — khassida_dataset
- decisions.md
- _legacy-claude.md
- build_id_map.py

## God Nodes (most connected - your core abstractions)
1. `Correzioni segmento per segmento` - 19 edges
2. `MANUALE — khassida_dataset` - 8 edges
3. `main()` - 8 edges
4. `sync_verses()` - 8 edges
5. `build()` - 8 edges
6. `A fine sessione: aggiungi la tua entry (formato in agent-collab-standards.md §4).` - 7 edges
7. `app_parts()` - 7 edges
8. `AGENTS.md — khassida_dataset` - 7 edges
9. `build()` - 6 edges
10. `align_bayts()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `3. ⚠️ Lezioni distillate` --references--> `sync_verses()`  [INFERRED]
  AGENTS.md → scripts/import_karamati.py
- `4. ⚠️ Lezioni distillate` --references--> `sync_verses()`  [INFERRED]
  docs/journal/_legacy-agents-log.md → scripts/import_karamati.py
- `3. Import dall'app (`import_karamati.py`)` --references--> `align_bayts()`  [INFERRED]
  docs/MANUALE.md → scripts/import_karamati.py
- `3. Import dall'app (`import_karamati.py`)` --references--> `sync_verses()`  [INFERRED]
  docs/MANUALE.md → scripts/import_karamati.py
- `build()` --calls--> `base_name()`  [EXTRACTED]
  scripts/build_id_map.py → scripts/import_karamati.py

## Import Cycles
- None detected.

## Communities (15 total, 3 thin omitted)

### Community 0 - "import_karamati.py"
Cohesion: 0.18
Nodes (15): 3. Import dall'app (`import_karamati.py`), align_bayts(), app_parts(), base_name(), clean(), find_part(), head(), main() (+7 more)

### Community 1 - "build_api.py"
Cohesion: 0.22
Nodes (9): available_editions(), build(), dump(), envelope(), main(), meta(), single_edition(), tree() (+1 more)

### Community 2 - "AGENTS.md — khassida_dataset"
Cohesion: 0.14
Nodes (13): 1.0 Cosa leggere e cosa no, 1.1 File: sorgenti e generati, 1.2 Modello dei dati, 1.3 Regole intoccabili, 1. 📌 Fatti di dominio, 2.1 Git e release, 2.2 Aggiornare il dataset, 2.3 Definition of Done (+5 more)

### Community 3 - "steps"
Cohesion: 0.15
Nodes (12): jobs, validate, name, on, pull_request, push, run, uses (+4 more)

### Community 4 - "Agent Collab Standards — v1.0"
Cohesion: 0.14
Nodes (13): 1. Protocollo di lettura (inizio sessione e dopo ogni compaction), 2.1 File: sorgenti e generati, 2.2 Modello dei dati, 2.3 Regole intoccabili, 2. 📌 Fatti di dominio, 3.1 Git e release, 3.2 Aggiornare il dataset, 3.3 Definition of Done (+5 more)

### Community 5 - "Correzioni segmento per segmento"
Cohesion: 0.11
Nodes (19): #102 Mawahibu 1 (18), #103 Mawahibu 2 (9), #104 Mawahibu 3 (14), #171 Wa Kaana Haqqan 1 (11), #172 Wa Kaana Haqqan 2 (5), #173 Wa Kaana Haqqan 3 (11), #180 Walaqad Karamna 1 (9), #181 Walaqad Karamna 2 (5) (+11 more)

### Community 6 - "2. Struttura file per progetto"
Cohesion: 0.22
Nodes (7): Agent Collab Standards, Aggiornare il dataset, Edizioni, Endpoint, Khassida Dataset API, Struttura dei dati, Struttura del repository

### Community 7 - "MANUALE — khassida_dataset"
Cohesion: 0.25
Nodes (7): 0. Identità e stato, 1. File, 2. Schema dei dati, 4-bis. Tabella degli ID (`build_id_map.py`), 4. Build dell'API (`build_api.py`), 5. Release, MANUALE — khassida_dataset

### Community 8 - "2026-10.md"
Cohesion: 0.22
Nodes (8): 2026-10-27 — feat: traduzioni Karamati e API statica v1, 2026-10-28 — data: import di tutte le traduzioni Karamati (111 opere), A fine sessione: aggiungi la tua entry (formato in agent-collab-standards.md §4)., (Entry ricostruite il 2026-12-07 dalla storia git, all'adozione dello standard.), JOURNAL — khassida_dataset — 2026-10, Nuove entry SEMPRE IN CIMA (sotto questo header). Non riscrivere entry esistenti;, QUESTO FILE È STORIA APPEND-ONLY PER GLI AGENTI AI. NON CANCELLARE NULLA., se un'entry è superata, barrarla con ~~testo~~ e linkare l'entry che la supera.

### Community 9 - "2026-12.md"
Cohesion: 0.17
Nodes (11): 2026-12-07 — chore: adozione agent-collab-standards, graphify e fix Astaghfirulaha v11, 2026-12-07 — data: allineamento alle 154 opere dell'app Karamati, 2026-12-07 — fix: copertura reale delle edizioni [release:v1.0.0], 2026-12-07 — release: v1.0.1 — Astaghfirulaha Bihi v11 [release:v1.0.1], 2026-12-14 — docs: adeguamento allo standard di collaborazione v1.4, 2026-12-14 — feat: tabella degli ID comuni alle app, A fine sessione: aggiungi la tua entry (formato in agent-collab-standards.md §4)., JOURNAL — khassida_dataset — 2026-12 (+3 more)

### Community 10 - "Philology Log — khassida_dataset"
Cohesion: 0.29
Nodes (6): 2026-10-27 — prime 16 opere (PR #1, `dab3223`), 2026-10-28 — import di 111 opere (PR #2, `f0151fd`), 2026-12-07 — allineamento a 154 opere (PR #3, `fbd9caf`), 2026-12-07 — fix: regressione di Astaghfirulaha Bihi v11 (branch `chore/agent-collab-standards`), Philology Log — khassida_dataset, Segmenti aggiunti (versi completati dall'app, senza trascrizione)

### Community 14 - "build_id_map.py"
Cohesion: 0.33
Nodes (4): build(), duplicates(), main(), specs()

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `sync_verses()` connect `import_karamati.py` to `AGENTS.md — khassida_dataset`, `Agent Collab Standards — v1.0`?**
  _High betweenness centrality (0.155) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `sync_verses()` (e.g. with `3. ⚠️ Lezioni distillate` and `4. ⚠️ Lezioni distillate`) actually correct?**
  _`sync_verses()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `AGENTS.md — khassida_dataset` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `3. ⚠️ Lezioni distillate` connect `AGENTS.md — khassida_dataset` to `import_karamati.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `Agent Collab Standards — v1.0` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `4. ⚠️ Lezioni distillate` connect `Agent Collab Standards — v1.0` to `import_karamati.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `Correzioni segmento per segmento` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._