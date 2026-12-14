#!/usr/bin/env python3
"""Tabella degli ID delle Khassida: ID canonico (base del nome file di Karamati), chiave, `no` e `number[]`.

Uso: python3 scripts/build_id_map.py ../karamati-khatou-yadi ../touba-cloud/contracts/khassida-id-map.json [--check]

Legge soltanto i repo e scrive il JSON indicato. Con --check non scrive: fallisce se il file non è aggiornato.
`number` è ordinato come l'opera intera (per `appNumber`), non per valore.
"""
import ast
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from import_karamati import FULL, base_name  # noqa: E402


def specs(app_dir):
    """SPECS di scripts/build-data.py, letto come dato: il file non viene eseguito."""
    tree = ast.parse((app_dir / "scripts/build-data.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SPECS":
            return [(e.elts[0].value, e.elts[1].value) for e in node.value.elts]
    raise SystemExit("SPECS non trovato in build-data.py")


def duplicates(values):
    seen = set()
    return sorted({v for v in values if v in seen or seen.add(v)})


def build(app_dir):
    nos = json.loads((app_dir / "scripts/catalog-numbers.json").read_text(encoding="utf-8"))
    khassidas = json.loads(FULL.read_text(encoding="utf-8"))["data"]["khassidas"]
    parts = {}
    for k in khassidas:
        parts.setdefault(base_name(k["name"]), []).append(k)

    works, errors = [], []
    for key, fname in specs(app_dir):
        wid = fname.removesuffix("-it.txt")
        numbers = [(b.get("appNumber", b["number"]), k["number"]) for k in parts.get(wid, []) for b in k["bayts"]]
        numbers.sort()
        if not numbers:
            errors.append(f"{wid}: nessuna khassida nel dataset")
        if [n for n, _ in numbers] != list(range(1, len(numbers) + 1)):
            errors.append(f"{wid}: numerazione dei bayt non continua tra le parti")
        if key not in nos:
            errors.append(f"{wid}: la chiave {key} non ha un `no`")
        works.append({"id": wid, "karamati_key": key, "karamati_no": nos.get(key),
                      "dataset_numbers": list(dict.fromkeys(num for _, num in numbers))})
    works.sort(key=lambda w: w["id"])

    for field in ("id", "karamati_key", "karamati_no"):
        if dup := duplicates(w[field] for w in works):
            errors.append(f"{field} doppi: {dup}")
    used = [n for w in works for n in w["dataset_numbers"]]
    if dup := duplicates(used):
        errors.append(f"number usati più volte: {dup}")
    if left := sorted({k["number"] for k in khassidas} - set(used)):
        errors.append(f"number senza opera: {left}")
    if left := sorted(set(nos) - {w["karamati_key"] for w in works}):
        errors.append(f"chiavi con `no` ma senza opera: {left}")
    if errors:
        raise SystemExit("\n".join(errors))
    return works, len(used)


def main():
    args = [a for a in sys.argv[1:] if a != "--check"]
    if len(args) != 2:
        raise SystemExit(__doc__)
    out = Path(args[1])
    works, total = build(Path(args[0]))
    rows = ",\n".join("  " + json.dumps(w, ensure_ascii=False) for w in works)
    text = '{"generated_by": "khassida_dataset/scripts/build_id_map.py", "works": [\n' + rows + "\n]}\n"
    if "--check" in sys.argv:
        if not out.exists() or out.read_text(encoding="utf-8") != text:
            raise SystemExit(f"{out} non è aggiornato: rilancia senza --check")
    else:
        out.write_text(text, encoding="utf-8")
    print(f"OK: {len(works)} opere, {total} number, ognuno usato una volta")


if __name__ == "__main__":
    main()
