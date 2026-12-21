"""새 북마크 폴더 제안 (JEV 1차 + 확신도 낮은 것만 Claude, 2026-11-20).

최신 소스(Favorites/SourceHTML)에 있고 직전 출력(Favorites/OutputHTML의 최신 Gen_ 파일)에 없는 URL을 "새 북마크"로 보고,
직전 출력의 하위 폴더 중 하나를 제안한다. 북마크 파일은 고치지 않는다 — 결과는 Favorites/Review/분류제안_<날짜>.md 로 남기고,
사용자가 확인한 뒤 기존 방식(출력 생성 스크립트)으로 반영한다.

  python -I -X utf8 tools/classify_new.py                 # 최신 소스 vs 최신 출력
  python -I -X utf8 tools/classify_new.py --base <출력 파일> --source <소스 파일> --limit 30   # 비교 대상 지정(시험용)

외부로 보내는 것: 북마크 제목과 도메인만(경로·매개변수 제외). 변경 금지 폴더(SOS·REPOSITORY·ZION)는 후보에서 뺀다.
공용 분류기: ~/SHARING/AI_Contexts/Harnesses/Agent_Control/tools/jev/jev_judge.py (2026-12-21 재구성, 별칭 경로)
"""
import argparse, glob, html, json, os, re, sys
from datetime import date
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FAV = os.path.join(ROOT, "Favorites")
sys.path.insert(0, os.path.join(os.path.expanduser("~"), "SHARING", "AI_Contexts", "Harnesses", "Agent_Control", "tools", "jev"))
from jev_judge import classify  # noqa: E402

PROTECTED = {"SOS", "REPOSITORY", "ZION", "AI_FAVORITE"}  # 변경 금지 + 사용자가 손으로 고르는 즐겨찾기
NEW_FOLDER = "(새 폴더 필요)"
# 개인 배포 주소는 도메인 대신 일반 표현만 보낸다(계정 이름·서버 IP 노출 방지, 2026-11-20)
PERSONAL_HOST = re.compile(r"(\d{1,3}[-.]){3}\d{1,3}|sslip\.io$|nip\.io$|\.github\.io$|\.vercel\.app$|\.netlify\.app$|\.pages\.dev$|\.onrender\.com$|^localhost$")


def safe_host(host):
    return "개인 배포 사이트" if PERSONAL_HOST.search(host or "") else host
STATE = ("사용자의 브라우저 북마크 정리 체계. 북마크(사이트 제목과 도메인)를 가장 알맞은 하위 폴더 하나에 넣는다. "
         "AI_FAVORITE·AI_OTHER는 AI 서비스, RESOURCE는 업무·디자인·개발 도구와 소재, SHOPPING은 쇼핑몰, SOCIAL은 소통 서비스, "
         "LEARN은 학습 사이트다.")


def newest(pattern):
    files = glob.glob(pattern)
    if not files:
        raise SystemExit(f"파일 없음: {pattern}")
    return max(files, key=os.path.getmtime)


def parse(path):
    text = open(path, encoding="utf-8").read()
    stack, pending, out = [], None, []
    for m in re.finditer(r'<DT><H3[^>]*>([^<]*)</H3>|<DT><A [^>]*HREF="([^"]+)"[^>]*>([^<]*)</A>|<DL>|</DL>', text, re.I):
        tok = m.group(0)
        if m.group(1) is not None:
            pending = html.unescape(m.group(1)).strip()
        elif tok.upper() == "<DL>":
            stack.append(pending); pending = None
        elif tok.upper() == "</DL>":
            if stack: stack.pop()
        else:
            out.append(([s for s in stack if s], m.group(2), html.unescape(m.group(3)).strip()))
    return out


def norm(url):
    return url.rstrip("/").lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source"); ap.add_argument("--base"); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--threshold", type=float, default=0.9)
    a = ap.parse_args()
    src = a.source or newest(os.path.join(FAV, "SourceHTML", "*.html"))
    base = a.base or newest(os.path.join(FAV, "OutputHTML", "Gen_*.html"))
    organized = parse(base)

    # 하위 폴더 목록: 직전 출력의 마지막 폴더(경로 표시는 맨 위 툴바 폴더 제외)
    leaves = {}
    for path, _, _ in organized:
        p = path[1:] if len(path) > 1 else path
        if not p or p[0] in PROTECTED:
            continue
        leaves[p[-1]] = " > ".join(p)
    known = {norm(u) for _, u, _ in organized}
    new = [(u, t) for _, u, t in parse(src) if norm(u) not in known and urlparse(u).hostname]
    seen, items = set(), []
    for u, t in new:
        if norm(u) in seen: continue
        seen.add(norm(u))
        items.append({"id": str(len(items) + 1), "text": f"{t or '(제목 없음)'} | {safe_host(urlparse(u).hostname)}", "url": u, "title": t})
    if a.limit: items = items[:a.limit]
    print(f"소스 {os.path.basename(src)} / 기준 {os.path.basename(base)} / 새 북마크 {len(items)}개 / 폴더 {len(leaves)}개")
    if not items:
        return
    labels = {name: f"{path} 폴더" for name, path in leaves.items()}
    labels[NEW_FOLDER] = "어느 폴더의 성격과도 맞지 않아 새 폴더를 만들어야 함"
    leaves[NEW_FOLDER] = "**새 폴더 필요**"
    res = classify([{"id": i["id"], "text": i["text"]} for i in items], labels, STATE, "이 북마크를 넣을 폴더", a.threshold)
    st = res["stats"]
    os.makedirs(os.path.join(FAV, "Review"), exist_ok=True)
    stamp = date.today().strftime("%y.%-m.%-d") if os.name != "nt" else f"{date.today():%y}.{date.today().month}.{date.today().day}"
    out = os.path.join(FAV, "Review", f"분류제안_{stamp}.md")
    lines = [f"# 새 북마크 폴더 제안 · {date.today()}", "",
             f"- 소스 `{os.path.basename(src)}` / 기준 `{os.path.basename(base)}` / 새 북마크 {st['total']}개",
             f"- JEV가 확신도 {st['threshold']} 이상으로 정한 것 {st['jev_kept']}개, Claude가 다시 판단한 것 {st['total'] - st['jev_kept']}개",
             f"- 비용: JEV ${st.get('jev_usd', 0)} · Claude ${st.get('claude_usd', 0)}", "",
             "| # | 북마크 | 제안 폴더 | 판단 | 확신도(JEV) | JEV 원래 답 |", "|---|---|---|---|---|---|"]
    who = {"jev": "JEV", "claude": "Claude", "jev-low": "확인 필요"}
    for i in items:
        r = res["answers"][i["id"]]
        lines.append(f"| {i['id']} | [{(i['title'] or i['url']).replace('|', '/')}]({i['url']}) | {leaves.get(r['label'], r['label'])} "
                     f"| {who[r['by']]} | {r['confidence']:.2f} | {r.get('jev_label', '')} |")
    lines += ["", "확인 후 \"분류제안 반영해줘\"라고 하면 출력 파일 생성 때 반영합니다. 틀린 줄은 제안 폴더 칸을 고쳐 두세요."]
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(json.dumps(st, ensure_ascii=False)); print("저장:", out)


if __name__ == "__main__":
    main()
