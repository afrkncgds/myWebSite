import React, { memo } from "react";
import MotionWrapper from "../../components/common/MotionWrapper";
import { SKILL_GROUPS, EXPERIENCE, EDUCATION, type TimelineItem } from "../../data";
import "./Skills.scss";

const Timeline: React.FC<{ items: TimelineItem[] }> = ({ items }) => (
    <>
        {items.map((item) => (
            <div key={`${item.period}-${item.title}`} className="timeline-item">
                <div className="timeline-content">
                    <span className="timeline-year">{item.period}</span>
                    <strong>{item.title}</strong>
                    <p className="timeline-place">{item.place}</p>
                    {item.desc && <p>{item.desc}</p>}
                </div>
            </div>
        ))}
    </>
);

const Skills: React.FC = memo(() => {
    return (
        <MotionWrapper direction="top">
            <section className="section skills" aria-label="Deneyim, eğitim ve yetenekler">
                <div className="title-item">
                    <h1>Deneyim & Yetenekler</h1>
                </div>
                <div className="skills-experience-wrapper">
                    <div className="education-group">
                        <h3 className="skills-title">Deneyim</h3>
                        <Timeline items={EXPERIENCE} />

                        <h3 className="skills-title">Eğitim</h3>
                        <Timeline items={EDUCATION} />
                    </div>

                    <div className="skills-columns">
                        <h3 className="skills-title">Yetenekler</h3>
                        {SKILL_GROUPS.map((group) => (
                            <div key={group.title} className="skill-group">
                                <h4 className="skill-group-title">{group.title}</h4>
                                <ul className="skill-tags">
                                    {group.items.map((item) => (
                                        <li key={item} className="skill-tag">{item}</li>
                                    ))}
                                </ul>
                            </div>
                        ))}
                    </div>
                </div>
            </section>
        </MotionWrapper>
    );
});

Skills.displayName = "Skills";

export default Skills;
