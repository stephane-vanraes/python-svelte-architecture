# app — architecture PoC

One shared logic layer (`app_core`), consumed two ways: a Qt desktop app
that imports it directly during development, and a browser worker that installs
it as a wheel into Pyodide. Same source, both places.

The data layer is pluggable — adapters conform to a Protocol defined in core,
and which one runs is chosen by config, not by editing code.

```
packages/
├── build.sh                     builds core's wheel into web/static/wheels/
├── core/                        the shared kernel (packaged as a wheel)
│   ├── pyproject.toml           builds src/app_core into app-core
│   ├── src/app_core/
│   │   ├── __init__.py          public surface (summarize, models, port)
│   │   ├── calc.py              the logic — request in, Summary out, no I/O
│   │   ├── models.py            SummarizeRequest / Summary (frozen dataclasses)
│   │   └── ports.py             SummaryRepository Protocol — the data contract
│   └── tests/                   pytest suite for core
├── desktop/                     the desktop app (run from source)
│   ├── main.py                  composition root: load config, wire, start
│   ├── config.toml              selects the backend
│   ├── data/                    adapters (logger, saving) + factory
│   └── ui/                      frontend (CLI stand-in for Qt)
└── web/                         browser app (SvelteKit + Pyodide); future
    └── static/wheels/           build.sh drops the wheel here
```

## Architecture

- **core imports nothing outside itself** — no UI, no DB, no I/O. That's what
  lets it load unchanged in both a Qt process and a Pyodide worker, and it's
  what the wheel packages.
- **The data contract lives in core** (`ports.SummaryRepository`), and adapters
  in `desktop/data/` conform to it structurally. The dependency arrow always
  points inward at core; core never imports its consumers.
- **The composition root** (`desktop/main.py`) is the one place concrete
  implementations get chosen. Config picks the backend; no source edits.
- **The config boundary is a data boundary** — only strings, numbers, and bools
  cross it. Live objects (a colour code now, a DB connection later) get
  constructed on the near side, in the factory or the adapter.

## Running the desktop app

Core is consumed as an editable install, so edits to core are picked up
immediately with no rebuild:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e "packages/core[dev]"

python packages/desktop/main.py
```

Switch backends by editing `packages/desktop/config.toml`
(`backend = "log"` or `"save"`) — no code changes.

## Tests

```bash
pytest                             # from packages/core/
```

## Web side (future)

The wheel is the release artifact for the browser. Desktop dev reads core from
the editable install; web reads it from the wheel:

```bash
./packages/build.sh                # builds the wheel into web/static/wheels/
```

Because desktop uses source and web uses the wheel, **rebuild the wheel after
changing core before testing the web app.** Core is expected to freeze once web
development begins, so this is mostly a one-time concern.

## Layout notes

- **core is a library, desktop is an application** — that's why core uses a
  `src/` layout and is packaged, while desktop is a flat folder you run
  directly. The shape reflects the role.
- The distribution is `app-core` (what pip installs); the import name is
  `app_core` (what you `import`). Hyphen vs underscore is the normal
  convention, not an inconsistency.
- Distribution model: clone the repo and run desktop from source. Only core
  needs installing (editable), which the desktop run step above covers.
