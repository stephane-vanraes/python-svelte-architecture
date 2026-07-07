# packages/core/scripts/gen_schema.py
# Dev-only: emits JSON Schema for app_core's public dataclasses, consumed by
# web/scripts/gen-types.mjs to produce TypeScript types. Not part of the
# app_core wheel — requires the `codegen` extra (pydantic).
import dataclasses
import json
import shutil
from pathlib import Path

from pydantic import TypeAdapter

import app_core

OUT_DIR = Path(__file__).resolve().parents[2] / "web" / "schemas"


def public_models():
    # __all__ is app_core's public surface (see __init__.py) — whatever a
    # model's home module is, it's exported for codegen iff it's listed
    # there. Anything left out of __all__ (internal-only models) is skipped.
    for name in app_core.__all__:
        obj = getattr(app_core, name)
        if dataclasses.is_dataclass(obj):
            yield obj


def main() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    for cls in public_models():
        schema = TypeAdapter(cls).json_schema()
        schema["title"] = cls.__name__
        for prop_schema in schema.get("properties", {}).values():
            prop_schema.pop("title", None)
        out_path = OUT_DIR / f"{cls.__name__}.schema.json"
        out_path.write_text(json.dumps(schema, indent=2) + "\n")
        print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
