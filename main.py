"""Roast Your Codebase entry — one brutally honest funny line about a messy codebase."""
from os import environ
from pathlib import Path

# Cap is 180 characters, counted on the str itself.

ENTRY = "My codebase has 47 utils files, each a graveyard of functions nobody calls, and the README still says 'quick start' like that is a joke we all agreed on."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 180:
        raise ValueError(f"entry length {len(text)} is outside 1..180")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
