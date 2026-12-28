/* 업무 자가진단: 답변은 화면에서만 계산하며 저장·전송하지 않는다. 원본: _source/check_page.py */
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
