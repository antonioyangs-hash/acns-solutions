"""사이트맵의 쪽별 수정일(lastmod)을 본문 변경일에 맞춘다.

모든 쪽에 같은 날짜를 넣으면 구글이 수정일을 믿지 않으므로, <main> 본문이
바뀐 쪽만 날짜를 올린다. 이전 본문의 지문과 날짜는 lastmod.json에 보관한다.
"""
import datetime
import hashlib
import json
import os
import re

STORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")


def fingerprint(html):
    m = re.search(r"<main.*?</main>", html, re.S)
    text = re.sub(r"<(script|style).*?</\1>", " ", m[0] if m else html, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"최종 업데이트 [\d-]+", "", text)
    return hashlib.sha256(re.sub(r"\s+", " ", text).strip().encode()).hexdigest()[:16]


def apply(out, base):
    store = json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else {}
    kst = datetime.timezone(datetime.timedelta(hours=9))
    today = datetime.datetime.now(kst).date().isoformat()
    path = os.path.join(out, "sitemap.xml")
    xml = open(path, encoding="utf-8").read()
    new = {}

    def fix(m):
        rel = m[1][len(base) + 1:]
        if not rel or rel.endswith("/"):
            rel += "index.html"
        mark = fingerprint(open(os.path.join(out, rel), encoding="utf-8").read())
        old = store.get(rel)
        new[rel] = old if old and old[0] == mark else [mark, today]
        return f"<loc>{m[1]}</loc><lastmod>{new[rel][1]}</lastmod>"

    xml = re.sub(r"<loc>([^<]+)</loc><lastmod>[^<]*</lastmod>", fix, xml)
    open(path, "w", encoding="utf-8").write(xml)
    json.dump(new, open(STORE, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
