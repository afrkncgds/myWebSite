export interface SkillGroup {
    title: string;
    items: string[];
}

export interface TimelineItem {
    period: string;
    title: string;
    place: string;
    desc?: string;
}

export const SKILL_GROUPS: SkillGroup[] = [
    {
        title: "Frontend",
        items: ["JavaScript", "TypeScript", "React.js", "Svelte", "HTML", "CSS", "Sass / SCSS", "Bootstrap", "jQuery", "Angular.js"],
    },
    {
        title: "Mobil",
        items: ["React Native", "Android Studio"],
    },
    {
        title: "Backend & Veritabanı",
        items: ["Node.js", "Express", "REST API", "C#", ".NET / ASP.NET", "ADO.NET", "Entity Framework", "SQL", "MySQL", "MongoDB"],
    },
    {
        title: "CMS & Araçlar",
        items: ["WordPress", "Git", "GitHub", "GitLab", "Prompt Engineering"],
    },
    {
        title: "Yönetim",
        items: ["Takım Liderliği", "Proje Yönetimi", "Müşteri İletişimi", "Ekip Koordinasyonu"],
    },
];

export const EXPERIENCE: TimelineItem[] = [
    {
        period: "2023 – Günümüz",
        title: "Senior Frontend Developer & Takım Lideri",
        place: "Pine-up Reklam Ajansı",
        desc: "Frontend Developer olarak başlayıp senior seviyeye geçtim; takım lideri olarak yönetimdeyim. Ekibe gelen projeleri dağıtıyor ve yazılım tarafının tamamından sorumluyum. WordPress, TypeScript, teknik SEO ve web performansını burada öğrendim; React ve WordPress projeleri, Node.js servisleri ve API entegrasyonları geliştiriyorum.",
    },
    {
        period: "2022 – 2023",
        title: "Freelance Frontend Developer",
        place: "Pine-up Reklam Ajansı",
        desc: "Kadroya geçmeden önce ajansın projelerinde freelance olarak frontend geliştirme.",
    },
    {
        period: "2020 – 2022",
        title: "Full-Stack Developer (Junior → Mid-Level) & Proje Müdür Yardımcısı",
        place: "Gülenayva İnteraktif Medya Ajansı",
        desc: "Junior olarak başladım; JavaScript, HTML, CSS, React, Svelte ve Node.js'i burada öğrendim. Mid-level seviyeye yükseldim ve aynı dönemde Proje Müdür Yardımcısı olarak yönetime geçtim: müşteri kararlarını ekiplere aktarma, ilerleyiş takibi ve yeni junior'ların projelere katılımının koordinasyonu.",
    },
    {
        period: "2009 – 2020",
        title: "Mağaza Müdürü",
        place: "Perakende Sektörü",
        desc: "11 yıl perakende deneyimi; mağaza müdürü olarak ekip ve günlük mağaza operasyonunun yönetimi. Yazılıma geçişten önceki liderlik ve müşteri iletişimi temelim.",
    },
];

export const EDUCATION: TimelineItem[] = [
    {
        period: "2023",
        title: "Yazılım Mühendisliği",
        place: "Business University of America (ABD)",
    },
    {
        period: "Sertifika",
        title: "Microsoft Yazılım Uzmanlığı · Web Tasarım Uzmanlığı · Android Uygulama Geliştirme Uzmanlığı",
        place: "Kariyer Mimarı Eğitim Kurumu",
    },
    {
        period: "Ara verildi",
        title: "Jeofizik Mühendisliği",
        place: "İstanbul Üniversitesi",
    },
];
