"""Check only the contents of this handbook. Python 3.10+, standard library."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.sha256"


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def validate():
    check(sys.argv[1:] in ([], ["--refresh"]), "Usage: python tools/verify.py [--refresh]")
    items = {}
    for path in ROOT.rglob("*"):
        name = path.relative_to(ROOT).as_posix()
        if ".git" in path.parts:
            continue
        check(not path.is_symlink(), f"Unexpected symlink: {name}")
        if not path.is_file() or path == MANIFEST:
            continue
        check(not (path.name.startswith((".env", "~$")) or path.suffix.lower() in {
            ".key", ".pem", ".jks", ".p12", ".pfx", ".ndjson", ".log", ".pyc", ".bundle"
        }), f"Unexpected local file: {name}")
        items[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        if path.suffix == ".json":
            json.loads(read(name))
        if path.suffix == ".md":
            for dest in re.findall(r"\]\(([^)]+)\)", read(name)):
                if dest.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                target = (path.parent / unquote(dest.split("#")[0])).resolve()
                check(target.is_relative_to(ROOT) and target.exists(), f"{name}: missing {dest}")
        if path.suffix == ".xlsx":
            with zipfile.ZipFile(path) as book:
                check(book.testzip() is None, f"Damaged workbook: {name}")
                ET.fromstring(book.read("xl/workbook.xml"))
                for xml in book.namelist():
                    if xml.endswith((".xml", ".rels")):
                        ET.fromstring(book.read(xml))
    data = json.loads(read("06_Checklists/Master_Checklist.json"))
    rules = data["requirements"]
    ids = {r["id"] for r in rules}
    check(len(ids) == len(rules) and ids, "Missing or duplicate rule IDs")
    check(read("VERSION").strip() == data["version"], "Wrong VERSION")
    sources = json.loads(read("00_Research/Sources_Register.json"))
    check(len(sources) == len(data["sources"]) and
          {x["id"]: x for x in sources} == data["sources"], "Source register differs")
    platforms = {p[0] for p in data["platforms"]}
    for r in rules:
        check(set(r["related_requirements"]) <= ids, f"Broken rule link in {r['id']}")
        check(set(r["source_ids"]) <= data["sources"].keys(), f"Missing source in {r['id']}")
        check(r["platform"] in platforms | {"ALL"}, f"Unknown platform {r['id']}")
        check(r["applicability"]["feature"] in data["fields"], f"Unknown feature {r['id']}")
    for code, _, folder, *_ in data["platforms"]:
        platform = json.loads(read(f"02_Platforms/{folder}/Requirements.json"))
        check(platform["version"] == data["version"] and platform["platform"] == code
              and platform["requirements"] == [r for r in rules if r["platform"] in ["ALL", code]],
              f"Outdated platform export: {code}")
    embedded = read("13_Dashboard/index.html").split("const D=", 1)[1]
    check(json.JSONDecoder().raw_decode(embedded)[0] == data, "Dashboard data differs")
    manifest = "".join(f"{items[k]}  {k}\n" for k in sorted(items))
    if "--refresh" in sys.argv:
        MANIFEST.write_bytes(manifest.encode("utf-8"))
    check(read(MANIFEST) == manifest, "Unexpected files or edits: review, then run with --refresh")
    print(f"OK: {len(items)} hashes, {len(rules)} rules, {len(platforms)} platforms")


if __name__ == "__main__":
    validate()
