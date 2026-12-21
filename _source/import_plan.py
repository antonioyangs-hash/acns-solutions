# -*- coding: utf-8 -*-
"""콘텐츠 기획 엑셀(ACNS_8종_유튜브유사기능_조사분석_콘텐츠기획_*.xlsx)에서
제품별 '업무 질문' 데이터(plan.py)를 만든다.

사용: python _source/import_plan.py <엑셀 경로>

사이트에는 질문(제목안)·도입 문장(훅)·답변(내레이션 초안)·한 줄 요약(브로셔 문구)·
도입 전 확인(적용조건·검증사항)·연결 기능만 싣는다. 썸네일·캐릭터·장면 구성·
참고 영상(타사 자료)은 내부 제작 자료이므로 싣지 않는다(엑셀 '표현과반영조건' 기준).
"""
import os, re, sys, pprint
import openpyxl

SHEET_SLUG = {"Check-i": "docu-check-i", "Conversion": "docu-conversion", "Viewer": "docu-viewer",
              "Braille": "docu-braille", "AD": "docu-ad", "Filter": "docu-filter", "AI": "docu-ai", "R2": "docu-r2"}
PRIORITY = {"우선 제작": 1, "2차 후보": 2, "확장 후보": 3}

# 사이트 문맥에 맞지 않는 표현(제작용 캐릭터 등)만 고친다.
HOOK_FIX = {"AD-C04": "같은 서식의 같은 칸을 오늘도 다시 가리고 있습니까?"}
TEXT_FIX = [(r"(?<![제품])소개서", "제품소개서"), (r"Docu(?=[A-Z])", "Docu "), (r"\s+", " ")]


def clean(s):
    s = "" if s is None else str(s).replace("\n", " ")
    for a, b in TEXT_FIX:
        s = re.sub(a, b, s)
    return s.strip()


def norm(h):
    return "" if h is None else str(h).replace("\n", "").replace(" ", "")


def main(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    qa = {}
    for ws in wb:
        key = ws.title.replace(" 콘텐츠", "")
        if key not in SHEET_SLUG:
            continue
        rows = [r for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)]
        hi = next(i for i, r in enumerate(rows) if norm(r[0]) == "기획ID")
        hdr = [norm(h) for h in rows[hi]]
        items = []
        for r in rows[hi + 1:]:
            if not r[0]:
                continue
            d = dict(zip(hdr, r))
            pid = clean(d["기획ID"])
            items.append({
                "id": pid.lower(),
                "priority": PRIORITY.get(clean(d["편집우선순위"]), 3),
                "q": clean(d["제목안"]),
                "hook": HOOK_FIX.get(pid, clean(d["도입·훅문구"])),
                "a": clean(d["내레이션초안"]),
                "summary": clean(d["브로셔·소개서활용문구안"]),
                "check": [c.strip() for c in clean(d["적용조건·검증사항"]).split(";") if c.strip()],
            })
        items.sort(key=lambda x: (x["priority"], x["id"]))
        qa[SHEET_SLUG[key]] = items
    out = os.path.join(os.path.dirname(__file__), "plan.py")
    with open(out, "w", encoding="utf-8") as f:
        f.write("# -*- coding: utf-8 -*-\n# 자동 생성: _source/import_plan.py (원본: ACNS 8종 콘텐츠 기획 엑셀). 직접 고치지 말고 엑셀을 고친 뒤 다시 생성.\n")
        f.write("QA = " + pprint.pformat(qa, width=160, sort_dicts=False) + "\n")
    print(out, sum(len(v) for v in qa.values()), "items")


if __name__ == "__main__":
    main(sys.argv[1])
