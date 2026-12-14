# CLAUDE.md
@AGENTS.md

> Manuale operativo (import, build, release): [`docs/MANUALE.md`](docs/MANUALE.md) — **non caricato in automatico**, leggilo a sezioni (`grep -n '^## ' docs/MANUALE.md`).

<!-- Sotto questa riga SOLO regole specifiche di Claude Code (hooks, subagent, slash command).
     Tutto il resto vive in AGENTS.md. Budget: 30 righe. -->
- Al bootstrap e dopo ogni compaction: AGENTS.md (importato sopra) + ultime 2 entry in cima al journal del mese corrente.
- Subagent: solo ricerca e verifica; non scrivono direttamente su `khassida-full.json`, journal o piani, riportano all'orchestratore.
