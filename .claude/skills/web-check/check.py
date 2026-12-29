# -*- coding: utf-8 -*-
"""공개 페이지 점검: 만든 시각, 빠진 절, 숨은 편집 코드, 남으면 안 되는 주소."""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

root = Path(__file__).resolve().parents[3]
text = (root / "index.html").read_text(encoding="utf-8")
bad = []
start = text.find("window.M_DATA = ")
data = json.JSONDecoder().raw_decode(text, start + len("window.M_DATA = "))[0] if start >= 0 else {}
made = data.get("made_at", "")
print("만든 시각:", made or "없음", "| 최신 확정월:", data.get("latest_month", "없음"), "| 크기:", f"{len(text) / 1e6:.2f}백만 자")
now = datetime.now(timezone(timedelta(hours=9))).replace(tzinfo=None)
if not made or now - datetime.strptime(made, "%Y-%m-%d %H:%M") > timedelta(hours=50):
    bad.append("만든 지 이틀이 넘었거나 시각이 없음")
for key in ("series", "cards", "weekly", "regions", "airlines", "surcharge", "ma", "news", "reports"):
    if not data.get(key):
        bad.append(f"자료 절이 비어 있음: {key}")
for name, pattern in {"숨은 편집 코드": r"/api/m/|repForm|wireReports|repSubmit",
                      "PC 경로": r"[A-Za-z]:\\+Users|OneDrive|127\.0\.0\.1|localhost"}.items():
    n = len(re.findall(pattern, text))
    if n:
        bad.append(f"{name} {n}곳")
print("\n".join("확인 필요: " + b for b in bad) or "이상 없음")
sys.exit(1 if bad else 0)
