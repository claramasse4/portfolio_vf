const API = "http://127.0.0.1:8000/api";
const SLUG = "clara-masse";
const UI_COPY = {
    fr: {
        "page.title": "Portfolio",
        "nav.about": "À propos",
        "nav.experience": "Expérience professionnelle",
        "nav.skills": "Compétences",
        "nav.projects": "Projets",
        "nav.education": "Formation",
        "nav.interests": "Intérêts",
        "nav.contact": "Contact",
        "nav.menu": "Menu de navigation",
        "switch.toEnglish": "Passer en anglais",
        "switch.toFrench": "Passer en français",
        "contact.dialogLabel": "Coordonnées",
        "contact.eyebrow": "Coordonnées",
        "contact.close": "Fermer les contacts",
        "contact.title": "Entrons en contact",
        "contact.description": "Au plaisir d'échanger autour de mon parcours, d'opportunités ou de nouveaux projets.",
        "contact.phone": "Téléphone",
        "contact.email": "Email",
        "contact.linkedin": "LinkedIn",
        "contact.loading": "Chargement...",
        "contact.notProvided": "Non renseigné",
        "hero.discover": "Découvrir",
        "profile.photoAlt": "Portrait de",
        "about.title": "À propos",
        "experience.eyebrow": "Parcours",
        "experience.title": "Expérience professionnelle",
        "experience.photoAlt": "Illustration parcours professionnel",
        "experience.photoFallbackTitle": "Parcours & terrain",
        "experience.photoFallbackDescription": "De l’analyse métier à l’ingénierie de données.",
        "experience.mission": "Mission :",
        "association.eyebrow": "Vie associative",
        "association.title": "Engagement associatif",
        "association.photoAlt": "Illustration engagement associatif",
        "association.photoFallbackTitle": "Collectif & impact",
        "association.photoFallbackDescription": "Développement durable et sensibilisation.",
        "skills.eyebrow": "Savoir-faire",
        "skills.title": "Compétences",
        "skills.technical": "Compétences techniques",
        "skills.transversal": "Compétences transversales",
        "skills.languages": "Langues",
        "skills.searchLabel": "Rechercher une compétence",
        "skills.searchPlaceholder": "Ex. Python, gestion de projet…",
        "skills.searchFound": "Compétence trouvée :",
        "skills.searchNotFound": "Aucune compétence correspondante.",
        "skills.button": "Voir les compétences",
        "skills.associated": "Compétences associées",
        "skills.dialogTitle": "Compétences mobilisées",
        "skills.empty": "Aucune compétence associée.",
        "projects.eyebrow": "Réalisations",
        "projects.title": "Projets",
        "projects.carousel": "Faire défiler les projets",
        "projects.previous": "Projet précédent",
        "projects.next": "Projet suivant",
        "projects.imageAlt": "Capture d’écran du projet :",
        "projects.loading": "Chargement...",
        "projects.loadError": "Impossible de charger ce projet.",
        "projects.similar": "Projets similaires",
        "education.eyebrow": "Parcours académique",
        "education.title": "Formation",
        "education.domains": "Compétences et domaines",
        "interests.eyebrow": "En dehors du travail",
        "interests.title": "Centres d'intérêts",
        "interest.music": "En rythme",
        "interest.theatre": "Côté scène",
        "interest.math": "À partager",
        "interest.travel": "En chemin",
        "interest.other": "Curiosité",
        "button.detail": "Voir le détail →",
        "button.details": "Voir les détails →",
        "dialog.close": "Fermer",
        "footer.top": "Haut de page",
        "date.today": "aujourd'hui",
    },
    en: {
        "page.title": "Portfolio",
        "nav.about": "About",
        "nav.experience": "Experience",
        "nav.skills": "Skills",
        "nav.projects": "Projects",
        "nav.education": "Education",
        "nav.interests": "Interests",
        "nav.contact": "Contact",
        "nav.menu": "Navigation menu",
        "switch.toEnglish": "Switch to English",
        "switch.toFrench": "Switch to French",
        "contact.dialogLabel": "Contact details",
        "contact.eyebrow": "Contact",
        "contact.close": "Close contact details",
        "contact.title": "Let's get in touch",
        "contact.description": "I would be delighted to talk about my background, opportunities, or new projects.",
        "contact.phone": "Phone",
        "contact.email": "Email",
        "contact.linkedin": "LinkedIn",
        "contact.loading": "Loading...",
        "contact.notProvided": "Not provided",
        "hero.discover": "Discover",
        "profile.photoAlt": "Portrait of",
        "about.title": "About",
        "experience.eyebrow": "Career",
        "experience.title": "Professional Experience",
        "experience.photoAlt": "Professional experience illustration",
        "experience.photoFallbackTitle": "Career & fieldwork",
        "experience.photoFallbackDescription": "From business analysis to data engineering.",
        "experience.mission": "Mission:",
        "association.eyebrow": "Volunteering",
        "association.title": "Community involvement",
        "association.photoAlt": "Volunteering illustration",
        "association.photoFallbackTitle": "Collective action & impact",
        "association.photoFallbackDescription": "Sustainable development and awareness.",
        "skills.eyebrow": "Expertise",
        "skills.title": "Skills",
        "skills.technical": "Technical Skills",
        "skills.transversal": "Transferable Skills",
        "skills.languages": "Languages",
        "skills.searchLabel": "Search for a skill",
        "skills.searchPlaceholder": "E.g. Python, project management…",
        "skills.searchFound": "Skill found:",
        "skills.searchNotFound": "No matching skill.",
        "skills.button": "View skills",
        "skills.associated": "Related skills",
        "skills.dialogTitle": "Skills in action",
        "skills.empty": "No skills are associated with this item.",
        "projects.eyebrow": "Selected work",
        "projects.title": "Projects",
        "projects.carousel": "Browse projects",
        "projects.previous": "Previous project",
        "projects.next": "Next project",
        "projects.imageAlt": "Screenshot of the project:",
        "projects.loading": "Loading...",
        "projects.loadError": "Unable to load this project.",
        "projects.similar": "Similar projects",
        "education.eyebrow": "Academic background",
        "education.title": "Education",
        "education.domains": "Skills and topics",
        "interests.eyebrow": "Beyond work",
        "interests.title": "Interests",
        "interest.music": "In rhythm",
        "interest.theatre": "On stage",
        "interest.math": "Sharing knowledge",
        "interest.travel": "Exploring",
        "interest.other": "Curiosity",
        "button.detail": "View details →",
        "button.details": "View details →",
        "dialog.close": "Close",
        "footer.top": "Back to top",
        "date.today": "present",
    },
};
let currentLanguage = localStorage.getItem("portfolio-language") === "en" ? "en" : "fr";
let portfolioData = { profile: null, competences: null, projets: null };

// Valeurs de `type` considérées comme bénévolat / engagement associatif (ajoute les tiennes)
const TYPES_ASSOCIATIFS = ["associatif", "benevolat", "engagement", "vie associative"];

const $ = (id) => document.getElementById(id);
const t = (key) => UI_COPY[currentLanguage][key] ?? UI_COPY.fr[key] ?? key;

function localizeRecord(record) {
    const translations = Object.fromEntries(
        Object.entries(record.translations?.[currentLanguage] ?? {})
            .filter(([, value]) => value !== null && value !== undefined)
    );
    return { ...record, ...translations };
}

function localizeProfile(profile) {
    const localized = localizeRecord(profile);
    return {
        ...localized,
        experiences: (profile.experiences ?? []).map(localizeRecord),
        formations: (profile.formations ?? []).map(localizeRecord),
    };
}

function applyUiLanguage() {
    document.documentElement.lang = currentLanguage;
    document.querySelectorAll("[data-i18n]").forEach((element) => {
        element.textContent = t(element.dataset.i18n);
    });
    document.querySelectorAll("[data-i18n-aria-label]").forEach((element) => {
        element.setAttribute("aria-label", t(element.dataset.i18nAriaLabel));
    });
    document.querySelectorAll("[data-i18n-alt]").forEach((element) => {
        element.setAttribute("alt", t(element.dataset.i18nAlt));
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
        element.setAttribute("placeholder", t(element.dataset.i18nPlaceholder));
    });

    const button = $("languageToggle");
    button.textContent = currentLanguage === "fr" ? "EN" : "FR";
    button.setAttribute("aria-label", t(currentLanguage === "fr" ? "switch.toEnglish" : "switch.toFrench"));
    button.setAttribute("aria-pressed", String(currentLanguage === "en"));
}

window.portfolioImageError = (image, kind) => {
    const prefix = kind === "experience" ? "experience" : "association";
    image.replaceWith(
        h("div", { class: "photo-placeholder" },
            h("span", {
                "data-i18n": `${prefix}.photoFallbackTitle`,
                text: t(`${prefix}.photoFallbackTitle`),
            }),
            h("p", {
                "data-i18n": `${prefix}.photoFallbackDescription`,
                text: t(`${prefix}.photoFallbackDescription`),
            })
        )
    );
};

function setLanguage(language) {
    currentLanguage = language === "en" ? "en" : "fr";
    localStorage.setItem("portfolio-language", currentLanguage);
    applyUiLanguage();
    renderLocalizedPortfolio();
}

// Minuscules + sans accents : « Bénévolat » == « benevolat »
const norm = (s) => (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();

// Un rendu qui plante ne bloque pas les autres sections
const safe = (fn) => { try { fn(); } catch (e) { console.error(e); } };

// Observer pour les éléments ajoutés dynamiquement
const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
        if (e.isIntersecting) {
            e.target.classList.add("in");
            revealObserver.unobserve(e.target);
        }
    });
}, { threshold: 0.15 });

function observeReveal(root) {
    root.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));
}

// ── Helpers ──────────────────────────────────────────────────────
async function getJson(path) {
    const r = await fetch(`${API}${path}`);
    if (!r.ok) throw new Error(`${path} : ${r.status}`);
    return r.json();
}

// Crée un élément sans innerHTML (évite l'injection de HTML)
function h(tag, attrs = {}, ...children) {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
        if (v === undefined || v === null) continue;
        if (k === "text") node.textContent = v;
        else if (k === "class") node.className = v;
        else node.setAttribute(k, v);
    }
    node.append(...children.flat().filter((c) => c !== null && c !== undefined && c !== false));
    return node;
}

const stripProto = (url) => url.replace(/^https?:\/\//, "");
const dateLabel = (value) => {
    if (/^\d{4}-\d{2}$/.test(value ?? "")) {
        const locale = currentLanguage === "en" ? "en-GB" : "fr-FR";
        return new Intl.DateTimeFormat(locale, { month: "short", year: "numeric" })
            .format(new Date(`${value}-01T12:00:00`));
    }
    return value;
};
const periode = (debut, fin) =>
    `${dateLabel(debut)} — ${fin ? dateLabel(fin) : t("date.today")}`;

// Dictionnaire slug -> nom, rempli au chargement
let competenceNoms = {};
const nomOf = (slug) => competenceNoms[slug] ?? slug;

// ── Contacts ─────────────────────────────────────────────────────
function setLink(el, value, { prefix = "", label = value } = {}) {
    if (!el) return;
    if (value) {
        el.textContent = label;
        el.href = prefix + value;
    } else {
        el.textContent = t("contact.notProvided");
        el.removeAttribute("href");
    }
}

function renderContacts(contacts) {
    setLink($("contactEmail"), contacts.email, { prefix: "mailto:" });

    setLink($("contactLinkedIn"), contacts.linkedin, {
        label: contacts.linkedin ? stripProto(contacts.linkedin) : "",
    });

}

// ── Bio ──────────────────────────────────────────────────
function renderProfil(p) {
    const fullName = [p.prenom, p.nom].filter(Boolean).join(" ");
    $("brandName").textContent = fullName;
    $("profileName").textContent = fullName;
    $("profilePhoto").alt = fullName ? `${t("profile.photoAlt")} ${fullName}` : "";
    $("copyright").textContent = `© ${new Date().getFullYear()} ${fullName}`;
    document.title = fullName ? `${fullName} — ${t("page.title")}` : t("page.title");

    const role = $("heroRole");
    if (role) role.textContent = p.titre ?? "";
    const bio = $("bio");
    if (bio) bio.textContent = p.bio ?? "";
    const headline = $("headline");
    if (headline) headline.textContent = p.accroche ?? "";
}

// ── Expériences & engagement ─────────────────────────────────────
function competencePopupButton(slugs, showEmpty = false) {
    const skills = Array.isArray(slugs) ? slugs : [];
    if (skills.length === 0 && !showEmpty) return null;
    return h("button", {
        class: "skill-popup-trigger",
        type: "button",
        "aria-haspopup": "dialog",
        "data-skill-slugs": skills.join(" "),
        text: `${t("skills.button")} (${skills.length})`,
    });
}

function renderTimeline(container, items) {
    container.replaceChildren(
        ...items.map((x) => {
            const missions = Array.isArray(x.missions) ? x.missions : [];
            const details = missions.slice(1);
            return h("article", { class: "item reveal" },
                h("span", { class: "when", text: periode(x.debut, x.fin) }),
                h("h3", { text: x.poste }),
                h("p", {
                    class: "org",
                    text: [x.structure, x.contrat, x.lieu, x.modalite_travail]
                        .filter(Boolean)
                        .join(" · "),
                }),
                h("div", { class: "item-actions" },
                    details.length
                        ? h("button", {
                            class: "project-more",
                            type: "button",
                            "aria-haspopup": "dialog",
                            "data-experience-id": x.id,
                            text: t("button.details"),
                        })
                        : null,
                    competencePopupButton(x.competences)
                ),
                missions[0]
                    ? h("p", { class: "item-mission" },
                        h("strong", { text: `${t("experience.mission")} ` }),
                        document.createTextNode(missions[0])
                    )
                    : null
            );
        })
    );
    observeReveal(container);
}

const isAssociatif = (x) => TYPES_ASSOCIATIFS.map(norm).includes(norm(x.type));
let experiencesById = new Map();

function renderExperiences(experiences) {
    const triees = [...experiences].sort((a, b) => (b.debut ?? "").localeCompare(a.debut ?? ""));
    experiencesById = new Map(triees.map((experience) => [experience.id, experience]));
    renderTimeline($("experiencesList"), triees.filter((x) => !isAssociatif(x)));
    renderTimeline($("assocList"), triees.filter(isAssociatif));
}

// ── Compétences ──────────────────────────────────────────────────
function renderSkills(competences) {
    const groupes = {};
    for (const c of competences.filter((skill) => skill.type !== "transversale")) {
        (groupes[c.categorie] ??= []).push(c.nom);
    }

    $("skillsList").replaceChildren(
        ...Object.entries(groupes).map(([categorie, noms]) =>
            h("div", { class: "skill-category" },
                h("div", { class: "group-head" },
                    h("h4", {}, h("span", { class: "star", text: "✳" }), categorie)
                ),
                h("div", { class: "chips" },
                    ...noms.map((nom) => h("span", { class: "chip", text: nom }))
                )
            )
        )
    );
}

function renderSoftSkills(slugs, competences) {
    const names = Object.fromEntries(competences.map((skill) => [skill.slug, skill.nom]));
    const labels = slugs.map((slug) => names[slug] ?? slug);
    $("softSkillsList").replaceChildren(
        h("div", { class: "skill-category" },
            h("div", { class: "chips" },
                ...labels.map((label) => h("span", { class: "chip", text: label }))
            )
        )
    );
}

function renderLangues(langues) {
    const labels = langues.map((langue) => `${langue.nom} (${langue.niveau})`);
    $("languagesList").replaceChildren(
        h("div", { class: "skill-category" },
            h("div", { class: "chips" },
                ...labels.map((label) => h("span", { class: "chip", text: label }))
            )
        )
    );
}

let lastSkillSearchMatch = null;

function updateSkillSearch() {
    const input = $("skillSearch");
    const status = $("skillSearchStatus");
    const panels = [...document.querySelectorAll(".skill-panel")];
    const chips = panels.flatMap((panel) => [...panel.querySelectorAll(".chip")]);
    const query = norm(input.value);

    chips.forEach((chip) => chip.classList.remove("is-search-match"));
    if (!query) {
        status.textContent = "";
        lastSkillSearchMatch = null;
        panels.forEach((panel) => {
            panel.open = false;
        });
        return;
    }

    const matches = chips.filter((chip) => norm(chip.textContent).includes(query));
    const matchingPanels = new Set(matches.map((chip) => chip.closest(".skill-panel")));
    panels.forEach((panel) => {
        panel.open = matchingPanels.has(panel);
    });

    if (!matches.length) {
        status.textContent = t("skills.searchNotFound");
        lastSkillSearchMatch = null;
        return;
    }

    const primaryMatch = matches.find((chip) => norm(chip.textContent) === query) ?? matches[0];
    matches.forEach((chip) => chip.classList.add("is-search-match"));
    status.textContent = `${t("skills.searchFound")} ${primaryMatch.textContent.trim()}`;

    if (primaryMatch !== lastSkillSearchMatch && document.activeElement === input) {
        primaryMatch.scrollIntoView({ behavior: "smooth", block: "center" });
    }
    lastSkillSearchMatch = primaryMatch;
}

// ── Centres d'intérêt ────────────────────────────────────────────
const INTERET_THEMES = [
    { match: /musique|clarinette|music|clarinet/i, theme: "music", symbol: "♫", caption: "interest.music" },
    { match: /théâtre|theatre/i, theme: "theatre", symbol: "✦", caption: "interest.theatre" },
    { match: /cours|math|tutoring/i, theme: "math", symbol: "π", caption: "interest.math" },
    { match: /voyage|travel/i, theme: "travel", symbol: "↗", caption: "interest.travel" },
];

function renderInterets(interets) {
    $("interetsList").replaceChildren(
        ...interets.map((interest, index) => {
            const theme = INTERET_THEMES.find((item) => item.match.test(interest))
                ?? { theme: "curiosity", symbol: "✳", caption: "interest.other" };
            return h("article", { class: `interest-card interest-card--${theme.theme} reveal` },
                h("div", { class: "interest-card-top" },
                    h("span", { class: "interest-index", text: String(index + 1).padStart(2, "0") }),
                    h("span", { class: "interest-caption", text: t(theme.caption) })
                ),
                h("span", { class: "interest-art", "aria-hidden": "true", text: theme.symbol }),
                h("div", { class: "interest-card-bottom" },
                    h("span", { class: "interest-line", "aria-hidden": "true" }),
                    h("h3", { text: interest })
                )
            );
        })
    );
    observeReveal($("interetsList"));
}

// ── Projets (liste + détail dans la boîte de dialogue) ───────────
const dialog = $("projetDialog");
const experienceDialog = $("experienceDialog");
const formationDialog = $("formationDialog");
const competencesDialog = $("competencesDialog");
let formationsById = new Map();

function projetCard(p) {
    const image = p.images?.[0];
    return h("article", {
            class: "project-card reveal",
        },
        h("div", {},
            h("div", {
                class: `project-visual${image ? " project-visual--image" : ""}`,
            }, image
                ? h("img", {
                    src: image,
                    alt: `${t("projects.imageAlt")} ${p.titre}`,
                    loading: "lazy",
                })
                : null
            ),
            h("div", { style: "margin-top: 1.3rem;" },
                h("span", { class: "project-meta", text: p.date_realisation }),
                h("h3", { text: p.titre }),
                h("p", { text: p.description ?? "" })
            )
        ),
        h("div", { class: "project-actions" },
            h("button", {
                class: "project-more",
                type: "button",
                "data-project-slug": p.slug,
                text: t("button.detail"),
            }),
            competencePopupButton(p.skills_slugs, true)
        )
    );
}

function renderProjets(projets) {
    $("projectsRail").replaceChildren(...projets.map(projetCard));
    document.querySelector(".rail-controls").hidden = projets.length < 2;
    observeReveal($("projectsRail"));
}

function renderProjectContent(markdown) {
    if (!markdown?.trim()) return null;

    const blocks = [];
    let listItems = [];
    let paragraphLines = [];

    const flushList = () => {
        if (!listItems.length) return;
        blocks.push(h("ul", { class: "project-detail-list" }, ...listItems));
        listItems = [];
    };
    const flushParagraph = () => {
        if (!paragraphLines.length) return;
        blocks.push(h("p", {
            class: "project-detail-paragraph",
            text: paragraphLines.join(" "),
        }));
        paragraphLines = [];
    };
    const flushText = () => {
        flushList();
        flushParagraph();
    };

    for (const line of markdown.split(/\r?\n/)) {
        const trimmed = line.trim();
        const heading = trimmed.match(/^#{1,6}\s+(.+)$/);
        const listItem = trimmed.match(/^[-*+]\s+(.+)$/);

        if (!trimmed) {
            flushText();
        } else if (heading) {
            flushText();
            blocks.push(h("h4", { class: "project-detail-heading", text: heading[1] }));
        } else if (listItem) {
            flushParagraph();
            listItems.push(h("li", { text: listItem[1] }));
        } else {
            flushList();
            paragraphLines.push(trimmed);
        }
    }
    flushText();

    return h("div", { class: "project-detail-content" }, ...blocks);
}

async function openProjet(slug) {
    const content = $("projetContent");
    content.replaceChildren(h("p", { text: t("projects.loading") }));
    dialog.showModal();

    try {
        const p = localizeRecord(await getJson(`/projets/${encodeURIComponent(slug)}`));

        content.replaceChildren(...[
            p.images?.[0]
                ? h("img", {
                    class: "project-detail-image",
                    src: p.images[0],
                    alt: `${t("projects.imageAlt")} ${p.titre}`,
                })
                : null,
            h("p", { class: "eyebrow", text: p.date_realisation }),
            h("h3", { text: p.titre }),
            p.description ? h("p", { text: p.description }) : null,
            p.resume ? h("p", { text: p.resume }) : null,
            renderProjectContent(p.contenu_md),

            competencePopupButton(p.skills_slugs, true),

            p.projets_similaires?.length
                ? h("h4", { text: t("projects.similar") })
                : null,
            ...(p.projets_similaires ?? []).map((s) =>
                h("button", { class: "link-btn", type: "button", "data-slug": s.slug, text: s.titre })
            )
        ].filter(Boolean));
    } catch (error) {
        console.error("Détail projet :", error);
        content.replaceChildren(h("p", { text: t("projects.loadError") }));
    }
}

function openExperience(id) {
    const experience = experiencesById.get(id);
    if (!experience) return;

    const missions = Array.isArray(experience.missions) ? experience.missions : [];
    const content = $("experienceContent");
    content.replaceChildren(
        h("p", { class: "eyebrow", text: periode(experience.debut, experience.fin) }),
        h("h3", { id: "experienceDialogTitle", text: experience.poste }),
        h("p", {
            class: "org",
            text: [experience.structure, experience.contrat, experience.lieu, experience.modalite_travail]
                .filter(Boolean)
                .join(" · "),
        }),
        missions.length > 1
            ? h("ul", { class: "experience-detail-list" },
                ...missions.slice(1).map((detail) => h("li", { text: detail }))
            )
            : null,
        competencePopupButton(experience.competences, true)
    );
    experienceDialog.showModal();
}

function openFormation(id) {
    const formation = formationsById.get(id);
    if (!formation) return;

    const modules = Array.isArray(formation.modules) ? formation.modules : [];
    const content = $("formationContent");
    content.replaceChildren(
        h("p", { class: "eyebrow", text: periode(formation.debut, formation.fin) }),
        h("h3", { id: "formationDialogTitle", text: formation.diplome }),
        h("p", { class: "org", text: [formation.ecole, formation.lieu].filter(Boolean).join(" · ") }),
        formation.description ? h("p", { class: "formation-dialog-description", text: formation.description }) : null,
        modules.length
            ? h("div", { class: "edu-modules" },
                h("h4", { class: "edu-modules-title", text: t("education.domains") }),
                h("ul", { class: "edu-list" }, ...modules.map((module) => h("li", { text: module })))
            )
            : null,
        competencePopupButton(formation.competences, true)
    );
    formationDialog.showModal();
}

// Détail d'un projet
$("projectsRail").addEventListener("click", (e) => {
    const button = e.target.closest("[data-project-slug]");
    if (button) openProjet(button.dataset.projectSlug);
});

document.addEventListener("click", (e) => {
    const button = e.target.closest("[data-experience-id]");
    if (button) openExperience(button.dataset.experienceId);
});

document.addEventListener("click", (e) => {
    const button = e.target.closest("[data-formation-id]");
    if (button) openFormation(button.dataset.formationId);
});

// Fermeture (✕, clic sur le fond) ; clic sur un projet similaire
dialog.addEventListener("click", (e) => {
    if (e.target === dialog || e.target.closest("#closeProjet")) return dialog.close();
    const lien = e.target.closest("[data-slug]");
    if (lien) openProjet(lien.dataset.slug);
});

experienceDialog.addEventListener("click", (e) => {
    if (e.target === experienceDialog || e.target.closest("#closeExperience")) {
        experienceDialog.close();
    }
});

formationDialog.addEventListener("click", (e) => {
    if (e.target === formationDialog || e.target.closest("#closeFormation")) {
        formationDialog.close();
    }
});

document.addEventListener("click", (e) => {
    const button = e.target.closest("[data-skill-slugs]");
    if (!button) return;

    const labels = button.dataset.skillSlugs.split(" ").filter(Boolean).map(nomOf);
    $("competencesDialogContent").replaceChildren(
        labels.length
            ? h("div", { class: "chips popup-skills" },
                ...labels.map((label) => h("span", { class: "chip", text: label }))
            )
            : h("p", { class: "skills-empty", text: t("skills.empty") })
    );
    competencesDialog.showModal();
});

competencesDialog.addEventListener("click", (e) => {
    if (e.target === competencesDialog || e.target.closest("#closeCompetences")) {
        competencesDialog.close();
    }
});

// ── Formations ───────────────────────────────────────────────────
function renderFormations(formations) {
    formationsById = new Map(formations.map((formation) => [formation.id, formation]));
    $("formationList").replaceChildren(
        ...formations.map((f) =>
            h("div", { class: "edu-box reveal" },
                h("div", {},
                    h("span", { class: "when", text: periode(f.debut, f.fin) }),
                    h("h3", { text: f.diplome }),
                    h("p", { class: "org", text: [f.ecole, f.lieu].filter(Boolean).join(" · ") }),
                    f.description ? h("p", { class: "edu-intro", text: f.description }) : null,
                    h("div", { class: "edu-actions" },
                        h("button", {
                            class: "project-more",
                            type: "button",
                            "aria-haspopup": "dialog",
                            "data-formation-id": f.id,
                            text: t("button.detail"),
                        }),
                        competencePopupButton(f.competences)
                    )
                )
            )
        )
    );
    observeReveal($("formationList"));
}

function renderLocalizedPortfolio() {
    const competences = (portfolioData.competences ?? []).map(localizeRecord);
    competenceNoms = Object.fromEntries(competences.map((skill) => [skill.slug, skill.nom]));

    if (portfolioData.profile) {
        const p = localizeProfile(portfolioData.profile);
        safe(() => renderContacts(p.contacts ?? {}));
        safe(() => renderProfil(p));
        safe(() => renderExperiences(p.experiences ?? []));
        safe(() => renderSkills(competences));
        safe(() => renderSoftSkills(p.competences_transversales ?? [], competences));
        safe(() => renderLangues(p.langues ?? []));
        safe(() => renderFormations(p.formations ?? []));
        safe(() => renderInterets(p.centres_interet ?? []));
    }

    if (portfolioData.projets) {
        const projets = portfolioData.projets.map(localizeRecord);
        safe(() => renderProjets(projets));
    }
    updateSkillSearch();
}

// ── Chargement ───────────────────────────────────────────────────
async function init() {
    const [detailR, competencesR, projetsR] = await Promise.allSettled([
        getJson(`/personnes/${encodeURIComponent(SLUG)}`),
        getJson("/competences"),
        getJson("/projets"),
    ]);

    if (competencesR.status === "fulfilled") {
        portfolioData.competences = competencesR.value;
    } else {
        console.error("Compétences :", competencesR.reason);
    }

    if (detailR.status === "fulfilled") {
        const detail = detailR.value;
        portfolioData.profile = detail.profil;
        console.log("Profil reçu :", detail);
    } else {
        console.error("Profil :", detailR.reason);
        renderContacts({});
    }

    if (projetsR.status === "fulfilled") {
        portfolioData.projets = projetsR.value.filter((x) => x.personne_slugs.includes(SLUG));
    } else {
        console.error("Projets :", projetsR.reason);
    }

    renderLocalizedPortfolio();
    console.log("Chargement terminé.");
}

applyUiLanguage();
const navToggle = $("navToggle");
const navLinks = $("navLinks");
function setNavMenuOpen(open) {
    navToggle.setAttribute("aria-expanded", String(open));
    navLinks.classList.toggle("open", open);
}
navToggle.addEventListener("click", () => {
    setNavMenuOpen(navToggle.getAttribute("aria-expanded") !== "true");
});
navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
        setNavMenuOpen(false);
    });
});
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && navToggle.getAttribute("aria-expanded") === "true") {
        setNavMenuOpen(false);
        navToggle.focus();
    }
});
window.addEventListener("resize", () => {
    if (window.innerWidth > 640) setNavMenuOpen(false);
});
$("languageToggle").addEventListener("click", () => {
    setLanguage(currentLanguage === "fr" ? "en" : "fr");
});
$("skillSearch").addEventListener("input", updateSkillSearch);

document.querySelector("footer a[href='#top']")?.addEventListener("click", (e) => {
  e.preventDefault();
  window.scrollTo({ top: 0, behavior: "smooth" });
});


init();
