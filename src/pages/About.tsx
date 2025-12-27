import React from "react";
import TitleSlider from "../components/layout/TitleSlider";
import type { PageId } from "../types";
import { APP_CONFIG } from "../config/app.config";
import "./About/About.scss";

interface AboutProps {
    onChangePage: (page: PageId) => void;
}

const highlights = [
    { label: "Frontend", value: "React / Svelte / Angular", detail: "Responsive, pixel-perfect teslimatlar" },
    { label: "Backend", value: "Node.js / .NET / SQL", detail: "API, EF, ADO.NET, veri modelleme" },
    { label: "Takım", value: "Takım yönetimi", detail: "PM asistanı, toplantı ve teslimat koordinasyonu" },
];

const experiences = [
    {
        role: "Front-End Developer",
        company: "Pine-up Reklam Ajansı",
        period: "2023 - Devam ediyor",
        impact: [
            "Gelen projelerin front-end'lerini responsive ve hızlı şekilde kodluyorum.",
            "Ajans projelerinde performans ve SEO iyileştirmeleri yapıyorum.",
            "Tasarım dağıtımı ve ekip içi görev paylaşımlarını yönetiyorum.",
        ],
    },
    {
        role: "Full-Stack Developer & Project Manager Assistant",
        company: "Gülenayva İnteraktif Medya Ajansı",
        period: "2020 - 2022",
        impact: [
            "React ve Svelte ile pixel-perfect front-end geliştirdim, Express API'leri bağladım.",
            "Project manager asistanı olarak müşteri taleplerini ekiplerle eşleştirdim ve sprint takibine destek oldum.",
            "25 kişilik ekibin günlük iş akışlarında kontrol ve ekip içi eğitimlerde rol aldım.",
        ],
    },
];

const focusAreas = [
    "Takım Yönetimi",
    "Front-End Kodlama",
    "Back-End Kodlama",
    "UX-UI Bakış Açısı",
    "SEO & Performans",
    "Türkçe, İngilizce, Arapça",
];

const workTypes = [
    {
        title: "Web Siteleri",
        detail: "Kurumsal, e-ticaret, landing; responsive ve SEO odaklı",
        tech: "React, Svelte, Angular, Sass, WordPress",
    },
    {
        title: "Mobil Uygulamalar",
        detail: "React Native, offline-first ve cihaz entegrasyonları",
        tech: "React Native, Expo, SQLite",
    },
    {
        title: "Dashboard & Panel",
        detail: "Yönetim panelleri, veri görselleştirme, rol bazlı erişim",
        tech: "React, Node.js, .NET, SQL",
    },
    {
        title: "Bilet / Üyelik / Katalog",
        detail: "Stok, biletleme, katalog ve kütüphane yönetimi",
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
                        <div className="badge">Software Developer</div>
                        <h1>Ayhan Furkan Çağdaş</h1>
                        <TitleSlider />
                        <p className="hero-subtitle">
                            Frontend liderliğinde full-stack geliştirici. UI/UX, ürün operasyonu ve
                            teslimat yönetiminde dengeli deneyim; ATS dostu, metrik bazlı çıktılar.
                        </p>
                        <div className="hero-meta">
                            <span>{APP_CONFIG.contact.location}</span>
                            <span>Doğum: 06.12.1989</span>
                            <span>Diller: Türkçe, İngilizce, Arapça</span>
                        </div>
                        <div className="hero-actions">
                            <a
                                className="btn primary"
                                href="/files/ayhan_furkan-cagdas_cv.pdf"
                                download
                            >
                                PDF CV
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
                        <p>Ajans ve ürün deneyimi</p>
                    </div>
                    <ul className="ats-list">
                        <li>Ajans projelerinde responsive ve performans odaklı front-end geliştirme</li>
                        <li>.NET, EF/ADO.NET ve SQL ile backend geliştirme deneyimi</li>
                        <li>WordPress tabanlı içerik yönetimi ve özelleştirme deneyimi</li>
                        <li>Takım koordinasyonu, müşteri iletişimi ve sprint takibi</li>
                        <li>SEO, performans optimizasyonu ve temiz kod yaklaşımı</li>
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
                    <h3>Deneyim & Etki</h3>
                    <p>Ölçülebilir sonuçlar ve teslimatlar</p>
                </div>
                <div className="experience-list">
                    {experiences.map((item) => (
                        <div key={item.role} className="experience-item">
                            <div className="experience-header">
                                <div>
                                    <h4>{item.role}</h4>
                                    <p>{item.company}</p>
                                </div>
                                <span className="period">{item.period}</span>
                            </div>
                            <ul>
                                {item.impact.map((impact) => (
                                    <li key={impact}>{impact}</li>
                                ))}
                            </ul>
                        </div>
                    ))}
                </div>
            </section>
        </div>
    );
};

export default About;
