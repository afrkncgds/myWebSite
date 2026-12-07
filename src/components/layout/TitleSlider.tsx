// src/components/layout/TitleSlider.tsx

import React, { useState, useEffect } from 'react';
import { TITLES } from "../../data";
import "./TitleSlider.scss";

const INTERVAL_MS = 3000;

/**
 * Cycles through TITLES with a cross-fade.
 * All titles sit in the same grid cell, so the box is always as wide as the
 * longest title and the layout never shifts when the title changes.
 */
const TitleSlider: React.FC = () => {
    const [currentIndex, setCurrentIndex] = useState<number>(0);

    useEffect(() => {
        const intervalId = setInterval(() => {
            setCurrentIndex((prevIndex) => (prevIndex + 1) % TITLES.length);
        }, INTERVAL_MS);
        return () => clearInterval(intervalId);
    }, []);

    return (
        <div className="title-item title-slider">
            {TITLES.map((title, i) => (
                <span
                    key={title}
                    className={`title-text${i === currentIndex ? " is-active" : ""}`}
                    aria-hidden={i !== currentIndex}
                >
                    {title}
                </span>
            ))}
        </div>
    );
};

export default TitleSlider;
