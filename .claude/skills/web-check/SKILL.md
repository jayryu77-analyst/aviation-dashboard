---
name: web-check
description: 항공 대시보드 공개 페이지(index.html)가 제대로 올라갔는지 확인한다. 오전 10시 자동 업로드 뒤나 화면이 이상하다는 말이 있을 때 쓴다.
---
1. `git pull --ff-only`로 최신판을 받는다.
2. 저장소 맨 위 폴더에서 `python -X utf8 .claude/skills/web-check/check.py`를 실행한다.
3. 결과를 그대로 보고한다. 「확인 필요」가 나오면 `index.html`을 고치지 않는다. PC `항공산업 대시보드` 폴더의 `web_edition.py`나 자료를 고쳐야 한다고 알린다.
