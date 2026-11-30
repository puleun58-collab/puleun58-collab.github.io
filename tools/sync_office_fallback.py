#!/usr/bin/env python3
"""office/index.html 안의 `var FALLBACK = {...};` 블록을 office/data.json 내용으로 맞춥니다.

- FALLBACK 이 스크립트 안에서 들여쓰여 있어도(예: 2칸) 그 들여쓰기를 유지한 채 치환합니다.
- JSON 본문은 data.json 과 같은 1칸 들여쓰기 포맷으로 다시 씁니다.
- 치환 뒤 FALLBACK 이 data.json 과 완전히 같은지 스스로 검증하고, 다르면 exit 1.

사용법:
    python3 tools/sync_office_fallback.py          # 동기화 + 검증
    python3 tools/sync_office_fallback.py --check  # 쓰지 않고 일치 여부만 확인
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "office" / "index.html"
DATA = ROOT / "office" / "data.json"

# `var FALLBACK = { ... };` — 시작 줄 들여쓰기를 캡처해, 같은 들여쓰기의 `};` 까지만 잡는다.
PATTERN = re.compile(
    r"(?m)^(?P<indent>[ \t]*)var[ \t]+FALLBACK[ \t]*=[ \t]*\{.*?^(?P=indent)\};[ \t]*$",
    re.S,
)


def load_data() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def dump_block(data: dict, indent: str = "") -> str:
    """data 를 `var FALLBACK = {...};` 로 감싼 본문으로 만듭니다.

    indent 가 있으면 둘째 줄부터 같은 들여쓰기를 붙여, 닫는 `};` 가
    시작 줄과 같은 들여쓰기 위치에 오도록 합니다(정규식이 그 줄에서 멈춤).
    """
    lines = json.dumps(data, ensure_ascii=False, indent=1).split("\n")
    body = lines[0] + "\n" + "\n".join(indent + ln for ln in lines[1:])
    return indent + "var FALLBACK = " + body + ";"


def find_fallback(html: str) -> tuple[re.Match, dict | None]:
    m = PATTERN.search(html)
    if not m:
        raise SystemExit("FAIL: index.html 에서 `var FALLBACK = {...};` 블록을 찾지 못했습니다.")
    body = m.group(0)
    json_text = body[body.index("=") + 1:].strip().rstrip(";")
    try:
        current = json.loads(json_text)
    except json.JSONDecodeError:
        current = None
    return m, current


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    data = load_data()
    html = HTML.read_text(encoding="utf-8")
    m, current = find_fallback(html)

    indent = m.group("indent")
    new_block = dump_block(data, indent)

    if check_only:
        ok = current == data
        print(("OK: FALLBACK == data.json" if ok else "MISMATCH: FALLBACK != data.json")
              + f" (rooms={len(data.get('rooms', []))}, indent={len(indent)})")
        return 0 if ok else 1

    updated = html[: m.start()] + new_block + html[m.end():]
    if updated != html:
        HTML.write_text(updated, encoding="utf-8")

    # 다시 읽어 실제 치환 결과를 검증합니다.
    html_after = HTML.read_text(encoding="utf-8")
    _, after = find_fallback(html_after)
    if after != data:
        print("FAIL: 치환 후에도 FALLBACK 과 data.json 이 다릅니다.")
        return 1
    print(f"OK: FALLBACK == data.json (rooms={len(data.get('rooms', []))}, "
          f"indent={len(indent)}, {'변경 있음' if updated != html else '변경 없음'})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
