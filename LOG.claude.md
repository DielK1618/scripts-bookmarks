# LOG.claude.md — scripts-bookmarks (Claude)

## 2026-11-20 KST · claude · 새 북마크 폴더 제안 도구(JEV 혼합) · 완료
- 사용자 결정(1A): JEV 시험 운영 결과(`DOCUMENTS/AI_LIBRARY/CASES/2026-11-20_JEV-시험운영/REPORT.md`)에 따라 혼합 분류를 북마크 정리에 넣음.
- 추가: `tools/classify_new.py` — 최신 소스와 최신 Gen_ 출력을 URL로 비교해 새 북마크를 찾고, 공용 분류기(`DEVELOPMENT/workspace/agent-control/tools/jev/jev_judge.py`)로 하위 폴더를 제안. JEV 확신도 0.9 미만은 Claude(헤드리스)가 다시 판단. 결과는 `Favorites/Review/분류제안_<YY.M.D>.md`(북마크 파일은 고치지 않음).
- 안전장치: 변경 금지 폴더(SOS·REPOSITORY·ZION)와 AI_FAVORITE는 후보에서 제외, "(새 폴더 필요)" 보기 추가, 개인 배포 주소(github.io·vercel.app·IP 등)는 도메인 대신 "개인 배포 사이트"로 전송.
- 시험: 6.8 출력 기준으로 8.31 소스의 새 21개 → JEV 7개 확정, Claude 14개, 개인 사이트 3개는 "새 폴더 필요", 파일 전송 5개는 모두 낮은 확신도(실제로 사용자가 새 폴더를 만든 묶음). 실제 실행: 8.31 소스 vs 8.31 출력의 새 2개(Design Systems Gallery → Design reference 0.92, 마이리얼트립 → LIFESTYLE > Travel 0.96).
- 알림: 수정 전 시험 1회에서 개인 배포 주소 3개(도메인)가 JEV로 전송됨. 이후 가림 처리.
- 커밋 안 함. 기존 미커밋(AGENTS.md·INDEX.md 수정, CLAUDE.md→PROJECT_RULES.md 이름 변경)은 2026-11-16 규칙 개편분이라 손대지 않음.

## 2026-11-20 KST · claude · 폴더 기준 확정·Gen_즐겨찾기_26.11.20 생성 · 완료
- 사용자 확정(애매한 11건): 쇼핑 = 판매 방식 기준, 도구 = 주 용도 기준, 특정 작업용 AI = Ai tools, 노션 템플릿만 Template & mockup으로. PROJECT_RULES.md에 "폴더 판단 기준"·"새 북마크 폴더 제안" 절 추가.
- `gen_bookmarks_26.11.20.py` → `Favorites/OutputHTML/Gen_즐겨찾기_26.11.20.html`(329개 / 폴더 72, DL 균형·개수 검사 통과). 이동 7: 착한가격업소→General mall, Adobe Acrobat 2→Docs & office, NaturalReaders→Voice & sound, SciSpace·Gamma→Ai tools, 노션 템플릿→Template & mockup. 추가 2(분류제안 반영, ICON 보존): Design Systems Gallery → Design reference, MyRealTrip – 여행·투어 예약 → LIFESTYLE > Travel.
- 확인: 도구 재실행 시 새 북마크 0개. 브라우저로 가져오기는 사용자 몫.
