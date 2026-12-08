document.addEventListener("DOMContentLoaded", () => {
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    // --- Thème : un seul bouton qui alterne clair → sombre → système ------
    const mediaQuery = window.matchMedia("(prefers-color-scheme: dark)");
    const ORDER = ["light", "dark", "system"];
    const currentPref = () => localStorage.getItem("theme") || "system";
    function applyTheme(pref) {
        const isDark = pref === "dark" || (pref === "system" && mediaQuery.matches);
        document.documentElement.classList.toggle("dark", isDark);
        document.documentElement.dataset.themePref = pref;
    }
    const themeBtn = document.getElementById("theme-cycle");
    if (themeBtn) {
        themeBtn.addEventListener("click", () => {
            const next = ORDER[(ORDER.indexOf(currentPref()) + 1) % ORDER.length];
            if (next === "system") localStorage.removeItem("theme");
            else localStorage.setItem("theme", next);
            applyTheme(next);
        });
    }
    mediaQuery.addEventListener("change", () => { if (currentPref() === "system") applyTheme("system"); });
    applyTheme(currentPref());

    // --- Menu mobile -------------------------------------------------------
    const menuToggle = document.getElementById("menu-toggle");
    const mobilePanel = document.getElementById("mobile-panel");
    if (menuToggle && mobilePanel) {
        const setOpen = (open) => {
            mobilePanel.classList.toggle("hidden", !open);
            menuToggle.setAttribute("aria-expanded", String(open));
        };
        menuToggle.addEventListener("click", (e) => {
            e.stopPropagation();
            setOpen(mobilePanel.classList.contains("hidden"));
        });
        document.addEventListener("click", (e) => {
            if (!mobilePanel.classList.contains("hidden") && !mobilePanel.contains(e.target)) setOpen(false);
        });
        window.addEventListener("resize", () => { if (window.innerWidth >= 768) setOpen(false); });
    }

    // --- Nav qui se cache en descendant, réapparaît en remontant + progression
    const header = document.querySelector("header");
    const progress = document.getElementById("scroll-progress");
    let lastY = window.scrollY;
    const onScroll = () => {
        const y = window.scrollY;
        if (header) {
            const menuOpen = mobilePanel && !mobilePanel.classList.contains("hidden");
            header.classList.toggle("is-hidden", y > 200 && y > lastY && !menuOpen);
        }
        if (progress) {
            const max = document.documentElement.scrollHeight - window.innerHeight;
            progress.style.width = max > 0 ? `${(y / max) * 100}%` : "0%";
        }
        lastY = y;
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    const toTop = document.getElementById("to-top");
    if (toTop) toTop.addEventListener("click", (e) => { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); });

    // --- Révélation au scroll, en cascade ------------------------------------
    const revealEls = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window && !reduceMotion) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
        revealEls.forEach((el, i) => {
            el.style.transitionDelay = `${(i % 6) * 80}ms`;
            observer.observe(el);
            // Une fois révélé, on retire le délai pour que le survol reste vif.
            el.addEventListener("transitionend", () => { el.style.transitionDelay = ""; }, { once: true });
        });
    } else {
        revealEls.forEach((el) => el.classList.add("is-visible"));
    }

    // --- Compteurs animés ------------------------------------------------------
    const counters = document.querySelectorAll(".counter");
    const runCounter = (el) => {
        const target = parseInt(el.dataset.target, 10) || 0;
        if (reduceMotion) { el.textContent = target; return; }
        const start = performance.now();
        const duration = 1600;
        const tick = (now) => {
            const p = Math.min((now - start) / duration, 1);
            el.textContent = Math.round(target * (1 - Math.pow(1 - p, 4)));
            if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
    };
    if ("IntersectionObserver" in window) {
        const co = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) { runCounter(entry.target); co.unobserve(entry.target); }
            });
        }, { threshold: 0.6 });
        counters.forEach((c) => co.observe(c));
    } else {
        counters.forEach(runCounter);
    }

    // --- Machine à écrire du titre --------------------------------------------
    const tw = document.querySelector(".typewriter");
    if (tw && !reduceMotion) {
        const words = (tw.dataset.words || "").split("|").filter(Boolean);
        let wi = 0, ci = words[0].length, deleting = true;
        const step = () => {
            const word = words[wi];
            if (deleting) {
                ci--;
                if (ci <= 0) { deleting = false; wi = (wi + 1) % words.length; ci = 0; }
            } else {
                ci++;
            }
            tw.textContent = words[wi].slice(0, ci) || "​";
            let delay = deleting ? 40 : 85;
            if (!deleting && ci === words[wi].length) { deleting = true; delay = 2200; }
            setTimeout(step, delay);
        };
        setTimeout(step, 2600);
    }

    // --- Fenêtre de code qui se tape toute seule ------------------------------
    const codeEl = document.getElementById("code-typing");
    if (codeEl) {
        const lang = document.documentElement.lang;
        const html = [
            `<span class="c"># ${lang === "en" ? "Hi there! Let's build something." : "Salut ! Construisons quelque chose."}</span>`,
            `<span class="k">class</span> <span class="f">Developer</span>:`,
            `    name = <span class="s">"Victorin Allagbe"</span>`,
            `    based_in = <span class="s">"Cotonou, Bénin"</span>`,
            `    stack = [<span class="s">"Python"</span>, <span class="s">"Flask"</span>,`,
            `             <span class="s">"Next.js"</span>, <span class="s">"Supabase"</span>]`,
            `    focus = {<span class="s">"web"</span>, <span class="s">"data"</span>, <span class="s">"ia"</span>}`,
            ``,
            `    <span class="k">def</span> <span class="f">build</span>(self, idea):`,
            `        app = design(idea) | code | ship`,
            `        <span class="k">return</span> app.with_impact(<span class="n">100</span>)`,
        ].join("\n");
        if (reduceMotion) {
            codeEl.innerHTML = html;
        } else {
            // On tape caractère par caractère sans casser les balises HTML.
            let i = 0;
            const type = () => {
                if (i >= html.length) return;
                if (html[i] === "<") i = html.indexOf(">", i) + 1;
                else if (html[i] === "&") i = html.indexOf(";", i) + 1;
                else i++;
                codeEl.innerHTML = html.slice(0, i);
                setTimeout(type, html[i - 1] === "\n" ? 140 : 18 + Math.random() * 30);
            };
            setTimeout(type, 700);
        }
    }

    // --- Constellation interactive en fond du hero ----------------------------
    const canvas = document.getElementById("constellation");
    if (canvas && !reduceMotion) {
        const ctx = canvas.getContext("2d");
        const hero = canvas.parentElement;
        let w, h, points = [], mouse = { x: -9999, y: -9999 }, running = true;
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const resize = () => {
            w = hero.clientWidth; h = hero.clientHeight;
            canvas.width = w * dpr; canvas.height = h * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            const count = Math.min(90, Math.floor((w * h) / 16000));
            points = Array.from({ length: count }, () => ({
                x: Math.random() * w, y: Math.random() * h,
                vx: (Math.random() - 0.5) * 0.35, vy: (Math.random() - 0.5) * 0.35,
            }));
        };
        resize();
        window.addEventListener("resize", resize);
        hero.addEventListener("mousemove", (e) => {
            const r = hero.getBoundingClientRect();
            mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top;
        });
        hero.addEventListener("mouseleave", () => { mouse.x = mouse.y = -9999; });
        new IntersectionObserver(([e]) => { running = e.isIntersecting; if (running) requestAnimationFrame(draw); }).observe(hero);

        function draw() {
            if (!running) return;
            const dark = document.documentElement.classList.contains("dark");
            const rgb = dark ? "167,155,255" : "91,63,240";
            ctx.clearRect(0, 0, w, h);
            for (const p of points) {
                p.x += p.vx; p.y += p.vy;
                if (p.x < 0 || p.x > w) p.vx *= -1;
                if (p.y < 0 || p.y > h) p.vy *= -1;
                // Les points fuient doucement le curseur.
                const dx = p.x - mouse.x, dy = p.y - mouse.y, d = Math.hypot(dx, dy);
                if (d < 120) { p.x += (dx / d) * 1.2; p.y += (dy / d) * 1.2; }
            }
            for (let i = 0; i < points.length; i++) {
                const a = points[i];
                for (let j = i + 1; j < points.length; j++) {
                    const b = points[j], d = Math.hypot(a.x - b.x, a.y - b.y);
                    if (d < 130) {
                        ctx.strokeStyle = `rgba(${rgb},${(1 - d / 130) * 0.25})`;
                        ctx.lineWidth = 1;
                        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
                    }
                }
                const dm = Math.hypot(a.x - mouse.x, a.y - mouse.y);
                if (dm < 180) {
                    ctx.strokeStyle = `rgba(${rgb},${(1 - dm / 180) * 0.5})`;
                    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
                }
                ctx.fillStyle = `rgba(${rgb},0.55)`;
                ctx.beginPath(); ctx.arc(a.x, a.y, 1.6, 0, Math.PI * 2); ctx.fill();
            }
            requestAnimationFrame(draw);
        }
        requestAnimationFrame(draw);
    }

    // --- Effets souris (desktop uniquement) ------------------------------------
    if (finePointer && !reduceMotion) {
        // Halo global qui suit le curseur
        const glow = document.getElementById("cursor-glow");
        if (glow) {
            let gx = 0, gy = 0, tx = 0, ty = 0;
            document.addEventListener("mousemove", (e) => { tx = e.clientX; ty = e.clientY; document.body.classList.add("has-cursor"); });
            document.addEventListener("mouseleave", () => document.body.classList.remove("has-cursor"));
            const follow = () => {
                gx += (tx - gx) * 0.12; gy += (ty - gy) * 0.12;
                glow.style.transform = `translate(${gx}px, ${gy}px)`;
                requestAnimationFrame(follow);
            };
            follow();
        }

        // Halo lumineux des cartes
        document.querySelectorAll(".spotlight").forEach((el) => {
            el.addEventListener("mousemove", (e) => {
                const r = el.getBoundingClientRect();
                el.style.setProperty("--x", `${e.clientX - r.left}px`);
                el.style.setProperty("--y", `${e.clientY - r.top}px`);
            });
        });

        // Boutons magnétiques
        document.querySelectorAll(".magnetic").forEach((el) => {
            el.addEventListener("mousemove", (e) => {
                const r = el.getBoundingClientRect();
                const x = e.clientX - r.left - r.width / 2;
                const y = e.clientY - r.top - r.height / 2;
                el.style.transform = `translate(${x * 0.25}px, ${y * 0.35}px)`;
            });
            el.addEventListener("mouseleave", () => { el.style.transform = ""; });
        });

        // Bascule 3D de la fenêtre de code
        document.querySelectorAll(".tilt").forEach((el) => {
            const max = parseFloat(el.dataset.tiltMax) || 6;
            const zone = el.parentElement;
            zone.addEventListener("mousemove", (e) => {
                const r = zone.getBoundingClientRect();
                const px = (e.clientX - r.left) / r.width - 0.5;
                const py = (e.clientY - r.top) / r.height - 0.5;
                el.style.transform = `perspective(900px) rotateX(${-py * max}deg) rotateY(${px * max}deg)`;
            });
            zone.addEventListener("mouseleave", () => { el.style.transform = ""; });
        });
    }

    // --- Parallaxe de la couverture (page projet) + ligne de la méthode -------
    const parallax = document.querySelector(".parallax-cover");
    const processLine = document.querySelector(".process-line");
    if (!reduceMotion && (parallax || processLine)) {
        const onParallax = () => {
            if (parallax) {
                const r = parallax.getBoundingClientRect();
                parallax.style.setProperty("--parallax", `${(r.top + r.height / 2 - window.innerHeight / 2) * -0.08}px`);
            }
            if (processLine) {
                const r = processLine.getBoundingClientRect();
                const p = Math.min(Math.max((window.innerHeight * 0.85 - r.top) / (window.innerHeight * 0.5), 0), 1);
                processLine.style.setProperty("--progress", p);
            }
        };
        onParallax();
        window.addEventListener("scroll", onParallax, { passive: true });
    } else if (processLine) {
        processLine.style.setProperty("--progress", 1);
    }

    // --- Filtres de la page Projets --------------------------------------------
    const filters = document.getElementById("filters");
    if (filters) {
        const cards = document.querySelectorAll("#projects-grid .project-card");
        const empty = document.getElementById("projects-empty");
        filters.addEventListener("click", (e) => {
            const btn = e.target.closest(".filter-chip");
            if (!btn) return;
            filters.querySelectorAll(".filter-chip").forEach((b) => b.classList.toggle("is-active", b === btn));
            const f = btn.dataset.filter;
            let shown = 0;
            cards.forEach((card) => {
                const stack = card.dataset.stack.split(",").map((s) => s.trim());
                const match = !f || stack.includes(f);
                card.classList.toggle("is-filtered-out", !match);
                card.classList.remove("pop-in");
                if (match) {
                    void card.offsetWidth; // relance l'animation
                    card.classList.add("pop-in", "is-visible");
                    shown++;
                }
            });
            if (empty) empty.classList.toggle("hidden", shown > 0);
        });
    }
});
