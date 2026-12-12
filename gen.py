# -*- coding: utf-8 -*-
"""Generates the static MIDAD site (plain HTML). Authoring aid only; output is static."""
import os, io

OUT = "/downloads/midad"
BASE = "https://midad-topaz.vercel.app/"
EMAIL = "youssef10md7@gmail.com"

NAV = [
    ("index.html", "الرئيسية"),
    ("world-libraries.html", "عالم المكتبات"),
    ("cataloging.html", "الفهرسة والتصنيف"),
    ("digital-libraries.html", "المكتبات الرقمية"),
    ("heritage.html", "التراث المصري"),
    ("ai-information.html", "الذكاء الاصطناعي والمعلومات"),
    ("student-library.html", "مكتبة الطالب"),
    ("about.html", "عن المنصة"),
]

I = {
 "book": '<path d="M4 4.5h5.5A3.5 3.5 0 0 1 13 8v12a2.5 2.5 0 0 0-2.5-2.5H4z"/><path d="M20 4.5h-5.5A3.5 3.5 0 0 0 11 8v12a2.5 2.5 0 0 1 2.5-2.5H20z"/>',
 "layers": '<path d="M12 3 3 8l9 5 9-5z"/><path d="m3 13 9 5 9-5"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 "landmark": '<path d="M3 21h18M5 21V10M19 21V10M9 21V10M15 21V10M12 3l8 5H4z"/>',
 "cpu": '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M4 10h3M4 14h3M17 10h3M17 14h3M10 4v3M14 4v3M10 17v3M14 17v3"/>',
 "cap": '<path d="M22 9 12 4 2 9l10 5z"/><path d="M6 11.5V16c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.6"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7.5 9 6 9-6"/>',
 "arrow": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "check": '<path d="m5 13 4 4L19 7"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "bulb": '<path d="M9.5 18h5M10.5 21h3"/><path d="M12 3a6 6 0 0 0-3.4 10.9V16h6.8v-2.1A6 6 0 0 0 12 3z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>',
 "link": '<path d="M10.5 13.5a4.5 4.5 0 0 0 6.4 0l1.8-1.8a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M13.5 10.5a4.5 4.5 0 0 0-6.4 0l-1.8 1.8a4.5 4.5 0 0 0 6.4 6.4l1-1"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "pencil": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m14 6 4 4"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18-3-3-3-15 0-18"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 5.2a3.5 3.5 0 0 1 0 6.6M17.5 20a6.5 6.5 0 0 0-2-4.7"/>',
 "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 "refresh": '<path d="M20 11a8 8 0 0 0-13.7-4.9L3 9"/><path d="M3 4v5h5"/><path d="M4 13a8 8 0 0 0 13.7 4.9L21 15"/><path d="M21 20v-5h-5"/>',
}

def icon(name, size=20, cls=""):
    body = I[name]
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{body}</svg>')

SEARCH_INDEX = [
    ("index.html", "الرئيسية", "نظرة عامة على منصة مِداد وأقسامها"),
    ("world-libraries.html", "عالم المكتبات", "تعريف المكتبة وأنواعها وتاريخها وخدماتها والبحث في الفهارس"),
    ("cataloging.html", "الفهرسة والتصنيف", "وصف مصادر المعلومات وتنظيمها ونظام ديوي العشري ورحلة الكتاب"),
    ("digital-libraries.html", "المكتبات الرقمية", "مميزات المكتبات الرقمية وعيوبها وأشهر المكتبات ومصادرها"),
    ("heritage.html", "التراث المصري", "التراث المادي وغير المادي ودور المكتبات في حفظه"),
    ("ai-information.html", "الذكاء الاصطناعي والمعلومات", "تطبيقات الذكاء الاصطناعي في المكتبات ومميزاته وتحدياته"),
    ("student-library.html", "مكتبة الطالب", "خطوات البحث الجامعي ومهارات الدراسة والتحقق من المعلومات وتوثيق المراجع"),
    ("about.html", "عن المنصة", "رسالة مِداد وأهدافها وإعداد المنصة وحقوق الاستخدام"),
]

def _cur(href, active):
    return ' aria-current="page"' if href == active else ""

def header(active):
    links = "".join(
        f'<a href="{href}"{_cur(href, active)}>{label}</a>'
        for href, label in NAV)
    mlinks = "".join(
        f'<li><a href="{href}"{_cur(href, active)}>{label}</a></li>'
        for href, label in NAV)
    idx = "[" + ",".join(
        '{"u":"%s","t":"%s","d":"%s"}' % (u, t, d) for u, t, d in SEARCH_INDEX) + "]"
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html">
      <span class="brand-mark">م</span>
      <span class="brand-text"><span class="brand-name">مِداد</span><span class="brand-sub">MIDAD</span></span>
    </a>
    <nav class="nav">{links}</nav>
    <div class="header-tools">
      <label class="icon-btn" for="search-toggle" title="بحث في الموقع" aria-label="بحث في الموقع">{icon("search", 20)}</label>
      <label class="menu-label" for="menu-toggle" aria-label="القائمة">{icon("menu", 22)}</label>
    </div>
  </div>
</header>
<input type="checkbox" id="search-toggle" class="menu-toggle" hidden>
<div class="search-panel">
  <div class="wrap">
    <div class="search-box">
      {icon("search", 20)}
      <input id="q" type="search" placeholder="دوّر على قسم أو موضوع…" aria-label="بحث في الموقع">
    </div>
    <div class="search-results" id="results"></div>
  </div>
</div>
<input type="checkbox" id="menu-toggle" class="menu-toggle" hidden>
<div class="mobile-nav"><ul>{mlinks}</ul></div>
<script>
(function(){{var pages={idx};var q=document.getElementById('q'),out=document.getElementById('results');
if(!q||!out)return;
function render(){{var v=q.value.trim();if(!v){{out.innerHTML='';return;}}
var hits=pages.filter(function(p){{return (p.t+' '+p.d).indexOf(v)>-1;}});
out.innerHTML=hits.length?hits.map(function(p){{return '<a href="'+p.u+'">'+p.t+'<span>'+p.d+'</span></a>';}}).join(''):'<p class="search-empty">مفيش نتائج مطابقة. جرّب كلمة تانية.</p>';}}
q.addEventListener('input',render);q.addEventListener('search',render);}})();
</script>'''

def footer():
    sections = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV[1:5])
    platform = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV[5:])
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="index.html">
          <span class="brand-mark">م</span>
          <span class="brand-text"><span class="brand-name">مِداد</span><span class="brand-sub">MIDAD</span></span>
        </a>
        <p>منصة معرفية تعليمية في علم المكتبات والمعلومات، الفهرسة والتصنيف، المكتبات الرقمية، التراث المصري، والذكاء الاصطناعي في إدارة المعلومات.</p>
      </div>
      <div class="footer-col">
        <h3>الأقسام</h3>
        <ul>{sections}</ul>
      </div>
      <div class="footer-col">
        <h3>المنصة</h3>
        <ul>{platform}</ul>
      </div>
      <div class="footer-col">
        <h3>تواصل</h3>
        <ul class="footer-contact">
          <li>{icon("mail", 18)}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 مِداد — كل الحقوق محفوظة</span>
      <span>إعداد وتصميم: يوسف محمد محمود وعمرو خالد فتحي</span>
    </div>
  </div>
</footer>'''

def document(title, desc, active, body, og_image="assets/img/og.jpg", path=None):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:site_name" content="مِداد | MIDAD">
<meta property="og:locale" content="ar_EG">
<meta name="theme-color" content="#111c32">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{BASE}{og_image}">
<meta property="og:url" content="{BASE}{(path or active)}">
<link rel="canonical" href="{BASE}{(path or active)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
{header(active)}
<main>
{body}
</main>
{footer()}
</body>
</html>
'''

def write(name, html):
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html))

# ---------- building blocks ----------
def card(ic, title, desc, href=None, label="تصفح القسم"):
    link = f'<span class="card-link">{label} {icon("arrow", 16)}</span>' if href else ""
    inner = f'''<span class="card-icon">{icon(ic, 22)}</span>
      <h3>{title}</h3>
      <p>{desc}</p>
      {link}'''
    if href:
        return f'<a class="card" href="{href}">{inner}</a>'
    return f'<div class="card">{inner}</div>'

def step(n, title, desc, tip=False):
    cls = "step step-tip" if tip else "step"
    return f'''<div class="{cls}">
        <span class="step-num">{n}</span>
        <div><h3>{title}</h3><p>{desc}</p></div>
      </div>'''

def panel(title, inner, navy=False, sub=""):
    cls = "panel panel-navy" if navy else "panel"
    h = f'<h3>{title}</h3>' if title else ""
    return f'<div class="{cls}">{h}{inner}</div>'

def bullets(items, neg=False):
    mark = "x" if neg else "check"
    lis = "".join(f'<li>{icon(mark, 16)}<span>{t}</span></li>' for t in items)
    cls = "bullets neg" if neg else "bullets"
    return f'<ul class="{cls}">{lis}</ul>'

def check_item(ic, title, desc):
    return f'''<div class="check-item">{icon(ic, 18)}<div><h3>{title}</h3><p>{desc}</p></div></div>'''

def tool(ic, name, sub, href):
    return f'''<a class="tool" href="{href}" target="_blank" rel="noopener">
        <span class="tool-icon">{icon(ic, 18)}</span>
        <span>{name}<small>{sub}</small></span>
      </a>'''

def related(items):
    lis = "".join(f'<a href="{h}">{l} {icon("arrow", 16)}</a>' for h, l in items)
    return f'<div class="related">{lis}</div>'

def sec_head(kicker, h2, p="", start=False):
    cls = "head-start" if start else "section-head"
    pp = f"<p>{p}</p>" if p else ""
    return f'<div class="{cls}"><span class="kicker">{kicker}</span><h2>{h2}</h2>{pp}</div>'

def page_hero(img, crumb, h1, sub, kicker=None):
    k = f'<span class="kicker">{kicker}</span>' if kicker else ""
    return f'''<section class="page-hero">
  <div class="hero-media" style="background-image:url('assets/img/{img}')"></div>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a><span>/</span><span>{crumb}</span></div>
      {k}
      <h1>{h1}</h1>
      <p>{sub}</p>
    </div>
  </div>
</section>'''

def lead(html):
    return f'<div class="wrap"><div class="lead-card">{html}</div></div>'

# ---------- homepage ----------
def home():
    cards = "".join([
        card("book", "عالم المكتبات", "أساسيات علم المكتبات وأنواعها ومصادر المعرفة", "world-libraries.html"),
        card("layers", "الفهرسة والتصنيف", "تنظيم مصادر المعلومات وأساليب الوصول إليها", "cataloging.html"),
        card("monitor", "المكتبات الرقمية", "المكتبات الإلكترونية وقواعد البيانات الرقمية", "digital-libraries.html"),
        card("landmark", "التراث المصري", "حفظ التراث وتوثيق المخطوطات والآثار", "heritage.html"),
        card("mail", "تواصل معنا", "عندك سؤال أو اقتراح؟ ابعتلنا رسالة من هنا", "about.html#contact", "راسلنا"),
        card("info", "عن المنصة", "رسالة مِداد وأهدافها وكيفية إعدادها", "about.html"),
        card("cap", "مكتبة الطالب", "أدوات ومهارات للبحث الجامعي والمذاكرة", "student-library.html"),
        card("cpu", "الذكاء الاصطناعي والمعلومات", "توظيف الذكاء الاصطناعي في خدمات المعلومات", "ai-information.html"),
    ])
    cards = cards.replace('<a class="card" href="about.html#contact"', '<a class="card card-gold" href="about.html#contact"')
    body = f'''<section class="hero">
  <div class="hero-media" style="background-image:url('assets/img/hero-library.jpg')"></div>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="kicker">منصة معرفية متخصصة</span>
      <h1>مِداد | منصة علم المكتبات والمعلومات</h1>
      <p>محتوى عربي مبسّط ومنظّم عن المكتبات والفهرسة والتصنيف والمصادر الرقمية وحفظ التراث، وتوظيف التقنيات الحديثة في إدارة المعلومات.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="#sections">ابدأ رحلتك {icon("arrow", 18)}</a>
        <a class="btn btn-ghost" href="about.html">عن المنصة</a>
      </div>
    </div>
  </div>
</section>

<section class="value-strip">
  <div class="wrap value-grid">
    <div class="value-item">
      <span class="value-icon">{icon("book", 20)}</span>
      <div><h3>محتوى مبسّط</h3><p>شرح واضح بعيد عن التعقيد</p></div>
    </div>
    <div class="value-item">
      <span class="value-icon">{icon("shield", 20)}</span>
      <div><h3>مصادر موثوقة</h3><p>مراجع وأدوات يمكن الاعتماد عليها</p></div>
    </div>
    <div class="value-item">
      <span class="value-icon">{icon("refresh", 20)}</span>
      <div><h3>تحديث مستمر</h3><p>أقسام تتأكد وتتحسّن باستمرار</p></div>
    </div>
  </div>
</section>

<section class="section section-cream" id="sections">
  <div class="wrap">
    {sec_head("الأقسام", "ابدأ رحلتك المعرفية", "سبعة أقسام تغطي علم المكتبات من الأساسيات حتى التقنيات الحديثة، وكل قسم صفحة كاملة فيها شرح ومراجع وأدوات.")}
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="section" id="why">
  <div class="wrap split">
    <div>
      <span class="kicker">ليه مِداد؟</span>
      <h2>لأن محتوى المكتبات والمعلومات غالبًا إما أكاديمي جاف أو مبعثر</h2>
      <p class="split-lead">مِداد بيجمع المحتوى في مكان واحد، بلغة عربية واضحة، وبترتيب يخليك توصل للمعلومة اللي بتدور عليها بسرعة.</p>
      <div class="reasons">
        <div class="reason">
          <span class="reason-icon">{icon("bulb", 20)}</span>
          <div><h3>عربي واضح</h3><p>شرح بالمصري المبسّط مع المصطلح العلمي في مكانه.</p></div>
        </div>
        <div class="reason">
          <span class="reason-icon">{icon("target", 20)}</span>
          <div><h3>بسط النظرية بالتطبيق</h3><p>كل مفهوم معه مثال عملي وأداة تقدر تختبرها.</p></div>
        </div>
        <div class="reason">
          <span class="reason-icon">{icon("link", 20)}</span>
          <div><h3>مصادر ملموسة ترجع لها</h3><p>مراجع وأدوات موثوقة بدل ما تدور ساعات.</p></div>
        </div>
      </div>
    </div>
    <div class="split-media">
      <img src="assets/img/student.jpg" alt="طالب يكتب ملاحظاته في مكتبة" width="1200" height="900">
    </div>
  </div>
</section>

<section class="cta">
  <div class="wrap cta-inner">
    <div>
      <h2>جاهز تبدأ من مكان محدد؟</h2>
      <p>إبدأ قسم «مكتبة الطالب» لو إنت بتذاكر، أو «عالم المكتبات» لو بتدور على الأساسيات من أولها.</p>
    </div>
    <a class="btn btn-gold" href="#sections">تصفح الأقسام {icon("arrow", 18)}</a>
  </div>
</section>'''
    write("index.html", document(
        "مِداد | منصة علم المكتبات والمعلومات",
        "منصة معرفية عربية مبسّطة عن علم المكتبات والمعلومات والفهرسة والتصنيف والمكتبات الرقمية والتراث المصري والذكاء الاصطناعي في إدارة المعلومات.",
        "index.html", body))

# ---------- section pages ----------
def world_libraries():
    body = f'''{page_hero("hero-library.jpg", "عالم المكتبات", "عالم المكتبات", "المكتبات مش مجرد أماكن مليانة كتب، لكنها مؤسسات معرفية بتجمع مصادر المعلومات وتنظمها وتحافظ عليها.")}
{lead("<strong>في الصفحة دي</strong> هنتعرف على عالم المكتبات، وأنواعها، وتاريخها، وأهم خدماتها، ودورها في نشر المعرفة وخدمة المجتمع. ومع التطور التكنولوجي اتغير دور المكتبات؛ فأصبحت بتقدم خدمات تقليدية ورقمية، وبتتيح الوصول إلى الكتب والمراجع والمخطوطات وقواعد البيانات من أماكن مختلفة.")}
<section class="section">
  <div class="wrap">
    {sec_head("التعريف", "ما هي المكتبة؟", "المكتبة مؤسسة ثقافية وتعليمية، ودورها أوسع من إعارة الكتب.", start=True)}
    <div class="duo">
      {panel("", "<p>المكتبة مؤسسة ثقافية وتعليمية تهتم بجمع مصادر المعلومات وتنظيمها وحفظها وإتاحتها للمستفيدين، سواء كانت كتبًا مطبوعة أو دوريات أو مخطوطات أو مصادر إلكترونية.</p><p>ولا يقتصر دور المكتبة على إعارة الكتب فقط، بل يمتد إلى دعم التعليم والبحث العلمي، وتنمية مهارات القراءة، ومساعدة الأفراد على الوصول إلى المعلومات الموثوقة.</p>")}
      {panel("", "<div class=" + '"callout"' + "><strong>الهدف الأساسي للمكتبة:</strong> توصيل المعرفة إلى المستفيد المناسب، في الوقت المناسب، بالطريقة المناسبة.</div>", True)}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("الأنواع", "تعرّف على أنواع المكتبات", "لكل نوع من المكتبات جمهوره ووظيفته ومصادره.")}
    <div class="cards">
      {card("landmark", "المكتبات العامة", "بتقدم خدماتها لمختلف أفراد المجتمع، وبتشجع على القراءة والتعلم المستمر، وبتتيح مصادر متنوعة للمعرفة والثقافة.")}
      {card("cap", "المكتبات الجامعية", "بتخدم الطلاب وأعضاء هيئة التدريس والباحثين، وبتوفر الكتب والمراجع والدوريات وقواعد البيانات اللازمة للدراسة والبحث العلمي.")}
      {card("monitor", "المكتبات الرقمية", "بتتيح الوصول إلى الكتب الإلكترونية والمقالات والمصادر الرقمية عبر الإنترنت، وبتساعد المستخدمين في البحث عن المعلومات من أي مكان.")}
      {card("book", "المكتبات المدرسية", "بتساعد الطلاب على تنمية مهارات القراءة والبحث، وبتوفر الكتب والقصص والمواد التعليمية المناسبة لمراحلهم الدراسية.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("التاريخ", "رحلة المكتبات عبر التاريخ", "من ألواح الطين إلى المكتبات الحديثة.", start=True)}
    <ul class="timeline">
      <li><h3>العصور القديمة</h3><p>حفظ النصوص على ألواح الطين والبردي والمخطوطات، حيث جُمعت النصوص وسُجلت المعرفة.</p></li>
      <li><h3>العصر الذهبي للحضارة الإسلامية</h3><p>ازدهار المكتبات ومراكز الترجمة والبحث، ومن أشهرها بيت الحكمة في بغداد.</p></li>
      <li><h3>العصر الحديث</h3><p>انتشار المكتبات العامة والجامعية، ثم ظهور المكتبات الرقمية وقواعد البيانات الإلكترونية.</p></li>
    </ul>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("الخدمات", "ماذا تقدم المكتبات لروّادها؟", "")}
    <div class="cards">
      {card("book", "الإعارة والاستعارة", "إتاحة الكتب للقراءة داخل المكتبة أو استعارتها لفترة محددة.")}
      {card("search", "البحث واسترجاع المعلومات", "الوصول إلى المصادر بالبحث في الفهارس وقواعد البيانات.")}
      {card("layers", "تنظيم مصادر المعرفة", "فهرسة المصادر وتصنيفها وترتيبها لتسهيل الوصول إليها.")}
      {card("users", "دعم التعليم والثقافة", "أنشطة وفعاليات وخدمات بتدعم القراءة والبحث العلمي.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("خطوات عملية", "إزاي تلاقي الكتاب اللي بتدور عليه؟", "فهارس المكتبات الإلكترونية بتساعدك توصل للكتاب من خلال عنوانه أو اسم مؤلفه أو موضوعه.", start=True)}
    <div class="steps">
      {step(1, "افتح موقع المكتبة أو الفهرس الإلكتروني", "من صفحة المكتبة على الإنترنت أو من داخل المكتبة.")}
      {step(2, "اكتب عنوان الكتاب أو اسم المؤلف", "في مربع البحث في الفهرس.")}
      {step(3, "راجع نتائج البحث", "وتأكد من بيانات المصدر: المؤلف، الناشر، سنة النشر.")}
      {step(4, "تعرّف على رقم التصنيف", "أو مكان وجود الكتاب على الرف.")}
      {step(5, "استخدم بيانات المصدر", "للوصول إليه أو طلبه من المكتبة.")}
      {step("", "نصيحة", "كل ما كانت كلمات البحث أكثر تحديدًا، زادت فرص الوصول إلى المصدر المناسب.", True)}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("مصادر خارجية", "اكتشف عالم المكتبات من مصادر موثوقة", "مواقع ومؤسسات مكتبية بتتيح مصادر متنوعة وأحدث التطورات في المجال.")}
    <div class="tools">
      {tool("globe", "WorldCat", "الفهرس العالمي", "https://search.worldcat.org")}
      {tool("landmark", "مكتبة الكونغرس الأمريكية", "loc.gov", "https://www.loc.gov")}
      {tool("link", "بنك المعرفة المصري", "ekb.eg", "https://www.ekb.eg")}
      {tool("users", "IFLA", "الاتحاد الدولي لجمعيات ومؤسسات المكتبات", "https://www.ifla.org")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("cataloging.html", "الفهرسة والتصنيف"), ("digital-libraries.html", "المكتبات الرقمية"), ("heritage.html", "التراث المصري")])}
  </div>
</section>'''
    write("world-libraries.html", document("عالم المكتبات | مِداد", "تعريف المكتبة وأنواعها وتاريخها وخدماتها، وخطوات البحث في فهرس المكتبة.", "world-libraries.html", body))

def cataloging():
    rows = [("التعريف", "وصف مصدر المعلومات وتسجيل بياناته", "تجميع المصادر حسب موضوعاتها"),
            ("الهدف", "تسهيل العثور على الكتاب والتمييز بين المصادر", "تحديد مكان الكتاب وترتيبه"),
            ("أمثلة", "اسم المؤلف، العنوان، بيانات النشر", "رقم ديوي أو رمز التصنيف"),
            ("النتيجة", "سجل ببليوجرافي يساعد في البحث", "رقم أو رمز يحدد مكان المصدر")]
    trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    body = f'''{page_hero("catalog.jpg", "الفهرسة والتصنيف", "الفهرسة والتصنيف", "تنظيم مصادر المعرفة ووصفها وترتيبها، وتسهيل الوصول إليها واسترجاعها بسرعة ودقة.")}
{lead("<strong>الفهرسة والتصنيف</strong> من العمليات الأساسية في علم المكتبات والمعلومات، حيث تساعدان على تنظيم مصادر المعرفة وتسهيل الوصول إليها واسترجاعها بسرعة ودقة. وتتناول هذه الصفحة أهم المفاهيم والأنظمة المستخدمة في وصف الكتب والمواد المعلوماتية وترتيبها داخل المكتبات التقليدية والرقمية.")}
<section class="section">
  <div class="wrap">
    {sec_head("المفاهيم", "ما المقصود بالفهرسة والتصنيف؟", "", start=True)}
    <div class="duo">
      {panel("الفهرسة", "<p>هي عملية وصف مصادر المعلومات وتسجيل بياناتها، مثل اسم المؤلف وعنوان الكتاب وبيانات النشر، لمساعدة المستفيد على العثور عليها بسهولة.</p>")}
      {panel("التصنيف", "<p>هو تنظيم مصادر المعلومات في مجموعات وفقًا لموضوعاتها، باستخدام رموز أو أرقام تساعد على تحديد مكان كل مصدر داخل المكتبة.</p>")}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("مقارنة", "الفرق بين الفهرسة والتصنيف", "أربعة أوجه توضح الفرق بين العمليتين.")}
    <div class="table-wrap">
      <table>
        <thead><tr><th>وجه المقارنة</th><th>الفهرسة</th><th>التصنيف</th></tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("نظام التصنيف", "كيف يعمل نظام ديوي العشري؟", "", start=True)}
    {panel("", "<p>يُعد نظام ديوي العشري من أشهر أنظمة تصنيف الكتب في المكتبات، حيث يقسم المعرفة إلى عشرة أقسام رئيسية، ويُخصّص لكل قسم رقم يساعد على تحديد موضوع الكتاب ومكانه على الرف.</p>")}
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("رحلة الكتاب", "رحلة الكتاب داخل المكتبة", "يمر الكتاب بعدة مراحل قبل أن يصل إلى القارئ.")}
    <div class="steps">
      {step(1, "اقتناء الكتاب", "اختيار الكتب وتوفيرها للمكتبة.")}
      {step(2, "فهرسة الكتاب", "تسجيل بيانات الكتاب ومؤلفه.")}
      {step(3, "تصنيف الكتاب", "تحديد موضوع الكتاب ورقم تصنيفه.")}
      {step(4, "وصول الكتاب للقارئ", "إتاحة الكتاب للبحث والقراءة أو الإعارة.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("مصادر خارجية", "اكتشف المزيد", "للتعمق في مجال الفهرسة والتصنيف، يمكنك الاستعانة بالمصادر التالية للتعرف على المعايير الدولية لتنظيم مصادر المعلومات، واستكشاف أنظمة التصنيف المستخدمة في المكتبات حول العالم.")}
    <div class="tools">
      {tool("landmark", "تصنيف مكتبة الكونغرس", "loc.gov", "https://www.loc.gov")}
      {tool("layers", "نظام ديوي العشري", "oclc.org", "https://www.oclc.org/en/dewey.html")}
      {tool("globe", "WorldCat", "الفهرس العالمي", "https://search.worldcat.org")}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("world-libraries.html", "عالم المكتبات"), ("digital-libraries.html", "المكتبات الرقمية"), ("ai-information.html", "الذكاء الاصطناعي والمعلومات")])}
  </div>
</section>'''
    write("cataloging.html", document("الفهرسة والتصنيف | مِداد", "مفاهيم الفهرسة والتصنيف، والمقارنة بينهما، ونظام ديوي العشري، ورحلة الكتاب داخل المكتبة.", "cataloging.html", body))

def digital_libraries():
    pros = ["سهولة الوصول: تتيح الوصول إلى مصادر المعلومات من أي مكان وفي أي وقت عبر الإنترنت",
            "سرعة البحث: تساعد على الوصول إلى الكتب والمراجع بسرعة باستخدام الكلمات المفتاحية",
            "تنوع المصادر: تضم الكتب الإلكترونية والمقالات العلمية والصور والمخطوطات والوثائق",
            "توفير المساحة: تحفظ عددًا كبيرًا من المصادر دون الحاجة إلى مساحات تخزين ورقية كبيرة",
            "دعم البحث العلمي: تساعد الطلاب والباحثين في جمع المعلومات وإعداد الدراسات والأبحاث"]
    cons = ["الحاجة إلى الإنترنت: قد يصعب الوصول إلى بعض المصادر عند انقطاع الاتصال",
            "الأجهزة الإلكترونية: تحتاج إلى هاتف أو حاسوب أو جهاز مناسب لقراءة المحتوى",
            "حقوق النشر: لا تتوفر جميع الكتب كاملة مجانًا، فقد تخضع بعض المواد لقيود حقوق الملكية الفكرية",
            "المشكلات التقنية: قد تؤثر الأعطال أو توقف المواقع في الوصول إلى المعلومات",
            "صعوبة القراءة الطويلة: قد يشعر بعض المستخدمين بالإجهاد عند القراءة من الشاشات لفترات طويلة"]
    body = f'''{page_hero("digital.jpg", "المكتبات الرقمية", "المكتبات الرقمية", "تنظيم مصادر المعلومات وإتاحتها عبر الإنترنت: كتب إلكترونية ومقالات ومخطوطات ومواد رقمية في مكان واحد.")}
{lead("<strong>المكتبات الرقمية</strong> وسيلة حديثة لتنظيم مصادر المعلومات وإتاحتها عبر الإنترنت، حيث تضم الكتب الإلكترونية والمقالات العلمية والصور والمخطوطات وغيرها من المواد الرقمية. وتساعد الطلاب والباحثين على الوصول إلى المعرفة بسرعة وسهولة، والبحث في مصادر متعددة دون الحاجة إلى زيارة المكتبة فعليًا.")}
<section class="section">
  <div class="wrap">
    {sec_head("المميزات والعيوب", "مميزات المكتبات الرقمية وعيوبها", "الصورة مش واحدة لكل المستخدمين، وكل ميزة معها حدها.")}
    <div class="duo">
      {panel("أولًا: المميزات", bullets(pros))}
      {panel("ثانيًا: العيوب", bullets(cons, neg=True))}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("أمثلة", "أشهر المكتبات الرقمية", "نماذج معروفة بتوفر مصادر رقمية للطلاب والباحثين.")}
    <div class="cards">
      {card("book", "مشروع جوتنبرج", "مكتبة إلكترونية تضم آلاف الكتب المجانية، وتركز على الكتب التي أصبحت متاحة ضمن الملكية العامة، ويمكن قراءة كثير منها أو تحميلها.")}
      {card("globe", "المكتبة الرقمية العالمية", "توفر مواد تراثية وثقافية من دول مختلفة، مثل المخطوطات والخرائط والصور التاريخية، وتساعد على التعرف على ثقافات العالم.")}
      {card("search", "كتب جوجل", "خدمة تتيح البحث داخل ملايين الكتب، والتعرّف على بياناتها ومحتواها، مع إمكانية قراءة بعض الكتب أو معاينة أجزاء منها حسب الإتاحة.")}
      {card("landmark", "مكتبة الكونغرس", "من أكبر المكتبات في العالم، وتوفر مجموعات رقمية متنوعة تشمل الكتب والمخطوطات والصور والخرائط والوثائق التاريخية.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("روابط", "روابط المكتبات الرقمية", "مواقع تنفع تبدأ منها بحثك.")}
    <div class="tools">
      {tool("book", "كتب جوجل", "books.google.com", "https://books.google.com")}
      {tool("landmark", "مكتبة الكونغرس الرقمية", "loc.gov", "https://www.loc.gov")}
      {tool("globe", "مشروع جوتنبرج", "gutenberg.org", "https://www.gutenberg.org")}
      {tool("link", "مكتبة اليونسكو الرقمية", "unesco.org", "https://www.unesco.org")}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("world-libraries.html", "عالم المكتبات"), ("cataloging.html", "الفهرسة والتصنيف"), ("student-library.html", "مكتبة الطالب")])}
  </div>
</section>'''
    write("digital-libraries.html", document("المكتبات الرقمية | مِداد", "مميزات المكتبات الرقمية وعيوبها، وأشهر المكتبات الرقمية وروابطها.", "digital-libraries.html", body))

def heritage():
    body = f'''{page_hero("heritage.jpg", "التراث المصري", "التراث المصري", "جزء مهم من الهوية الثقافية والحضارية لمصر، بيعكس تاريخ المجتمع وعاداته وتقاليده عبر العصور.")}
{lead("<strong>يُعد التراث المصري</strong> جزءًا مهمًا من الهوية الثقافية والحضارية لمصر، فهو يعكس تاريخ المجتمع وعاداته وتقاليده عبر العصور. ويشمل التراث المباني الأثرية والمساجد التاريخية والمخطوطات والحرف التقليدية والموروثات الشعبية التي انتقلت من جيل إلى آخر. وتهدف هذه الصفحة إلى التعريف بأهم مظاهر التراث المصري، ودور المكتبات ومراكز المعلومات في توثيقه وحفظه وإتاحته للأجيال القادمة.")}
<section class="section">
  <div class="wrap">
    {sec_head("النوعان", "نوعا التراث المصري", "ينقسم التراث المصري إلى نوعين أساسيين، يعبران عن تاريخ مصر وهويتها الثقافية.")}
    <div class="duo">
      {panel("التراث المادي", "<p>يشمل الآثار والمباني التاريخية والمساجد القديمة والمخطوطات والتماثيل والأدوات التي استخدمها الإنسان في الماضي، مثل الأهرامات والمساجد الأثرية والقصور التاريخية.</p>")}
      {panel("التراث غير المادي", "<p>يشمل العادات والتقاليد والفنون الشعبية والحرف اليدوية والأغاني والحكايات المتوارثة بين الأجيال، مثل صناعة الخيامية وفن التحطيب والاحتفالات الشعبية.</p>")}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("مظاهر", "مظاهر من التراث المصري", "نماذج بتعبر عن تنوع التراث الفني والمعماري والحرفي في مصر.")}
    <div class="cards">
      {card("users", "التنورة المصرية", "من الفنون الأدائية الشعبية المعروفة في مصر، وتتميز بالحركة الدائرية والملابس الملونة، وتعبر عن جانب من التراث الفني والثقافي المصري.")}
      {card("layers", "فن الخيامية", "حرفة يدوية مصرية تعتمد على زخرفة الأقمشة وتطريزها بأشكال وألوان متنوعة، وتُعد من الفنون الشعبية التي تعبر عن مهارة الحرفيين المصريين.")}
      {card("landmark", "شارع المعز بالقاهرة", "يضم مجموعة مميزة من المباني والآثار الإسلامية التاريخية، ويُظهر جمال العمارة والزخارف التي تميزت بها القاهرة عبر العصور.")}
      {card("globe", "الأهرامات وأبو الهول", "من أشهر المعالم الأثرية في مصر، وتعكس عظمة الحضارة المصرية القديمة وتقدمها في الهندسة والعمارة.")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("الدور", "دور المكتبات في حفظ التراث المصري", "المكتبات ومراكز المعلومات بتساهم في حفظ التراث من خلال العمل على مصادره.", start=True)}
    <div class="duo">
      {panel("", bullets([
        "جمع المصادر التاريخية المتعلقة بالتراث",
        "فهرستها وتصنيفها لتصبح قابلة للبحث",
        "رقمنتها لتسهيل الوصول إليها وحمايتها",
        "إتاحتها للباحثين والأجيال القادمة"]))}
      {panel("", "<div class=" + '"quote"' + ">يسعى موقع مِداد إلى إبراز أهمية التراث المصري ودور المكتبات ومراكز المعلومات في الحفاظ عليه للأجيال القادمة. فمن خلال جمع المصادر التاريخية وفهرستها وتصنيفها ورقمنتها، يمكن تسهيل الوصول إلى المعلومات التراثية ودعم البحث العلمي ونشر المعرفة بتاريخ مصر وحضارتها.<br><br><strong>حفظ التراث مسؤولية مشتركة، والمعرفة هي الطريق إلى صون هويتنا الثقافية.</strong></div>", True)}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("cataloging.html", "الفهرسة والتصنيف"), ("digital-libraries.html", "المكتبات الرقمية"), ("world-libraries.html", "عالم المكتبات")])}
  </div>
</section>'''
    write("heritage.html", document("التراث المصري | مِداد", "التراث المادي وغير المادي في مصر، ومظاهره، ودور المكتبات في حفظه وتوثيقه.", "heritage.html", body))

def ai_information():
    pros = ["سرعة البحث: يساعد على الوصول إلى المعلومات والمصادر المطلوبة في وقت قصير",
            "توفير الوقت والجهد: يساهم في إنجاز بعض المهام المتكررة بصورة أسرع",
            "تحسين تنظيم المعلومات: يساعد في الفهرسة والتصنيف واستخراج البيانات",
            "تطوير خدمات المستفيدين: يوفر أدوات للمساعدة والإجابة عن الأسئلة",
            "دعم البحث العلمي: يساعد الباحثين في تلخيص النصوص واكتشاف المصادر المرتبطة بموضوعاتهم"]
    cons = ["احتمال وجود معلومات غير دقيقة: قد يقدم إجابات خاطئة تحتاج إلى التحقق",
            "الخصوصية: يجب حماية بيانات المستخدمين وعدم إدخال معلومات شخصية أو سرية في أدوات غير موثوقة",
            "حقوق الملكية الفكرية: ينبغي مراعاة حقوق المؤلفين ومصادر المحتوى",
            "الاعتماد الزائد على التقنية: لا يغني الذكاء الاصطناعي عن التفكير النقدي والخبرة البشرية",
            "الحاجة إلى المراجعة: يجب على أخصائي المكتبات التأكد من دقة النتائج قبل اعتمادها"]
    body = f'''{page_hero("ai.jpg", "الذكاء الاصطناعي والمعلومات", "الذكاء الاصطناعي والمعلومات", "تقنيات حديثة بتساعد على تنظيم مصادر المعرفة، وتسريع البحث والاسترجاع، وتحسين الخدمات المقدمة للمستفيدين.")}
{lead("<strong>يُعد الذكاء الاصطناعي</strong> من التقنيات الحديثة التي أحدثت تطورًا كبيرًا في مجال المكتبات والمعلومات، حيث يساعد على تنظيم مصادر المعرفة، وتسريع عمليات البحث والاسترجاع، وتحسين الخدمات المقدمة للمستفيدين. وأصبح يُستخدم في تحليل المعلومات، والإجابة عن الأسئلة، وتلخيص النصوص، واكتشاف المصادر المناسبة للبحث العلمي.")}
<section class="section">
  <div class="wrap">
    {sec_head("الاستخدامات", "أهم استخدامات الذكاء الاصطناعي في المكتبات", "أربعة مجالات ظهر فيها الأثر بشكل واضح.")}
    <div class="cards">
      {card("layers", "الفهرسة والتصنيف الآلي", "يمكن استخدام الذكاء الاصطناعي في تحليل محتوى الكتب والوثائق، واستخراج بياناتها الأساسية، واقتراح الموضوعات والتصنيفات المناسبة، مما يساعد أخصائي المكتبات على تنظيم مصادر المعلومات واسترجاعها بسهولة أكبر.")}
      {card("search", "تحسين البحث داخل المكتبات", "يساعد على تحسين عمليات البحث من خلال فهم أسئلة المستخدمين واقتراح المصادر والكتب المناسبة لموضوع البحث، مما يوفر الوقت والجهد ويسهّل الوصول إلى المعلومات.")}
      {card("landmark", "رقمنة التراث وحفظه", "يساعد في تحويل الوثائق والمخطوطات القديمة إلى نصوص رقمية قابلة للبحث، والتعرّف على الكلمات داخل الصور، مما يسهّل حفظ التراث التاريخي وإتاحته للباحثين والأجيال القادمة.")}
      {card("users", "المساعدات الذكية", "روبوتات المحادثة بتتيح للمستفيدين طرح الأسئلة والحصول على إجابات وإرشادات حول خدمات المكتبة ومصادر المعلومات، وبتساعد في توجيه الباحثين إلى المصادر المناسبة لاحتياجاتهم.")}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("التقييم", "مميزات وتحديات الذكاء الاصطناعي في المكتبات", "الاستخدام المسؤول هو الفرق بين أداة مفيدة وأداة مضرة.")}
    <div class="duo">
      {panel("أولًا: المميزات", bullets(pros))}
      {panel("ثانيًا: التحديات", bullets(cons, neg=True))}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("الخلاصة", "الخلاصة", "", start=True)}
    <div class="quote">يحقق الذكاء الاصطناعي فوائد كبيرة للمكتبات ومراكز المعلومات عند استخدامه بصورة مسؤولة، مع مراجعة النتائج والحفاظ على الخصوصية وحقوق الملكية الفكرية. ومع تطور هذه التقنيات، تظل الخبرة البشرية والتفكير النقدي والتحقق من مصادر المعلومات عناصر أساسية لضمان الاستخدام الصحيح والمسؤول.</div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("digital-libraries.html", "المكتبات الرقمية"), ("cataloging.html", "الفهرسة والتصنيف"), ("student-library.html", "مكتبة الطالب")])}
  </div>
</section>'''
    write("ai-information.html", document("الذكاء الاصطناعي والمعلومات | مِداد", "تطبيقات الذكاء الاصطناعي في المكتبات، ومميزاته وتحدياته، والاستخدام المسؤول.", "ai-information.html", body))

def student_library():
    steps = [("اختيار الموضوع", "حدّد موضوعًا واضحًا ومناسبًا للتكليف."),
             ("تحديد هدف البحث", "اعرف الأسئلة اللي عايز البحث يجاوب عنها."),
             ("جمع المعلومات", "استخدم الكتب والمقالات العلمية والمواقع الموثوقة."),
             ("تنظيم المحتوى", "قسّم البحث إلى مقدمة وعناصر رئيسية وخاتمة."),
             ("كتابة البحث", "اعرض المعلومات بأسلوبك، مع توضيح الأفكار والاستشهاد بالمصادر."),
             ("توثيق المراجع", "سجّل بيانات كل مصدر استخدمته."),
             ("المراجعة النهائية", "راجع اللغة والتنسيق وتأكد من صحة المعلومات.")]
    st = "".join(step(i + 1, t, d) for i, (t, d) in enumerate(steps))
    st += step("", "نصيحة", "لا تعتمد على مصدر واحد، وابدأ دائمًا بتحديد الكلمات المفتاحية قبل البحث.", True)
    checks = [("globe", "مصدر المعلومة", "هل المعلومة منشورة في موقع رسمي أو مؤسسة علمية موثوقة؟"),
              ("users", "اسم المؤلف", "هل الكاتب متخصص في الموضوع؟"),
              ("clock", "تاريخ النشر", "هل المعلومات حديثة ومناسبة لموضوع البحث؟"),
              ("link", "الأدلة والمراجع", "هل المعلومة مدعومة بأدلة ومصادر يمكن الرجوع إليها؟"),
              ("shield", "مقارنة المعلومات", "هل توجد مصادر موثوقة أخرى تؤكد المعلومة نفسها؟")]
    ch = "".join(check_item(*c) for c in checks)
    body = f'''{page_hero("hero-library.jpg", "مكتبة الطالب", "مكتبة الطالب", "مساحتك المعرفية اللي بتساعدك على تطوير مهاراتك الدراسية والبحثية.")}
{lead("<strong>مرحبًا بك في مكتبة الطالب</strong> من منصة مِداد. هتلاقي هنا إرشادات عملية للبحث العلمي، وإعداد الأبحاث والتكليفات الجامعية، وتنظيم المراجع وتوثيق المصادر، بالإضافة إلى أدوات ومواقع مفيدة للمذاكرة والوصول إلى المعلومات الموثوقة. هدفنا إنك تتعلم إزاي تبحث، وتفهم، وتنظم معلوماتك، وتستخدمها بطريقة صحيحة في دراستك الجامعية.")}
<section class="section">
  <div class="wrap">
    {sec_head("الخطوات", "إزاي تعمل بحث جامعي ناجح؟", "إعداد البحث الجامعي مش مجرد تجميع معلومات، لكنه عملية منظمة بتبدأ بتحديد الموضوع وتنتهي بكتابة النتائج وتوثيق المصادر.")}
    <div class="steps">{st}</div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("المهارات", "مهارات وأدوات يحتاجها كل طالب جامعي", "أربع مهارات بتفرق في الدراسة والبحث.")}
    <div class="cards">
      {card("pencil", "تنظيم المذاكرة", "نظّم محاضراتك وملاحظاتك، وقسّم المهام الكبيرة إلى خطوات صغيرة، وحدّد وقتًا مناسبًا لكل مهمة.", "world-libraries.html", "اكتشف")}
      {card("search", "البحث العلمي", "تعلّم كيفية اختيار موضوع البحث، وتحديد الكلمات المفتاحية، والوصول إلى الكتب والمقالات.", "cataloging.html", "اكتشف")}
      {card("monitor", "استخدام المكتبات الرقمية", "استفد من الكتب الإلكترونية وقواعد البيانات والفهارس الرقمية للوصول إلى المعلومات من أي مكان.", "digital-libraries.html", "اكتشف")}
      {card("book", "توثيق المراجع", "سجّل بيانات الكتب والمقالات التي استخدمتها، واذكر المصادر داخل البحث وفي قائمة المراجع حفاظًا على الأمانة العلمية.", "heritage.html", "اكتشف")}
    </div>
  </div>
</section>
<section class="section check-band">
  <div class="wrap check-grid">
    <div>
      <span class="kicker">جوهرة أساسية</span>
      <h2>التحقق من المعلومات</h2>
      <p>مش كل معلومة بنلاقيها على الإنترنت بتكون صحيحة، وعشان كده لازم نتأكد من موثوقية المصدر قبل استخدامه في الأبحاث والتكليفات الجامعية.</p>
    </div>
    <div class="check-list">{ch}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("الأمانة العلمية", "الأمانة العلمية وحقوق الملكية الفكرية", "من أهم المبادئ التي يجب على كل طالب جامعي الالتزام بها عند إعداد الأبحاث والتكليفات.", start=True)}
    <div class="duo">
      {panel("ما المقصود بالسرقة الأدبية؟", "<p>هي استخدام كلمات أو أفكار أو أعمال شخص آخر وتقديمها على أنها عمل شخصي، دون الإشارة إلى المصدر الأصلي.</p><div class=" + '"callout"' + " style=" + '"margin-top:16px"' + "><strong>مهم:</strong> تغيير بعض الكلمات في نص منقول لا يُغني عن توثيق المصدر، حتى لو أعدت صياغة الفكرة بأسلوبك.</div>")}
      {panel("إزاي تحافظ على الأمانة العلمية؟", bullets([
        "اكتب الأفكار بأسلوبك بعد فهمها جيدًا",
        "ضع علامات الاقتباس عند نقل نص حرفي",
        "وثّق الكتب والمقالات والمواقع التي اعتمدت عليها",
        "أضف قائمة بالمراجع في نهاية البحث",
        "لا تنسب أفكار الآخرين أو أعمالهم إلى نفسك"]))}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("مواقع وأدوات", "مواقع وأدوات تساعدك في دراستك", "احرص دائمًا على مراجعة موثوقية المعلومات قبل استخدامها في أبحاثك.")}
    <div class="tools">
      {tool("globe", "WorldCat", "الفهرس العالمي", "https://search.worldcat.org")}
      {tool("link", "بنك المعرفة المصري", "ekb.eg", "https://www.ekb.eg")}
      {tool("search", "Google Scholar", "scholar.google.com", "https://scholar.google.com")}
      {tool("book", "Zotero", "zotero.org", "https://www.zotero.org")}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {sec_head("أقسام ذات صلة", "كمّل من هنا", "")}
    {related([("world-libraries.html", "عالم المكتبات"), ("digital-libraries.html", "المكتبات الرقمية"), ("ai-information.html", "الذكاء الاصطناعي والمعلومات")])}
  </div>
</section>'''
    write("student-library.html", document("مكتبة الطالب | مِداد", "خطوات إعداد البحث الجامعي، ومهارات الدراسة، والتحقق من المعلومات، والأمانة العلمية، وأدوات مفيدة للطالب.", "student-library.html", body))

def about():
    goals = ["تبسيط مفاهيم علم المكتبات والمعلومات",
             "التعريف بالفهرسة والتصنيف وأساليب تنظيم مصادر المعرفة",
             "نشر الوعي بأهمية المكتبات الرقمية ومصادر المعلومات الإلكترونية",
             "تسليط الضوء على التراث المصري وطرق الحفاظ عليه",
             "توضيح دور الذكاء الاصطناعي في تطوير خدمات المعلومات",
             "مساعدة الطلاب على إعداد البحوث الجامعية بطريقة علمية سليمة",
             "تشجيع الاستخدام الواعي والمسؤول للمعلومات والتكنولوجيا"]
    body = f'''{page_hero("hero-library.jpg", "عن المنصة", "عن منصة مِداد", "منصة معرفية تعليمية تهدف إلى نشر المعرفة في مجال المكتبات والمعلومات، وتقديم محتوى مبسط ومفيد للطلاب والباحثين.")}
{lead("<strong>مِداد هي منصة معرفية تعليمية</strong> تهدف إلى نشر المعرفة في مجال المكتبات والمعلومات، وتقديم محتوى مبسط ومفيد للطلاب والباحثين وكل المهتمين بعالم المعرفة. تجمع المنصة بين علم المكتبات والمعلومات، والفهرسة والتصنيف، والمكتبات الرقمية، وحفظ التراث المصري، وتوظيف الذكاء الاصطناعي في إدارة المعلومات، بالإضافة إلى تقديم مصادر وأدوات تساعد الطلاب في رحلتهم التعليمية. نسعى من خلال مِداد إلى جعل المعرفة أكثر سهولة وتنظيمًا، وتشجيع البحث والتعلم المستمر، والاستفادة من التقنيات الحديثة في الوصول إلى المعلومات الموثوقة.")}
<section class="section">
  <div class="wrap">
    <div class="duo">
      {panel("رسالة مِداد", "<p>نسعى إلى تقديم محتوى معرفي منظم يساعد الطلاب والباحثين على فهم علم المكتبات والمعلومات، والوصول إلى مصادر موثوقة، ومواكبة التطورات التكنولوجية في مجال إدارة المعرفة.</p>")}
      {panel("أهداف المنصة", bullets(goals))}
    </div>
  </div>
</section>
<section class="section section-cream">
  <div class="wrap">
    {sec_head("الإعداد", "إعداد المنصة", "تم إعداد منصة مِداد ضمن مشروع تعليمي يهدف إلى توظيف المعرفة الرقمية في مجال المكتبات والمعلومات.")}
    <div class="duo">
      {panel("", "<ul class=" + '"bullets"' + "><li>" + icon("pencil", 16) + "<span>إعداد وتصميم: يوسف محمد محمود وعمرو خالد فتحي</span></li><li>" + icon("cap", 16) + "<span>التخصص: المكتبات والمعلومات</span></li><li>" + icon("info", 16) + "<span>مشروع تعليمي للتعريف بأهم مصادر المعلومات والخدمات المعرفية الحديثة</span></li></ul>")}
      {panel("حقوق الاستخدام", "<p>محتوى مِداد تعليمي، مُقدَّم للاستفادة الشخصية والبحثية، ويهدف إلى مساعدة الطالب والباحث على فهم موضوعات المكتبات والمعلومات ومصادرها.</p><p style=" + '"margin-top:12px"' + ">عند الاقتباس من المحتوى أو الاستفادة منه في عمل بحثي، يُرجى الإشارة إلى المصدر الأصلي الذي استند إليه المحتوى مع ذكر منصة مِداد، حفاظًا على الأمانة العلمية وحقوق أصحاب الأعمال.</p><p style=" + '"margin-top:12px"' + ">المحتوى مساعدة للفهم والدراسة، وليس بديلًا عن المراجع الأكاديمية والكتب والدوريات المتخصصة، ويبقى الرجوع إليها هو الأساس في أي بحث أو توثيق.</p>")}
    </div>
  </div>
</section>
<section class="section" id="contact">
  <div class="wrap">
    {sec_head("تواصل", "تواصل معنا", "عندك سؤال أو اقتراح أو ملاحظة على محتوى قسم؟ اكتب رسالتك وهتوصل على إيميل المنصة.")}
    <form class="contact-form" id="contact-form" name="contact" method="POST" action="mailto:{EMAIL}" enctype="text/plain">
      <p class="hp"><label>لا تملأ هذا الحقل: <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></p>
      <div class="form-row">
        <label>الاسم<input type="text" name="name" required placeholder="اسمك"></label>
        <label>الإيميل<input type="email" name="email" required placeholder="بريدك الإلكتروني"></label>
      </div>
      <label>الرسالة<textarea name="message" rows="5" required placeholder="اكتب رسالتك هنا"></textarea></label>
      <button class="btn btn-gold" type="submit">ابعت الرسالة {icon("arrow", 18)}</button>
      <p class="form-note" id="form-status">لو مش عايز تستخدم النموذج، تقدر تبعت على <a href="mailto:{EMAIL}">{EMAIL}</a> مباشرة.</p>
    </form>
    <script>
    (function(){{
      var f = document.getElementById('contact-form');
      if (!f) return;
      var status = document.getElementById('form-status');
      f.addEventListener('submit', function(e){{
        e.preventDefault();
        var name = f.elements['name'].value.trim();
        var email = f.elements['email'].value.trim();
        var msg = f.elements['message'].value.trim();
        var subject = 'رسالة من موقع مِداد' + (name ? ' — ' + name : '');
        var body = msg + '\n\n— ' + name + (email ? '\n' + email : '');
        var href = 'mailto:{EMAIL}?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        window.location.href = href;
        if (status) status.textContent = 'هنفتح تطبيق الإيميل عندك والرسالة جاهزة، ابعت الضغط على إرسال.';
      }});
    }})();
    </script>
  </div>
</section>
<section class="cta">
  <div class="wrap cta-inner">
    <div>
      <h2>ابدأ من قسم يناسبك</h2>
      <p>سبعة أقسام تغطي علم المكتبات من الأساسيات حتى التقنيات الحديثة.</p>
    </div>
    <a class="btn btn-gold" href="index.html#sections">تصفح الأقسام {icon("arrow", 18)}</a>
  </div>
</section>'''
    write("about.html", document("عن المنصة | مِداد", "نبذة عن منصة مِداد ورسالتها وأهدافها وإعدادها وحقوق الاستخدام.", "about.html", body))


def write_extra():
    import io as _io
    # 404
    body404 = """<section class="section" style="padding:120px 0;text-align:center">
  <div class="wrap">
    <span class="kicker" style="justify-content:center">404</span>
    <h1 style="font-size:34px;color:#111c32;margin:14px 0 10px">الصفحة مش موجودة</h1>
    <p style="color:#5c6577;max-width:520px;margin:0 auto 26px">الرابط اللي فتحته ممكن يكون قديم أو فيه خطأ إملائي. تقدر ترجع للرئيسية أو تبدأ من الأقسام.</p>
    <a class="btn btn-gold" href="/index.html">الرئيسية</a>
  </div>
</section>"""
    h404 = document("الصفحة غير موجودة | مِداد", "الصفحة المطلوبة غير موجودة على منصة مِداد.", "404.html", body404, path="404.html")
    for f in ["index.html", "world-libraries.html", "cataloging.html", "digital-libraries.html", "heritage.html",
              "ai-information.html", "student-library.html", "about.html", "assets/styles.css", "assets/favicon.svg"]:
        h404 = h404.replace('href="' + f + '"', 'href="/' + f + '"')
    h404 = h404.replace('src="assets/', 'src="/assets/')
    with io.open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(h404)
    print("wrote 404.html", len(h404))

    # thanks
    body_thanks = """<section class="section thanks-box">
  <div class="wrap">
    <span class="card-icon" style="margin:0 auto;width:56px;height:56px">""" + icon("check", 26) + """</span>
    <h1>وصلت رسالتك</h1>
    <p>شكرًا لتواصلك مع مِداد. هنراجع رسالتك ونرد عليك على الإيميل اللي كتبته.</p>
    <p style="margin-top:22px"><a class="btn btn-gold" href="/index.html">رجوع للرئيسية</a></p>
  </div>
</section>"""
    write("thanks.html", document("شكرًا لتواصلك | مِداد", "تم استلام رسالتك على منصة مِداد.", "thanks.html", body_thanks, path="thanks.html"))

    # robots
    robots = "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n"
    with _io.open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    # sitemap
    pages = [("", "1.0"), ("world-libraries.html", "0.8"), ("cataloging.html", "0.8"),
             ("digital-libraries.html", "0.8"), ("heritage.html", "0.8"), ("ai-information.html", "0.8"),
             ("student-library.html", "0.9"), ("about.html", "0.6")]
    items = "".join("  <url><loc>" + BASE + p + "</loc><changefreq>monthly</changefreq><priority>" + pr + "</priority></url>\n" for p, pr in pages)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n"
    with _io.open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    print("extras written")

def favicon():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="16" fill="#ffd54f"/>
<text x="32" y="45" font-family="Cairo, Tahoma, sans-serif" font-size="38" font-weight="900" fill="#111c32" text-anchor="middle">م</text>
</svg>'''
    with io.open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(svg)

if __name__ == "__main__":
    home()
    world_libraries()
    cataloging()
    digital_libraries()
    heritage()
    ai_information()
    student_library()
    about()
    favicon()
    write_extra()
    print("done")
