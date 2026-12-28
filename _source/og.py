"""쪽별 공유 이미지(1200x630) 생성: python3 _source/og.py <Pretendard OTF 폴더> <Pretendard JP OTF 폴더>
gen.py로 만든 HTML의 제목(h1)·꼬리표를 읽어 assets/og/*.png로 저장. 새 쪽을 추가하면 gen → og → gen 순서로 실행."""
import glob, html, os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KR, JP = sys.argv[1], sys.argv[2]
W, H, M = 1200, 630, 80
NAVY, BLUE, LINE = "#102757", "#246BEB", "#D7E5FB"

def text(x):
    return re.sub(r"[ \t\r\n]+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()

def wrap(d, s, f, width, cjk):
    out = []
    for para in s.split("\n"):
        cur = ""
        for t in (list(para) if cjk else re.findall(r"\S+\s*", para)):
            if cur and d.textlength((cur + t).rstrip(), font=f) > width:
                out.append(cur.strip()); cur = t
            else:
                cur += t
        out.append(cur.strip())
    return out

def make(path):
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", src, re.S)
    if not h1 or 'content="noindex' in src:
        return
    title = "\n".join(text(x) for x in re.split(r"<br\s*/?>", h1[1]))
    sub = re.search(r'<p class="sub">(.*?)</p>', src, re.S)
    tag = re.search(r'<span class="tag">(.*?)</span>', src, re.S)
    jp = path.startswith("ja/")
    font = lambda w, n: ImageFont.truetype(glob.glob(os.path.join(JP if jp else KR, f"*-{w}.otf"))[0], n)
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 16, H), fill=BLUE)
    y = 84
    if tag:
        f = font("ExtraBold", 28); t = text(tag[1]); w = d.textlength(t, font=f)
        d.rounded_rectangle((M, y, M + w + 44, y + 52), 26, fill=BLUE)
        d.text((M + 22, y + 26), t, font=f, fill="white", anchor="lm")
    y = 172
    for size in range(76, 43, -4):
        f = font("Black", size); lines = wrap(d, title, f, W - 2 * M, jp)
        if len(lines) * size * 1.28 <= 250: break
    for ln in lines:
        d.text((M, y), ln, font=f, fill="white"); y += int(size * 1.28)
    if sub:
        f = font("ExtraBold", 34)
        for ln in wrap(d, text(sub[1]), f, W - 2 * M, jp)[:2]:
            d.text((M, y + 14), ln, font=f, fill=LINE); y += 46
    logo = Image.open(os.path.join(ROOT, "_source", "logo-horizontal-kr-white.png")).convert("RGBA")
    logo = logo.resize((int(logo.width * 48 / logo.height), 48), Image.LANCZOS)
    im.paste(logo, (M, H - 104), logo)
    d.text((W - M, H - 80), "solutions.acns.co.kr", font=font("Medium", 28), fill=LINE, anchor="rm")
    out = os.path.join(ROOT, "assets/og", path[:-5].replace("/", "-") + ".png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.quantize(64).save(out, optimize=True)
    print(out)

for p in sorted(glob.glob("**/*.html", root_dir=ROOT, recursive=True)):
    if not p.startswith("_source"): make(p)
