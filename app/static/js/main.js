document.addEventListener("DOMContentLoaded", () => {
    // --- Thème clair / sombre / système ---------------------------------
    const mediaQuery = window.matchMedia("(prefers-color-scheme: dark)");

    function currentPref() {
        return localStorage.getItem("theme") || "system";
    }

    function applyTheme(pref) {
        const isDark = pref === "dark" || (pref === "system" && mediaQuery.matches);
        document.documentElement.classList.toggle("dark", isDark);
        document.querySelectorAll(".theme-btn").forEach((btn) => {
            btn.classList.toggle("is-active", btn.dataset.themeChoice === pref);
        });
    }

    document.querySelectorAll(".theme-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
            const choice = btn.dataset.themeChoice;
            if (choice === "system") {
                localStorage.removeItem("theme");
            } else {
                localStorage.setItem("theme", choice);
            }
            applyTheme(choice);
        });
    });

    mediaQuery.addEventListener("change", () => {
        if (currentPref() === "system") applyTheme("system");
    });

    applyTheme(currentPref());

    // --- Menu mobile ------------------------------------------------------
    const menuToggle = document.getElementById("menu-toggle");
    const mobilePanel = document.getElementById("mobile-panel");
    const iconOpen = document.getElementById("menu-icon-open");
    const iconClose = document.getElementById("menu-icon-close");

    if (menuToggle && mobilePanel) {
        const closeMenu = () => {
            mobilePanel.classList.add("hidden");
            iconOpen.classList.remove("hidden");
            iconClose.classList.add("hidden");
            menuToggle.setAttribute("aria-expanded", "false");
        };
        const toggleMenu = () => {
            const willOpen = mobilePanel.classList.contains("hidden");
            mobilePanel.classList.toggle("hidden", !willOpen);
            iconOpen.classList.toggle("hidden", willOpen);
            iconClose.classList.toggle("hidden", !willOpen);
            menuToggle.setAttribute("aria-expanded", String(willOpen));
        };

        menuToggle.addEventListener("click", (e) => {
            e.stopPropagation();
            toggleMenu();
        });
        mobilePanel.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
        document.addEventListener("click", (e) => {
            if (!mobilePanel.classList.contains("hidden") && !mobilePanel.contains(e.target)) closeMenu();
        });
        window.addEventListener("resize", () => {
            if (window.innerWidth >= 640) closeMenu();
        });
    }

    // --- Ombre de la nav au scroll ----------------------------------------
    const header = document.querySelector("header");
    if (header) {
        const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
        onScroll();
        window.addEventListener("scroll", onScroll, { passive: true });
    }

    // --- Barre de progression de lecture -----------------------------------
    const progress = document.getElementById("scroll-progress");
    if (progress) {
        const updateProgress = () => {
            const doc = document.documentElement;
            const max = doc.scrollHeight - doc.clientHeight;
            progress.style.width = max > 0 ? `${(doc.scrollTop / max) * 100}%` : "0%";
        };
        updateProgress();
        window.addEventListener("scroll", updateProgress, { passive: true });
    }

    // --- Révélation progressive au scroll, avec léger effet de cascade -----
    const revealEls = document.querySelectorAll(".reveal");
    if (revealEls.length && "IntersectionObserver" in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.15, rootMargin: "0px 0px -60px 0px" });

        revealEls.forEach((el, i) => {
            el.style.transitionDelay = `${(i % 6) * 90}ms`;
            observer.observe(el);
        });
    } else {
        revealEls.forEach((el) => el.classList.add("is-visible"));
    }

    // --- Légère bascule 3D au survol des cartes (souris fine uniquement) ---
    if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
        document.querySelectorAll(".tilt-card").forEach((card) => {
            card.addEventListener("mousemove", (e) => {
                const rect = card.getBoundingClientRect();
                const px = (e.clientX - rect.left) / rect.width - 0.5;
                const py = (e.clientY - rect.top) / rect.height - 0.5;
                card.style.transform = `perspective(700px) rotateX(${-py * 6}deg) rotateY(${px * 6}deg) translateY(-4px)`;
            });
            card.addEventListener("mouseleave", () => {
                card.style.transform = "";
            });
        });
    }

    // --- Halo qui suit le curseur dans le hero -----------------------------
    const hero = document.querySelector(".hero-interactive");
    if (hero) {
        hero.addEventListener("mousemove", (e) => {
            const rect = hero.getBoundingClientRect();
            hero.style.setProperty("--mx", `${e.clientX - rect.left}px`);
            hero.style.setProperty("--my", `${e.clientY - rect.top}px`);
        });
    }
});
