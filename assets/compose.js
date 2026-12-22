// ACNS 실사형 동물 인터뷰 쇼츠 합성기 (브라우저 실행용)
// 입력: Gemini 클립 Blob + 에피소드 메타 → 1080x1920 영상 (자막·명찰·엔드카드·배경음악)
(function () {
  const RAW = 'https://raw.githubusercontent.com/antonioyangs-hash/acns-solutions/media/assets/';
  const W = 1080, H = 1920, END = 3.0, HOLD = 1.0;
  const C = { navy: '#102757', blue: '#246BEB', yel: '#FFC930', red: '#EF4D2A', lblue: '#3467B1', ink: '#111111' };

  async function loadFonts() {
    if (window.__acnsFonts) return;
    for (const [w, f] of [[900, 'Black'], [800, 'ExtraBold'], [700, 'Bold']]) {
      const ff = new FontFace('Pretendard', `url(${RAW}Pretendard-${f}.woff2)`, { weight: String(w) });
      await ff.load(); document.fonts.add(ff);
    }
    window.__acnsFonts = true;
  }
  function loadImg(u) { return new Promise((ok, no) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => ok(i); i.onerror = no; i.src = u; }); }

  // 음성 구간 분석 → 질문/답변 시점
  async function speech(blob) {
    const ac = new OfflineAudioContext(1, 44100, 44100);
    const buf = await ac.decodeAudioData(await blob.arrayBuffer());
    const d = buf.getChannelData(0), sr = buf.sampleRate, hop = Math.round(sr * 0.05);
    const rms = [];
    for (let i = 0; i + hop <= d.length; i += hop) { let s = 0; for (let j = i; j < i + hop; j++) s += d[j] * d[j]; rms.push(Math.sqrt(s / hop)); }
    const sorted = [...rms].sort((a, b) => a - b), mx = sorted[Math.floor(sorted.length * 0.97)], floor = sorted[Math.floor(sorted.length * 0.2)];
    const th = floor + (mx - floor) * 0.22;
    let segs = [], on = -1;
    rms.forEach((v, i) => { if (v > th && on < 0) on = i; if (v <= th && on >= 0) { segs.push([on, i]); on = -1; } });
    if (on >= 0) segs.push([on, rms.length]);
    const m = []; for (const s of segs) { if (m.length && s[0] - m[m.length - 1][1] <= 5) m[m.length - 1][1] = s[1]; else m.push([...s]); }
    const out = m.filter(s => s[1] - s[0] >= 3).map(s => [s[0] * 0.05, s[1] * 0.05]);
    return { segs: out, dur: buf.duration };
  }

  function rr(x, a, b, w, h, r) { x.beginPath(); x.roundRect(a, b, w, h, r); x.fill(); }
  function fitFont(x, txt, weight, size, maxW) { let s = size; do { x.font = `${weight} ${s}px Pretendard`; if (x.measureText(txt).width <= maxW) break; s -= 2; } while (s > 20); return s; }

  // 부분 강조: "*단어*" 는 노란색
  function drawRich(x, line, cx, y, size, weight, base, hi) {
    const parts = line.split('*'); x.font = `${weight} ${size}px Pretendard`;
    const total = parts.reduce((a, p) => a + x.measureText(p).width, 0); let px = cx - total / 2;
    x.textAlign = 'left';
    parts.forEach((p, i) => { x.fillStyle = i % 2 ? hi : base; x.fillText(p, px, y); px += x.measureText(p).width; });
    x.textAlign = 'center';
  }
  function captionBox(x, lines, y, size, bg, fg, hi) {
    x.font = `800 ${size}px Pretendard`;
    while (size > 30 && Math.max(...lines.map(l => x.measureText(l.replace(/\*/g, '')).width)) > W - 150) { size -= 2; x.font = `800 ${size}px Pretendard`; }
    const lh = size * 1.28, padX = 36, padY = 22;
    const wmax = Math.max(...lines.map(l => x.measureText(l.replace(/\*/g, '')).width));
    const bw = Math.min(W - 60, wmax + padX * 2), bh = lines.length * lh + padY * 2 - (lh - size);
    x.fillStyle = bg; rr(x, (W - bw) / 2, y, bw, bh, 22);
    lines.forEach((l, i) => drawRich(x, l, W / 2, y + padY + size * 0.86 + i * lh, size, 800, fg, hi));
    return bh;
  }

  function drawEnd(x, ep, t, logo) {
    const k = Math.min(1, t / 0.35), e = 1 - Math.pow(1 - k, 3);
    x.fillStyle = C.navy; x.fillRect(0, 0, W, H);
    // 3색 닷
    [[C.red, -60], [C.lblue, 0], [C.yel, 60]].forEach(([c, dx]) => { x.fillStyle = c; x.beginPath(); x.arc(W / 2 + dx, 470, 18 * e, 0, 7); x.fill(); });
    x.globalAlpha = e; x.textAlign = 'center';
    x.fillStyle = C.yel; fitFont(x, ep.end.kicker, 800, 58, W - 90); x.fillText(ep.end.kicker, W / 2, 610);
    const ps = fitFont(x, ep.end.product, 900, 132, W - 120); x.fillStyle = '#FFFFFF'; x.fillText(ep.end.product, W / 2, 610 + 70 + ps);
    x.font = '700 56px Pretendard'; x.fillStyle = '#FFFFFF';
    ep.end.desc.split('\n').forEach((l, i) => x.fillText(l, W / 2, 960 + i * 78));
    x.fillStyle = C.yel; x.font = '800 54px Pretendard'; const cw = x.measureText(ep.end.cta).width + 90;
    rr(x, (W - cw) / 2, 1190, cw, 104, 52); x.fillStyle = C.navy; x.fillText(ep.end.cta, W / 2, 1262);
    if (logo) { const lw = 300, lh = lw * logo.height / logo.width; x.drawImage(logo, (W - lw) / 2, 1450, lw, lh); }
    x.fillStyle = '#C9D3E6'; x.font = '700 30px Pretendard'; x.fillText('본 영상은 AI로 제작되었으며 등장인물·기관은 가상입니다', W / 2, 1780);
    x.globalAlpha = 1;
  }

  function drawTag(x, tag, name) {
    x.save(); x.translate(tag.x, tag.y); x.rotate((tag.rot || 0) * Math.PI / 180);
    x.fillStyle = '#FFFFFF'; x.strokeStyle = '#1F2123'; x.lineWidth = 4;
    x.beginPath(); x.roundRect(-tag.w / 2, -tag.h / 2, tag.w, tag.h, 10); x.fill(); x.stroke();
    const s = fitFont(x, name, 900, tag.h * 0.55, tag.w * 0.86); x.fillStyle = '#111111'; x.textAlign = 'center';
    x.fillText(name, 0, s * 0.36); x.restore();
  }

  async function timingFor(clip, part) {
    const sp = await speech(clip), off = part.offset || 0, dur = Math.min(sp.dur - off, part.max || 10);
    const segs = sp.segs.filter(s => s[1] > off + 0.05 && s[0] < off + dur).map(s => [Math.max(0, s[0] - off), s[1] - off]);
    let qEnd = 0, qStart = 0;
    if (part.q) {
      qStart = segs[0] ? segs[0][0] : 0.2; qEnd = segs.length ? segs[0][1] : 2;
      for (let i = 1; i < segs.length; i++) { if (segs[i][0] - segs[i - 1][1] >= 0.4) { qEnd = segs[i - 1][1]; break; } }
    }
    if (part.qEnd != null) qEnd = part.qEnd;
    const aSegs = segs.filter(s => s[0] >= qEnd - 0.01 && s[0] < dur);
    const aStart = part.aStart ?? (aSegs[0] ? aSegs[0][0] : qEnd + 0.3);
    const aEnd = part.aEnd ?? Math.min(dur, aSegs.length ? aSegs[aSegs.length - 1][1] : dur - 0.5);
    const lens = part.a.map(t => t.replace(/[*\n]/g, '').length), tot = lens.reduce((p, q) => p + q, 0);
    let acc = aStart; const aTimes = part.a.map((t, i) => { const s = acc; acc += (aEnd - aStart) * lens[i] / tot; return [s, i === part.a.length - 1 ? dur : acc]; });
    return { dur, qStart, qEnd, aTimes, segs };
  }

  // clips: Blob[] (부분별), ep.parts: [{q, a:[..], tag, max, hook}]
  async function compose(clips, ep, opts = {}) {
    await loadFonts();
    const logo = await loadImg(RAW + 'logo_w.png').catch(() => null);
    const T = []; for (let i = 0; i < clips.length; i++) T.push(await timingFor(clips[i], ep.parts[i]));
    if (opts.dry) return T;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d');
    const ctx = new AudioContext(); await ctx.resume();
    const dest = ctx.createMediaStreamDestination();
    const vids = [];
    for (const c of clips) {
      const v = document.createElement('video'); v.src = URL.createObjectURL(c); v.playsInline = true; v.preload = 'auto';
      await new Promise(r => { v.oncanplaythrough = r; v.load(); });
      ctx.createMediaElementSource(v).connect(dest); vids.push(v);
    }
    const bgmBuf = await ctx.decodeAudioData(await (await fetch(RAW + `bgm_${ep.bgm || 11}.m4a`)).arrayBuffer());
    const bg = ctx.createBufferSource(); bg.buffer = bgmBuf; const g = ctx.createGain(); bg.connect(g); g.connect(dest);
    const stream = new MediaStream([...cv.captureStream(30).getVideoTracks(), ...dest.stream.getAudioTracks()]);
    const mime = ['video/mp4;codecs=avc1.640028,mp4a.40.2', 'video/mp4', 'video/webm;codecs=vp9,opus'].find(m => MediaRecorder.isTypeSupported(m));
    const rec = new MediaRecorder(stream, { mimeType: mime, videoBitsPerSecond: 10e6, audioBitsPerSecond: 192e3 });
    const chunks = []; rec.ondataavailable = e => e.data.size && chunks.push(e.data);
    const done = new Promise(r => rec.onstop = r);
    const starts = []; let acc = 0; T.forEach(t => { starts.push(acc); acc += t.dur; });
    const clipTotal = acc, hold = ep.hold ?? HOLD, endAt = clipTotal + hold, total = endAt + END;

    function frame(t) {
      if (t >= endAt) return drawEnd(x, ep, t - endAt, logo);
      let k = 0; while (k < T.length - 1 && t >= starts[k + 1]) k++;
      const lt = Math.min(t - starts[k], T[k].dur - 0.02), v = vids[k], P = ep.parts[k], tm = T[k];
      const vw = v.videoWidth, vh = v.videoHeight, s = Math.max(W / vw, H / vh) * (P.zoom || 1), ay = P.anchorY ?? 0.5;
      x.drawImage(v, (W - vw * s) / 2, (H - vh * s) * ay, vw * s, vh * s);
      (P.masks || []).forEach(M => { if (lt >= (M.s ?? 0) && lt < (M.e ?? 99)) { x.save(); x.beginPath(); M.poly.forEach(([px, py], i) => { const X = (W - vw * s) / 2 + px * vw * s, Y = (H - vh * s) * ay + py * vh * s; i ? x.lineTo(X, Y) : x.moveTo(X, Y); }); x.closePath(); x.clip(); x.filter = `blur(${M.blur || 36}px)`; x.drawImage(v, (W - vw * s) / 2, (H - vh * s) * ay, vw * s, vh * s); x.filter = 'none'; x.fillStyle = M.tint || 'rgba(10,20,40,0.45)'; x.fill(); x.restore(); } });
      if (k > 0 && lt < 0.12) { x.fillStyle = `rgba(255,255,255,${1 - lt / 0.12})`; x.fillRect(0, 0, W, H); }
      if (P.tag) drawTag(x, P.tag, ep.end.product);
      captionBox(x, P.hook || ep.hook, 150, 66, k > 0 ? C.blue : C.navy, '#FFFFFF', C.yel);
      if (P.q && lt >= tm.qStart - 0.1 && lt < tm.qEnd + 0.15) captionBox(x, [P.q], P.subY || 1440, 56, 'rgba(0,0,0,0.82)', C.yel, C.yel);
      tm.aTimes.forEach(([s0, e0], i) => { if (lt >= s0 - 0.05 && lt < e0) captionBox(x, P.a[i].split('\n'), P.subY || 1440, 60, 'rgba(0,0,0,0.82)', '#FFFFFF', C.yel); });
      (P.labels || []).forEach(L => { if (lt >= L.s && lt < L.e) captionBox(x, [L.t], L.y || 900, L.size || 52, L.bg || '#FFFFFF', L.fg || '#111111', C.yel); });
      x.fillStyle = 'rgba(255,255,255,0.85)'; x.font = '700 28px Pretendard'; x.textAlign = 'right'; x.fillText('AI 생성 영상', W - 40, 70); x.textAlign = 'center';
    }
    frame(0);
    const n = ctx.currentTime;
    g.gain.setValueAtTime(0.07, n); g.gain.setValueAtTime(0.07, n + starts[T.length - 1]);
    g.gain.linearRampToValueAtTime(0.16, n + starts[T.length - 1] + 0.3);
    g.gain.setValueAtTime(0.16, n + endAt - 0.2); g.gain.linearRampToValueAtTime(0.55, n + endAt + 0.2);
    g.gain.setValueAtTime(0.55, n + total - 0.6); g.gain.linearRampToValueAtTime(0, n + total);
    for (let i = 0; i < vids.length; i++) { const o = ep.parts[i].offset || 0; if (Math.abs(vids[i].currentTime - o) > 0.01) { const p = new Promise(r => vids[i].onseeked = r); vids[i].currentTime = o; await p; } }
    rec.start(250); bg.start(); await vids[0].play();
    const t0 = performance.now(); let cur = 0;
    await new Promise(res => {
      const tick = () => {
        const t = (performance.now() - t0) / 1000;
        let k = 0; while (k < T.length - 1 && t >= starts[k + 1]) k++;
        if (t >= clipTotal) { vids.forEach(v => v.pause()); }
        else if (k !== cur) { vids[cur].pause(); cur = k; vids[k].play(); }
        frame(t); if (t < total) requestAnimationFrame(tick); else res();
      };
      requestAnimationFrame(tick);
    });
    rec.stop(); await done; bg.stop(); ctx.close();
    return { blob: new Blob(chunks, { type: mime.split(';')[0] }), mime, T };
  }

  function idb() { return new Promise((ok, no) => { const r = indexedDB.open('acns', 1); r.onupgradeneeded = () => r.result.createObjectStore('v'); r.onsuccess = () => ok(r.result); r.onerror = no; }); }
  async function put(k, b) { const d = await idb(); return new Promise(ok => { const t = d.transaction('v', 'readwrite'); t.objectStore('v').put(b, k); t.oncomplete = ok; }); }
  async function get(k) { const d = await idb(); return new Promise(ok => { const r = d.transaction('v').objectStore('v').get(k); r.onsuccess = () => ok(r.result); }); }
  async function keys() { const d = await idb(); return new Promise(ok => { const r = d.transaction('v').objectStore('v').getAllKeys(); r.onsuccess = () => ok(r.result); }); }
  window.ACNS = { compose, speech, put, get, keys, loadFonts };
})();
