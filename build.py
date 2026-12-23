#!/usr/bin/env python3
"""Build the standalone 'Design Preview' page.

Reads the eight preview JPEGs from /downloads, inlines them as base64 data URIs
(no remote hotlinks, images untouched), and writes index.html.
"""
import base64
import pathlib

from PIL import Image

SRC = pathlib.Path("/downloads")
OUT = pathlib.Path("/workspace/design-preview")

SECTIONS = [
    ("identity", "01", "الهوية البصرية", "Identity", [
        dict(f="01-logos.jpg", ar="الشعار — ثلاثة اتجاهات", en="Logo concepts",
             desc="قوس ومونوجرام، ختم وشيفرون، وأفق — بنسخ أفقية ورأسية ومعكوسة، مع نسخة صغيرة للحجم ٢٦ مم.",
             meta="PDS 1.0 · 420 × 297 مم"),
    ]),
    ("stationery", "02", "المطبوعات الإدارية", "Stationery", [
        dict(f="02-card-letterhead.jpg", ar="بطاقة العمل والترويسة", en="Business card & letterhead",
             desc="بطاقة بوجهين (داكن وفاتح) وترويسة A4 بنموذج عرض سعر جاهز للطباعة.",
             meta="بطاقة ٨٥ × ٥٥ مم · ترويسة A4"),
        dict(f="03-invoice.jpg", ar="فاتورة ضريبية", en="Tax invoice",
             desc="فاتورة متوافقة مع هيئة الزكاة والضريبة والجمارك، مع مربع رمز QR وخانة الختم والتوقيع.",
             meta="A4 · 210 × 297 مم"),
    ]),
    ("print", "03", "المطبوعات الدعائية", "Print", [
        dict(f="05-poster-brochure.jpg", ar="بوستر وبروشور", en="Poster & brochure",
             desc="بوستر A3 بعنوان «جهّز مكتبك من مكان واحد»، وبروشور ثلاثي الطيات بدليل تجهيز المكتب.",
             meta="A3 · 297 × 420 مم + بروشور"),
    ]),
    ("social", "04", "السوشيال ميديا", "Social", [
        dict(f="04-social-posts.jpg", ar="منشورات حملة ضمان ستين", en="Social posts",
             desc="ثمانية منشورات مربعة لحملة ضمان ستين شهرًا، بالتبديل بين الخلفية الداكنة والفاتحة.",
             meta="٨ منشورات · 1:1"),
    ]),
    ("catalogue", "05", "الكتالوج", "Catalogue", [
        dict(f="06-catalogue-cover-spread.jpg", ar="الغلاف وصفحة مفتوحة", en="Catalogue cover & spread",
             desc="غلاف كتالوج 2027 وصفحة مفتوحة توضح تقسيم الأقسام: مكاتب وطاولات، كراسي ومقاعد، إضاءة، ورقيات ومستهلكات.",
             meta="A4 · إصدار 2027"),
        dict(f="07-catalogue-pages.jpg", ar="صفحات داخلية", en="Catalogue pages",
             desc="صفحة منتجات بصور توضيحية وأسعار، وصفحة قائمة الأسعار بالكود والوحدة والسعر.",
             meta="A4 · ص ٢ و ٣"),
    ]),
    ("presentation", "06", "العرض التقديمي", "Presentation", [
        dict(f="08-deck.jpg", ar="خطة تجهيز المكاتب 2027", en="Presentation deck",
             desc="خمس شرائح لعرض خطة تجهيز المكاتب على العملاء: المحاور، الأرقام، ونقاط التركيز.",
             meta="٥ شرائح · 16:9"),
    ]),
]

CSS = """
:root{
  --navy:#0B1A26; --navy-2:#0F2432; --gold:#C09A4E; --gold-soft:#E3C98F;
  --text:#EAE5D9; --body:#B9C6CF; --muted:#8FA2AE; --line:rgba(192,154,78,.28);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--navy);color:var(--text);
  font-family:"Segoe UI","Noto Kufi Arabic","Dubai",Tahoma,system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
  line-height:1.65;-webkit-font-smoothing:antialiased}
img{max-width:100%}
.wrap{width:min(1140px,92vw);margin-inline:auto}
a{color:inherit}

/* hero */
.hero{position:relative;overflow:hidden;padding:clamp(44px,8vw,92px) 0 clamp(28px,5vw,48px);
  border-bottom:1px solid rgba(255,255,255,.08);
  background:radial-gradient(120% 90% at 85% 0%,#123044 0%,#0B1A26 62%)}
.hero .decor{position:absolute;inset-inline-start:-90px;top:-70px;width:min(460px,60vw);height:auto;
  opacity:.13;pointer-events:none}
.eyebrow{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0 0 16px;
  font-size:12.5px;letter-spacing:.12em;color:var(--gold-soft)}
.eyebrow .dot{width:5px;height:5px;border-radius:50%;background:var(--gold);display:inline-block}
.hero h1{margin:0 0 14px;font-size:clamp(29px,6vw,50px);line-height:1.18;font-weight:700}
.hero h1 .en{display:block;margin-top:12px;font-size:clamp(12px,2vw,15px);letter-spacing:.26em;
  text-transform:uppercase;color:var(--gold);font-weight:500}
.lede{max-width:60ch;margin:0 0 28px;color:#C6D1D8;font-size:clamp(14.5px,2.3vw,17px)}
.toc{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.toc a{display:inline-block;padding:8px 14px;border:1px solid var(--line);border-radius:999px;
  text-decoration:none;font-size:13.5px;background:rgba(255,255,255,.03);transition:.18s}
.toc a:hover,.toc a:focus-visible{border-color:var(--gold);color:var(--gold-soft);background:rgba(192,154,78,.1)}
.toc a .n{color:var(--gold);font-variant-numeric:tabular-nums;margin-inline-end:6px;font-size:12px}

/* sections */
main{padding-bottom:8px}
.sec{padding:clamp(32px,5.5vw,60px) 0 0}
.sec-head{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;
  padding-bottom:12px;margin-bottom:clamp(16px,2.6vw,24px);border-bottom:1px solid rgba(255,255,255,.08)}
.sec-head .num{font-size:12.5px;letter-spacing:.16em;color:var(--gold);font-variant-numeric:tabular-nums}
.sec-head h2{margin:0;font-size:clamp(19px,3.2vw,26px);font-weight:700}
.sec-head .en{margin-inline-start:auto;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}

.grid{display:grid;gap:clamp(14px,2.2vw,22px);grid-template-columns:1fr;align-items:start}
@media (min-width:780px){.grid{grid-template-columns:repeat(2,1fr)}}
.grid.one{grid-template-columns:1fr}
.card{margin:0;display:flex;flex-direction:column;overflow:hidden;border-radius:16px;
  background:linear-gradient(180deg,#13293A,#0E2230);border:1px solid rgba(255,255,255,.08);
  transition:border-color .2s ease,transform .2s ease}
.card:hover{border-color:var(--line);transform:translateY(-2px)}
.shot{all:unset;display:block;position:relative;cursor:zoom-in;padding:10px;background:#09141C;line-height:0}
.shot img{display:block;width:100%;height:auto;border-radius:9px}
.shot:focus-visible{outline:2px solid var(--gold);outline-offset:-2px;border-radius:14px}
.shot .badge{position:absolute;inset-block-start:18px;inset-inline-end:18px;opacity:0;transition:opacity .2s;
  padding:4px 10px;border-radius:999px;font-size:11.5px;line-height:1.5;color:#0B1A26;
  background:var(--gold-soft);box-shadow:0 4px 14px rgba(0,0,0,.35)}
.card:hover .badge,.shot:focus-visible .badge{opacity:1}
.card figcaption{padding:14px 16px 18px}
.card h3{margin:0 0 3px;font-size:16.5px;font-weight:700}
.card .en{display:block;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold-soft)}
.card p{margin:9px 0 0;font-size:13.8px;color:var(--body)}
.card .meta{margin:10px 0 0;font-size:12px;color:var(--muted);display:flex;align-items:center;gap:7px}
.card .meta:before{content:"";width:14px;height:1px;background:var(--gold);opacity:.8}

footer{margin-top:clamp(34px,5.5vw,60px);padding:26px 0 46px;border-top:1px solid rgba(255,255,255,.08);
  color:var(--muted);font-size:12.8px}
footer p{margin:0 0 6px}
footer strong{color:var(--body);font-weight:600}

/* lightbox */
.lb{position:fixed;inset:0;z-index:100;display:none;background:rgba(5,12,18,.965)}
.lb.open{display:grid;grid-template-rows:1fr auto}
.lb-stage{display:flex;align-items:center;justify-content:center;overflow:auto;
  padding:clamp(8px,2.6vw,26px);touch-action:pan-y}
.lb-stage img{max-width:100%;max-height:calc(100vh - 128px);width:auto;height:auto;
  border-radius:6px;cursor:zoom-in;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.lb-stage img.zoomed{max-width:none;max-height:none;cursor:zoom-out}
.lb-stage.zoomed{align-items:flex-start;justify-content:flex-start}
.lb-bar{display:flex;align-items:center;gap:10px;padding:8px clamp(12px,3vw,22px) 16px}
.lb-cap{flex:1;min-width:0}
.lb-cap b{display:block;font-size:15px;font-weight:700}
.lb-cap span{display:block;font-size:12px;color:var(--muted);letter-spacing:.06em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lb-count{font-size:12.5px;color:var(--gold-soft);font-variant-numeric:tabular-nums;white-space:nowrap}
.lb-btn{flex:0 0 auto;width:44px;height:44px;border-radius:50%;border:1px solid var(--line);
  background:rgba(255,255,255,.06);color:var(--text);font-size:19px;line-height:1;cursor:pointer;
  display:grid;place-items:center;transition:.16s}
.lb-btn:hover,.lb-btn:focus-visible{background:rgba(192,154,78,.22);border-color:var(--gold);color:#fff}
.lb-close{position:absolute;inset-block-start:12px;inset-inline-end:12px;z-index:2;background:rgba(11,26,38,.9)}
.lb-hint{display:none}
@media (min-width:780px){.lb-hint{display:block;font-size:11.5px;color:var(--muted);margin-inline-end:6px}}
body.locked{overflow:hidden}

@media print{
  body{background:#fff;color:#111}
  .hero{background:#fff;border-color:#ddd}
  .toc,.lb,.card .badge{display:none}
  .card{border-color:#ddd;background:#fff;break-inside:avoid}
  .card p,.card .meta{color:#444}
  .sec-head{border-color:#ddd}
  .sec-head .en,.eyebrow{color:#666}
}
"""

JS = """
(function(){
  var shots = Array.prototype.slice.call(document.querySelectorAll('.shot'));
  var lb = document.getElementById('lb');
  var stage = lb.querySelector('.lb-stage');
  var img = document.getElementById('lbImg');
  var capTitle = document.getElementById('lbTitle');
  var capEn = document.getElementById('lbEn');
  var counter = document.getElementById('lbCount');
  var btnClose = lb.querySelector('.lb-close');
  var btnPrev = lb.querySelector('.lb-prev');
  var btnNext = lb.querySelector('.lb-next');
  var items = shots.map(function(b){
    var im = b.querySelector('img');
    return {src: im.getAttribute('src'), alt: im.getAttribute('alt') || '',
            title: b.getAttribute('data-title') || '', en: b.getAttribute('data-en') || ''};
  });
  var idx = 0, lastFocus = null;

  function render(){
    var it = items[idx];
    img.classList.remove('zoomed');
    stage.classList.remove('zoomed');
    img.setAttribute('src', it.src);
    img.setAttribute('alt', it.alt);
    capTitle.textContent = it.title;
    capEn.textContent = it.en;
    counter.textContent = (idx + 1) + ' / ' + items.length;
    stage.scrollTop = 0;
    stage.scrollLeft = 0;
  }
  function open(i){
    idx = i;
    lastFocus = document.activeElement;
    render();
    lb.classList.add('open');
    lb.setAttribute('aria-hidden', 'false');
    document.body.classList.add('locked');
    btnClose.focus();
  }
  function close(){
    lb.classList.remove('open');
    lb.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('locked');
    img.classList.remove('zoomed');
    stage.classList.remove('zoomed');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function go(step){
    idx = (idx + step + items.length) % items.length;
    render();
  }
  shots.forEach(function(b, i){
    b.addEventListener('click', function(e){ e.preventDefault(); open(i); });
  });
  btnClose.addEventListener('click', close);
  btnNext.addEventListener('click', function(){ go(1); });
  btnPrev.addEventListener('click', function(){ go(-1); });
  img.addEventListener('click', function(e){
    e.stopPropagation();
    img.classList.toggle('zoomed');
    stage.classList.toggle('zoomed', img.classList.contains('zoomed'));
  });
  stage.addEventListener('click', function(e){ if (e.target === stage) close(); });
  document.addEventListener('keydown', function(e){
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') { close(); }
    else if (e.key === 'ArrowLeft' || e.key === 'ArrowDown' || e.key === 'PageDown') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowRight' || e.key === 'ArrowUp' || e.key === 'PageUp') { e.preventDefault(); go(-1); }
    else if (e.key === 'Home') { e.preventDefault(); idx = 0; render(); }
    else if (e.key === 'End') { e.preventDefault(); idx = items.length - 1; render(); }
  });
  var sx = 0, sy = 0, tracking = false;
  stage.addEventListener('touchstart', function(e){
    if (e.touches.length !== 1) { tracking = false; return; }
    sx = e.touches[0].clientX; sy = e.touches[0].clientY; tracking = true;
  }, {passive: true});
  stage.addEventListener('touchend', function(e){
    if (!tracking) return;
    tracking = false;
    if (img.classList.contains('zoomed')) return;
    var t = e.changedTouches[0];
    var dx = t.clientX - sx, dy = t.clientY - sy;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      go(dx < 0 ? 1 : -1);
    }
  }, {passive: true});
})();
"""

ARCH_SVG = """<svg class="decor" viewBox="0 0 200 200" fill="none" aria-hidden="true">
  <path d="M40 190V92a60 60 0 0 1 120 0v98" stroke="#C09A4E" stroke-width="1.6"/>
  <path d="M60 190V96a40 40 0 0 1 80 0v94" stroke="#C09A4E" stroke-width="1.2"/>
  <circle cx="100" cy="150" r="13" stroke="#C09A4E" stroke-width="1.6"/>
  <path d="M100 137v26" stroke="#C09A4E" stroke-width="1.6"/>
</svg>"""


def data_uri(path: pathlib.Path) -> str:
    raw = path.read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    cards_by_section = []
    total = sum(len(s[4]) for s in SECTIONS)
    n = 0
    for anchor, num, ar, en, items in SECTIONS:
        cards = []
        for it in items:
            p = SRC / it["f"]
            with Image.open(p) as im:
                w, h = im.size
            n += 1
            uri = data_uri(p)
            cards.append(f"""
      <figure class="card">
        <button class="shot" type="button" data-title="{it['ar']}" data-en="{it['en']}"
                aria-label="تكبير الصورة: {it['ar']}">
          <img src="{uri}" width="{w}" height="{h}" alt="{it['ar']} — {it['en']}" loading="lazy" decoding="async">
          <span class="badge">اضغط للتكبير</span>
        </button>
        <figcaption>
          <h3>{it['ar']}</h3>
          <span class="en">{it['en']}</span>
          <p>{it['desc']}</p>
          <p class="meta">{it['meta']}</p>
        </figcaption>
      </figure>""")
        cards_by_section.append(f"""
  <section class="sec" id="{anchor}">
    <div class="wrap">
      <div class="sec-head">
        <span class="num">{num}</span>
        <h2>{ar}</h2>
        <span class="en">{en}</span>
      </div>
      <div class="grid{' one' if len(cards) == 1 else ''}">{''.join(cards)}
      </div>
    </div>
  </section>""")

    toc = "".join(
        f'<li><a href="#{a}"><span class="n">{num}</span>{ar}</a></li>'
        for a, num, ar, en, items in SECTIONS
    )

    html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>معاينة التصاميم — Design Preview</title>
<meta name="description" content="معاينة ثماني لوحات من تصميم الهوية والمطبوعات والكتالوج والعرض التقديمي لمؤسسة محمد أسامة للتجارة.">
<meta name="theme-color" content="#0B1A26">
<meta property="og:title" content="معاينة التصاميم — Design Preview">
<meta property="og:description" content="ثماني لوحات: الهوية، المطبوعات الإدارية، الدعائية، السوشيال ميديا، الكتالوج، والعرض التقديمي.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230B1A26'/%3E%3Cpath d='M10 26V15a6 6 0 0 1 12 0v11' stroke='%23C09A4E' stroke-width='1.8' fill='none'/%3E%3C/svg%3E">
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  {ARCH_SVG}
  <div class="wrap">
    <p class="eyebrow"><span>مؤسسة محمد أسامة للتجارة</span><span class="dot"></span><span dir="ltr">Mohammed Osama Trading Est.</span></p>
    <h1>معاينة التصاميم<span class="en">Design Preview</span></h1>
    <p class="lede">ثماني لوحات من نظام التصميم: الهوية البصرية، المطبوعات الإدارية والدعائية، منشورات السوشيال ميديا، الكتالوج، والعرض التقديمي. اضغط على أي لوحة لعرضها بالحجم الكامل.</p>
    <ul class="toc">{toc}</ul>
  </div>
</header>
<main>{''.join(cards_by_section)}
</main>
<footer>
  <div class="wrap">
    <p><strong>معاينة التصاميم · Design Preview</strong> — {total} لوحات</p>
    <p>الصور معروضة كما هي بدون تعديل. اضغط على الصورة للتكبير، واستخدم الأسهم أو السحب للتنقل بين اللوحات، و<kbd>Esc</kbd> للإغلاق.</p>
  </div>
</footer>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="عارض الصور" aria-hidden="true">
  <button class="lb-btn lb-close" type="button" aria-label="إغلاق">&times;</button>
  <div class="lb-stage">
    <img id="lbImg" alt="">
  </div>
  <div class="lb-bar">
    <button class="lb-btn lb-prev" type="button" aria-label="الصورة السابقة">&#8250;</button>
    <button class="lb-btn lb-next" type="button" aria-label="الصورة التالية">&#8249;</button>
    <div class="lb-cap"><b id="lbTitle"></b><span id="lbEn"></span></div>
    <span class="lb-hint">اضغط الصورة للتكبير · الأسهم للتنقل · Esc للإغلاق</span>
    <span class="lb-count" id="lbCount" dir="ltr"></span>
  </div>
</div>
<script>{JS}</script>
</body>
</html>
"""
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print("sections:", len(SECTIONS), "images:", n)
    print("index.html bytes:", (OUT / "index.html").stat().st_size)


if __name__ == "__main__":
    main()
