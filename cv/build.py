"""Build the TR and EN CV PDFs.

Usage (from the repo root):
    python3 cv/build.py

Writes cv/out/cv-tr.html, cv/out/cv-en.html and renders them to
public/files/ayhan_furkan_cagdas_cv.pdf and public/files/ayhan_furkan_cagdas_cv_en.pdf
with headless Google Chrome. Edit the content dicts below to change the CV.
"""

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cv" / "out"
PHOTO = (ROOT / "public" / "img" / "cv-foto.png").as_uri()
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CONTACT = {
    "phone": "+90 541 918 96 71",
    "email": "frkncagdas@gmail.com",
    "linkedin": ("linkedin.com/in/furkan-çağdaş-41058292",
                 "https://www.linkedin.com/in/furkan-%C3%A7a%C4%9Fda%C5%9F-41058292"),
    "github": ("github.com/afrkncgds", "https://github.com/afrkncgds"),
    "web": ("ayhanfurkancagdas.vercel.app", "https://ayhanfurkancagdas.vercel.app"),
}

TR = {
    "lang": "tr",
    "file": "ayhan_furkan_cagdas_cv.pdf",
    "title": "Full-Stack Developer",
    "labels": {
        "about": "Hakkımda", "languages": "Diller", "expertise": "Uzmanlık Alanları",
        "experience": "Deneyim", "education": "Eğitim", "projects": "Projeler",
        "pro_projects": "Profesyonel Projeler", "own_projects": "Kendi Projelerim",
        "skills": "Yetenekler",
    },
    "birth": "06.12.1989",
    "location": "Kadıköy, İstanbul",
    "about": (
        "Pine-up Reklam Ajansı'nda Senior Frontend Developer ve takım lideriyim; "
        "projeleri ekibe dağıtıyor, yazılım tarafının tamamından sorumluyum. React, "
        "React Native, Node.js ve WordPress ile uçtan uca geliştirme yapıyorum. "
        "Yazılıma geçmeden önce 11 yıl perakendede çalıştım ve mağaza müdürlüğü yaptım; "
        "ekip yönetimi ve müşteri iletişimi tecrübemi yazılım ekiplerine taşıyorum. "
        "İngilizcem A2 (temel) seviyesinde; teknik dokümanları İngilizce takip edebiliyorum."
    ),
    "languages": ["Türkçe", "İngilizce (A2)", "Arapça"],
    "expertise": ["Takım Liderliği", "Frontend Geliştirme", "Backend & API",
                  "Mobil (React Native)", "UX-UI Bakış Açısı"],
    "experience": [
        {
            "title": "Senior Frontend Developer & Takım Lideri",
            "place": "Pine-up Reklam Ajansı",
            "period": "2023 – Devam ediyor",
            "items": [
                "Frontend Developer olarak başladım, senior seviyeye yükseldim. Ekibe gelen "
                "projeleri dağıtıyor ve yazılım tarafının tamamından sorumluyum.",
                "WordPress, TypeScript, teknik SEO ve web performansını burada öğrendim; React ve "
                "WordPress ile responsive projeler, Node.js ile servis ve API entegrasyonları.",
                "Şirket içi projelerde performans ve SEO iyileştirmeleri.",
            ],
        },
        {
            "title": "Freelance Frontend Developer",
            "place": "Pine-up Reklam Ajansı",
            "period": "2022 – 2023",
            "items": ["Kadroya geçmeden önce ajansın projelerinde freelance frontend geliştirme."],
        },
        {
            "title": "Full-Stack Developer (Junior → Mid) & Proje Müdür Yardımcısı",
            "place": "Gülenayva İnteraktif Medya Ajansı",
            "period": "2020 – 2022",
            "items": [
                "Junior olarak başladım; JavaScript, HTML, CSS, React, Svelte ve Node.js'i burada "
                "öğrendim, mid-level'a yükseldim ve aynı dönemde yönetime geçtim.",
                "React ve Svelte ile pixel perfect, responsive arayüzler; Node.js / Express ile API "
                "entegrasyonlarında görev aldım.",
                "Proje Müdür Yardımcısı olarak müşteri kararlarını ekiplere aktarıp ilerleyişi "
                "takip ettim; yeni junior'ların projelere dahil olmasını koordine ettim.",
            ],
        },
        {
            "title": "Mağaza Müdürü",
            "place": "Perakende Sektörü",
            "period": "2009 – 2020",
            "items": ["11 yıl perakende deneyimi; mağaza müdürü olarak mağaza ekibinin ve "
                      "günlük operasyonun yönetimi."],
        },
    ],
    "education": [
        ("Business University of America (ABD)", "Yazılım Mühendisliği", "2023 Mezunu"),
        ("İstanbul Üniversitesi", "Jeofizik Mühendisliği", "Ara verildi"),
        ("Kariyer Mimarı Eğitim Kurumu Sertifikaları",
         "Microsoft Yazılım Uzmanlığı · Web Tasarım Uzmanlığı · Android Uygulama Geliştirme Uzmanlığı", ""),
    ],
    "pro_intro": "Birçok büyük markaya proje üreten ajanslarda yer aldığım projelerden bazıları:",
    "pro_projects": [
        ("VitrA", "Dijital Fiyat Kataloğu, Renk Kartelası, Root RoadShow ve Root Configurator "
                  "projelerinin backend ve frontend kısımları."),
        ("Honda", "Web sitesinde data layer, SEO ve site içi eklentiler."),
        ("Bitay", "Web sitesini sıfırdan geliştirdim; frontend'in tamamı benim sorumluluğumdaydı."),
        ("Archideco", "E-ticaret sitesi projesinde frontend geliştirme."),
        ("Gülenayva", "CookieSuit ve CookieConsent ürünlerinin frontend geliştirmesi."),
    ],
    "own_projects": [
        ("Namaz Vakitleri", "React Native ile geliştirdiğim mobil uygulama (geliştirme aşamasında)."),
        ("Sadakat Uygulaması", "React Native ile geliştirdiğim müşteri sadakat uygulaması "
                               "(geliştirme aşamasında)."),
        ("Portfolyo Sitesi", "React, TypeScript ve Vite ile geliştirdiğim kişisel sitem: "
                             "ayhanfurkancagdas.vercel.app"),
        ("C# & SQL Masaüstü Uygulamaları", "Kariyer Mimarı eğitimi sonrası geliştirdiğim Stok Takip, "
                                           "Sinema Bilet, Kütüphane ve Ajanda sistemleri "
                                           "(github.com/afrkncgds)."),
    ],
    "skills": [
        ("Frontend", "JavaScript, TypeScript, React.js, Svelte, HTML, CSS, Sass / SCSS, Bootstrap, jQuery, Angular.js"),
        ("Mobil", "React Native, Android Studio"),
        ("Backend & Veritabanı", "Node.js, Express, REST API, C#, .NET / ASP.NET, ADO.NET, Entity Framework, "
                                 "Code First, MVC, OOP, SQL, MySQL, MongoDB"),
        ("CMS & Araçlar", "WordPress, Git, GitHub, GitLab, Prompt Engineering, Microsoft Office"),
        ("Yönetim", "Takım Liderliği, Proje Yönetimi, Müşteri İletişimi, Junior Eğitimi"),
        ("Diğer", "Unity, TinkerCAD"),
    ],
}

EN = {
    "lang": "en",
    "file": "ayhan_furkan_cagdas_cv_en.pdf",
    "title": "Full-Stack Developer",
    "labels": {
        "about": "About Me", "languages": "Languages", "expertise": "Areas of Expertise",
        "experience": "Experience", "education": "Education", "projects": "Projects",
        "pro_projects": "Professional Projects", "own_projects": "Personal Projects",
        "skills": "Skills",
    },
    "birth": None,
    "location": "Kadıköy, Istanbul",
    "about": (
        "Senior Frontend Developer and team lead at Pine-up Advertising Agency, where I "
        "distribute projects across the team and own the software side end to end. I build "
        "with React, React Native, Node.js and WordPress. Before software I spent 11 years in "
        "retail, the last of them as a store manager, and I bring that team management and "
        "customer communication experience to development teams. My English is at A2 "
        "(elementary) level and I read and follow technical documentation in English."
    ),
    "languages": ["Turkish", "English (A2)", "Arabic"],
    "expertise": ["Team Leadership", "Front-End Development", "Back-End & APIs",
                  "Mobile (React Native)", "UX/UI Perspective"],
    "experience": [
        {
            "title": "Senior Frontend Developer & Team Lead",
            "place": "Pine-up Advertising Agency",
            "period": "2023 – Present",
            "items": [
                "Joined as Frontend Developer and grew into the senior role. I distribute incoming "
                "projects across the team and own the whole software side.",
                "Learned WordPress, TypeScript, technical SEO and web performance here; responsive "
                "projects with React and WordPress, Node.js services and API integrations.",
                "Performance and SEO improvements for in-house projects.",
            ],
        },
        {
            "title": "Freelance Frontend Developer",
            "place": "Pine-up Advertising Agency",
            "period": "2022 – 2023",
            "items": ["Front-end development on the agency's projects before joining full time."],
        },
        {
            "title": "Full-Stack Developer (Junior → Mid) & Assistant Project Manager",
            "place": "Gülenayva Interactive Media Agency",
            "period": "2020 – 2022",
            "items": [
                "Started as a junior; learned JavaScript, HTML, CSS, React, Svelte and Node.js here, "
                "grew to mid-level and moved into management in the same period.",
                "Pixel-perfect, responsive front-ends with React and Svelte; worked on API "
                "integrations with Node.js / Express.",
                "As Assistant Project Manager, relayed client decisions to the teams, tracked "
                "progress and coordinated onboarding of new junior developers.",
            ],
        },
        {
            "title": "Store Manager",
            "place": "Retail",
            "period": "2009 – 2020",
            "items": ["11 years in retail; as store manager, led the store team and daily operations."],
        },
    ],
    "education": [
        ("Business University of America (USA)", "Software Engineering", "Graduated 2023"),
        ("Istanbul University", "Geophysical Engineering", "On hold"),
        ("Kariyer Mimarı Training Institute Certificates",
         "Microsoft Software Specialist · Web Design Specialist · Android Application Development Specialist", ""),
    ],
    "pro_intro": "Selected projects from agencies delivering work for major brands:",
    "pro_projects": [
        ("VitrA", "Back-end and front-end of the Digital Price Catalog, Color Chart, Root RoadShow "
                  "and Root Configurator projects."),
        ("Honda", "Website data layer, SEO and on-site plugins."),
        ("Bitay", "Built the website from scratch; the entire front-end was my responsibility."),
        ("Archideco", "Front-end development for the e-commerce website."),
        ("Gülenayva", "Front-end of the CookieSuit and CookieConsent products."),
    ],
    "own_projects": [
        ("Prayer Times", "Mobile app built with React Native (in progress)."),
        ("Loyalty App", "Customer loyalty app built with React Native (in progress)."),
        ("Portfolio Website", "Personal site built with React, TypeScript and Vite: "
                              "ayhanfurkancagdas.vercel.app"),
        ("C# & SQL Desktop Apps", "Stock Tracking, Cinema Ticket, Library and Agenda systems built "
                                  "after the Kariyer Mimarı program (github.com/afrkncgds)."),
    ],
    "skills": [
        ("Front-End", "JavaScript, TypeScript, React.js, Svelte, HTML, CSS, Sass / SCSS, Bootstrap, jQuery, Angular.js"),
        ("Mobile", "React Native, Android Studio"),
        ("Back-End & Data", "Node.js, Express, REST APIs, C#, .NET / ASP.NET, ADO.NET, Entity Framework, "
                            "Code First, MVC, OOP, SQL, MySQL, MongoDB"),
        ("CMS & Tools", "WordPress, Git, GitHub, GitLab, Prompt Engineering, Microsoft Office"),
        ("Management", "Team Leadership, Project Management, Client Communication, Junior Mentoring"),
        ("Other", "Unity, TinkerCAD"),
    ],
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Montserrat', 'Helvetica Neue', Arial, sans-serif; color: #1f2430; font-size: 9.6pt; line-height: 1.45; }
.page { width: 210mm; height: 297mm; display: grid; grid-template-columns: 70mm 1fr; position: relative; overflow: hidden; page-break-after: always; }
.page:last-child { page-break-after: auto; }
.side { background: #1c1c1e; color: #f2f2f2; padding: 0 6mm 10mm; }
.p2 .side { padding-top: 4mm; }
.main { padding: 0 11mm 10mm 9mm; }
.band { position: absolute; top: 14mm; left: 0; right: 0; height: 42mm; background: linear-gradient(100deg, #10297a 0%, #1d3fa8 100%); }
.photo { position: relative; z-index: 2; width: 50mm; height: 50mm; margin: 10mm auto 0; border-radius: 50%; border: 2mm solid #1d3fa8; background: url('PHOTO') center/cover; }
.head { position: relative; z-index: 2; color: #fff; height: 42mm; margin-top: 14mm; display: flex; flex-direction: column; justify-content: center; align-items: flex-end; text-align: right; }
.head h1 { font-size: 27pt; font-weight: 800; line-height: 1.05; letter-spacing: .5pt; }
.head .role { font-size: 13pt; font-weight: 400; margin-top: 2.5mm; }
.side h2 { font-size: 13pt; font-weight: 500; text-align: center; margin: 7mm 0 2.5mm; }
.side h2.pill { border: .5mm solid #3b6fd8; border-radius: 10mm; padding: 1.2mm 0; font-size: 11pt; }
.side p.about { text-align: center; font-size: 8.8pt; line-height: 1.5; color: #e6e6e6; }
.contact { list-style: none; margin-top: 5mm; }
.contact li { display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2.6mm; font-size: 8pt; overflow-wrap: anywhere; }
.contact .ic { flex: 0 0 6.5mm; height: 6.5mm; border-radius: 50%; background: #1d5fc4; display: flex; align-items: center; justify-content: center; }
.contact .ic svg { width: 3.6mm; height: 3.6mm; fill: #fff; }
.contact a { color: #f2f2f2; text-decoration: none; }
.side ul.dots { margin: 2mm 0 0 6mm; font-size: 9.5pt; }
.side ul.dots li { margin-bottom: 1.4mm; }
.sec { display: inline-block; background: #10297a; color: #fff; border-radius: 10mm; padding: 1.4mm 10mm; font-size: 11pt; font-weight: 500; margin: 7mm 0 3.5mm; }
.job { margin-bottom: 3.6mm; }
.job h3 { font-size: 10.6pt; font-weight: 600; }
.job .meta { display: flex; justify-content: space-between; font-size: 8.8pt; color: #4a5160; margin: .4mm 0 1.2mm; }
.job .meta b { color: #1f2430; font-weight: 600; }
.job ul { margin-left: 4.5mm; }
.job li { margin-bottom: .7mm; }
.edu { margin-bottom: 2.8mm; }
.edu h3 { font-size: 10pt; font-weight: 600; }
.edu p { font-size: 9pt; color: #4a5160; }
.intro { margin-bottom: 2mm; }
ul.proj { margin-left: 4.5mm; }
ul.proj li { margin-bottom: 1.4mm; }
.skills { display: grid; grid-template-columns: 38mm 1fr; row-gap: 2mm; column-gap: 3mm; }
.skills dt { font-weight: 600; }
.p2 .main { padding-top: 8mm; }
.p2 .sub { font-size: 11pt; font-weight: 600; margin: 1mm 0 2mm; }
"""

ICONS = {
    "birth": '<path d="M12 6a2 2 0 0 0 2-2c0-.38-.1-.73-.29-1.03L12 0l-1.71 2.97A2 2 0 0 0 12 6zm6 3h-5V7h-2v2H6a3 3 0 0 0-3 3v9a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1v-9a3 3 0 0 0-3-3z"/>',
    "phone": '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
    "email": '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/>',
    "linkedin": '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.6c0-1.34-.02-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V21h-4z"/>',
    "github": '<path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.26.8-.58v-2c-3.34.73-4.04-1.6-4.04-1.6-.55-1.4-1.34-1.77-1.34-1.77-1.08-.74.08-.73.08-.73 1.2.09 1.84 1.24 1.84 1.24 1.07 1.83 2.8 1.3 3.49 1 .1-.78.42-1.3.76-1.6-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.13-.3-.54-1.52.12-3.18 0 0 1-.32 3.3 1.23a11.5 11.5 0 0 1 6 0c2.3-1.55 3.3-1.23 3.3-1.23.66 1.66.25 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.62-5.48 5.92.43.37.81 1.1.81 2.22v3.29c0 .32.21.69.82.57A12 12 0 0 0 12 .5z"/>',
    "web": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.95a15.6 15.6 0 0 0-1.38-3.56A8 8 0 0 1 18.9 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a8 8 0 0 1 0-4h3.38a16.5 16.5 0 0 0 0 4zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56A8 8 0 0 1 5.08 16zM8.03 8H5.08a8 8 0 0 1 4.33-3.56A15.6 15.6 0 0 0 8.03 8zM12 19.96A14 14 0 0 1 10.09 16h3.82A14 14 0 0 1 12 19.96zM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8 8 0 0 1-4.33 3.56zM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8 8 0 0 1 0 4z"/>',
    "location": '<path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/>',
}

e = html.escape


def contact_row(icon, text, href=None):
    body = f'<a href="{e(href)}">{e(text)}</a>' if href else e(text)
    return f'<li><span class="ic"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg></span><span>{body}</span></li>'


def render(d):
    L = d["labels"]
    rows = []
    if d["birth"]:
        rows.append(contact_row("birth", d["birth"]))
    rows += [
        contact_row("phone", CONTACT["phone"], "tel:" + CONTACT["phone"].replace(" ", "")),
        contact_row("email", CONTACT["email"], "mailto:" + CONTACT["email"]),
        contact_row("linkedin", *CONTACT["linkedin"]),
        contact_row("github", *CONTACT["github"]),
        contact_row("web", *CONTACT["web"]),
        contact_row("location", d["location"]),
    ]
    jobs = "".join(
        f'<div class="job"><h3>{e(j["title"])}</h3>'
        f'<div class="meta"><b>{e(j["place"])}</b><span>{e(j["period"])}</span></div>'
        f'<ul>{"".join(f"<li>{e(i)}</li>" for i in j["items"])}</ul></div>'
        for j in d["experience"]
    )
    edu = "".join(
        f'<div class="edu"><h3>{e(a)}</h3><p>{e(b)}</p>' + (f"<p>{e(c)}</p>" if c else "") + "</div>"
        for a, b, c in d["education"]
    )
    pro = "".join(f"<li><b>{e(a)}:</b> {e(b)}</li>" for a, b in d["pro_projects"])
    own = "".join(f"<li><b>{e(a)}:</b> {e(b)}</li>" for a, b in d["own_projects"])
    skills = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in d["skills"])
    dots = lambda items: "".join(f"<li>{e(i)}</li>" for i in items)

    return f"""<!doctype html>
<html lang="{d['lang']}"><head><meta charset="utf-8">
<title>Ayhan Furkan Çağdaş - CV</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;800&display=swap" rel="stylesheet">
<style>{CSS.replace('PHOTO', PHOTO)}</style></head><body>
<section class="page">
  <div class="band"></div>
  <aside class="side">
    <div class="photo"></div>
    <h2>{e(L['about'])}</h2>
    <p class="about">{e(d['about'])}</p>
    <ul class="contact">{''.join(rows)}</ul>
  </aside>
  <main class="main">
    <div class="head"><h1>AYHAN FURKAN<br>ÇAĞDAŞ</h1><div class="role">{e(d['title'])}</div></div>
    <div class="sec">{e(L['experience'])}</div>
    {jobs}
    <div class="sec">{e(L['education'])}</div>
    {edu}
  </main>
</section>
<section class="page p2">
  <aside class="side">
    <h2 class="pill">{e(L['languages'])}</h2>
    <ul class="dots">{dots(d['languages'])}</ul>
    <h2 class="pill">{e(L['expertise'])}</h2>
    <ul class="dots">{dots(d['expertise'])}</ul>
  </aside>
  <main class="main">
    <div class="sec">{e(L['projects'])}</div>
    <div class="sub">{e(L['pro_projects'])}</div>
    <p class="intro">{e(d['pro_intro'])}</p>
    <ul class="proj">{pro}</ul>
    <div class="sub" style="margin-top:3mm">{e(L['own_projects'])}</div>
    <ul class="proj">{own}</ul>
    <div class="sec">{e(L['skills'])}</div>
    <dl class="skills">{skills}</dl>
  </main>
</section>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for d in (TR, EN):
        src = OUT / f"cv-{d['lang']}.html"
        src.write_text(render(d), encoding="utf-8")
        pdf = ROOT / "public" / "files" / d["file"]
        subprocess.run([
            CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
            "--allow-file-access-from-files", "--virtual-time-budget=8000",
            f"--print-to-pdf={pdf}", src.as_uri(),
        ], check=True, capture_output=True)
        print("wrote", pdf.relative_to(ROOT))


if __name__ == "__main__":
    main()
