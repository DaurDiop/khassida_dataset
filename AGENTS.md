# AGENTS.md — khassida_dataset

> **Identità**: dataset strutturato dei Khassida di Serigne Touba, pubblicato come **API JSON statica** (stile alquran.cloud) servita da jsDelivr: `https://cdn.jsdelivr.net/gh/DaurDiop/khassida_dataset@<tag>/v1`. Nessun server.
> **Branch**: `main` (solo via PR, squash merge). **Release**: tag `vX.Y.Z` su `main`, pinnati dai client (es. Khassidafy usa `@v1.0.0`).
> **Standard di collaborazione**: [`docs/agent-collab-standards.md`](docs/agent-collab-standards.md) (v1.0).

---

## 1. Protocollo di lettura (inizio sessione e dopo ogni compaction)

1. Leggi questo file per intero.
2. Leggi le **ultime 2 entry** in cima a `docs/journal/<mese-corrente>.md` (a inizio mese anche l'ultima del mese precedente).
3. Se riprendi un task: leggi il suo piano in `docs/plans/`.
4. Per domande sul codice (`scripts/`): leggi `graphify-out/GRAPH_REPORT.md` e usa `graphify query` prima di grep o di aprire file (§6).
5. Solo on-demand: `docs/MANUALE.md` (il *come*: import, build, release — leggilo a sezioni), `docs/decisions.md`, `docs/philology-log.md`, journal vecchi, `docs/postmortems/`, `README.md` (per umani e per chi consuma l'API).
6. **Mai leggere per intero** `khassida-full.json` (11 MB) né i file in `v1/` (1.600+ JSON generati): interrogali con `python3`/`jq` o con range di righe.

---

## 2. 📌 Fatti di dominio

### 2.1 File: sorgenti e generati
- **Sorgenti** (si editano): `khassida-full.json` (tutte le khassida con `verses` e `bayts`), `editions.json`, `scripts/`.
- **Generati** (mai a mano): `khassidas_meta.json` e tutto `v1/`, prodotti da `python3 scripts/build_api.py`.
- Sorgente esterna delle traduzioni: repo dell'app **Karamati Khatou Yadi**, clonato accanto a questo (`../karamati-khatou-yadi`), cartella `traduzioni/{ar,it,en,fr}/`.

### 2.2 Modello dei dati
- `verses` = **segmenti** (emistichi). `bayts` = **versi interi** tradotti dall'app; ogni bayt copre i segmenti `verseFrom..verseTo` (di solito 2; 4 nelle quartine di Tawbatun Nasuuh, Ajabani Rabbus Sama, Fuzti; 5 nel Takhmiisi; 1 in un verso di Ashaabul Jannati).
- Le traduzioni dell'app vanno **solo** nei `bayts` (edizioni `it/en/fr.karamati`, unità `bayt`), mai forzate sui segmenti.
- Opere divise in parti (es. `Jazbu 1..4`) = khassida separate; nei loro bayt `appNumber` è la numerazione continua dell'app. Il nome della parte è `<Nome Opera> <N>`; l'opera si ricava togliendo il numero finale.
- Ogni risposta usa la busta `{ "code": 200, "status": "OK", "data": … }`.

### 2.3 Regole intoccabili
- **`number` è un identificatore stabile**: mai rinumerare né riusare. Le khassida nuove si aggiungono in fondo (`max+1`); il validatore esige `number == posizione`.
- **Il testo arabo dell'app ha la precedenza** su quello del dataset: l'import lo sostituisce e segnala ogni correzione, che va registrata in `docs/philology-log.md`. Testo = arabo dei file di traduzione (`traduzioni/{it,en,fr}/`), segmentazione = `traduzioni/ar/` (`docs/decisions.md`).
- **I nomi seguono l'app** (derivati dall'id del file: `nuuru_daarayni_27` → `Nuuru Daarayni 27`) e possono cambiare; i client devono usare `number`.
- **Mai inventare dati mancanti**: trascrizione assente = `""`, metro sconosciuto = `null`. `meter: "Rajas"` sulle 193 khassida originali è un valore di riempimento storico, non un dato verificato.
- **Un'edizione è "disponibile" solo se ha almeno un testo non vuoto**; negli endpoint a edizione singola i versi/bayt vuoti sono omessi (i `number` possono avere salti).
- Compatibilità dell'API: il percorso `v1/` e lo schema dei campi esistenti non si rompono. Una modifica incompatibile = nuovo `v2/` + major release, deciso dall'utente.

---

## 3. Workflow

### 3.1 Git e release
- Branch `tipo/slug` da `main` (`feat/`, `fix/`, `data/`, `chore/`, `docs/`), PR verso `main`, **squash merge** dopo CI verde. Commit e messaggi in italiano.
- Commit, push, merge e tag **solo su richiesta dell'utente**.
- Release: tag annotato `vX.Y.Z` sul commit di `main`. **MAJOR** = schema/percorsi incompatibili; **MINOR** = khassida/edizioni/campi aggiunti o rinomine; **PATCH** = correzioni di testo/traduzioni. Un tag pubblicato non si sposta né si cancella (i client lo pinnano e jsDelivr lo mette in cache).
- La prima entry di journal di una release porta `[release:vX.Y.Z]` nel titolo.

### 3.2 Aggiornare il dataset
```bash
python3 scripts/import_karamati.py ../karamati-khatou-yadi   # solo se cambiano le traduzioni dell'app
python3 scripts/build_api.py                                   # valida e rigenera khassidas_meta.json + v1/
```

### 3.3 Definition of Done
1. `python3 scripts/build_api.py --check` → `OK` (è anche la CI, `.github/workflows/validate.yml`).
2. Se hai eseguito l'import: rieseguilo e verifica che `khassida-full.json` non cambi (idempotenza); leggi **tutto** il log (correzioni, rinomine, segmenti aggiunti) e riporta correzioni e aggiunte in `docs/philology-log.md`.
3. Se cambiano khassida, edizioni o copertura: aggiorna conteggi e tabella edizioni nel `README.md`.
4. Se hai toccato file di codice o la documentazione del repo: `graphify update .` e committa `graphify-out/` **nello stesso commit** (§6).
5. Entry nel journal (§5) e, se serve, regola qui o decisione in `docs/decisions.md`.

---

## 4. ⚠️ Lezioni distillate

- **Abbinare le parti per testo, non per nome**: l'app rinomina e ristruttura le opere (es. `Ahmadu Mughniyan` separata da `Nuuru Daarayni`: le vecchie #138–140 «Nuuru Daarayni 27–29» erano lei). `import_karamati.py` confronta i primi segmenti arabi normalizzati; non tornare al match per nome. Contesto: `docs/journal/2026-12.md`.
- **`traduzioni/ar/` dell'app non è il testo finale**: le correzioni certificate (es. Astaghfirulaha Bihi v11 `اكْشِفِ`) sono solo nei file di traduzione. Usare `ar/` come testo ha reintrodotto un refuso nel tag `v1.0.0`. Prima di fidarti di un conteggio di correzioni, confrontalo con un import completo: quello della PR #3 era 352, non ~130. Contesto: `docs/journal/2026-12.md`.
- **I file `-tarjuman`, `-khatima`, `-sections` dell'app non sono khassida** (prologo, prosa finale, titoli di sezione): l'import li ignora.
- **Un'opera intera nell'app può essere divisa in parti nel dataset** (Mafatihul Bishri: 1 file nell'app, 6 parti qui): l'import la ripartisce come il dataset. Se un'opera "perde" i bayt dopo un import, controlla questo caso.
- **Una chiave presente non significa un testo presente**: le 193 khassida originali hanno `translations.fr = ""` su ~10.000 segmenti. Ogni conteggio di copertura va fatto su testi non vuoti (`.strip()`).
- **Verificare le parti dopo l'import**: confronta numero di segmenti per khassida prima/dopo e che nessuna trascrizione esistente sia andata persa; `sync_verses` conserva i dati solo dei segmenti che riesce ad abbinare.

---

## 5. Protocollo di scrittura (fine sessione)

- Entry **in cima** a `docs/journal/<YYYY-MM>.md`, max ~15 righe, formato `docs/agent-collab-standards.md` §4.1, firmata con tool + modello. Il *cosa* è in git: nel journal va il *perché*, cosa resta **Aperto** e cosa **non** è stato verificato.
- Regola valida per sempre → qui (§2–4, 1–5 righe, con link). Decisione irreversibile → `docs/decisions.md`. Promemoria temporali → campo **Aperto** del journal, mai qui.
- Budget: questo file ≤ 300 righe; `CLAUDE.md` ≤ 30 righe. Mai duplicare regole tra i due.
- Un agente per branch alla volta; lavoro a metà di un altro agente → annotalo nell'Handoff log del piano, non riscriverlo in silenzio.

---

## 6. graphify

Il grafo del codice vive in `graphify-out/`: si versionano `graph.json` e `GRAPH_REPORT.md` (il resto è in `.gitignore`). I dati (`khassida-full.json`, `khassidas_meta.json`, `editions.json`, `v1/`) sono esclusi in `.graphifyignore` e non devono mai entrarci.
- **Prima** di rispondere a domande su architettura/codice: `graphify-out/GRAPH_REPORT.md`, poi `graphify query "<domanda>"`, `graphify explain "<nodo>"`, `graphify path "A" "B"` invece di grep/lettura estesa.
- **Dopo ogni modifica** a `scripts/` o ai file di testo del repo: `graphify update .` (AST, gratis, nessun LLM né chiave API) e committa `graphify-out/` insieme alla modifica. Se `GRAPH_REPORT.md` dice "Built from commit" diverso da `git rev-parse HEAD` e ci sono modifiche al codice nel mezzo, il grafo è vecchio: aggiornalo prima di usarlo.
- Rete di sicurezza: gli hook git (`post-commit`, `post-checkout`, `post-merge`, `post-rewrite`) rigenerano il grafo da soli. Sono **locali** (`.git/hooks/`, non versionati): su ogni nuovo clone o macchina esegui `graphify hook install` (verifica con `graphify hook status`). Il merge driver per `graph.json` è dichiarato in `.gitattributes`.
- Non usare `graphify claude install` / `codex install`: scrivono una seconda sezione graphify in `CLAUDE.md`/`AGENTS.md` (regole duplicate, vietato dallo standard).
