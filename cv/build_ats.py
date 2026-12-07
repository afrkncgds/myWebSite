"""Build the ATS-friendly TR and EN CVs (PDF + DOCX).

Usage (from the repo root):
    python3 cv/build_ats.py

ATS (applicant tracking system) parsers read a CV top to bottom as plain text.
This layout keeps everything in one column, in reading order, with standard
section headings, real text (no icons, photo or text in images) and dates in
one consistent format. The DOCX copy is written only when python-docx is
installed (pip install python-docx); many ATS portals parse .docx best.

Outputs:
    public/files/ayhan_furkan_cagdas_cv_ats.pdf      (+ .docx)
    public/files/ayhan_furkan_cagdas_cv_ats_en.pdf   (+ .docx)
"""

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cv" / "out"
FILES = ROOT / "public" / "files"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

NAME = "Ayhan Furkan Çağdaş"
LINKS = [
    ("frkncagdas@gmail.com", "mailto:frkncagdas@gmail.com"),
    ("+90 541 918 96 71", "tel:+905419189671"),
    ("linkedin.com/in/furkan-çağdaş-41058292",
     "https://www.linkedin.com/in/furkan-%C3%A7a%C4%9Fda%C5%9F-41058292"),
    ("github.com/afrkncgds", "https://github.com/afrkncgds"),
    ("ayhanfurkancagdas.vercel.app", "https://ayhanfurkancagdas.vercel.app"),
]

TR = {
    "lang": "tr",
    "file": "ayhan_furkan_cagdas_cv_ats",
    "headline": "Full-Stack Developer | Senior Frontend Developer | Takım Lideri",
    "location": "Kadıköy, İstanbul",
    "h": {
        "summary": "Profesyonel Özet", "skills_kw": "Temel Yetkinlikler",
        "experience": "İş Deneyimi", "projects": "Projeler", "education": "Eğitim",
        "certs": "Sertifikalar", "tech": "Teknik Beceriler", "languages": "Diller",
    },
    "summary": (
        "React, TypeScript, React Native ve Node.js ile uçtan uca web ve mobil uygulama "
        "geliştiren Full-Stack Developer. Pine-up Reklam Ajansı'nda Senior Frontend Developer "
        "ve takım lideri olarak projeleri ekibe dağıtıyor, yazılım tarafının tamamından "
        "sorumluyum. VitrA, Honda ve Bitay gibi markalar için responsive, performans ve SEO "
        "odaklı projeler geliştirdim. Yazılımdan önce 11 yıl perakendede çalıştım ve mağaza "
        "müdürlüğü yaptım; ekip yönetimi ve müşteri iletişimi deneyimimi yazılım ekiplerine taşıyorum."
    ),
    "keywords": [
        "React", "TypeScript", "JavaScript (ES6+)", "React Native", "Node.js", "Express",
        "REST API", "WordPress", "SEO", "Web Performansı", "HTML5", "CSS3", "Sass / SCSS",
        "Responsive Tasarım", "Svelte", "C# / .NET", "SQL", "MongoDB", "Git",
        "Takım Liderliği", "Proje Yönetimi", "Mentorluk",
    ],
    "experience": [
        {
            "title": "Senior Frontend Developer & Takım Lideri",
            "company": "Pine-up Reklam Ajansı", "place": "İstanbul",
            "dates": "2023 – Günümüz",
            "bullets": [
                "Frontend Developer olarak başladım; Senior Frontend Developer ve takım lideri rolüne yükseldim.",
                "WordPress, TypeScript, teknik SEO, data layer ve web performansını Pine-up'ta öğrenip projelerde uyguluyorum.",
                "Ekibe gelen projeleri planlayıp geliştiricilere dağıtıyor, yazılım tarafının tamamından "
                "(teknik kararlar, geliştirme, teslim) sorumluyum.",
                "React, TypeScript ve WordPress ile responsive, SEO uyumlu kurumsal ve kampanya siteleri geliştiriyorum.",
                "Node.js ile servisler geliştirip REST API entegrasyonları yapıyorum.",
                "Şirket içi projelerde web performansı ve SEO iyileştirmeleri yapıyorum.",
            ],
        },
        {
            "title": "Freelance Frontend Developer",
            "company": "Pine-up Reklam Ajansı", "place": "İstanbul",
            "dates": "2022 – 2023",
            "bullets": ["Kadroya geçmeden önce ajansın müşteri projelerinde frontend geliştirme yaptım."],
        },
        {
            "title": "Full-Stack Developer (Junior → Mid-Level) & Proje Müdür Yardımcısı",
            "company": "Gülenayva İnteraktif Medya Ajansı", "place": "İstanbul",
            "dates": "2020 – 2022",
            "bullets": [
                "Junior Full-Stack Developer olarak başladım; JavaScript, HTML, CSS, React, Svelte ve "
                "Node.js'i burada öğrenip gerçek projelerde kullandım.",
                "Mid-level seviyeye yükseldim; aynı dönemde Proje Müdür Yardımcısı olarak yönetim tarafına geçtim.",
                "Tasarımları React ve Svelte ile pixel perfect, responsive arayüzlere dönüştürdüm.",
                "Node.js / Express ile REST API geliştirme ve entegrasyonlarında görev aldım.",
                "CookieSuit ve CookieConsent ürünlerinin frontend geliştirmesinde çalıştım.",
                "Müşteri toplantılarına katılıp alınan kararları tasarım ve yazılım ekiplerine aktardım; "
                "ekiplerin projelerdeki ilerleyişini takip ettim.",
                "Yeni başlayan junior geliştiricilerin projelere dahil olma sürecini koordine ettim.",
            ],
        },
        {
            "title": "Mağaza Müdürü",
            "company": "Perakende Sektörü", "place": "İstanbul",
            "dates": "2009 – 2020",
            "bullets": [
                "11 yıl perakende deneyimi; mağaza müdürü olarak mağaza ekibini ve günlük operasyonu yönettim.",
                "Ekip yönetimi, personel yönlendirme ve müşteri ilişkileri deneyimi kazandım.",
            ],
        },
    ],
    "client_title": "Müşteri Projeleri (Ajans)",
    "client_projects": [
        ("VitrA", "Dijital Fiyat Kataloğu, Renk Kartelası, Root RoadShow ve Root Configurator; backend ve frontend."),
        ("Honda", "Web sitesinde data layer, SEO ve site içi eklentiler."),
        ("Bitay", "Kurumsal web sitesini sıfırdan geliştirdim; frontend'in tamamından sorumluydum."),
        ("Archideco", "E-ticaret sitesinde frontend geliştirme."),
    ],
    "own_title": "Kişisel Projeler",
    "own_projects": [
        ("Randevum – Online Randevu Sistemi", "React, Node.js, Express, SQLite",
         "Boş saat hesabı, transaction ile çift rezervasyon koruması, kodla iptal ve yönetim takvimi.",
         "github.com/afrkncgds/randevum"),
        ("MetaLens – SEO Denetim Aracı", "React, Node.js, Express",
         "Sayfayı 18 SEO kontrolünden geçirip puan, Google ve paylaşım önizlemesi üretir; SSRF koruması.",
         "github.com/afrkncgds/metalens"),
        ("Cüzdan – Bütçe Takibi", "Svelte 5, TypeScript, SCSS",
         "SVG harcama grafikleri, ay sonu tahminli kategori bütçeleri, CSV içe/dışa aktarma.",
         "github.com/afrkncgds/cuzdan"),
        ("Kartela – Karo Yapılandırıcı", "React, TypeScript, SCSS, SVG",
         "Canlı SVG önizleme, fire payı ve kutu adediyle otomatik teklif, URL ile paylaşım.",
         "github.com/afrkncgds/kartela"),
        ("StoreDesk – Mağaza Operasyon Paneli", "React, TypeScript, SCSS",
         "KPI kartları, ciro grafiği, kritik stok listesi ve kural kontrollü vardiya planı.",
         "github.com/afrkncgds/storedesk"),
        ("TeamBoard – Sprint Panosu", "React, TypeScript, SCSS",
         "Sürükle-bırak Kanban, WIP limitleri, sprint ilerlemesi ve iş yükü takibi.",
         "github.com/afrkncgds/teamboard"),
        ("Namaz Vakitleri & Sadakat Uygulaması", "React Native, TypeScript",
         "İki mobil uygulama (geliştirme aşamasında).", ""),
        ("C# & SQL Masaüstü Uygulamaları", "C#, .NET, SQL",
         "Stok Takip, Sinema Bilet, Kütüphane ve Ajanda yönetim sistemleri.",
         "github.com/afrkncgds"),
    ],
    "education": [
        ("Yazılım Mühendisliği", "Business University of America (ABD)", "2023"),
        ("Jeofizik Mühendisliği", "İstanbul Üniversitesi", "Ara verildi"),
    ],
    "certs": [
        ("Microsoft Yazılım Uzmanlığı", "Kariyer Mimarı Eğitim Kurumu"),
        ("Web Tasarım Uzmanlığı", "Kariyer Mimarı Eğitim Kurumu"),
        ("Android Uygulama Geliştirme Uzmanlığı", "Kariyer Mimarı Eğitim Kurumu"),
    ],
    "tech": [
        ("Frontend", "React, TypeScript, JavaScript (ES6+), Svelte, HTML5, CSS3, Sass / SCSS, Bootstrap, jQuery"),
        ("Mobil", "React Native, Android Studio"),
        ("Backend", "Node.js, Express, REST API, C#, .NET, ASP.NET MVC, Entity Framework, ADO.NET"),
        ("Veritabanı", "SQL, MySQL, SQLite, MongoDB"),
        ("CMS & SEO", "WordPress, teknik SEO, data layer, web performansı"),
        ("Araçlar", "Git, GitHub, GitLab, Vite, Prompt Engineering"),
    ],
    "languages": "Türkçe (ana dil), İngilizce (A2, temel seviye; teknik dokümantasyonu takip edebiliyorum), Arapça",
}

EN = {
    "lang": "en",
    "file": "ayhan_furkan_cagdas_cv_ats_en",
    "headline": "Full-Stack Developer | Senior Frontend Developer | Team Lead",
    "location": "Kadıköy, Istanbul, Türkiye",
    "h": {
        "summary": "Professional Summary", "skills_kw": "Core Competencies",
        "experience": "Work Experience", "projects": "Projects", "education": "Education",
        "certs": "Certifications", "tech": "Technical Skills", "languages": "Languages",
    },
    "summary": (
        "Full-Stack Developer building web and mobile applications end to end with React, "
        "TypeScript, React Native and Node.js. As Senior Frontend Developer and team lead at "
        "Pine-up Advertising Agency, I distribute projects across the team and own the software "
        "side. Delivered responsive, performance- and SEO-focused projects for brands such as "
        "VitrA, Honda and Bitay. Before software I spent 11 years in retail, including as a store "
        "manager, and bring that team management and client communication experience to development teams."
    ),
    "keywords": [
        "React", "TypeScript", "JavaScript (ES6+)", "React Native", "Node.js", "Express",
        "REST APIs", "WordPress", "SEO", "Web Performance", "HTML5", "CSS3", "Sass / SCSS",
        "Responsive Design", "Svelte", "C# / .NET", "SQL", "MongoDB", "Git",
        "Team Leadership", "Project Management", "Mentoring",
    ],
    "experience": [
        {
            "title": "Senior Frontend Developer & Team Lead",
            "company": "Pine-up Advertising Agency", "place": "Istanbul",
            "dates": "2023 – Present",
            "bullets": [
                "Joined as Frontend Developer and was promoted to Senior Frontend Developer and team lead.",
                "Learned WordPress, TypeScript, technical SEO, data layer and web performance at Pine-up and apply them in client projects.",
                "Plan incoming projects, assign them to developers and own the software side end to end "
                "(technical decisions, development, delivery).",
                "Build responsive, SEO-friendly corporate and campaign websites with React, TypeScript and WordPress.",
                "Develop Node.js services and integrate REST APIs.",
                "Improve web performance and SEO across in-house projects.",
            ],
        },
        {
            "title": "Freelance Frontend Developer",
            "company": "Pine-up Advertising Agency", "place": "Istanbul",
            "dates": "2022 – 2023",
            "bullets": ["Delivered front-end work on the agency's client projects before joining full time."],
        },
        {
            "title": "Full-Stack Developer (Junior → Mid-Level) & Assistant Project Manager",
            "company": "Gülenayva Interactive Media Agency", "place": "Istanbul",
            "dates": "2020 – 2022",
            "bullets": [
                "Started as a Junior Full-Stack Developer; learned JavaScript, HTML, CSS, React, Svelte "
                "and Node.js here and used them on real projects.",
                "Grew to mid-level and, in the same period, moved into management as Assistant Project Manager.",
                "Turned designs into pixel-perfect, responsive interfaces with React and Svelte.",
                "Worked on REST API development and integrations with Node.js / Express.",
                "Worked on the front-end of the CookieSuit and CookieConsent products.",
                "Attended client meetings, relayed decisions to the design and development teams and "
                "tracked the teams' progress on projects.",
                "Coordinated onboarding of newly joined junior developers onto projects.",
            ],
        },
        {
            "title": "Store Manager",
            "company": "Retail", "place": "Istanbul",
            "dates": "2009 – 2020",
            "bullets": [
                "11 years in retail; as store manager, led the store team and daily operations.",
                "Built experience in team management, staff coaching and customer relations.",
            ],
        },
    ],
    "client_title": "Client Projects (Agency)",
    "client_projects": [
        ("VitrA", "Digital Price Catalog, Color Chart, Root RoadShow and Root Configurator; back end and front end."),
        ("Honda", "Website data layer, SEO and on-site plugins."),
        ("Bitay", "Built the corporate website from scratch; owned the entire front end."),
        ("Archideco", "Front-end development for the e-commerce website."),
    ],
    "own_title": "Personal Projects",
    "own_projects": [
        ("Randevum – Online Booking System", "React, Node.js, Express, SQLite",
         "Availability engine, transactional double-booking protection, code-based cancellation and admin calendar.",
         "github.com/afrkncgds/randevum"),
        ("MetaLens – SEO Audit Tool", "React, Node.js, Express",
         "Runs 18 SEO checks on any page with a score, search and social previews; SSRF protection.",
         "github.com/afrkncgds/metalens"),
        ("Cüzdan – Budget Tracker", "Svelte 5, TypeScript, SCSS",
         "SVG spending charts, category budgets with month-end projection, CSV import/export.",
         "github.com/afrkncgds/cuzdan"),
        ("Kartela – Tile Configurator", "React, TypeScript, SCSS, SVG",
         "Live SVG preview, automatic quote with waste allowance and box count, shareable URLs.",
         "github.com/afrkncgds/kartela"),
        ("StoreDesk – Retail Operations Dashboard", "React, TypeScript, SCSS",
         "KPI cards, revenue chart, low-stock list and a rule-checked weekly shift planner.",
         "github.com/afrkncgds/storedesk"),
        ("TeamBoard – Sprint Board", "React, TypeScript, SCSS",
         "Drag-and-drop Kanban with WIP limits, sprint progress and workload tracking.",
         "github.com/afrkncgds/teamboard"),
        ("Prayer Times & Loyalty App", "React Native, TypeScript",
         "Two mobile apps (in progress).", ""),
        ("C# & SQL Desktop Applications", "C#, .NET, SQL",
         "Stock tracking, cinema ticketing, library and agenda management systems.",
         "github.com/afrkncgds"),
    ],
    "education": [
        ("Software Engineering", "Business University of America (USA)", "2023"),
        ("Geophysical Engineering", "Istanbul University", "On hold"),
    ],
    "certs": [
        ("Microsoft Software Specialist", "Kariyer Mimarı Training Institute"),
        ("Web Design Specialist", "Kariyer Mimarı Training Institute"),
        ("Android Application Development Specialist", "Kariyer Mimarı Training Institute"),
    ],
    "tech": [
        ("Front End", "React, TypeScript, JavaScript (ES6+), Svelte, HTML5, CSS3, Sass / SCSS, Bootstrap, jQuery"),
        ("Mobile", "React Native, Android Studio"),
        ("Back End", "Node.js, Express, REST APIs, C#, .NET, ASP.NET MVC, Entity Framework, ADO.NET"),
        ("Databases", "SQL, MySQL, SQLite, MongoDB"),
        ("CMS & SEO", "WordPress, technical SEO, data layer, web performance"),
        ("Tools", "Git, GitHub, GitLab, Vite, Prompt Engineering"),
    ],
    "languages": "Turkish (native), English (A2, elementary; comfortable with technical documentation), Arabic",
}

CSS = """
@page { size: A4; margin: 15mm 17mm 14mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Arial, Helvetica, sans-serif; color: #1d2330; font-size: 9.7pt; line-height: 1.42; }
a { color: inherit; text-decoration: none; }
header { padding-bottom: 3.5mm; border-bottom: .7mm solid #12306f; margin-bottom: 1mm; }
h1 { font-size: 23pt; font-weight: 700; color: #0f1b3d; }
.headline { font-size: 11pt; color: #1f4fb8; font-weight: 600; margin-top: .8mm; }
.contact { font-size: 8.8pt; color: #3d4556; margin-top: 1mm; }
.headline + .contact { margin-top: 1.8mm; }
.contact span + span::before { content: "  |  "; color: #9aa3b5; white-space: pre; }
h2 { font-size: 10.2pt; font-weight: 700; text-transform: uppercase; color: #12306f;
     margin: 4.6mm 0 1.8mm; padding-bottom: .8mm; border-bottom: .25mm solid #c9d1e3; break-after: avoid; }
p.kw { color: #2b3242; }
.job { margin-bottom: 2.8mm; break-inside: avoid; }
.row { display: flex; justify-content: space-between; gap: 4mm; align-items: baseline; }
.row h3 { font-size: 10.3pt; font-weight: 700; color: #0f1b3d; }
.row .date { font-size: 9pt; font-weight: 600; color: #1f4fb8; white-space: nowrap; }
.org { font-size: 9.2pt; color: #4a5263; font-style: italic; margin-bottom: .8mm; }
ul { padding-left: 4.4mm; }
li { margin-bottom: .55mm; }
li::marker { color: #1f4fb8; }
h4 { font-size: 9.8pt; font-weight: 700; margin: 1.6mm 0 .8mm; color: #0f1b3d; }
.proj li b { color: #0f1b3d; }
.stack { color: #4a5263; }
.tech { display: grid; grid-template-columns: 27mm 1fr; column-gap: 3mm; row-gap: .9mm; }
.tech dt { font-weight: 700; color: #0f1b3d; }
"""

e = html.escape


def render_html(d):
    h = d["h"]
    spans = [f"<span>{e(d['location'])}</span>"] + [
        f'<span><a href="{e(u)}">{e(t)}</a></span>' for t, u in LINKS
    ]
    contact = [f'<div class="contact">{"".join(spans[:3])}</div>',
               f'<div class="contact">{"".join(spans[3:])}</div>']
    jobs = "".join(
        f'<div class="job"><div class="row"><h3>{e(j["title"])}</h3><span class="date">{e(j["dates"])}</span></div>'
        f'<div class="org">{e(j["company"])}, {e(j["place"])}</div>'
        f'<ul>{"".join(f"<li>{e(b)}</li>" for b in j["bullets"])}</ul></div>'
        for j in d["experience"]
    )
    own = "".join(
        f"<li><b>{e(n)}</b> <span class=\"stack\">({e(s)})</span>: {e(desc)}"
        + (f' <a href="https://{e(link)}">{e(link)}</a>' if link else "") + "</li>"
        for n, s, desc, link in d["own_projects"]
    )
    client = "".join(f"<li><b>{e(n)}:</b> {e(desc)}</li>" for n, desc in d["client_projects"])
    edu = "".join(
        f'<div class="job"><div class="row"><h3>{e(deg)}</h3><span class="date">{e(when)}</span></div>'
        f'<div class="org">{e(school)}</div></div>'
        for deg, school, when in d["education"]
    )
    certs = "".join(f"<li><b>{e(c)}</b> – {e(by)}</li>" for c, by in d["certs"])
    tech = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in d["tech"])
    return f"""<!doctype html>
<html lang="{d['lang']}"><head><meta charset="utf-8">
<title>{e(NAME)} – {e(d['headline'].split(' | ')[0])} CV</title>
<style>{CSS}</style></head><body>
<header>
  <h1>{e(NAME)}</h1>
  <div class="headline">{e(d['headline'])}</div>
  {''.join(contact)}
</header>
<h2>{e(h['summary'])}</h2>
<p>{e(d['summary'])}</p>
<h2>{e(h['skills_kw'])}</h2>
<p class="kw">{e(' · '.join(d['keywords']))}</p>
<h2>{e(h['experience'])}</h2>
{jobs}
<h2>{e(h['projects'])}</h2>
<h4>{e(d['own_title'])}</h4>
<ul class="proj">{own}</ul>
<h4>{e(d['client_title'])}</h4>
<ul class="proj">{client}</ul>
<h2>{e(h['tech'])}</h2>
<dl class="tech">{tech}</dl>
<h2>{e(h['education'])}</h2>
{edu}
<h2>{e(h['certs'])}</h2>
<ul>{certs}</ul>
<h2>{e(h['languages'])}</h2>
<p>{e(d['languages'])}</p>
</body></html>"""


def render_docx(d, path):
    from docx import Document
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor

    NAVY, BLUE, GREY = RGBColor(0x0F, 0x1B, 0x3D), RGBColor(0x1F, 0x4F, 0xB8), RGBColor(0x4A, 0x52, 0x63)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin = sec.right_margin = Mm(17)
    sec.top_margin, sec.bottom_margin = Mm(15), Mm(14)
    content_width = sec.page_width - sec.left_margin - sec.right_margin

    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Arial", Pt(10)
    normal.paragraph_format.space_after = Pt(2)

    def para(text="", size=None, bold=False, italic=False, color=None, after=None):
        p = doc.add_paragraph()
        if text:
            r = p.add_run(text)
            r.bold, r.italic = bold, italic
            if size:
                r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        if after is not None:
            p.paragraph_format.space_after = Pt(after)
        return p

    def heading(text):
        if d["lang"] == "tr":
            text = text.replace("i", "İ").replace("ı", "I")
        p = para(text.upper(), 11, True, color=NAVY, after=3)
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.keep_with_next = True
        border = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "C9D1E3"}.items():
            bottom.set(qn(k), v)
        border.append(bottom)
        p._p.get_or_add_pPr().append(border)

    def titled_row(title, date):
        p = para(after=0)
        p.paragraph_format.tab_stops.add_tab_stop(content_width, WD_TAB_ALIGNMENT.RIGHT)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(title)
        r.bold, r.font.color.rgb = True, NAVY
        r = p.add_run("\t" + date)
        r.bold, r.font.color.rgb = True, BLUE

    def bullet(text, lead=None):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(1)
        if lead:
            p.add_run(lead).bold = True
        p.add_run(text)

    para(NAME, 22, True, color=NAVY, after=0)
    para(d["headline"], 11.5, True, color=BLUE, after=2)
    para("  |  ".join([d["location"]] + [t for t, _ in LINKS]), 9, color=GREY, after=4)

    heading(d["h"]["summary"])
    para(d["summary"])
    heading(d["h"]["skills_kw"])
    para(" · ".join(d["keywords"]))

    heading(d["h"]["experience"])
    for j in d["experience"]:
        titled_row(j["title"], j["dates"])
        para(f'{j["company"]}, {j["place"]}', italic=True, color=GREY, after=1)
        for b in j["bullets"]:
            bullet(b)

    heading(d["h"]["projects"])
    para(d["own_title"], bold=True, color=NAVY, after=1)
    for n, s, desc, link in d["own_projects"]:
        bullet(f" ({s}): {desc}" + (f" {link}" if link else ""), lead=n)
    para(d["client_title"], bold=True, color=NAVY, after=1)
    for n, desc in d["client_projects"]:
        bullet(" " + desc, lead=n + ":")

    heading(d["h"]["tech"])
    for a, b in d["tech"]:
        p = para(after=1)
        p.add_run(a + ": ").bold = True
        p.add_run(b)

    heading(d["h"]["education"])
    for deg, school, when in d["education"]:
        titled_row(deg, when)
        para(school, italic=True, color=GREY, after=3)

    heading(d["h"]["certs"])
    for c, by in d["certs"]:
        bullet(" – " + by, lead=c)

    heading(d["h"]["languages"])
    para(d["languages"])

    doc.core_properties.author = NAME
    doc.core_properties.title = f"{NAME} CV"
    doc.save(path)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        import docx  # noqa: F401
        has_docx = True
    except ImportError:
        has_docx = False
        print("python-docx not installed; skipping .docx output")

    for d in (TR, EN):
        src = OUT / f"cv-ats-{d['lang']}.html"
        src.write_text(render_html(d), encoding="utf-8")
        pdf = FILES / f"{d['file']}.pdf"
        subprocess.run([
            CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
            "--virtual-time-budget=4000", f"--print-to-pdf={pdf}", src.as_uri(),
        ], check=True, capture_output=True)
        print("wrote", pdf.relative_to(ROOT))
        if has_docx:
            out = FILES / f"{d['file']}.docx"
            render_docx(d, out)
            print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
