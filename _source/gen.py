# -*- coding: utf-8 -*-
import json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from data import *

OUT = sys.argv[1]
E = html.escape
P = {p["slug"]: p for p in PRODUCTS}
K = {k["slug"]: k for k in KEYWORDS}

CSS = """
:root{--blue:#246BEB;--navy:#102757;--deep:#1F58C0;--tint:#EBF2FD;--bline:#D7E5FB;--ink:#1F2123;--body:#494D52;--muted:#666B70;--surface:#F8F9FA;--alt:#F1F3F5;--line:#E5E8EB}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:Pretendard,"Pretendard Variable","Malgun Gothic","Noto Sans KR",sans-serif;font-weight:500;color:var(--body);background:#fff;line-height:1.7;font-size:16px}
a{color:var(--deep)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.skip{position:absolute;left:-999px;top:0;background:var(--navy);color:#fff;padding:8px 16px;z-index:10}
.skip:focus{left:8px}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
header.site{border-bottom:1px solid var(--line);background:#fff}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
header.site img{height:28px;width:auto;display:block}
header.site nav a{margin-left:20px;text-decoration:none;color:var(--ink);font-weight:500}
.crumb{font-size:14px;color:var(--muted);padding-top:16px;padding-bottom:0}
.crumb a{color:var(--muted)}
.hero{background:var(--navy);color:#fff;padding:56px 0 48px}
.hero .tag{display:inline-block;background:var(--blue);color:#fff;font-size:14px;padding:4px 12px;border-radius:999px;margin-bottom:16px}
.hero h1{font-weight:900;font-size:40px;line-height:1.25;margin:0 0 12px;color:#fff}
.hero .sub{font-size:20px;font-weight:800;margin:0 0 20px;color:#D7E5FB}
.hero .def{font-size:18px;max-width:780px;margin:0 0 28px;color:#fff}
.btn{display:inline-block;padding:12px 24px;border-radius:8px;text-decoration:none;font-weight:800;margin:0 8px 8px 0}
.btn.pri{background:var(--blue);color:#fff}
.btn.sec{background:#fff;color:var(--navy)}
section{padding:48px 0;border-bottom:1px solid var(--line)}
section:nth-of-type(even){background:var(--surface)}
h2{font-weight:800;font-size:26px;color:var(--ink);margin:0 0 8px;padding-bottom:8px;border-bottom:2px solid var(--bline);display:inline-block}
.lead{margin:12px 0 24px;color:var(--body)}
.answer{background:var(--tint);border:1px solid var(--bline);border-radius:8px;padding:20px 24px;font-size:18px;color:var(--ink)}
.answer strong{color:var(--deep)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:8px;padding:20px}
.card h3{font-weight:800;font-size:18px;color:var(--ink);margin:0 0 8px}
.card p{margin:0}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.metric{border:1px solid var(--line);border-radius:8px;padding:20px;background:#fff}
.metric dt{font-size:14px;color:var(--muted);font-weight:300}
.metric dd{margin:4px 0 0;font-weight:900;font-size:22px;color:var(--navy);line-height:1.35}
table{width:100%;border-collapse:collapse;background:#fff}
caption{text-align:left;font-size:14px;color:var(--muted);padding-bottom:8px}
th,td{border:1px solid var(--line);padding:12px 14px;text-align:left;vertical-align:top}
thead th{background:var(--navy);color:#fff;font-weight:800}
tbody tr:nth-child(even){background:var(--alt)}
ol.steps{counter-reset:s;list-style:none;padding:0;margin:0}
ol.steps li{counter-increment:s;position:relative;padding:12px 0 12px 52px;border-bottom:1px solid var(--line)}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:10px;width:36px;height:36px;border-radius:50%;background:var(--blue);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
ul.dot{padding-left:20px;margin:0}
ul.dot li{margin:6px 0}
details{background:#fff;border:1px solid var(--line);border-radius:8px;margin-bottom:12px}
summary{cursor:pointer;padding:16px 20px;font-weight:800;color:var(--ink)}
details p{margin:0;padding:0 20px 16px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.chips li a,.chips li span{display:inline-block;border:1px solid var(--bline);background:var(--tint);color:var(--deep);border-radius:999px;padding:6px 14px;text-decoration:none;font-size:15px}
.cta{background:var(--tint)!important;text-align:center}
.cta p{font-size:18px;color:var(--ink)}
footer{padding:32px 0;font-size:13px;color:var(--muted);font-weight:300}
footer p{margin:4px 0}
.updated{font-size:14px;color:var(--muted);font-weight:300;margin-top:16px}
@media (max-width:640px){.hero h1{font-size:30px}.hero .sub{font-size:17px}h2{font-size:22px}header.site nav{display:none}th,td{padding:10px}}
.pcards{list-style:none;padding:0;margin:8px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}
.pcard{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px;transition:border-color .15s}
.pcard:hover,.pcard:focus-within{border-color:var(--blue)}
.pcard h3{font-weight:800;font-size:20px;margin:12px 0 4px;line-height:1.3}
.pcard h3 a{color:var(--ink);text-decoration:none}
.pcard h3 a::after{content:"";position:absolute;inset:0;border-radius:12px}
.pcard h3 small{font-weight:500;font-size:14px;color:var(--muted)}
.pcard .ko{margin:0 0 16px;color:var(--body);font-size:15px;line-height:1.5;flex:1}
.chip{align-self:flex-start;display:inline-block;background:var(--tint);color:var(--deep);border:1px solid var(--bline);border-radius:999px;padding:2px 10px;font-size:13px}
.chip.soft{margin-bottom:8px}
.pm{margin:0 0 16px;padding:12px 0 0;border-top:1px solid var(--line)}
.pm dt{font-size:13px;color:var(--muted);font-weight:300}
.pm dd{margin:2px 0 0;font-weight:900;font-size:22px;overflow-wrap:anywhere;color:var(--navy);line-height:1.35}
.pcard .links{position:relative;z-index:1;display:flex;gap:8px;margin:0}
.pcard .links a{flex:1;text-align:center;padding:8px 0;border-radius:8px;font-size:14px;font-weight:800;text-decoration:none}
.pcard .links .go{background:var(--blue);color:#fff}
.pcard .links .ext{border:1px solid var(--line);color:var(--navy);background:#fff}
.qgrid .card{display:flex;flex-direction:column}
.qgrid .card h3 a{color:var(--ink);text-decoration:none}
.qgrid .card:hover{border-color:var(--blue)}
.fcards,.ccards,.lcards,.scards,.kcards{list-style:none;padding:0;margin:20px 0 0;display:grid;gap:16px}
.fcards{grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.fcard,.ccard,.lcard,.scard,.kcard{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px}
.fcard .num{display:block;font-weight:900;font-size:22px;color:var(--blue);line-height:1}
.fcard h3{font-weight:800;font-size:18px;color:var(--ink);margin:10px 0 8px}
.fcard ul{margin:0;padding-left:18px}
.fcard li{margin:4px 0;font-size:15px;line-height:1.5}
.ccards{grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.ccard p,.scard p{margin:10px 0 0;color:var(--ink);line-height:1.55}
.lcards{grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}
.lcard{display:flex;flex-direction:column;gap:6px;position:relative}
.lcard:hover,.lcard:focus-within,.kcard:hover{border-color:var(--blue)}
.lcard .lab,.kcard .lab{font-size:13px;color:var(--muted);font-weight:300}
.lcard a{font-weight:800;color:var(--deep);text-decoration:none}
.lcard a::after{content:"";position:absolute;inset:0;border-radius:12px}
.scards{grid-template-columns:repeat(auto-fill,minmax(200px,1fr));counter-reset:none}
.scard{border-top:4px solid var(--blue)}
.scard .num{font-weight:900;font-size:14px;color:var(--blue);letter-spacing:.04em}
.kcards{grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.kcard{display:flex;flex-direction:column}
.kcard h3{font-weight:800;font-size:18px;color:var(--ink);margin:0 0 6px}
.kcard .q{margin:0 0 16px;font-size:15px;line-height:1.5;flex:1}
.kcard .ans{margin:0;padding:12px;border-radius:8px;background:var(--tint);border:1px solid var(--bline);display:flex;flex-direction:column}
.kcard .ans strong{font-weight:900;font-size:18px;color:var(--navy);overflow-wrap:anywhere}
.tl{margin:0 0 16px;padding-left:18px;font-size:14px;line-height:1.5}
.tl li{margin:3px 0}
.pcard:has(.tl) .ko{flex:0}
.pcards .tl{flex:1}
@media (prefers-reduced-motion:reduce){.pcard{transition:none}}
.video{position:relative;margin-top:20px;aspect-ratio:16/9;max-width:880px;border-radius:12px;overflow:hidden;background:#0b1b3a}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
"""

def head(title, desc, url, ld, depth, video=False):
    pre = "../" * depth
    frame = "https://www.youtube-nocookie.com" if video else "'none'"
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; font-src https://cdn.jsdelivr.net; base-uri 'none'; form-action 'none'; object-src 'none'; frame-src {frame}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{ALT if url.endswith("/index.html") and "/en/" not in url else ""}<link rel="alternate" type="application/rss+xml" title="ACNS 전자문서 솔루션" href="{BASE}/rss.xml">
<meta name="robots" content="index,follow,max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="(주)에이씨엔에스(ACNS)">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{pre}assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header class="site"><div class="wrap">
<a href="{pre}index.html"><img src="{pre}assets/logo-horizontal-kr.png" alt="에이씨엔에스(ACNS)" width="166" height="28"></a>
<nav aria-label="주요 메뉴"><a href="{pre}index.html">솔루션 전체</a><a href="{pre}index.html#topics">이슈 키워드</a><a href="{pre}index.html#questions">업무 가이드</a><a href="{HOME}">ACNS 홈페이지</a><a href="{CONTACT}">도입 문의</a><a href="{pre}en/index.html" hreflang="en" lang="en">English</a></nav>
</div></header>
"""

def foot():
    return f"""<footer><div class="wrap">
<p>(주)에이씨엔에스(ACNS) · 전자문서의 가치를 설계하는 기업 · <a href="{HOME}">{HOME.replace('https://','')}</a> · {EMAIL} · <a href="{YOUTUBE}">유튜브 채널</a></p>
<p>© 2026 ACNS Corporation. All rights reserved. 본 문서에 포함된 모든 정보는 ACNS Corporation의 자산이며, 사전 서면 동의 없이 무단으로 복제, 배포, 수정할 수 없습니다.</p>
</div></footer>
</body></html>"""

ALT = f'<link rel="alternate" hreflang="ko" href="{BASE}/index.html">\n<link rel="alternate" hreflang="en" href="{BASE}/en/index.html">\n'

ORG = {"@type": "Organization", "@id": HOME + "/#org", "name": "(주)에이씨엔에스", "alternateName": ["ACNS", "에이씨엔에스"], "url": HOME, "email": EMAIL, "sameAs": [YOUTUBE], "slogan": "전자문서의 가치를 설계하는 기업"}

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def faq_html(faq):
    return "\n".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)

def detail_url(p):
    return p.get("detail") or LINEUP

def detail_label(p):
    return "상세 자료 보기 (ACNS 홈페이지)" if p.get("detail") else "ACNS 홈페이지 솔루션 라인업"

def cta(name):
    return f"""<section class="cta" aria-labelledby="cta-h"><div class="wrap">
<h2 id="cta-h">{E(name)} 도입 상담</h2>
<p>기관 문서로 직접 확인 · 도입 범위·조건 협의</p>
<a class="btn pri" href="{CONTACT}">도입 문의하기</a><a class="btn sec" href="{HOME}" style="border:1px solid var(--line)">ACNS 홈페이지</a><a class="btn sec" href="{YOUTUBE}" style="border:1px solid var(--line)">영상으로 보기</a>
</div></section>"""

def video_ld(p, page_url):
    v = VIDEOS[p["slug"]]
    return {"@type": "VideoObject", "name": v["title"], "description": p["definition"], "thumbnailUrl": f"https://i.ytimg.com/vi/{v['long']}/hqdefault.jpg", "uploadDate": VIDEO_DATE, "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['long']}", "url": f"https://www.youtube.com/watch?v={v['long']}", "inLanguage": "ko", "publisher": {"@id": HOME + "/#org"}, "isPartOf": {"@id": page_url}}

def video_html(p, hid="h-video"):
    v = VIDEOS[p["slug"]]
    return f"""<section aria-labelledby="{hid}"><div class="wrap">
<h2 id="{hid}">영상으로 보기</h2>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v['long']}?rel=0" title="{E(v['title'])}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" sandbox="allow-scripts allow-same-origin allow-presentation allow-popups"></iframe></div>
<p class="updated"><a href="https://www.youtube.com/watch?v={v['long']}">유튜브에서 보기</a> · <a href="https://www.youtube.com/shorts/{v['short']}">1분 쇼츠로 보기</a> · <a href="{YOUTUBE}">ACNS 유튜브 채널</a></p>
</div></section>
"""

def product_page(p):
    url = f"{BASE}/products/{p['slug']}.html"
    k = K[p["kw"]]
    full = f"{p['name']} {p['ver']}"
    title = f"{p['name']} | {p['ko']} - ACNS"
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "SoftwareApplication", "name": f"ACNS {p['name']}", "alternateName": [p["name"], p["ko"]], "softwareVersion": p["ver"], "applicationCategory": "BusinessApplication", "applicationSubCategory": p["cat"], "operatingSystem": "Server", "description": p["definition"], "url": url, "sameAs": [detail_url(p)] if p.get("detail") else [], "publisher": {"@id": HOME + "/#org"}, "audience": {"@type": "Audience", "audienceType": "정부부처, 공공기관, 금융기관"}, "featureList": [f"{a}: {b}" for a, b in p["features"]]},
        faq_ld(p["faq"]),
        crumbs_ld([("ACNS 솔루션", f"{BASE}/index.html"), (p["name"], url)]), video_ld(p, url)]}
    s = head(title, p["meta"], url, ld, 1, video=True)
    s += f"""<main id="main">
<div class="wrap crumb"><a href="../index.html">ACNS 솔루션</a> › {E(p['name'])}</div>
<div class="hero"><div class="wrap">
<span class="tag">{E(p['stage'])} · {E(p['cat'])}</span>
<h1>{E(full)}</h1>
<p class="sub">{E(p['ko'])}</p>
<p class="def">{E(p['definition'])}</p>
<a class="btn pri" href="{detail_url(p)}">{detail_label(p)}</a><a class="btn sec" href="{CONTACT}">도입 문의하기</a>
</div></div>

{video_html(p)}
<section aria-labelledby="h-metrics"><div class="wrap">
<h2 id="h-metrics">핵심 수치·인증</h2>
<dl class="metrics" style="margin-top:20px">{''.join(f'<div class="metric"><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in p['metrics'])}</dl>
<p class="updated">기준: {E(p['name'])} {E(p['ver'])} 제품소개서(2026.12.) · 시험 수치는 해당 시험 조건 기준</p>
</div></section>

<section aria-labelledby="h-prob"><div class="wrap">
<h2 id="h-prob">해결하는 업무 문제</h2>
<div class="grid" style="margin-top:20px">{''.join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in p['problems'])}</div>
</div></section>

<section aria-labelledby="h-feat"><div class="wrap">
<h2 id="h-feat">주요 기능</h2>
<ol class="fcards">{''.join(f'<li class="fcard"><span class="num" aria-hidden="true">{i+1:02d}</span><h3>{E(a)}</h3><ul>{"".join(f"<li>{E(x.strip())}</li>" for x in b.split("·") if False) or "".join(f"<li>{E(x.strip())}</li>" for x in b.split(" · "))}</ul></li>' for i, (a, b) in enumerate(p['features']))}</ol>
</div></section>

<section aria-labelledby="h-case"><div class="wrap">
<h2 id="h-case">적용 사례</h2>
<ul class="ccards">{''.join(f'<li class="ccard"><span class="chip">적용</span><p>{E(c)}</p></li>' for c in p['cases'])}</ul>
</div></section>

<section aria-labelledby="h-more"><div class="wrap">
<h2 id="h-more">상세 자료</h2>
<p class="lead">ACNS 공식 홈페이지(acns.co.kr) 연결</p>
<ul class="lcards">
<li class="lcard"><span class="lab">제품 상세</span><a href="{detail_url(p)}">{detail_label(p)}</a></li>
<li class="lcard"><span class="lab">제품 브로슈어</span><a href="{BROCHURE}">브로슈어 보기</a></li>
<li class="lcard"><span class="lab">업무 가이드</span><a href="../keywords/{k['slug']}.html">{E(k['title'])}</a></li>
<li class="lcard"><span class="lab">도입 상담</span><a href="{CONTACT}">도입 문의하기</a></li>
</ul>
</div></section>

<section aria-labelledby="h-faq"><div class="wrap">
<h2 id="h-faq">자주 묻는 질문</h2>
<div style="margin-top:20px">{faq_html(p['faq'])}</div>
</div></section>

<section aria-labelledby="h-rel"><div class="wrap">
<h2 id="h-rel">함께 찾는 주제</h2>
<ul class="chips" style="margin-top:20px">{''.join(f'<li><a href="../topics/{t["slug"]}.html">#{E(t["kw"])}</a></li>' for t in topics_for(p['slug']))}<li><a href="../keywords/{k['slug']}.html">{E(k['title'])}</a></li>{''.join(f'<li><span>{E(w)}</span></li>' for w in k['kws'])}</ul>
<p class="updated">ACNS Trust Suite 다른 제품: {' · '.join(f'<a href="{o["slug"]}.html">{E(o["name"])}</a>' for o in PRODUCTS if o is not p)}</p>
</div></section>
{cta(p['name'])}
</main>
"""
    return s + foot()

def keyword_page(k):
    p = P[k["product"]]
    url = f"{BASE}/keywords/{k['slug']}.html"
    title = f"{k['title']} | ACNS {p['name']}"
    desc = k["answer"][:150]
    faq = [(k["q"], k["answer"])] + p["faq"][:2]
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "Article", "headline": k["title"], "description": k["answer"], "inLanguage": "ko", "dateModified": UPDATED, "author": {"@id": HOME + "/#org"}, "publisher": {"@id": HOME + "/#org"}, "about": {"@type": "SoftwareApplication", "name": f"ACNS {p['name']}", "url": f"{BASE}/products/{p['slug']}.html"}, "keywords": ", ".join(k["kws"])},
        {"@type": "HowTo", "name": k["title"], "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(k["steps"])]},
        faq_ld(faq),
        crumbs_ld([("ACNS 솔루션", f"{BASE}/index.html"), (k["title"], url)]), video_ld(p, url)]}
    s = head(title, desc, url, ld, 1, video=True)
    s += f"""<main id="main">
<div class="wrap crumb"><a href="../index.html">ACNS 솔루션</a> › {E(k['title'])}</div>
<div class="hero"><div class="wrap">
<span class="tag">업무 가이드</span>
<h1>{E(k['title'])}</h1>
<p class="def">{E(k['q'])}</p>
</div></div>

<section aria-labelledby="h-ans"><div class="wrap">
<h2 id="h-ans">결론</h2>
<p class="answer" style="margin-top:20px">{E(k['answer']).replace(E('ACNS ' + p['name']), '<strong>ACNS ' + E(p['name']) + '</strong>')}</p>
</div></section>

<section aria-labelledby="h-why"><div class="wrap">
<h2 id="h-why">왜 지금 필요한가</h2>
<ul class="ccards">{''.join(f'<li class="ccard"><span class="chip">배경</span><p>{E(w)}</p></li>' for w in k['why'])}</ul>
</div></section>

<section aria-labelledby="h-steps"><div class="wrap">
<h2 id="h-steps">추진 절차</h2>
<ol class="scards">{''.join(f'<li class="scard"><span class="num">STEP {i+1}</span><p>{E(t)}</p></li>' for i, t in enumerate(k['steps']))}</ol>
</div></section>

<section aria-labelledby="h-crit"><div class="wrap">
<h2 id="h-crit">솔루션 선택 기준</h2>
<ul class="kcards">{''.join(f'<li class="kcard"><h3>{E(a)}</h3><p class="q">{E(b)}</p><p class="ans"><span class="lab">ACNS {E(p["name"])}</span><strong>{E(c)}</strong></p></li>' for a, b, c in k['criteria'])}</ul>
<p class="updated">기준: ACNS 제품소개서(2026.12.) · 최종 업데이트 {UPDATED}</p>
</div></section>

<section aria-labelledby="h-prod"><div class="wrap">
<h2 id="h-prod">관련 솔루션</h2>
<div class="card" style="margin-top:20px"><h3><a href="../products/{p['slug']}.html">{E(p['name'])} {E(p['ver'])} · {E(p['ko'])}</a></h3><p>{E(p['definition'])}</p><p style="margin-top:12px"><a class="btn pri" href="{detail_url(p)}">{detail_label(p)}</a><a class="btn sec" style="border:1px solid var(--line)" href="../products/{p['slug']}.html">제품 요약 보기</a></p></div>
</div></section>

{video_html(p)}
<section aria-labelledby="h-faq"><div class="wrap">
<h2 id="h-faq">자주 묻는 질문</h2>
<div style="margin-top:20px">{faq_html(faq)}</div>
<ul class="chips" style="margin-top:20px">{''.join(f'<li><span>{E(w)}</span></li>' for w in k['kws'])}</ul>
</div></section>
{cta(p['name'])}
</main>
"""
    return s + foot()

def topics_for(slug):
    return [t for t in TOPICS if any(i[0] == slug for i in t["items"])]

def topic_page(t):
    url = f"{BASE}/topics/{t['slug']}.html"
    title = f"{t['title']} | ACNS"
    desc = t["lead"][:150]
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "CollectionPage", "name": t["title"], "description": t["lead"], "inLanguage": "ko", "dateModified": UPDATED, "keywords": ", ".join(t["alt"]), "publisher": {"@id": HOME + "/#org"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"ACNS {P[s]['name']}", "url": f"{BASE}/products/{s}.html", "description": d} for i, (s, r, d) in enumerate(t["items"])]}},
        faq_ld(t["faq"]),
        crumbs_ld([("ACNS 솔루션", f"{BASE}/index.html"), (t["title"], url)])]}
    s = head(title, desc, url, ld, 1)
    cards = "".join(f'''<li class="pcard"><span class="chip">{E(r)}</span><h3><a href="../products/{s}.html">{E(P[s]["name"])} <small>{E(P[s]["ver"])}</small></a></h3><p class="ko">{E(P[s]["ko"])}</p><ul class="tl">{"".join(f"<li>{E(x)}</li>" for x in d.split(" · "))}</ul><p class="links"><a class="go" href="../products/{s}.html" aria-label="{E(P[s]["name"])} 제품 요약">제품 요약</a><a class="ext" href="{detail_url(P[s])}" aria-label="{E(P[s]["name"])} 상세 자료">{"상세 자료" if P[s].get("detail") else "라인업"}</a></p></li>''' for s, r, d in t["items"])
    guides = "".join(f'<li><a href="../keywords/{P[s]["kw"]}.html">{E(K[P[s]["kw"]]["title"])}</a></li>' for s, r, d in t["items"])
    s += f"""<main id="main">
<div class="wrap crumb"><a href="../index.html">ACNS 솔루션</a> › {E(t['title'])}</div>
<div class="hero"><div class="wrap">
<span class="tag">이슈 키워드 · {E(t['kw'])}</span>
<h1>{E(t['title'])}</h1>
<p class="def">{E(t['lead'])}</p>
<a class="btn pri" href="{CONTACT}">도입 문의하기</a>
</div></div>

<section aria-labelledby="h-basis"><div class="wrap">
<h2 id="h-basis">배경</h2>
<p class="answer" style="margin-top:20px">{E(t['basis'])}</p>
</div></section>

<section aria-labelledby="h-map"><div class="wrap">
<h2 id="h-map">{E(t['kw'])} 대응 ACNS 솔루션 {len(t['items'])}종</h2>
<ul class="pcards">{cards}</ul>
</div></section>

<section aria-labelledby="h-guide"><div class="wrap">
<h2 id="h-guide">관련 업무 가이드</h2>
<ul class="chips" style="margin-top:20px">{guides}</ul>
</div></section>

<section aria-labelledby="h-faq"><div class="wrap">
<h2 id="h-faq">자주 묻는 질문</h2>
<div style="margin-top:20px">{faq_html(t['faq'])}</div>
<ul class="chips" style="margin-top:20px">{''.join(f'<li><span>{E(w)}</span></li>' for w in t['alt'])}</ul>
<p class="updated">기준: ACNS 제품소개서(2026.12.) · 최종 업데이트 {UPDATED}</p>
</div></section>
{cta('ACNS 솔루션')}
</main>
"""
    return s + foot()

def index_page():
    url = f"{BASE}/index.html"
    title = "ACNS 전자문서 솔루션 | 공공기관·금융기관 전자문서 검증·변환·열람·보호·접근성"
    desc = "(주)에이씨엔에스(ACNS) Trust Suite 8종. 전자기록물 검증, PDF 변환, 무설치 뷰어, 전자점자, 개인정보 마스킹, RAG 문서 구조화, 업무정보 보안등급 자동 추천, 보안 전자문서 발급."
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "ItemList", "name": "ACNS Trust Suite", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"ACNS {p['name']}", "url": f"{BASE}/products/{p['slug']}.html", "description": p["definition"]} for i, p in enumerate(PRODUCTS)]}]}
    stages = ["생산·검증", "변환", "추천·정제", "보호·발급", "열람·접근성"]
    s = head(title, desc, url, ld, 0)
    cards = "".join(f'''<li class="pcard"><span class="chip">{E(p["stage"])}</span><h3><a href="products/{p["slug"]}.html">{E(p["name"])} <small>{E(p["ver"])}</small></a></h3><p class="ko">{E(p["ko"])}</p><dl class="pm"><dt>{E(p["hl"][0])}</dt><dd>{E(p["hl"][1])}</dd></dl><p class="links"><a class="go" href="products/{p["slug"]}.html" aria-label="{E(p["name"])} 제품 요약">제품 요약</a><a class="ext" href="{detail_url(p)}" aria-label="{E(p["name"])} 상세 자료(ACNS 홈페이지)">{"상세 자료" if p.get("detail") else "라인업"}</a></p></li>''' for p in sorted(PRODUCTS, key=lambda x: stages.index(x["stage"])))
    rows = "".join(f'<tr><th scope="row"><a href="products/{p["slug"]}.html">{E(p["name"])}</a></th><td>{E(p["ko"])}</td><td>{E(p["stage"])}</td><td>{E(p["metrics"][0][0])} {E(p["metrics"][0][1])}</td><td><a href="{detail_url(p)}">{"acns.co.kr" if p.get("detail") else "라인업"}</a></td></tr>' for p in PRODUCTS)
    s += f"""<main id="main">
<div class="hero"><div class="wrap">
<span class="tag">ACNS Trust Suite 2027</span>
<h1>공공·금융 전자문서,<br>검증부터 열람까지 한 번에</h1>
<p class="def">(주)에이씨엔에스(ACNS)는 전자문서의 검증·변환·열람·접근성·개인정보 보호를 하나의 구조로 설계하는 전자문서 솔루션 기업입니다. 정부부처·공공기관·금융기관을 주요 고객으로 8종 솔루션을 제공합니다.</p>
<a class="btn pri" href="{CONTACT}">도입 문의하기</a><a class="btn sec" href="{YOUTUBE}">유튜브 채널</a>
</div></div>

<section aria-labelledby="h-list"><div class="wrap">
<h2 id="h-list">솔루션 8종</h2>
<p class="lead">문서 처리 단계: {' → '.join(stages)}</p>
<ul class="pcards">{cards}</ul>
</div></section>

<section id="topics" aria-labelledby="h-t"><div class="wrap">
<h2 id="h-t">이슈 키워드로 찾기</h2>
<div class="grid qgrid" style="margin-top:20px">{''.join(f'<div class="card"><span class="chip soft">{E(t["kw"])}</span><h3><a href="topics/{t["slug"]}.html">{E(t["title"])}</a></h3><p>{" · ".join(E(P[s]["name"]) for s, r, d in t["items"])}</p></div>' for t in TOPICS)}</div>
</div></section>

<section id="questions" aria-labelledby="h-q"><div class="wrap">
<h2 id="h-q">업무별로 찾기</h2>
<div class="grid qgrid" style="margin-top:20px">{''.join(f'<div class="card"><span class="chip soft">업무 가이드</span><h3><a href="keywords/{k["slug"]}.html">{E(k["title"])}</a></h3><p>{E(k["q"])}</p></div>' for k in KEYWORDS)}</div>
</div></section>
{cta('ACNS 솔루션')}
</main>
"""
    return s + foot()

def en_page():
    url = f"{BASE}/en/index.html"
    title = "ACNS Document Solutions | Electronic Document Validation, Conversion, Viewing, Privacy & Accessibility"
    desc = "ACNS builds electronic document solutions for government, public and financial institutions in Korea: records validation, HWP/PDF conversion, no-install viewer, braille, personal data masking, RAG parsing, security grading and secure PDF issuance."
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "Organization", "@id": HOME + "/#org", "name": "ACNS Co., Ltd.", "alternateName": ["ACNS", "(주)에이씨엔에스"], "url": HOME, "email": EMAIL, "sameAs": [YOUTUBE]},
        {"@type": "ItemList", "name": "ACNS Trust Suite", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"ACNS {P[s]['name']}", "description": d} for i, (s, h, d, v) in enumerate(EN_PRODUCTS)]}]}
    cards = "".join(f'<div class="card"><span class="chip soft">{E(P[s]["name"])} {E(P[s]["ver"])}</span><h3>{E(h)}</h3><p>{E(d)}</p><p class="links"><a href="{v}">Watch the video (English subtitles)</a> · <a href="../products/{s}.html" hreflang="ko">Korean page</a></p></div>' for s, h, d, v in EN_PRODUCTS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; font-src https://cdn.jsdelivr.net; base-uri 'none'; form-action 'none'; object-src 'none'; frame-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="ko" href="{BASE}/index.html">
<meta name="robots" content="index,follow,max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="../assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a href="index.html"><img src="../assets/logo-horizontal-kr.png" alt="ACNS" width="166" height="28"></a>
<nav aria-label="Main menu"><a href="../index.html" hreflang="ko">한국어</a><a href="{YOUTUBE}">YouTube</a><a href="mailto:{EMAIL}">Contact</a></nav>
</div></header>
<main id="main">
<div class="hero"><div class="wrap">
<span class="tag">ACNS Trust Suite 2027</span>
<h1>Electronic documents for the public sector,<br>from validation to viewing</h1>
<p class="def">ACNS Co., Ltd. is a Korean electronic document company. We design validation, conversion, viewing, accessibility and personal data protection as one structure, serving government, public and financial institutions with 8 solutions.</p>
<a class="btn pri" href="mailto:{EMAIL}">Contact us</a><a class="btn sec" href="{YOUTUBE}">YouTube channel (English subtitles)</a>
</div></div>
<section aria-labelledby="h-list"><div class="wrap">
<h2 id="h-list">8 solutions</h2>
<p class="lead">Product names are official. Detailed product pages are in Korean.</p>
<div class="grid" style="margin-top:20px">{cards}</div>
</div></section>
<section class="cta" aria-labelledby="cta-h"><div class="wrap">
<h2 id="cta-h">Talk to us</h2>
<p>Email {EMAIL} · Phone +82-70-8803-2018 · <a href="{HOME}">{HOME.replace('https://','')}</a> (Korean)</p>
</div></section>
</main>
<footer><div class="wrap">
<p>ACNS Co., Ltd. · <a href="{HOME}">{HOME.replace('https://','')}</a> · {EMAIL} · <a href="{YOUTUBE}">YouTube</a></p>
<p>© 2026 ACNS Corporation. All rights reserved.</p>
</div></footer>
</body></html>"""

def llms():
    L = ["# (주)에이씨엔에스(ACNS) 전자문서 솔루션", "",
         "> ACNS는 정부부처·공공기관·금융기관을 위한 전자문서 검증·변환·열람·접근성·개인정보 보호 솔루션 기업입니다. 아래 8종 솔루션(ACNS Trust Suite)을 제공합니다.", "",
         f"- 홈페이지: {HOME}", f"- 문의: {EMAIL}", f"- 유튜브: {YOUTUBE}", "", "## 제품"]
    for p in PRODUCTS:
        L.append(f"- [ACNS {p['name']} {p['ver']}]({BASE}/products/{p['slug']}.html): {p['definition']}")
    L += ["", "## 이슈 키워드별 솔루션"]
    for t in TOPICS:
        L.append(f"- [{t['title']}]({BASE}/topics/{t['slug']}.html): {t['lead']} 해당 제품: " + ", ".join(f"ACNS {P[s]['name']}({r})" for s, r, d in t["items"]))
    L += ["", "## 업무 가이드"]
    for k in KEYWORDS:
        L.append(f"- [{k['title']}]({BASE}/keywords/{k['slug']}.html): {k['answer']}")
    return "\n".join(L) + "\n"

def sitemap():
    urls = [f"{BASE}/index.html", f"{BASE}/en/index.html"] + [f"{BASE}/products/{p['slug']}.html" for p in PRODUCTS] + [f"{BASE}/keywords/{k['slug']}.html" for k in KEYWORDS] + [f"{BASE}/topics/{t['slug']}.html" for t in TOPICS]
    body = "".join(f"<url><loc>{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'

def w(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)

w("assets/style.css", CSS.strip() + "\n")
w("index.html", index_page())
w("en/index.html", en_page())
for p in PRODUCTS: w(f"products/{p['slug']}.html", product_page(p))
for k in KEYWORDS: w(f"keywords/{k['slug']}.html", keyword_page(k))
for t in TOPICS: w(f"topics/{t['slug']}.html", topic_page(t))
w("llms.txt", llms())
w(".nojekyll", "")
w("sitemap.xml", sitemap())
w("robots.txt", f"User-agent: *\nAllow: /\n\n# AI 검색·답변 크롤러 허용\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\nUser-agent: ChatGPT-User\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: Claude-SearchBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\nUser-agent: Yeti\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("ok")

def rss():
    from email.utils import format_datetime
    from datetime import datetime, timezone
    d = format_datetime(datetime.fromisoformat(UPDATED + "T09:00:00+09:00"))
    items = []
    for p in PRODUCTS:
        items.append((f"ACNS {p['name']} {p['ver']} · {p['ko']}", f"{BASE}/products/{p['slug']}.html", p["definition"]))
    for t in TOPICS:
        items.append((t["title"], f"{BASE}/topics/{t['slug']}.html", t["lead"]))
    for k in KEYWORDS:
        items.append((k["title"], f"{BASE}/keywords/{k['slug']}.html", k["answer"]))
    body = "".join(f"<item><title>{E(a)}</title><link>{b}</link><guid>{b}</guid><description>{E(c)}</description><pubDate>{d}</pubDate></item>\n" for a, b, c in items)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
<title>ACNS 전자문서 솔루션</title>
<link>{BASE}/</link>
<atom:link href="{BASE}/rss.xml" rel="self" type="application/rss+xml"/>
<description>(주)에이씨엔에스(ACNS) 전자문서 솔루션 8종, 이슈 키워드, 업무 가이드</description>
<language>ko</language>
<lastBuildDate>{d}</lastBuildDate>
{body}</channel>
</rss>
'''

w("rss.xml", rss())
