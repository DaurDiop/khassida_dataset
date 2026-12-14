# MANUALE — khassida_dataset

> Manuale operativo per agenti e manutentori. **Non caricato in automatico**: leggilo a sezioni (`grep -n '^## ' docs/MANUALE.md`).
> Le regole vincolanti sono in `AGENTS.md`; qui c'è il *come*. La documentazione per chi consuma l'API è nel `README.md`.

## 0. Identità e stato

- Dataset dei Khassida di Serigne Touba come API JSON statica: ogni endpoint è un file già generato in `v1/`, servito da jsDelivr (`https://cdn.jsdelivr.net/gh/DaurDiop/khassida_dataset@<tag>/v1`).
- Stato al 2026-12-07 (`v1.0.0`): **247 khassida** (193 originali + 54 dall'app), 17.143 segmenti, 8.417 bayt, 154 opere dell'app Karamati Khatou Yadi.
- Client noti: **Khassidafy** (pinna `@v1.0.0`).

## 1. File

| File | Tipo | Contenuto |
|---|---|---|
| `khassida-full.json` | sorgente | `{code, status, data: {khassidas: [...]}}`: ogni khassida ha `number`, `name`, `transliterationName`, `meter`, `verses`, `bayts` |
| `editions.json` | sorgente | elenco edizioni (`identifier`, `language`, `unit`: `verse`/`bayt`, `source`) |
| `scripts/import_karamati.py` | codice | importa testo arabo e traduzioni dall'app |
| `scripts/build_api.py` | codice | valida il dataset e genera `khassidas_meta.json` + `v1/` |
| `khassidas_meta.json`, `v1/` | generati | mai a mano |
| `.github/workflows/validate.yml` | CI | `build_api.py --check` a ogni push e PR |

## 2. Schema dei dati

- `verses[]`: `{number, text, transcription, translations: {fr?, en?}}`, un elemento per **segmento** (emistichio). Le traduzioni per segmento (`fr.translation`, `en.translation`) vengono dal dataset originale e sono molto parziali.
- `bayts[]`: `{number, verseFrom, verseTo, text, translations: {"it.karamati", "en.karamati", "fr.karamati"}, appNumber?}`, un elemento per **verso intero**. `text` = segmenti uniti da ` ۞ `. I bayt coprono tutti i segmenti, in ordine e senza buchi (il validatore lo controlla).
- `appNumber`: solo nelle opere divise in più khassida; è il numero del verso nell'opera intera dell'app.
- Campi vuoti: `transcription: ""`, `translations.fr: ""`, `meter: null`. Mai inventare valori.

## 3. Import dall'app (`import_karamati.py`)

Uso: `python3 scripts/import_karamati.py ../karamati-khatou-yadi` (repo dell'app clonato accanto).

Cosa legge dall'app (`traduzioni/`):
- `it|en|fr/<id>-<lang>.txt`: righe `numero | arabo del verso | traduzione`. Le opere sono quelle con file `it`; `-tarjuman`, `-khatima`, `-sections` sono ignorati.
- `ar/<id>[_N]-ar.txt`: un segmento per riga, una parte per file. Dà la **divisione in parti e segmenti**.
- Il **testo** dei segmenti viene dall'arabo dei file di traduzione (lì l'app tiene le correzioni certificate); se la segmentazione non coincide con `ar/` (Jazbu, Mawahibu) resta il testo di `ar/`. Spazi multipli ridotti a uno.

Passi per ogni opera:
1. Parti dell'app → khassida del dataset **per testo** (somiglianza ≥ 0,85 sui primi 4 segmenti normalizzati, a parità vince lo stesso nome). Se l'app ha un file unico ma il dataset più parti (Mafatihul Bishri 1–6), i segmenti si ripartiscono come nel dataset.
2. Nessuna corrispondenza → nuova khassida in fondo (`number = max+1`, `meter: null`, niente trascrizione).
3. Corrispondenza con nome diverso → rinomina (log «rinominata»).
4. `sync_verses`: i segmenti diventano quelli dell'app; quelli abbinati (difflib sul testo normalizzato) conservano `transcription` e `translations`. Log: correzioni di testo, segmenti aggiunti/rimossi.
5. `align_bayts`: consuma segmenti finché il testo normalizzato copre il verso dell'app; si ferma se la somiglianza è < 0,85 o se un verso attraversa due parti.
6. Khassida che avevano bayt ma non sono più nell'app: bayt rimossi (log).

Dopo l'import: leggi tutto il log, registra le correzioni in `docs/philology-log.md`, rilancia l'import per verificare l'idempotenza.

## 4. Build dell'API (`build_api.py`)

- `python3 scripts/build_api.py`: valida (numerazione khassida/versi/bayt, testo arabo presente, edizioni note, bayt contigui e completi) e rigenera tutto `v1/` da zero.
- `--check`: genera in una cartella temporanea e confronta con i file committati. È il controllo della CI.
- `editions` di una khassida = edizioni con almeno un testo non vuoto. Endpoint a edizione singola: omessi i versi/bayt vuoti.

Endpoint: `v1/editions.json`, `v1/khassidas.json`, `v1/khassida/{n}.json`, `v1/khassida/{n}/{edizione}.json`.

## 4-bis. Tabella degli ID (`build_id_map.py`)
Collega l'ID canonico di un'opera (base del nome file di Karamati) alla chiave, al `no` e ai `number` del dataset. Legge soltanto; il risultato sta in `touba-cloud/contracts/khassida-id-map.json`.
```bash
python3 scripts/build_id_map.py ../karamati-khatou-yadi ../touba-cloud/contracts/khassida-id-map.json           # rigenera
python3 scripts/build_id_map.py ../karamati-khatou-yadi ../touba-cloud/contracts/khassida-id-map.json --check   # verifica
```
Da rilanciare quando si aggiungono khassida o cambiano `SPECS` e `catalog-numbers.json` dell'app.

## 5. Release

1. PR verso `main` con CI verde, squash merge (solo su richiesta dell'utente).
2. `git tag -a vX.Y.Z -m "<sintesi>" <commit di main>` e `git push origin vX.Y.Z`.
3. Verifica jsDelivr: `curl -s https://cdn.jsdelivr.net/gh/DaurDiop/khassida_dataset@vX.Y.Z/v1/khassidas.json` deve restituire il numero atteso di khassida.
4. Entry di journal con `[release:vX.Y.Z]` nel titolo.

SemVer: MAJOR = schema o percorsi incompatibili (nuovo `v2/`); MINOR = khassida, edizioni o campi aggiunti, rinomine; PATCH = correzioni di testo o traduzioni. Un tag pubblicato non si sposta.
