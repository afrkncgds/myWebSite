import React, { memo, useCallback } from "react";
import TitleSlider from "../../components/layout/TitleSlider";
import type {PageId} from "../../types";
import "./About.scss";

interface AboutProps {
    onChangePage: (page: PageId) => void;
}

const About: React.FC<AboutProps> = memo(({ onChangePage }) => {
    const handleContactClick = useCallback((e: React.MouseEvent<HTMLAnchorElement>) => {
        e.preventDefault();
        onChangePage("contact");
    }, [onChangePage]);

    return (
        <div className="about-root">
            <div className="about-wrapper">
                <div className="image-container">
                    <img 
                        src="/img/cv-foto.png"
                        alt="Ayhan Furkan Çağdaş" 
                        loading="lazy"
                    />
                </div>
                <div className="text-container">
                    <div className="title-item">
                        <TitleSlider />
                    </div>
                    <div className="mid-title-item">
                        <h3>Ayhan Furkan Çağdaş</h3>
                    </div>
                    <div className="text-block">
                        <p>
                            Pine-up Reklam Ajansı'nda Senior Frontend Developer ve takım lideriyim;
                            ekibe gelen projeleri dağıtıyor, yazılım tarafının tamamından sorumluyum.
                            React, React Native, Node.js ve WordPress ile uçtan uca projeler geliştiriyorum.
                        </p>
                        <p>
                            Yazılıma geçmeden önce 11 yıl perakendede çalıştım ve mağaza müdürlüğü yaptım.
                            Ekip yönetimi ve müşteri iletişimi tecrübemi bugün yazılım ekiplerine taşıyorum;
                            temiz ve sade kod yazmaya önem veriyorum.
                        </p>
                    </div>
                    <div className="button-block">
                        <a 
                            href="/files/ayhan_furkan_cagdas_cv_ats.pdf" 
                            download 
                            className="btn btn-primary-outline"
                            aria-label="Download CV"
                        >
                            Download CV
                        </a>
                        <a
                            href="#contact"
                            className="btn btn-secondary-outline"
                            onClick={handleContactClick}
                            aria-label="Go to contact page"
                        >
                            Contact
                        </a>
                    </div>
                </div>
            </div>
        </div>
    );
});

About.displayName = "About";

export default About;
