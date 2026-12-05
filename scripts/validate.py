#!/usr/bin/env python3
"""Checks index.json against the vauxyy schema 1 rules the Paperly app enforces."""
import json, re, sys

ENGINES = {"madara", "themesia", "generic", "nhentai"}      # keep in sync with Engines.known in the app
RENDER = {"http", "browser"}

def main(path="index.json"):
    errors = []
    try:
        root = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        sys.exit(f"{path}: not valid JSON ({e})")
    if root.get("schema", 1) != 1:
        errors.append("schema must be 1")
    sources = root.get("sources")
    if not isinstance(sources, list) or not sources:
        sys.exit(f"{path}: needs a non-empty \"sources\" list")
    seen = set()
    for i, s in enumerate(sources):
        where = f"sources[{i}] ({s.get('id', '?')})"
        sid = s.get("id", "")
        if not re.fullmatch(r"[a-z0-9_-]+", sid):
            errors.append(f"{where}: id must be lowercase letters, digits, - or _")
        if sid in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(sid)
        if not s.get("name"):
            errors.append(f"{where}: missing name")
        if not re.fullmatch(r"https?://[^/\s]+", s.get("baseUrl", "")):
            errors.append(f"{where}: baseUrl must be https://host with no trailing path or slash")
        if s.get("engine") not in ENGINES:
            errors.append(f"{where}: engine must be one of {sorted(ENGINES)}")
        if s.get("render", "http") not in RENDER:
            errors.append(f"{where}: render must be http or browser")
        if not isinstance(s.get("version", 1), int) or s.get("version", 1) < 1:
            errors.append(f"{where}: version must be a whole number >= 1")
        opts = s.get("options", {})
        if not isinstance(opts, dict):
            errors.append(f"{where}: options must be an object")
            opts = {}
        for name in ("seriesRegex", "chapterRegex"):
            try:
                re.compile(opts.get(name, "") or "x")
            except re.error as e:
                errors.append(f"{where}: options.{name} is not a valid regular expression ({e})")
        if s.get("engine") == "generic":
            for part in filter(None, (opts.get("sections") or "").split(";")):
                sec_name, _, sec_path = part.partition("|")
                if not sec_name.strip() or not sec_path.strip().startswith("/"):
                    errors.append(f"{where}: options.sections entries look like Name|/path (got '{part}')")
        if s.get("engine") == "nhentai" and not s.get("nsfw"):
            errors.append(f"{where}: nhentai sources must set nsfw to true")
    if errors:
        print("\n".join(errors)); sys.exit(1)
    print(f"{path}: OK, {len(sources)} source(s)")

if __name__ == "__main__":
    main(*sys.argv[1:])
