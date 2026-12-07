import React from "react";
import TitleSlider from "../components/layout/TitleSlider";
import type { PageId } from "../types";
import { APP_CONFIG } from "../config/app.config";
import { EXPERIENCE } from "../data";
import "./About/About.scss";

interface AboutProps {
    onChangePage: (page: PageId) => void;
}

const highlights = [
    { label: "Frontend", value: "React / TypeScript / Svelte", detail: "Responsive, pixel-perfect arayüzler; performans ve SEO" },
    { label: "Mobil & Backend", value: "React Native / Node.js / .NET", detail: "Mobil uygulamalar, API geliştirme ve entegrasyonlar" },
    { label: "Liderlik", value: "Takım lideri", detail: "Proje dağıtımı ve ekip yönetimi; 11 yıllık perakende yöneticiliği" },
];

const focusAreas = [
    "Takım Liderliği",
    "Frontend Geliştirme",
    "Backend & API",
    "React Native",
    "WordPress",
    "SEO & Performans",
    "Türkçe, İngilizce, Arapça",
];

const workTypes = [
    {
        title: "Web Siteleri",
        detail: "Kurumsal, e-ticaret ve kampanya siteleri; responsive ve SEO odaklı",
        tech: "React, Svelte, Sass, WordPress",
    },
    {
        title: "Mobil Uygulamalar",
        detail: "React Native ile mobil uygulamalar",
        tech: "React Native, TypeScript",
    },
    {
        title: "API & Backend",
        detail: "Node.js / Express servisleri ve frontend entegrasyonları",
        tech: "Node.js, Express, REST API, MongoDB",
    },
    {
        title: "Masaüstü & Yönetim Sistemleri",
        detail: "Stok, biletleme, ajanda ve kütüphane yönetimi",
        tech: "C#, .NET, EF/ADO.NET, SQL",
    },
];

const About: React.FC<AboutProps> = ({ onChangePage }) => {
    return (
        <div className="about-root">
            <section className="about-hero">
                <div className="hero-top">
                    <div className="hero-avatar">
                        <img src="/img/cv-foto.png" alt="Ayhan Furkan Çağdaş" loading="lazy" decoding="async" />
                    </div>
                    <div className="hero-heading">
                        <div className="badge">Full-Stack Developer</div>
                        <h1>Ayhan Furkan Çağdaş</h1>
                        <TitleSlider />
                        <p className="hero-subtitle">
                            Pine-up Reklam Ajansı'nda Senior Frontend Developer ve takım lideri. React,
                            React Native, Node.js ve WordPress ile uçtan uca geliştirme; yazılımdan önce
                            11 yıl perakendede çalıştım ve mağaza müdürlüğü yaptım.
                        </p>
                        <div className="hero-meta">
                            <span>{APP_CONFIG.contact.location}</span>
                            <span>Doğum: 06.12.1989</span>
                            <span>Diller: Türkçe, İngilizce, Arapça</span>
                        </div>
                        <div className="hero-actions">
                            <a
                                className="btn primary"
                                href="/files/ayhan_furkan_cagdas_cv_ats.pdf"
                                download
                            >
                                CV (TR)
                            </a>
                            <a
                                className="btn ghost"
                                href="/files/ayhan_furkan_cagdas_cv_ats_en.pdf"
                                download
                                hrefLang="en"
                            >
                                CV (EN)
                            </a>
                            <button className="btn ghost" onClick={() => onChangePage("contact")}>
                                İletişim kur
                            </button>
                        </div>
                    </div>
                </div>

                <div className="hero-focus">
                    {focusAreas.map((item) => (
                        <span key={item} className="pill">
                            {item}
                        </span>
                    ))}
                </div>
            </section>

            <section className="about-grid">
                <div className="about-card">
                    <div className="card-title">
                        <h3>Özet</h3>
                        <p>Ajans, liderlik ve perakende deneyimi</p>
                    </div>
                    <ul className="ats-list">
                        <li>Senior Frontend Developer ve takım lideri; projeleri ekibe dağıtıp yazılım tarafının tamamını yönetiyorum</li>
                        <li>Gülenayva'da JavaScript, React, Svelte ve Node.js'i öğrendim; Pine-up'ta WordPress ile kurumsal ve kampanya siteleri geliştiriyorum</li>
                        <li>Node.js / Express ile API geliştirme ve entegrasyonlar; C#, .NET ve SQL geçmişi</li>
                        <li>React Native ile iki mobil uygulama: Namaz Vakitleri ve sadakat uygulaması</li>
                        <li>Gülenayva'da junior'dan mid-level'a yükselip Proje Müdür Yardımcısı olarak yönetime geçtim; öncesinde 11 yıl perakende ve mağaza müdürlüğü</li>
                    </ul>
                    <div className="contact-inline">
                        <a href={`mailto:${APP_CONFIG.contact.email}`}>{APP_CONFIG.contact.email}</a>
                        <span>{APP_CONFIG.contact.phone}</span>
                    </div>
                </div>

                <div className="about-card highlights">
                    {highlights.map((item) => (
                        <div key={item.label} className="highlight">
                            <div className="highlight-label">{item.label}</div>
                            <div className="highlight-value">{item.value}</div>
                            <p>{item.detail}</p>
                        </div>
                    ))}
                </div>
            </section>

            <section className="about-card works">
                <div className="card-title">
                    <h3>Yaptığım İşler</h3>
                    <p>Web, mobil, panel ve yönetim çözümleri</p>
                </div>
                <div className="works-grid">
                    {workTypes.map((work) => (
                        <div key={work.title} className="work-card">
                            <h4>{work.title}</h4>
                            <p className="work-detail">{work.detail}</p>
                            <p className="work-tech">{work.tech}</p>
                        </div>
                    ))}
                </div>
            </section>

            <section className="about-experience about-card">
                <div className="card-title">
                    <h3>Deneyim</h3>
                    <p>Perakendeden yazılım liderliğine</p>
                </div>
                <div className="experience-list">
                    {EXPERIENCE.map((item) => (
                        <div key={`${item.period}-${item.title}`} className="experience-item">
                            <div className="experience-header">
                                <div>
                                    <h4>{item.title}</h4>
                                    <p>{item.place}</p>
                                </div>
                                <span className="period">{item.period}</span>
                            </div>
                            {item.desc && <p className="experience-desc">{item.desc}</p>}
                        </div>
                    ))}
                </div>
            </section>
        </div>
    );
};

export default About;
