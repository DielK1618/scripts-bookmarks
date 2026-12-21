# HANDOFF.claude.md — scripts-bookmarks (Claude)

## 2026-11-20 KST · claude · 새 북마크 폴더 제안 도구 · 완료

### 현재 상태
- 최신 소스 `bookmarks_26. 8. 31..html`, 최신 출력 `Gen_즐겨찾기_26.8.31.html`. 새 북마크 2개 제안 → 아래 항목에서 반영됨.

## 2026-11-20 KST · claude · 폴더 기준 확정·26.11.20 출력 · 완료

### 현재 상태
- 최신 출력 `Gen_즐겨찾기_26.11.20.html`(329개 / 폴더 72). 폴더 판단 기준은 PROJECT_RULES.md "폴더 판단 기준(2026-11-20)".
- 새 북마크가 생기면: 브라우저에서 내보낸 소스를 `Favorites/SourceHTML/`에 넣고 `python -I -X utf8 tools/classify_new.py` → `Favorites/Review/분류제안_*.md` 확인 → "분류제안 반영해줘".
- 키 오류 시: `DEVELOPMENT/workspace/agent-control/tools/jev/README.md` "처음 한 번".

### 다음 할 일
- [ ] 사용자: `Gen_즐겨찾기_26.11.20.html`을 브라우저(Edge/Chrome)에서 북마크 가져오기로 적용.
- [ ] (선택) PROJECT_RULES.md "현재 최상위 구조"가 실제(LIFESTYLE·File transfer·DEV 8분할 등)와 다름 — 사용자 확인 후 갱신.
- 커밋 안 함(내 변경: tools/classify_new.py, gen_bookmarks_26.11.20.py, Favorites/OutputHTML/Gen_즐겨찾기_26.11.20.html, Favorites/Review/, PROJECT_RULES.md, LOG/HANDOFF.claude.md). 기존 미커밋(AGENTS.md·INDEX.md·CLAUDE.md 이름 변경)은 11-16 규칙 개편분.
