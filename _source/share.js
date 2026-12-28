/* 공유 버튼: 휴대폰은 공유 창, PC는 링크 복사. 원본: _source/share.js → gen.py가 assets/share.js로 복사 */
(function () {
  "use strict";
  var box = document.querySelector(".hero .wrap") || document.querySelector("main .wrap:not(.crumb)");
  if (!box) return;
  var lang = document.documentElement.lang, L = lang === "en" ? ["Share this page", "Link copied"] : lang === "ja" ? ["このページを共有", "リンクをコピーしました"] : ["이 페이지 링크 공유", "링크 복사 완료"];
  var link = document.querySelector('link[rel="canonical"]'), url = (link && link.href) || location.href.split("#")[0];
  var p = document.createElement("p"), b = document.createElement("button"), s = document.createElement("span");
  p.className = "share"; b.type = "button"; b.textContent = L[0]; s.setAttribute("role", "status"); s.style.marginLeft = "10px";
  p.appendChild(b); p.appendChild(s); box.appendChild(p);
  function sent(how) { document.dispatchEvent(new CustomEvent("acns:event", { detail: { name: "share_click", method: how } })); }
  b.addEventListener("click", function () {
    if (navigator.share && matchMedia("(pointer: coarse)").matches) {
      navigator.share({ title: document.title, url: url }).then(function () { sent("share"); }, function () {});
      return;
    }
    function ok() { s.textContent = L[1]; sent("copy"); }
    function manual() { s.textContent = url; }
    if (navigator.clipboard) navigator.clipboard.writeText(url).then(ok, manual); else manual();
  });
})();
