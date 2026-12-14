# Decisions Log (ADR-lite) — khassida_dataset

> Decisioni irreversibili di prodotto e di formato. NON invertire senza ordine esplicito dell'utente. Nuove voci in cima.

- **2026-12-07 — Il testo dei segmenti viene dall'arabo dei file di traduzione dell'app, la segmentazione da `traduzioni/ar/`**: l'app tiene le correzioni certificate (es. Astaghfirulaha Bihi v11 `اكْشِفِ`) solo nei file di traduzione, non in `ar/`. Usare `ar/` come testo ha reintrodotto un refuso in `v1.0.0`. Origine: journal 2026-12.
- **2026-12-07 — Tag `vX.Y.Z` immutabili, pinnati dai client**: Khassidafy su jsDelivr usa oggi il commit `f0151fda01a80cec1525a181031237c2bfcd7059` (28/10, precedente ai tag; `www/js/lyrics.js`), non `@v1.0.0` come scritto qui fino al 2026-12-14; il piano `2026-12-15-divergenze-1-3.md` della repo `touba-cloud` la porta a v1.0.1 (`d973f57`). Un tag pubblicato non si sposta né si cancella: le correzioni escono come nuova versione PATCH.
- **2026-12-07 — Un'edizione è disponibile solo se ha almeno un testo non vuoto**: `fr.translation` dichiarata su 49 khassida invece di 193. Negli endpoint a edizione singola i versi/bayt vuoti sono omessi, quindi i `number` possono avere salti (i client abbinano per `number`, non per posizione).
- **2026-12-07 — Le parti si abbinano per testo e prendono il nome dell'app**: i nomi possono cambiare (#138–140 «Nuuru Daarayni 27–29» → «Ahmadu Mughniyan 1–3», #142 → «Nuuru Daarayni 27»); `number` no. I client identificano le khassida per `number`.
- **2026-12-07 — Divisione in parti del dataset conservata**: se l'app ha un'opera in un file unico e il dataset la divide in parti (Mafatihul Bishri 1–6), restano le parti del dataset. Non fondere, per non cambiare i `number`.
- **2026-12-07 — Dati mancanti lasciati vuoti, mai inventati**: le khassida aggiunte dall'app hanno `meter: null` e niente trascrizione. `meter: "Rajas"` sulle 193 originali è un riempimento storico non verificato, lasciato com'è finché non c'è una fonte.
- **2026-10-28 — `number` stabile, nuove khassida in fondo**: mai rinumerare né riusare un numero; il validatore richiede `number == posizione`.
- **2026-10-27 — Il testo arabo dell'app ha la precedenza su quello del dataset**: è curato a mano. L'import sostituisce e registra ogni differenza (oggi in `docs/philology-log.md`).
- **2026-10-27 — Traduzioni dell'app per verso intero in un array separato `bayts`**: non si spezzano sui segmenti; ogni bayt dichiara i segmenti che copre (`verseFrom..verseTo`). Edizioni `it/en/fr.karamati` con `unit: "bayt"`.
- **2026-10-27 — API statica con la busta di alquran.cloud**: `{code, status, data}`, file generati in `v1/`, nessun server; la CI blocca i push con `v1/` non rigenerato.
