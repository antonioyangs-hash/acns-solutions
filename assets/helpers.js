// 브라우저 도우미 (G탭·중계탭·Gemini·Studio) — fetch 후 (0,eval)(code)로 로드
(function () {
  const API = 'https://api.github.com/repos/antonioyangs-hash/acns-solutions/contents/';
  window.GETJSON = async (path) => (await fetch(API + path + '?ref=media', { headers: { Accept: 'application/vnd.github.raw' } })).json();
  // G탭: 에피소드 묶음 로드 + 렌더
  window.LOADEPS = async (dir) => { const e = await GETJSON(dir + '/episodes.json'); window.EPSS = Array.isArray(e) ? e : (e.episodes || Object.values(e)); return EPSS.map(x => x.key); };
  window.renderS = async (key, opts = {}) => {
    const ep = EPSS.find(e => e.key === key); const clips = [];
    for (let k = 0; k < ep.parts.length; k++) { const o = await ACNS.get(key + '_p' + (k + 1)); clips.push(o.blob || o); if (ep.parts[k].offset == null) ep.parts[k].offset = 10 * k; }
    const r = await ACNS.compose(clips, ep, opts); await ACNS.put('OUT_' + key, r.blob);
    const v = document.createElement('video'); v.src = URL.createObjectURL(r.blob); await new Promise(ok => v.onloadedmetadata = ok);
    if (v.duration === Infinity) { v.currentTime = 1e9; await new Promise(ok => v.ontimeupdate = ok); }
    return v.duration;
  };
  // 프레임 미리보기: SHOW(key, [초...])
  window.SHOW = async (key, ts, w = 300) => {
    document.querySelectorAll('.tc').forEach(e => e.remove());
    const o = await ACNS.get(key); const v = document.createElement('video'); v.src = URL.createObjectURL(o.blob || o); v.muted = true; await new Promise(r => v.onloadeddata = r);
    const h = Math.round(w * 16 / 9);
    for (const [i, t] of ts.entries()) { v.currentTime = Math.min(t, v.duration - 0.05); await new Promise(r => v.onseeked = r);
      const c = document.createElement('canvas'); c.className = 'tc'; c.width = w; c.height = h; const x = c.getContext('2d'); x.drawImage(v, 0, 0, w, h); x.fillStyle = 'red'; x.font = '18px sans-serif'; x.fillText(key + ' ' + t, 4, h - 6);
      c.style.cssText = `position:fixed;top:0;left:${i * (w + 4)}px;z-index:99`; document.body.appendChild(c); }
    return v.duration;
  };
  // 중계탭(example.com/?acns=g2|g3): put/get 응답
  window.RELAYTAB = (name) => { window.name = name; document.title = name + ' ready'; const got = [];
    window.addEventListener('message', async e => { const d = e.data || {};
      if (d.key && d.blob) { await ACNS_PUT(d.key, d.blob); got.push(d.key + ':' + d.blob.size); document.title = 'got ' + got.join(','); e.source.postMessage({ ack: d.key }, e.origin); }
      else if (d.req) { const o = await ACNS_GET(d.req); const b = o && (o.blob || o); e.source.postMessage({ key: d.req, blob: b }, e.origin); document.title = 'sent ' + d.req + ':' + (b && b.size); } }); };
  const idb = () => new Promise(ok => { const r = indexedDB.open('acns', 1); r.onupgradeneeded = () => r.result.createObjectStore('v'); r.onsuccess = () => ok(r.result); });
  window.ACNS_PUT = async (k, b) => { const d = await idb(); return new Promise(ok => { const t = d.transaction('v', 'readwrite'); t.objectStore('v').put(b, k); t.oncomplete = ok; }); };
  window.ACNS_GET = async (k) => { const d = await idb(); return new Promise(ok => { const r = d.transaction('v').objectStore('v').get(k); r.onsuccess = () => ok(r.result); }); };
  // Gemini/Studio: 중계 버튼 + 전송/수신
  window.RELAYBTN = (name) => { const b = document.createElement('button'); b.textContent = 'RELAY'; b.style.cssText = 'position:fixed;top:4px;left:700px;z-index:99999;background:yellow;padding:6px 20px';
    b.onclick = () => { window.__relay = window.open('', name); b.textContent = 'RELAY ok'; }; document.body.appendChild(b);
    window.addEventListener('message', e => { if (e.origin !== 'https://example.com') return; if (e.data && e.data.ack) window.__ack = e.data.ack; if (e.data && e.data.blob) window.__got = e.data; }); };
  window.SENDV = async (key, idx) => { const v = document.querySelectorAll('video')[idx]; const b = await (await fetch(v.src, { credentials: 'include' })).blob(); window.__relay.postMessage({ key, blob: b }, 'https://example.com'); return b.size; };
})();
