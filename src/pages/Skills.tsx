import React, { type CSSProperties } from "react";
import "./Skills.scss";
import MotionWrapper from "../components/common/MotionWrapper.tsx";

interface SkillBar {
    name: string;
    value: number;
}

interface TimelineItem {
    year: string;
    title: string;
    place: string;
    impact: string;
}

const skillBars: SkillBar[] = [
    { name: "Proje Yönetimi", value: 95 },
    { name: "JavaScript / React", value: 95 },
    { name: "Node.js", value: 90 },
    { name: "Svelte / Angular", value: 90 },
    { name: "jQuery", value: 90 },
    { name: "HTML / CSS / Sass", value: 95 },
    { name: "WordPress / CMS", value: 75 },
    { name: "MVC", value: 90 },
    { name: "Bootstrap", value: 95 },
    { name: "Git / GitHub / GitLab", value: 90 },
    { name: "Microsoft Office", value: 85 },
    { name: "OOP", value: 90 },
    { name: "C#", value: 80 },
    { name: "SQL / MySQL", value: 80 },
    { name: ".NET / ASP.NET / ADO.NET / EF", value: 80 },
    { name: "Prompt Engineering", value: 80 },
    { name: "Code First", value: 80 },
    { name: "MongoDB", value: 80 },
    { name: "Unity", value: 80 },
    { name: "Android Studio", value: 80 },
    { name: "TinkerCAD", value: 80 },
];

const stack = [
    { title: "Frontend", items: ["React", "Svelte", "Angular", "jQuery", "Responsive", "SEO"] },
    { title: "Backend", items: ["Node.js", "C#", ".NET", "ASP.NET", "EF / ADO.NET", "SQL", "MySQL"] },
    { title: "Araçlar", items: ["Git/GitHub/GitLab", "Bootstrap", "Sass", "MVC", "Code First", "MongoDB", "WordPress"] },
    { title: "Ekstralar", items: ["Unity", "Android Studio", "TinkerCAD", "Prompt Engineering", "Microsoft Office"] },
];

const education: TimelineItem[] = [
    {
        year: "2023",
        title: "Yazılım Mühendisliği",
        place: "Business University of America",
        impact: "Yazılım mühendisliği mezunu",
    },
    {
        year: "Yarıda",
        title: "Jeofizik Mühendisliği",
        place: "İstanbul Üniversitesi",
        impact: "Yarıda bırakıldı",
    },
    {
        year: "Sertifikalar",
        title: "Microsoft Yazılım Uzmanlığı, Web Tasarım, Android Uygulama Geliştirme",
        place: "Kariyer Mimarı Eğitim Kurumu",
        impact: "C#, SQL, Android ve web tasarım odaklı sertifika programı",
    },
];

const Skills: React.FC = () => {
    return (
        <MotionWrapper direction="top">
            <section className="section skills">
                <div className="title-item">
                    <h1>Yetenekler</h1>
                    <p className="section-sub">ATS okunabilir, ölçülebilir yetkinlik seti</p>
                </div>

                <div className="skills-grid">
                    <div className="skills-card">
                        <div className="skills-card-header">
                            <h3>Teknik Güç</h3>
                            <span>Yetkinlik yüzdeleri</span>
                        </div>
                        <div className="skill-bars">
                            {skillBars.map((skill) => (
                                <div key={skill.name} className="skill-bar">
                                    <div className="skill-bar-header">
                                        <span>{skill.name}</span>
                                        <span>{skill.value}%</span>
                                    </div>
                                    <div className="skill-bar-track">
                                        <div
                                            className="skill-bar-fill"
                                            style={{
                                                width: `${skill.value}%`,
                                                ["--target-width" as string]: `${skill.value}%`,
                                            } as CSSProperties}
                                        />
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>

                    <div className="skills-card stack-card">
                        <div className="skills-card-header">
                            <h3>Stack & Ops</h3>
                            <span>Üretimde kullandığım araçlar</span>
                        </div>
                        <div className="stack-grid">
                            {stack.map((group) => (
                                <div key={group.title} className="stack-group">
                                    <p className="stack-title">{group.title}</p>
                                    <div className="tag-list">
                                        {group.items.map((item) => (
                                            <span key={item} className="tag">
                                                {item}
                                            </span>
                                        ))}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>

                <div className="skills-grid">
                    <div className="skills-card education-card">
                        <div className="skills-card-header">
                            <h3>Deneyim / Eğitim</h3>
                            <span>Güncel odaklar</span>
                        </div>
                        <div className="timeline">
                            {education.map((item) => (
                                <div key={item.title} className="timeline-item">
                                    <div className="timeline-year">{item.year}</div>
                                    <div className="timeline-content">
                                        <strong>{item.title}</strong>
                                        <p className="timeline-place">{item.place}</p>
                                        <p>{item.impact}</p>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>

                    <div className="skills-card quick-facts">
                        <div className="skills-card-header">
                            <h3>Quick Facts</h3>
                            <span>ATS anahtarları</span>
                        </div>
                        <ul className="facts-list">
                            <li>WCAG checklist, Lighthouse 90+ hedefi</li>
                            <li>Storybook dokümantasyonu, test coverage odaklı PR süreçleri</li>
                            <li>CI/CD, feature-flag ve progressive rollout</li>
                            <li>Kanban / Scrum: tahmin doğruluğu + retrospektif çıktıları</li>
                        </ul>
                    </div>
                </div>
            </section>
        </MotionWrapper>
    );
};

export default Skills;
