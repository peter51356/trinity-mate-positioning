#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Search Trinity Mate Positioning v2.1 references, 24-batch axioms, and optional 699-card KB.

Usage:
    python -X utf8 scripts/search_kb.py [--mentor tianshu|chennan|aoye] [--limit 8] <keyword1> [keyword2 ...]
"""

import argparse
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MENTOR_ALIASES = {
    "tianshu": ["天书", "天书定位", "tianshu"],
    "chennan": ["陈楠", "陈楠说媒", "chennan"],
    "aoye": ["鳌烨", "月老鳌烨", "熬夜", "大王", "大王说媒", "婚恋金融学", "aoye"],
}


def find_optional_kb(script_dir: Path) -> Path | None:
    skill_dir = script_dir.parent
    candidates = [
        skill_dir / "resources" / "complete_kb_699cards.md",
        skill_dir.parent / "trinity-mate-positioning-council" / "resources" / "complete_kb_699cards.md",
    ]
    for c in candidates:
        if c.is_file():
            return c
    return None


def split_sections(text: str, source_label: str) -> list[tuple[str, str]]:
    lines = text.splitlines()
    sec_starts = [i for i, l in enumerate(lines) if re.match(r"^#{1,3}\s+", l)]
    if not sec_starts:
        return [(source_label, text.strip())]
    out: list[tuple[str, str]] = []
    for idx, start in enumerate(sec_starts):
        end = sec_starts[idx + 1] if idx + 1 < len(sec_starts) else len(lines)
        block = "\n".join(lines[start:end]).strip()
        if len(block) > 2200:
            block = block[:2200] + "\n... [truncated]"
        out.append((f"[{source_label}] {lines[start].strip()}", block))
    return out


def split_cards(kb_text: str) -> list[tuple[str, str]]:
    lines = kb_text.splitlines()
    card_pattern = re.compile(
        r"^(?:#{2,4}|\d+\.|-\s*\*\*|\*\*)[^\n]{0,24}?(?:档案卡|Card|案例卡)\s*#?0*(\d+)\b"
    )
    batch_pattern = re.compile(r"^#\s+")
    indices: list[tuple[int, str, str]] = []
    for idx, line in enumerate(lines):
        if card_pattern.match(line):
            indices.append((idx, "card", line.strip()))
        elif batch_pattern.match(line):
            indices.append((idx, "batch", line.strip()))
    cards: list[tuple[str, str]] = []
    for pos, (start, kind, title) in enumerate(indices):
        if kind != "card":
            continue
        end = indices[pos + 1][0] if pos + 1 < len(indices) else len(lines)
        block = "\n".join(lines[start:end]).strip()
        if len(block) > 2800:
            block = block[:2800] + "\n... [truncated]"
        cards.append((title, block))
    return cards


def score_block(block: str, keywords: list[str], mentor: str | None) -> int:
    low = block.lower()
    if mentor:
        aliases = MENTOR_ALIASES.get(mentor.lower(), [mentor.lower()])
        if not any(a.lower() in low for a in aliases):
            return 0
    matched_kws = 0
    score = 0
    for kw in keywords:
        kl = kw.lower()
        cnt = low.count(kl)
        if cnt > 0:
            matched_kws += 1
            score += min(cnt, 5) * 10
    if matched_kws == 0:
        return 0
    score += 100 if matched_kws == len(keywords) else matched_kws * 20
    return score


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search Trinity Mate Positioning v2.1 axioms and references."
    )
    parser.add_argument("--mentor", choices=["tianshu", "chennan", "aoye"], default=None)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("keywords", nargs="+")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    ref_dir = script_dir.parent / "references"
    results: list[tuple[int, str, str]] = []

    if ref_dir.is_dir():
        for md in sorted(ref_dir.rglob("*.md")):
            if md.name == "batch-axioms-index.md":
                continue
            rel = md.relative_to(ref_dir).as_posix()
            txt = md.read_text(encoding="utf-8", errors="replace")
            for title, block in split_sections(txt, rel):
                sc = score_block(block, args.keywords, args.mentor)
                if sc > 0:
                    results.append((sc, title, block))

    kb_path = find_optional_kb(script_dir)
    if kb_path:
        kb_text = kb_path.read_text(encoding="utf-8", errors="replace")
        for title, block in split_cards(kb_text):
            sc = score_block(block, args.keywords, args.mentor)
            if sc > 0:
                results.append((sc + 5, f"[KB-699] {title}", block))

    results.sort(key=lambda x: x[0], reverse=True)
    top = results[: args.limit]
    mode_label = f"references + {kb_path.name}" if kb_path else "references + 24-batch axioms (public edition)"
    print(f"Query: {' '.join(args.keywords)} | mentor={args.mentor or 'all'} | hits={len(results)} (showing top {len(top)})")
    print(f"Source: {mode_label}")
    print("=" * 72)
    for rank, (sc, title, block) in enumerate(top, 1):
        print(f"\n--- Result #{rank} (score={sc}) | {title} ---")
        print(block)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
