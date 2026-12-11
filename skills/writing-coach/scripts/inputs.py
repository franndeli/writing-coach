from __future__ import annotations

import sys
from pathlib import Path


class InputError(Exception):
    pass


def read_input(path: Path) -> bytes:
    if not path.is_file():
        raise InputError(f"{path} is not a file")
    data = path.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as e:
        raise InputError(f"{path} is not valid UTF-8 (byte {e.start})") from e
    if not text.strip("\ufeff \t\r\n"):
        raise InputError(f"{path} is empty")
    return data


def read_input_text(path: Path) -> str:
    return read_input(path).decode("utf-8-sig")


def utf8_stdout() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
