#!/usr/bin/env python3
"""Importa le traduzioni it/en/fr dell'app Karamati Khatou Yadi nel dataset.

Uso:
    python3 scripts/import_karamati.py /percorso/karamati-khatou-yadi

Importa tutte le khassida pubblicate nell'app (quelle con traduzione in
`traduzioni/it/`). I file ausiliari `-tarjuman`, `-khatima` e `-sections`
(prologo, prosa finale, titoli di sezione) non sono khassida e vengono
ignorati. Le khassida del dataset che non sono nell'app restano invariate.

Il testo arabo dell'app (`traduzioni/ar/<id>[_N]-ar.txt`, un segmento per
riga) è curato a mano e fa da riferimento:
  - ogni parte dell'app viene abbinata alla khassida del dataset con lo stesso
    testo iniziale (non per nome: il dataset può avere nomi superati, es. le
    vecchie "Nuuru Daarayni 27-29" che sono "Ahmadu Mughniyan 1-3");
  - la khassida abbinata prende il nome dell'app e i suoi segmenti: i segmenti
    già presenti conservano trascrizione e traduzioni, quelli nuovi restano
    senza; le correzioni del testo vengono segnalate;
  - le parti senza corrispondenza diventano nuove khassida in fondo al dataset.

Nell'app ogni traduzione copre un verso intero (bayt), mentre nel dataset
ogni elemento di `verses` è un segmento (emistichio). Le traduzioni vengono
salvate nell'array `bayts` di ogni khassida; ogni bayt indica quali `verses`
copre (`verseFrom`..`verseTo`). Le khassida divise in più parti (es. "Jazbu
1".."Jazbu 4") vengono allineate in sequenza; `appNumber` conserva la
numerazione continua dell'app. Se il testo di un bayt non corrisponde ai
segmenti lo script si ferma (probabile disallineamento).
"""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "khassida-full.json"
LANGS = ("it", "en", "fr")
EDITION = "{}.karamati"
AUX = re.compile(r"-(tarjuman|khatima|sections)$")
MIN_SIMILARITY = 0.85


def norm(s):
    s = re.sub(r"[ً-ٰٟۖ-ۭ]", "", s)
    s = re.sub(r"[^ء-ي]", "", s)
    return s.replace("ى", "ي").replace("ٱ", "ا")


def slug(name):
    return name.lower().replace(" ", "_")


def base_name(name):
    return re.sub(r"_\d+$", "", slug(name))


def title(stem):
    return " ".join(w.capitalize() for w in stem.split("_"))


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def read_translation(path):
    rows = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        n, ar, tr = (p.strip() for p in line.split(" | ", 2))
        rows[int(n)] = (ar, tr)
    return rows


def clean(s):
    return " ".join(s.split())


def app_parts(app_dir, app_id, tr_it):
    """[(nome parte, [segmenti arabi])] nell'ordine dell'app.

    I file `traduzioni/ar/` danno la divisione in parti e segmenti; il testo
    viene dall'arabo dei file di traduzione, dove l'app tiene le correzioni
    certificate che il file `ar/` non ha (es. Astaghfirulaha Bihi v11
    `اطْشِفِ` -> `اكْشِفِ`). Se le due segmentazioni non coincidono (Jazbu,
    Mawahibu) resta il testo di `ar/`.
    """
    tr_segs = [clean(s) for n in sorted(tr_it) for s in re.split(r"[۞•]", tr_it[n][0]) if norm(s)]
    files = [f for f in (app_dir / "traduzioni/ar").glob(f"{app_id}*-ar.txt")
             if re.fullmatch(re.escape(app_id) + r"(_\d+)?-ar\.txt", f.name)]
    files.sort(key=lambda f: int(m.group(1)) if (m := re.search(r"_(\d+)-ar\.txt$", f.name)) else 0)
    if not files:  # nessun file arabo: i segmenti si ricavano dalla traduzione
        return [(title(app_id), tr_segs)]
    parts = [(title(f.name[: -len("-ar.txt")]),
              [clean(l) for l in f.read_text(encoding="utf-8-sig").splitlines() if norm(l)])
             for f in files]
    if sum(len(segs) for _, segs in parts) == len(tr_segs):
        it = iter(tr_segs)
        parts = [(name, [next(it) for _ in segs]) for name, segs in parts]
    return parts


def split_like_dataset(khassidas, app_id, parts):
    """Un'opera intera nell'app ma divisa in parti nel dataset (es. Mafatihul Bishri 1-6)
    resta divisa: i segmenti dell'app si ripartiscono come nel dataset."""
    ds = [k for k in khassidas if re.fullmatch(re.escape(app_id) + r"_\d+", slug(k["name"]))]
    if len(parts) != 1 or len(ds) < 2:
        return parts
    ds.sort(key=lambda k: int(slug(k["name"]).rsplit("_", 1)[1]))
    segs, out, pos = parts[0][1], [], 0
    for i, k in enumerate(ds):
        end = len(segs) if i == len(ds) - 1 else pos + len(k["verses"])
        out.append((k["name"], segs[pos:end]))
        pos = end
    return out


def head(segs, n=4):
    return "".join(norm(s) for s in segs[:n])


def find_part(khassidas, name, segs, claimed):
    """Khassida del dataset con lo stesso inizio (a parità, quella con lo stesso nome)."""
    target = head(segs)
    best, best_score = None, MIN_SIMILARITY
    for k in khassidas:
        if id(k) in claimed or not k["verses"]:
            continue
        score = similarity(target, head([v["text"] for v in k["verses"]])) + (0.01 if k["name"] == name else 0)
        if score >= best_score:
            best, best_score = k, score
    return best


def sync_verses(k, segs, log):
    """Sostituisce i segmenti di `k` con quelli dell'app, conservando i dati dei segmenti abbinati."""
    old = k["verses"]
    a, b = [norm(v["text"]) for v in old], [norm(s) for s in segs]
    new = []
    added = removed = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            pairs = list(zip(range(i1, i2), range(j1, j2)))
        else:
            pairs = [(None, j) for j in range(j1, j2)]
            removed += i2 - i1
        for i, j in pairs:
            if i is None:
                added += 1
                new.append({"text": segs[j], "transcription": "", "translations": {}})
                continue
            v = dict(old[i])
            if a[i] != b[j]:
                log.append(f"{k['name']} verso {i + 1}: «{v['text']}» -> «{segs[j]}»")
            v["text"] = segs[j]
            new.append(v)
    k["verses"] = [{"number": n, **{key: val for key, val in v.items() if key != "number"}}
                   for n, v in enumerate(new, 1)]
    if added or removed:
        log.append(f"{k['name']}: {added} segmenti aggiunti, {removed} rimossi (da {len(old)} a {len(new)})")


def align_bayts(app_id, parts, tr):
    segments = [(k, v) for k in parts for v in k["verses"]]
    pos = 0
    for n in sorted(tr["it"]):
        ar = tr["it"][n][0]
        target = norm(ar)
        # si consumano segmenti finché il testo normalizzato non copre il verso
        end, acc = pos, ""
        while end < len(segments) and len(acc) < len(target):
            acc += norm(segments[end][1]["text"])
            end += 1
        chunk = segments[pos:end]
        if not chunk:
            sys.exit(f"{app_id} v{n}: il dataset ha meno segmenti dell'app")
        part = chunk[0][0]
        if any(k is not part for k, _ in chunk):
            sys.exit(f"{app_id} v{n}: il verso attraversa due parti del dataset")
        sim = similarity(target, acc)
        if sim < MIN_SIMILARITY:
            sys.exit(f"{app_id} v{n}: testo non allineato ({sim:.2f})\n  app: {ar}\n  dataset: {' / '.join(v['text'] for _, v in chunk)}")
        bayt = {
            "number": len(part["bayts"]) + 1,
            "verseFrom": chunk[0][1]["number"],
            "verseTo": chunk[-1][1]["number"],
            "text": " ۞ ".join(v["text"] for _, v in chunk),
            "translations": {EDITION.format(l): tr[l][n][1] for l in LANGS if n in tr[l]},
        }
        if len(parts) > 1:
            bayt["appNumber"] = n
        part["bayts"].append(bayt)
        pos = end
    if pos != len(segments):
        sys.exit(f"{app_id}: {len(segments) - pos} segmenti del dataset non coperti dall'app")


def main(app_dir):
    app_dir = Path(app_dir)
    full = json.loads(FULL.read_text(encoding="utf-8"))
    khassidas = full["data"]["khassidas"]

    ids = sorted(p.name[: -len("-it.txt")] for p in (app_dir / "traduzioni/it").glob("*-it.txt"))
    ids = [i for i in ids if not AUX.search(i)]
    claimed, log, created = set(), [], []
    for app_id in ids:
        tr = {l: read_translation(app_dir / f"traduzioni/{l}/{app_id}-{l}.txt") for l in LANGS}
        parts = []
        for name, segs in split_like_dataset(khassidas, app_id, app_parts(app_dir, app_id, tr["it"])):
            k = find_part(khassidas, name, segs, claimed)
            if k is None:
                k = {"number": len(khassidas) + 1, "name": name, "transliterationName": name,
                     "meter": None, "verses": []}
                khassidas.append(k)
                created.append(name)
            elif k["name"] != name:
                log.append(f"#{k['number']} rinominata: «{k['name']}» -> «{name}»")
                k["name"] = k["transliterationName"] = name
            claimed.add(id(k))
            sync_verses(k, segs, log)
            k["bayts"] = []
            parts.append(k)
        align_bayts(app_id, parts, tr)
        print(f"{app_id}: {len(tr['it'])} versi -> {', '.join(k['name'] for k in parts)}")

    for k in khassidas:
        if k.get("bayts") and id(k) not in claimed:
            log.append(f"#{k['number']} {k['name']}: non più nell'app, bayt rimossi")
            del k["bayts"]

    FULL.write_text(json.dumps(full, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n{len(ids)} khassida dell'app, {len(created)} nuove nel dataset: {', '.join(created) or '-'}")
    for line in log:
        print(" ", line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
