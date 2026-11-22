"""Serialise generated puzzles to JSON and back (tuples/Status survive), and render them as Python source."""
import json
from backend.Components.components import Status


def _enc(o):
    if isinstance(o, Status):
        return {"__status__": o.value}
    if isinstance(o, tuple):
        return {"__tuple__": [_enc(x) for x in o]}
    if isinstance(o, dict):
        return {k: _enc(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_enc(x) for x in o]
    return o


def _dec(o):
    if isinstance(o, dict):
        if "__status__" in o:
            return Status(o["__status__"])
        if "__tuple__" in o:
            return tuple(_dec(x) for x in o["__tuple__"])
        return {k: _dec(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_dec(x) for x in o]
    return o


def dump(puzzle, path, hard=None):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"puzzle": _enc(puzzle), "hardness": hard}, f, ensure_ascii=False, indent=1)


def load(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return _dec(d["puzzle"]), d.get("hardness")


def py(o, ind=0):
    """Python source for puzzle data (Status.X for statuses, tuples kept)."""
    sp = " " * ind
    if isinstance(o, Status):
        return f"Status.{o.name}"
    if isinstance(o, dict):
        if not o:
            return "{}"
        inner = ", ".join(f"{json.dumps(k, ensure_ascii=False)}: {py(v, ind)}" for k, v in o.items())
        return "{" + inner + "}"
    if isinstance(o, tuple):
        return "(" + ", ".join(py(x, ind) for x in o) + ("," if len(o) == 1 else "") + ")"
    if isinstance(o, list):
        return "[" + ", ".join(py(x, ind) for x in o) + "]"
    return json.dumps(o, ensure_ascii=False) if isinstance(o, str) else repr(o)
