"""Offline SCBKR simulation API, limited to the bundled gallery example."""
from __future__ import annotations

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from typing import Any

PACK = Path(__file__).with_name("synthetic.rules.json")
DIGEST = "8fe6cdbc4a6f0c60aec38214b882739f26a1549d1763329cfa94d87e331586ef"


def sample() -> dict[str, Any]:
    """Return a fresh fixture. Refuse substituted content before parsing."""
    source = PACK.read_bytes().replace(b"\r\n", b"\n")
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError("unexpected sample file")
    return json.loads(source)


def simulate(request: dict[str, str]) -> dict[str, Any]:
    """Preview a rule match without accepting any identity or authorization flags."""
    spec = sample()
    keys = set(spec["scope"]) | {"tool", "text"}
    if (type(request) is not dict or set(request) != keys
            or any(type(item) is not str or not item.strip() for item in request.values())):
        raise ValueError("provide exactly six nonempty text fields")
    text = request["text"].casefold()
    if any(request[name] != expected for name, expected in spec["scope"].items()):
        reason = "outside_scope"
    elif not all(phrase.casefold() in text for phrase in spec["requires"]):
        reason = "missing_evidence"
    elif any(phrase.casefold() in text for phrase in spec["invalidates"]):
        reason = "on_hold"
    else:
        reason = "applicable"
    match = reason == "applicable"
    permitted = set(spec["allowed_tools"]).difference(spec["denied_tools"])
    return {
        "profile": spec["profile"],
        "mode": "simulation",
        "reason": reason,
        "matched": match,
        "tool_would_match": match and request["tool"] in permitted,
        "authorized": False,
        "executed": False,
    }


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--task-type", default="caption")
    parser.add_argument("--workflow", default="gallery")
    parser.add_argument("--action", default="publish")
    parser.add_argument("--resource-kind", default="poster")
    parser.add_argument("--tool", default="proof-viewer")
    parser.add_argument("--text", default="Blue Kite proof ready")
    try:
        print(json.dumps(simulate(vars(parser.parse_args())), sort_keys=True))
    except (OSError, ValueError):
        parser.error("invalid simulation request or fixture")


if __name__ == "__main__":
    main()
