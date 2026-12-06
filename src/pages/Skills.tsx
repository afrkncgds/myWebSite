import React from "react";
import "./Skills.scss";
import MotionWrapper from "../components/common/MotionWrapper.tsx";
import { SKILL_GROUPS, EDUCATION } from "../data";

const Skills: React.FC = () => {
    return (
        <MotionWrapper direction="top">
            <section className="section skills">
                <div className="title-item">
                    <h1>Yetenekler</h1>
                    <p className="section-sub">Teknolojiler, eğitim ve sertifikalar</p>
                </div>

                <div className="skills-grid">
                    <div className="skills-card stack-card">
                        <div className="skills-card-header">
                            <h3>Teknolojiler</h3>
                            <span>Projelerde kullandığım araçlar</span>
                        </div>
                        <div className="stack-grid">
                            {SKILL_GROUPS.map((group) => (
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

                    <div className="skills-card education-card">
                        <div className="skills-card-header">
                            <h3>Eğitim</h3>
                            <span>Lisans ve sertifikalar</span>
                        </div>
                        <div className="timeline">
                            {EDUCATION.map((item) => (
                                <div key={item.title} className="timeline-item">
                                    <div className="timeline-year">{item.period}</div>
                                    <div className="timeline-content">
                                        <strong>{item.title}</strong>
                                        <p className="timeline-place">{item.place}</p>
                                        {item.desc && <p>{item.desc}</p>}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </section>
        </MotionWrapper>
    );
};

export default Skills;
