"""Rebuild the Funnel from the browsable source and verify the reference outputs."""
import json
from pathlib import Path
import sys
import tempfile

PROJECT = Path(__file__).resolve().parent / "project"
sys.path.insert(0, str(PROJECT))
from run import build


def main():
    reference = PROJECT / "results" / "7ef3a0071254409c"
    expected = json.loads((reference / "manifest.json").read_text(encoding="utf8"))["outputs"]
    with tempfile.TemporaryDirectory() as directory:
        rebuilt = build(Path(directory))
        actual = json.loads((rebuilt / "manifest.json").read_text(encoding="utf8"))["outputs"]
        if rebuilt.name != reference.name or actual != expected or len(actual) != 15:
            mismatch = sorted(name for name in set(actual) | set(expected) if actual.get(name) != expected.get(name))
            raise SystemExit(f"Replay mismatch for run {rebuilt.name}: {mismatch}")
        print(f"{rebuilt.name}: all {len(actual)} output hashes match the published manifest.")


if __name__ == "__main__":
    main()
