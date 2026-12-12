#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 inspired-by home recipe entry."""
import os
from pathlib import Path

ENTRY = """Ruby Air — inspired-by, not the commercial formula.
Buy (perfumery supplier): 10% dilutions in DPG of all below except neat cedarwood oil; perfumer's alcohol; 10ml amber spray, glass vial, pipettes.
Concentrate 10ml: ambroxan 3.5ml, ethyl maltol (sugar-cane sweetness) 2.0, fir balsam absolute 1.0, jasmine absolute 1.0, amberwood/woody-amber accord 1.0, saffron accord (Safraleine) 0.7, cedarwood 0.5, ambergris accord 0.2, oakmoss absolute 0.1.
Mix base first—oakmoss, cedar, fir, ambroxan, ambergris, ethyl maltol—then amberwood, jasmine, saffron last. Cap, shake, rest 7 days dark. Dilute 2ml concentrate + 8ml alcohol (20%) in spray; macerate 3–4 weeks cool/dark, shake every week. Settled when alcohol blast fades and saffron-jasmine melts into sweet woody amber.
Wear 1–2 sprays on pulse points, don't rub. Patch-test 24h; avoid eyes/broken skin, never ingest, keep from flame/children. Store upright, cool, dark; label/date. Harsh? Rest a week. Faint? Next batch 2.5ml+7.5ml."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
