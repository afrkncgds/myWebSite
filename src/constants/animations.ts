export const PAGE_VARIANTS = {
    initial: (direction: "top" | "right" | "left" | "bottom") => {
        switch (direction) {
            case "right":
                return { opacity: 0, x: 140, y: 0, scale: 0.94, rotate: 2 };
            case "left":
                return { opacity: 0, x: -140, y: 0, scale: 0.94, rotate: -2 };
            case "bottom":
                return { opacity: 0, y: 140, x: 0, scale: 0.94, rotate: 1 };
            case "top":
            default:
                return { opacity: 0, y: -140, x: 0, scale: 0.94, rotate: -1 };
        }
    },
    animate: { opacity: 1, x: 0, y: 0, scale: 1.02, rotate: 0 },
    exit: (direction: "top" | "right" | "left" | "bottom") => {
        switch (direction) {
            case "right":
                return { opacity: 0, x: -90, y: 0, scale: 0.96, rotate: -1 };
            case "left":
                return { opacity: 0, x: 90, y: 0, scale: 0.96, rotate: 1 };
            case "bottom":
                return { opacity: 0, y: -90, x: 0, scale: 0.96, rotate: -1 };
            case "top":
            default:
                return { opacity: 0, y: 90, x: 0, scale: 0.96, rotate: 1 };
        }
    },
} as const;

export const PAGE_TRANSITION = {
    type: "spring",
    stiffness: 220,
    damping: 18,
    mass: 0.8,
    restSpeed: 0.5,
    restDelta: 0.5,
} as const;
