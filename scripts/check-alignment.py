#!/usr/bin/env python3
"""Check the shared definition text and advertised statement against the pinned PR extract."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
# Digest of the source namespace, section variables, local Classical scope and theorem
# header (including the proof introducer). Documentation and attributes are excluded.
PR_HEADER_SHA256 = "41bea275b50b79bc71cb665f7bbb992bd8aa26dad415fb2024603f78ca72ab41"


def signature(text, name):
    marker = "theorem " + name
    start = text.index(marker)
    stop = text.index(" := by\n", start) + len(" := by\n")
    scope = text[text.index("namespace WrittenOnTheWallII."):start]
    scope = scope.split("/--", 1)[0].splitlines()
    binders = [line for line in scope if line.startswith(("namespace ", "variable ", "open "))]
    return "\n".join(binders) + "\n" + text[start:stop]


def main():
    config = json.loads((ROOT / "comparator.json").read_text(encoding="utf-8"))
    theorem, = config["theorem_names"]
    namespace, name = theorem.rsplit(".", 1)
    lib = "WOWII" + name.removeprefix("conjecture")
    challenge = (ROOT / "Challenge.lean").read_text(encoding="utf-8")
    solution = (ROOT / "Solution.lean").read_text(encoding="utf-8")
    definitions = (ROOT / lib / "Defs.lean").read_text(encoding="utf-8")
    if not challenge.startswith(definitions + "\n"):
        sys.exit("Definition sources differ")
    found = re.findall(r"^(?:noncomputable )?def (\w+) ", definitions, flags=re.MULTILINE)
    if ["SimpleGraph." + key for key in found] != config["definition_names"]:
        sys.exit("Definition list differs from comparator.json")
    sig = signature(challenge, name)
    if not sig.startswith("namespace " + namespace + "\n") or sig != signature(solution, name):
        sys.exit("Challenge and Solution signatures differ")
    if sha256(sig.encode()).hexdigest() != PR_HEADER_SHA256:
        sys.exit("Signature differs from the pinned PR header")
    if len(sys.argv) > 1:
        source = Path(sys.argv[1]).read_text(encoding="utf-8")
        if signature(source, name) != sig:
            sys.exit("Signature differs from the supplied source file")
    print(f"{theorem}: PR signature matches. {len(found)} definitions have identical source text.")


if __name__ == "__main__":
    main()
