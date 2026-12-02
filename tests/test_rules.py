"""Integrity & honesty rules for BTC AI Navigator. Fails CI rather than warning."""
import json
import pathlib
import re
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FORBIDDEN_HOST = "aikeluargalee-tech" + ".github" + ".io"


def _data_section():
    p = ROOT / "pack.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    marker = "\n\n---\n\n# BTC AI Trading Navigator"
    assert marker in text, "pack.md must place data first and '# BTC AI Trading Navigator' after '---'"
    return text.split(marker, 1)[0]


def test_no_circular_own_artifacts():
    """Engine code must never read from our own published GitHub Pages repos."""
    bad = []
    for p in ROOT.rglob("*"):
        if p.is_dir() or p.suffix not in (".py", ".yml", ".yaml", ".html"):
            continue
        if "__pycache__" in str(p) or p.name == "test_rules.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if FORBIDDEN_HOST in txt:
            bad.append(str(p.relative_to(ROOT)))
    assert not bad, f"Circular dependency on own published GitHub Pages: {bad}"


def test_data_first_prompt_second():
    p = ROOT / "pack.md"
    if not p.exists():
        return
    text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert re.match(r"^# PACK \d+ ·", text), "pack.md must start directly with '# PACK <N> ·' (no top prompt)"
    assert "\n\n---\n\n# BTC AI Trading Navigator\n" in text, "Navigator prompt must appear after data section"
    assert text.strip().endswith("If no attractive opportunity exists, NO TRADE is the correct answer."), (
        "pack.md must end with the verbatim Navigator v1.0 prompt"
    )


def test_every_unavailable_has_a_reason():
    data = _data_section()
    if data is None:
        return
    for line in data.splitlines():
        if "UNAVAILABLE" in line:
            after = line.split("UNAVAILABLE", 1)[1]
            assert "—" in after or "-" in after, f"UNAVAILABLE with no reason: {line[:100]}"


def test_no_judgement_words_in_data():
    data = _data_section()
    if data is None:
        return
    banned = (
        "bullish", "bearish", "cheap", "expensive", "overbought", "oversold",
        "likely", "suggests", "we expect", "should buy", "should sell",
    )
    hits = [ln for ln in data.splitlines() if any(w in ln.lower() for w in banned)]
    assert not hits, f"Judgement words found in data section: {hits[:3]}"


def test_no_future_stamps():
    p = ROOT / "pack.json"
    if not p.exists():
        return
    meta = json.loads(p.read_text(encoding="utf-8"))
    now = time.time() + 300
    bad = [(s["id"], s["stamp"]) for s in meta["sections"] if s.get("stamp") and s["stamp"] > now]
    assert not bad, f"Future timestamps in pack.json: {bad}"


def test_pack_deterministic():
    db = ROOT / "navigator.db"
    if not db.exists():
        return
    import pack as _pack
    import store as _store
    con = _store.connect(str(db))
    md1, _ = _pack.build(con, {}, now_ts=1796210000, pack_no=1)
    md2, _ = _pack.build(con, {}, now_ts=1796210000, pack_no=1)
    con.close()
    assert md1 == md2, "pack.build() is not deterministic"


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"  PASS {name}")
            except AssertionError as e:
                failures += 1
                print(f"  FAIL {name}: {e}")
    print(f"\n  {failures} failure(s)")
    sys.exit(1 if failures else 0)
