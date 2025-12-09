import { AnimatePresence, motion } from "framer-motion";
import React, { useMemo, memo } from "react";
import { About, Projects, Skills, Contact } from "../pages";
import type { PageId } from "../types";
import { PAGE_VARIANTS, PAGE_TRANSITION } from "../constants";
import "./Content.scss";

interface ContentProps {
    activePage: PageId;
    onChangePage: (page: PageId) => void;
}

// 1. DÜZELTME: onChangePage'i burada süslü parantez içine ekleyin
const Content: React.FC<ContentProps> = memo(({ activePage, onChangePage }) => {

    const pageContentMap: Record<PageId, React.ReactNode> = useMemo(() => ({
        about: <About onChangePage={onChangePage} />,
        projects: <Projects />,
        skills: <Skills />,
        contact: <Contact />,
    }), [onChangePage]);

    const pageDirections: Record<PageId, "top" | "right" | "left" | "bottom"> = {
        about: "top",
        projects: "right",
        skills: "left",
        contact: "bottom",
    };
    const direction = pageDirections[activePage] ?? "top";

    return (
        <div className="content-wrapper" style={{ flex: 1, overflow: "hidden" }}>
            <AnimatePresence mode="wait">
                <motion.div
                    key={activePage}
                    variants={PAGE_VARIANTS}
                    initial="initial"
                    animate="animate"
                    exit="exit"
                    custom={direction}
                    transition={PAGE_TRANSITION}
                    className="content-container"
                    style={{ willChange: "transform, opacity" }}
                >
                    <div className="content">
                        {pageContentMap[activePage] || (
                            <motion.h2 variants={PAGE_VARIANTS}>Sayfa Bulunamadı</motion.h2>
                        )}
                    </div>
                </motion.div>
            </AnimatePresence>
        </div>
    );
});

Content.displayName = "Content";

export default Content;
