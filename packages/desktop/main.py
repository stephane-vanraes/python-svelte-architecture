# packages/desktop/main.py
from data.factory import make_repository
from ui import start

import tomllib
from pathlib import Path


def load_config(path: str | Path = "config.toml") -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)

def main():
    config = load_config()
    repo = make_repository(config)
    start(repo)

if __name__ == "__main__":
    main()