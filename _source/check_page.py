"""업무 자가진단(check.html): 입력·업로드 없이 예/아니요만 고르는 점검표.
질문은 data.py KEYWORDS의 업무 단계·선택 기준(제품소개서 근거)에서만 가져온다."""
import html

E = html.escape
# (업무 가이드 slug, 분야, [질문 2개], 먼저 할 일)
AREAS = [
    ("e-record-damage-check", "전자기록물 검증", ["결재·생산 단계에서 손상 파일을 자동으로 걸러내고 있음", "암호 설정·빈 문서·관인 누락도 함께 검사하고 있음"], "검사 대상 파일 형식 목록부터 확정"),
    ("hwpx-pdfa-conversion", "문서 변환", ["HWP 문서를 HWPX 등 개방형 형식으로 한꺼번에 전환할 방법이 있음", "변환에 실패한 문서를 찾아 다시 변환하는 절차가 있음"], "전환 대상 문서의 범위와 형식부터 정리"),
    ("no-install-web-viewer", "문서 열람", ["별도 프로그램 설치 없이 브라우저에서 PDF를 열 수 있음", "열람 후 PC에 임시파일이 남는지 확인해 본 적이 있음"], "설치 없이 열리는지, PC에 무엇이 남는지부터 확인"),
    ("braille-obligation", "점자·접근성", ["요청이 오면 문서를 점자로 바로 제공할 수 있음", "점자 요청과 제공 실적을 기록하고 있음"], "점자 제공 대상 문서와 채널부터 파악"),
    ("print-masking", "개인정보 출력 보호", ["화면·인쇄·파일 저장 때 권한에 따라 개인정보가 가려짐", "누가 무엇을 출력했는지 이력이 남음"], "화면·인쇄·파일 중 개인정보가 나가는 경로부터 파악"),
    ("rag-document-parsing", "AI용 문서 정리", ["AI에 넣은 문서에서 표와 글상자가 빠지지 않는지 확인하고 있음", "AI 답변이 어느 문서 몇 쪽에서 나왔는지 확인할 수 있음"], "AI에 넣을 문서의 형식(HWP·PDF·오피스) 비율부터 파악"),
    ("n2sf-security-grade", "보안등급 분류", ["업무정보를 기밀·민감·공개로 나누는 기관 기준이 있음", "등급을 정한 근거와 승인 이력이 남음"], "기관의 등급 기준부터 문서로 정리"),
    ("secure-bulk-notice", "고지서·증명서 발급", ["발급 문서에서 개인정보 항목만 따로 보호하고 있음", "발급이 몰리는 기간에도 지연 없이 처리되고 있음"], "발급 서식에서 보호할 항목부터 표시"),
]
N = sum(len(a[2]) for a in AREAS)
DESC = f"전자기록물·변환·열람·점자·개인정보·AI·보안등급·대량 발급까지 {N}개 질문으로 우리 기관 전자문서 업무의 빈틈을 2분 안에 확인하는 무료 점검표. 가입·입력·파일 업로드 없음."

JS = r"""/* 업무 자가진단: 답변은 화면에서만 계산하며 저장·전송하지 않는다. 원본: _source/check_page.py */
(function () {
  "use strict";
  var form = document.getElementById("check"), out = document.getElementById("check-result");
  if (!form || !out) return;
  var areas = [].slice.call(form.querySelectorAll("fieldset")), btn = document.getElementById("check-go");
  function rows() { return [].slice.call(form.querySelectorAll("[role=radiogroup]")); }
  function picked(r) { var i = r.querySelector("input:checked"); return i && i.value; }
  btn.addEventListener("click", function () {
    var miss = rows().filter(function (r) { return !picked(r); });
    var msg = document.getElementById("check-msg");
    if (miss.length) {
      msg.textContent = "아직 답하지 않은 질문 " + miss.length + "개. 첫 질문으로 이동함.";
      miss[0].querySelector("input").focus();
      return;
    }
    msg.textContent = "";
    var weak = 0;
    areas.forEach(function (f) {
      var bad = [].slice.call(f.querySelectorAll("[role=radiogroup]")).filter(function (r) { return picked(r) !== "y"; }).length;
      var card = document.getElementById("r-" + f.id);
      card.hidden = !bad;
      if (bad) weak++;
      card.querySelector(".chip").textContent = bad === 2 ? "우선 점검" : "보완 필요";
    });
    document.getElementById("check-sum").textContent = weak
      ? "8개 분야 중 " + weak + "개 분야에 점검이 필요함"
      : "8개 분야 모두 기본 준비가 되어 있음";
    out.hidden = false;
    out.querySelector("h2").focus();
    document.dispatchEvent(new CustomEvent("acns:event", { detail: { name: "check_done" } }));
  });
  document.getElementById("check-print").addEventListener("click", function () { window.print(); });
  form.addEventListener("reset", function () { out.hidden = true; });
})();
"""

CSS = """
.ck fieldset{border:1px solid var(--line);border-radius:8px;padding:16px 20px;margin:0 0 16px;background:#fff}
.ck legend{font-weight:800;color:var(--ink);font-size:18px;padding:0 8px}
.ck .q{display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:space-between;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.ck .q:first-of-type{border-top:0}
.ck .q>span{flex:1 1 320px;color:var(--ink)}
.ck .opts{display:flex;gap:8px}
.ck .opts label{border:1px solid var(--bline);border-radius:999px;padding:6px 14px;cursor:pointer;white-space:nowrap}
.ck .opts label:has(input:checked){background:var(--tint);border-color:var(--blue);color:var(--deep);font-weight:800}
.ck .opts label:focus-within{outline:3px solid var(--blue);outline-offset:2px}
.ck button.btn,.share button{border:0;font-family:inherit;font-size:16px;cursor:pointer}
.ck button.sec{border:1px solid var(--line)}
#check-msg{color:var(--deep);font-weight:800;min-height:1.7em;margin:0}
#check-result[hidden],#check-result [hidden]{display:none}
.share{margin-top:12px;font-size:14px}
.share button{background:transparent;color:inherit;border:1px solid currentColor;border-radius:999px;padding:6px 16px;font-size:14px;font-weight:800}
@media print{header.site,footer,.skip,.cta,.share,.hero .btn,#check .acts,#check-print{display:none!important}.ck fieldset,.card{break-inside:avoid}}
"""

def page(g):
    """g = gen.py의 전역(head·foot·K·P·BASE 등)"""
    base, url = g["BASE"], g["BASE"] + "/check.html"
    title = "전자문서 업무 자가진단 2분 점검표 (공공기관·금융기관 무료) | ACNS"
    ld = {"@context": "https://schema.org", "@graph": [g["ORG"],
          {"@type": "WebApplication", "name": "전자문서 업무 자가진단", "url": url, "description": DESC, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "browserRequirements": "JavaScript", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "publisher": {"@id": g["HOME"] + "/#org"}},
          g["crumbs_ld"]([("ACNS 솔루션", f"{base}/index.html"), ("업무 자가진단", url)])]}
    f, r = "", ""
    n = 0
    for slug, name, qs, first in AREAS:
        k = g["K"][slug]
        p = g["P"][k["product"]]
        f += f'<fieldset id="{slug}"><legend>{E(name)}</legend>'
        for q in qs:
            n += 1
            opts = "".join(f'<label><input type="radio" name="q{n}" value="{v}"> {t}</label>' for v, t in (("y", "예"), ("n", "아니요"), ("u", "모름")))
            f += f'<div class="q"><span id="q{n}-t">{n}. {E(q)}</span><div class="opts" role="radiogroup" aria-labelledby="q{n}-t">{opts}</div></div>'
        f += "</fieldset>"
        r += f'<div class="card" id="r-{slug}" hidden><span class="chip soft"></span><h3>{E(name)}</h3><p>먼저 할 일: {E(first)}</p><p class="links"><a href="keywords/{slug}.html">{E(k["title"])}</a> · <a href="products/{p["slug"]}.html">{E(p["name"])}</a></p></div>'
    return g["head"](title, DESC, url, ld, 0) + f"""<main id="main" class="ck">
<div class="wrap crumb"><a href="index.html">ACNS 솔루션</a> › 업무 자가진단</div>
<div class="hero"><div class="wrap">
<span class="tag">무료 · 가입 없음 · 약 2분</span>
<h1>우리 기관 전자문서 업무,<br>어디부터 챙겨야 할까</h1>
<p class="def">{N}개 질문에 예·아니요로 답하면 먼저 점검할 분야와 첫 할 일 확인. 글 입력·파일 업로드 없음, 답변은 저장·전송하지 않음.</p>
</div></div>
<section aria-labelledby="h-ck"><div class="wrap">
<h2 id="h-ck">자가진단 질문 {N}개</h2>
<noscript><p class="lead">결과 계산에는 자바스크립트 필요. 질문은 인쇄해 점검표로 사용 가능.</p></noscript>
<form id="check" style="margin-top:20px">{f}
<p id="check-msg" role="status"></p>
<p class="acts"><button type="button" class="btn pri" id="check-go">결과 보기</button><button type="reset" class="btn sec">다시 하기</button></p></form>
</div></section>
<section id="check-result" aria-labelledby="h-cr" hidden><div class="wrap">
<h2 id="h-cr" tabindex="-1">진단 결과</h2>
<p class="answer" id="check-sum" style="margin:20px 0"></p>
<div class="grid">{r}</div>
<p style="margin-top:20px"><button type="button" class="btn sec" id="check-print">인쇄·PDF 저장</button></p>
<p class="updated">참고용 간이 점검으로, 법적 준수 여부나 인증 결과를 뜻하지 않음</p>
</div></section>
{g["cta"]("전자문서 업무")}
</main>
""" + g["foot"]().replace("</body>", '<script src="assets/check.js" defer></script>\n</body>')
