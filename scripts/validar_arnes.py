"""Valida feature_list.json y la presencia de specs según el estado de cada feature."""
from __future__ import annotations

import json
import os
import sys

VALID_STATUS = {"pending", "spec_ready", "in_progress", "done", "blocked"}
REQUIRES_SPEC = {"spec_ready", "in_progress", "done"}
SPEC_FILES = ("requirements.md", "design.md", "tasks.md")


def validate(data: dict, spec_exists) -> list[str]:
    """Devuelve la lista de errores del arnés. Lista vacía = arnés sano.

    `spec_exists(path)` indica si un archivo de spec existe; se inyecta para
    que la validación sea pura y testeable sin disco.
    """
    features = data.get("features")
    if not isinstance(features, list):
        return ["feature_list.json no tiene una lista 'features'"]

    errors = []
    seen_ids = set()
    seen_names = set()
    for feature in features:
        fid = feature.get("id")
        name = feature.get("name")
        status = feature.get("status")
        if fid in seen_ids:
            errors.append(f"id duplicado: {fid}")
        if name in seen_names:
            errors.append(f"name duplicado: {name}")
        seen_ids.add(fid)
        seen_names.add(name)
        if status not in VALID_STATUS:
            errors.append(f"feature {fid} ({name}): estado inválido '{status}'")
            continue
        if feature.get("sdd") and status in REQUIRES_SPEC:
            for fname in SPEC_FILES:
                path = os.path.join("specs", str(name), fname)
                if not spec_exists(path):
                    errors.append(f"feature {fid} ({name}) en {status} sin {path}")

    in_progress = [f for f in features if f.get("status") == "in_progress"]
    if len(in_progress) > 1:
        errors.append(f"hay {len(in_progress)} features en in_progress (máximo 1)")
    return errors


def main(path: str = "feature_list.json") -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL]  No se pudo leer {path}: {exc}", file=sys.stderr)
        return 1

    errors = validate(data, os.path.isfile)
    if errors:
        for error in errors:
            print(f"[FAIL]  {error}", file=sys.stderr)
        return 1
    print(f"[OK]    feature_list.json válido ({len(data['features'])} features)")
    print("[OK]    Specs presentes para las features que los requieren")
    return 0


if __name__ == "__main__":
    sys.exit(main())
