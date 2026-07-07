# packages/core/scripts/gen_schema.py
# Dev-only: emits JSON Schema for app_core's dataclasses, consumed by
# web/scripts/gen-types.mjs to produce TypeScript types. Not part of the
# app_core wheel — requires the `codegen` extra (pydantic).
import json
from pathlib import Path

from pydantic import TypeAdapter

from app_core.models import Summary, SummarizeRequest

MODELS = [SummarizeRequest, Summary]

OUT_DIR = Path(__file__).resolve().parents[2] / "web" / "schemas"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for cls in MODELS:
        schema = TypeAdapter(cls).json_schema()
        schema["title"] = cls.__name__
        for prop_schema in schema.get("properties", {}).values():
            prop_schema.pop("title", None)
        out_path = OUT_DIR / f"{cls.__name__}.schema.json"
        out_path.write_text(json.dumps(schema, indent=2) + "\n")
        print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
