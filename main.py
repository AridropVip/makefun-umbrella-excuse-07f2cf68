"""Deterministic make.fun entry: writes one fixed text to /output/entry.txt.
No dependencies, network, randomness, or secrets. Local fallback only:
./output/entry.txt beside this file when /output is absent.
"""
from pathlib import Path

TEXT = "I didn't vanish, I resigned mid-storm: three bent ribs, two nights abandoned in taxis, and wind forever trying to flip me into a satellite dish. Even an umbrella has limits—mine were structural."


def main() -> None:
    out = Path("/output")
    if not out.is_dir():
        out = Path(__file__).resolve().parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
