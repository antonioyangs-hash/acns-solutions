/* ACNS 솔루션 안내 사이트 방문 통계 (구글 애널리틱스 GA4)
   원본: _source/stats.js → gen.py가 assets/stats.js로 복사
   - page_view     : 페이지 조회 (GA4 기본)
   - content_read  : 화면 가운데에 놓고 실제로 읽은 본문 항목과 시간(초)
   - stay_reached  : 실제 체류 10초·30초·1분·3분 도달
   - faq_open      : 펼쳐 본 질문
   - contact_click : 도입 문의·이메일 클릭
   - share_click   : 링크 공유·복사
   - check_done    : 자가진단 결과 보기(답변 내용은 보내지 않음)
   - video_click   : 유튜브 영상·채널로 이동
   - video_play    : 본문 영상 재생기 누름(영상마다 1회)
   실제 체류 = 탭이 보이는 상태이고 최근 30초 안에 조작이 있던 시간만 합산 */
(function () {
  "use strict";
  var ID = "G-CKT65QMS1H", HOST = "solutions.acns.co.kr", OFF_KEY = "acns-stats-off";
  var IDLE_MS = 30000, MIN_READ = 3, UNIT = "li.qa, details[open], section, .hero";
  var STAYS = [[10, "1) 10초 이상"], [30, "2) 30초 이상"], [60, "3) 1분 이상"], [180, "4) 3분 이상"]];
  var en = document.documentElement.lang === "en", ja = document.documentElement.lang === "ja";
  function T(k, e, j) { return ja ? j : (en ? e : k); }

  function isOff() { try { return localStorage.getItem(OFF_KEY) === "1"; } catch (e) { return false; } }
  function setOff(v) { try { v ? localStorage.setItem(OFF_KEY, "1") : localStorage.removeItem(OFF_KEY); } catch (e) {} }

  // 하단 안내와 수집 거부 버튼
  function notice() {
    var box = document.querySelector("footer .wrap");
    if (!box) return;
    var p = document.createElement("p"), b = document.createElement("button");
    p.appendChild(document.createTextNode(T(
      "이 사이트는 방문 통계(조회 페이지·체류 시간) 확인을 위해 구글 애널리틱스 쿠키를 사용합니다. ",
      "This site uses Google Analytics cookies to measure visits and reading time. ",
      "当サイトでは、閲覧ページや滞在時間などのアクセス状況を把握するため、Googleアナリティクスのクッキーを使用しています。")));
    b.type = "button";
    b.className = "stats-toggle";
    b.textContent = isOff() ? T("통계 수집 꺼짐 · 다시 켜기", "Statistics off · turn on", "収集停止中・再開する") : T("통계 수집 거부", "Turn off statistics", "収集を拒否する");
    b.addEventListener("click", function () { setOff(!isOff()); location.reload(); });
    p.appendChild(b);
    box.appendChild(p);
  }
  notice();

  if (location.hostname !== HOST || isOff()) return;

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
  gtag("js", new Date());
  gtag("config", ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);

  function send(name, params) { params.transport_type = "beacon"; gtag("event", name, params); }
  function clean(t) { return (t || "").replace(/\s+/g, " ").trim().slice(0, 100); }
  function titleOf(el) {
    var h = el.matches("details") ? el.querySelector("summary") : el.querySelector("h1, h2, h3");
    return clean(h && h.textContent) || (en ? "(untitled)" : "(제목 없음)");
  }

  var lastAct = Date.now(), lastTick = Date.now(), stay = 0, nextStay = 0, cur = null, curSec = 0;
  ["scroll", "pointermove", "pointerdown", "keydown", "touchstart"].forEach(function (e) {
    addEventListener(e, function () { lastAct = Date.now(); }, { passive: true, capture: true });
  });

  function flush() {
    if (cur && curSec >= MIN_READ) send("content_read", { content_title: titleOf(cur), read_seconds: Math.round(curSec) });
    curSec = 0;
  }
  function tick() {
    var now = Date.now(), dt = Math.min((now - lastTick) / 1000, 2);
    lastTick = now;
    if (document.visibilityState !== "visible" || now - lastAct > IDLE_MS) return;
    stay += dt;
    while (nextStay < STAYS.length && stay >= STAYS[nextStay][0]) send("stay_reached", { stay_level: STAYS[nextStay++][1] });
    var hit = document.elementFromPoint(innerWidth / 2, innerHeight * 0.4);
    var el = hit && hit.closest(UNIT);
    if (el !== cur) { flush(); cur = el; }
    if (cur) curSec += dt;
  }
  setInterval(tick, 1000);
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") flush(); else lastAct = lastTick = Date.now();
  });
  addEventListener("pagehide", flush);

  document.addEventListener("toggle", function (e) {
    if (e.target.matches && e.target.matches("details") && e.target.open) send("faq_open", { content_title: titleOf(e.target) });
  }, true);
  document.addEventListener("acns:event", function (e) {
    var d = e.detail || {}, p = { content_title: clean(document.title) };
    if (d.method) p.method = d.method;
    send(d.name, p);
  });
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (a && (/^mailto:/.test(a.href) || a.href.indexOf("support.html?type=sales") > 0)) send("contact_click", { content_title: clean(a.textContent) });
    if (a && /^https:\/\/(www\.)?youtube\.com\//.test(a.href)) send("video_click", { content_title: clean(a.textContent) });
  }, true);
  // 다른 출처의 재생기 안쪽 클릭은 보이지 않으므로, 초점이 재생기로 옮겨 간 순간을 재생으로 봄
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[target="player"]');
    if (a) send("video_play", { content_title: clean(document.title) });
  }, true);
  var played = [];
  addEventListener("blur", function () {
    setTimeout(function () {
      var f = document.activeElement;
      if (!f || f.tagName !== "IFRAME" || played.indexOf(f) >= 0) return;
      played.push(f);
      send("video_play", { content_title: clean(f.title) });
    }, 0);
  });
})();
