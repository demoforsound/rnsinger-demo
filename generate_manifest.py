#!/usr/bin/env python3
from pathlib import Path
import json
import re


BASE = Path(__file__).resolve().parent

MAIN_DIRS = {
    "recordings": "wavs/recordings",
    "rnsinger": "wavs/rnsinger",
    "diffssinger": "wavs/diffssinger",
    "sifisinger": "wavs/sifisinger",
    "visinger2": "wavs/visinger2",
}

POSTERIOR_DIRS = {
    "recordings": "posterior_wavs/recordings",
    "ddsp": "posterior_wavs/ddsp",
    "nsf": "posterior_wavs/nsf",
}


def extract_id(filename: str):
    match = re.search(r"(\d{10})", filename)
    return match.group(1) if match else None


def build_mapping(rel_dir: str):
    abs_dir = BASE / rel_dir
    mapping = {}
    for file in sorted(abs_dir.iterdir()):
        if not file.is_file():
            continue
        sid = extract_id(file.name)
        if sid:
            mapping[sid] = file.name
    return {"dir": rel_dir, "mapping": mapping}


def main():
    data = {"main": {}, "posterior": {}}

    for key, rel_dir in MAIN_DIRS.items():
        data["main"][key] = build_mapping(rel_dir)

    for key, rel_dir in POSTERIOR_DIRS.items():
        data["posterior"][key] = build_mapping(rel_dir)

    data["main_ids"] = sorted(
        set().union(*(set(v["mapping"].keys()) for v in data["main"].values()))
    )
    data["posterior_ids"] = sorted(
        set.intersection(*(set(v["mapping"].keys()) for v in data["posterior"].values()))
    )

    output = BASE / "audio_manifest.json"
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote: {output}")
    print(f"Main samples: {len(data['main_ids'])}")
    print(f"Posterior samples: {len(data['posterior_ids'])}")


if __name__ == "__main__":
    main()
