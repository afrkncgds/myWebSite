import React from "react";
import { motion } from "framer-motion";
import { APP_CONFIG } from "../config/app.config";
import "./Contact.scss";

const contactMethods = [
    {
        label: "E-posta",
        value: APP_CONFIG.contact.email,
        href: `mailto:${APP_CONFIG.contact.email}`,
        icon: (
            <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z" />
        ),
    },
    {
        label: "Telefon",
        value: APP_CONFIG.contact.phone,
        href: `tel:${APP_CONFIG.contact.phone.replace(/\s+/g, "")}`,
        icon: (
            <path d="M20 15.5c-1.25 0-2.45-.25-3.57-.79a.6.6 0 0 0-.3-.02l-2.03.52c-.75.19-1.55-.08-2.06-.59-1.46-1.46-2.92-2.92-4.38-4.38-.51-.51-.78-1.31-.59-2.06l.52-2.03a.6.6 0 0 0-.02-.3C8.75 4.45 8.5 3.25 8.5 2c0-.55-.45-1-1-1H3c-.55 0-1 .45-1 1C2 12.1 11.9 22 23 22c.55 0 1-.45 1-1v-4.5c0-.55-.45-1-1-1H20z" />
        ),
    },
    {
        label: "Lokasyon",
        value: APP_CONFIG.contact.location,
        href: "https://maps.google.com/?q=Kadikoy",
        icon: (
            <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" />
        ),
    },
];

const availability = [
    "1-2 hafta içinde başlangıç",
    "Remote / Hybrid",
    "B2 İngilizce",
    "Güvenli deployment & dokümantasyon",
];

const ContactPage: React.FC = () => {
    const containerVariants = {
        hidden: { opacity: 0, y: 12 },
        visible: { opacity: 1, y: 0, transition: { staggerChildren: 0.1, duration: 0.4 } },
    };

    return (
        <motion.div
            className="contact-page-root"
            initial="hidden"
            animate="visible"
            variants={containerVariants}
        >
            <div className="title-item">
                <h1>İletişim</h1>
                <p className="section-sub">Projeye hızlı onboard olan, ATS uyumlu profil</p>
            </div>

            <div className="contact-grid">
                <div className="contact-cta">
                    <p className="eyebrow">Sizin için ne yapabilirim?</p>
                    <h3>Frontend + ürün teslimat odağıyla birlikte çalışalım.</h3>
                    <p className="cta-text">
                        Yakın zamanda başladıktan sonra roadmap/OKR eşlemesi, komponentleştirme ve
                        ölçülebilir yayın süreci kurabilirim. Kısa toplantı için bana ulaşabilirsiniz.
                    </p>
                    <div className="cta-actions">
                        <a className="btn primary" href={`mailto:${APP_CONFIG.contact.email}`}>
                            E-posta gönder
                        </a>
                        <a className="btn ghost" href="/files/ayhan_furkan-cagdas_cv.pdf" download>
                            CV PDF
                        </a>
                    </div>
                    <div className="availability">
                        {availability.map((item) => (
                            <span key={item} className="pill">
                                {item}
                            </span>
                        ))}
                    </div>
                </div>

                <div className="map-container">
                    <iframe
                        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1920.654316666249!2d29.0201314!3d40.9922258!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14cac63f273574d7%3A0x66f643e2e71860e!2sKad%C4%B1k%C3%B6y%2C%20%C4%B0stanbul%2C%20T%C3%BCrkiye!5e0!3m2!1str!2sus!4v1678891234567!5m2!1str!2sus"
                        width="100%"
                        height="300"
                        style={{ border: 0 }}
                        allowFullScreen={true}
                        loading="lazy"
                        referrerPolicy="no-referrer-when-downgrade"
                        title="Kadıköy Konumu"
                    ></iframe>
                    <div className="map-overlay" aria-hidden="true" />
                </div>
            </div>

            <div className="contact-cards-container">
                {contactMethods.map((method) => (
                    <motion.a
                        key={method.label}
                        className="contact-card"
                        href={method.href}
                        target={method.label === "Lokasyon" ? "_blank" : undefined}
                        rel="noreferrer"
                    >
                        <div className="icon-wrapper" aria-hidden="true">
                            <svg
                                xmlns="http://www.w3.org/2000/svg"
                                viewBox="0 0 24 24"
                                fill="currentColor"
                                width="48px"
                                height="48px"
                            >
                                {method.icon}
                            </svg>
                        </div>
                        <div className="card-label">{method.label}</div>
                        <div className="card-value">{method.value}</div>
                    </motion.a>
                ))}
            </div>
        </motion.div>
    );
};

export default ContactPage;
