"""
소스: bookmarks_26. 8. 31..html (새 북마크 2개의 ICON) / 기준: Gen_즐겨찾기_26.8.31.html
출력: Gen_즐겨찾기_26.11.20.html
작업(2026-11-20 사용자 확정 폴더 기준 + JEV 분류 제안 반영):
  - 이동 7: 착한가격업소→General mall, Adobe Acrobat 2개→Docs & office, NaturalReaders→Voice & sound,
            SciSpace·Gamma→Ai tools, 노션 템플릿(Jeremy)→Template & mockup
  - 추가 2: Design Systems Gallery→Design reference, MyRealTrip→Travel
"""
import os, re

_HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(_HERE, "Favorites", "SourceHTML", "bookmarks_26. 8. 31..html")
BASE = os.path.join(_HERE, "Favorites", "OutputHTML", "Gen_즐겨찾기_26.8.31.html")
DST = os.path.join(_HERE, "Favorites", "OutputHTML", "Gen_즐겨찾기_26.11.20.html")

lines = open(BASE, encoding="utf-8").read().split("\n")
src = open(SRC, encoding="utf-8").read()


def take(url):
    """기준 파일에서 URL의 북마크 줄을 빼서 돌려준다(앞 공백 제거)."""
    idx = [i for i, l in enumerate(lines) if f'HREF="{url}"' in l]
    assert len(idx) == 1, f"{url}: {len(idx)}개"
    return lines.pop(idx[0]).strip()


def from_source(url, title):
    m = re.search(r'<DT><A HREF="%s"[^>]*>[^<]*</A>' % re.escape(url), src)
    assert m, url
    return re.sub(r">[^<]*</A>$", f">{title}</A>", m.group(0))


def put(folder, tag):
    """폴더(H3 이름, & 는 &amp;) 목록의 끝에 넣는다."""
    name = folder.replace("&", "&amp;")
    h = [i for i, l in enumerate(lines) if re.search(r"<H3[^>]*>%s</H3>" % re.escape(name), l)]
    assert len(h) == 1, f"{folder}: {len(h)}개"
    i = h[0] + 1
    assert lines[i].strip() == "<DL><p>", lines[i]
    depth, j = 0, i
    while True:
        s = lines[j].strip()
        if s == "<DL><p>": depth += 1
        elif s == "</DL><p>":
            depth -= 1
            if depth == 0: break
        j += 1
    indent = " " * (len(lines[h[0]]) - len(lines[h[0]].lstrip()) + 4)
    lines.insert(j, indent + tag)


moves = [
    ("https://www.goodprice.go.kr/", "General mall"),
    ("https://acrobat.adobe.com/link/home/?x_api_client_id=acom_nav", "Docs & office"),
    ("https://acrobat.adobe.com/", "Docs & office"),
    ("https://www.naturalreaders.com/online/", "Voice & sound"),
    ("https://typeset.io/", "Ai tools"),
    ("https://gamma.app/", "Ai tools"),
    ("https://www.jeremykang.kr/ccbae780-0cfd-41ef-ba2d-eb9a42537c9d", "Template & mockup"),
]
for url, folder in moves:
    put(folder, take(url))

assert not any("oppadu.com/tools/design-systems-site" in l or "myrealtrip.com" in l for l in lines), "이미 있음"
put("Design reference", from_source("https://www.oppadu.com/tools/design-systems-site/", "Design Systems Gallery – 디자인 시스템 모음"))
put("Travel", from_source("https://www.myrealtrip.com/", "MyRealTrip – 여행·투어 예약"))

out = "\n".join(lines)
assert out.count("<DL><p>") == out.count("</DL><p>"), "DL 균형 깨짐"
assert out.count("<DT><A ") == open(BASE, encoding="utf-8").read().count("<DT><A ") + 2
open(DST, "w", encoding="utf-8").write(out)
print("저장:", DST, "북마크", out.count("<DT><A "), "폴더", out.count("<DT><H3"))
