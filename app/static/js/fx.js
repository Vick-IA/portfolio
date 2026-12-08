/* =====================================================================
   Couche d'animation avancée : GSAP (ScrollTrigger, SplitText) + Lenis.
   Tout est optionnel : si les librairies manquent ou si le visiteur a
   demandé moins d'animations, le site reste entièrement fonctionnel.
   ===================================================================== */
(() => {
    const html = document.documentElement;
    const finishLoading = () => html.classList.remove("fx-loading");
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    if (reduce || !window.gsap || !window.ScrollTrigger) { finishLoading(); return; }
    gsap.registerPlugin(ScrollTrigger);
    if (window.SplitText) gsap.registerPlugin(SplitText);
    html.classList.add("fx-on");

    // ------------------------------------------------ Défilement fluide (Lenis)
    let lenis = null;
    if (window.Lenis) {
        lenis = new Lenis({ lerp: 0.085, smoothWheel: true, wheelMultiplier: 1 });
        window.lenis = lenis;
        lenis.on("scroll", ScrollTrigger.update);
        gsap.ticker.add((time) => lenis.raf(time * 1000));
        gsap.ticker.lagSmoothing(0);
    }
    const scrollToY = (target, opts = {}) => {
        if (lenis) lenis.scrollTo(target, { duration: 1.4, ...opts });
        else if (typeof target === "number") window.scrollTo({ top: target, behavior: "smooth" });
        else target.scrollIntoView({ behavior: "smooth" });
    };
    document.querySelectorAll('a[href^="#"]').forEach((a) => {
        a.addEventListener("click", (e) => {
            const id = a.getAttribute("href");
            if (id.length < 2) return;
            const el = document.querySelector(id);
            if (!el) return;
            e.preventDefault();
            scrollToY(el, { offset: -90 });
        });
    });

    // ----------------------------------------------- Préloader & rideau d'entrée
    const pre = document.getElementById("preloader");
    const curtain = gsap.utils.toArray("#curtain span");
    const fromTransition = sessionStorage.getItem("fx-transition") === "1";
    const firstVisit = !sessionStorage.getItem("fx-intro");
    sessionStorage.removeItem("fx-transition");
    sessionStorage.setItem("fx-intro", "1");

    let onIntroDone = [];
    const whenIntroDone = (fn) => onIntroDone.push(fn);
    const introFinished = () => { if (!onIntroDone) return; const fns = onIntroDone; onIntroDone = null; fns.forEach((fn) => fn()); };

    if (fromTransition) {
        finishLoading();
        gsap.set(curtain, { scaleY: 1, transformOrigin: "top" });
        gsap.to(curtain, {
            scaleY: 0, duration: 0.8, ease: "power4.inOut", stagger: 0.07, delay: 0.05,
            onComplete: introFinished,
        });
        gsap.delayedCall(0.35, introFinished);
    } else if (pre) {
        pre.classList.add("is-running");
        const count = document.getElementById("pl-count");
        const counter = { v: 0 };
        const total = firstVisit ? 1.7 : 0.9;
        gsap.set(".pl-name span", { y: 0, yPercent: 110 });
        const tl = gsap.timeline({
            defaults: { ease: "expo.out" },
            onComplete: () => { pre.classList.remove("is-running"); },
        });
        tl.to(".pl-name span", { yPercent: 0, duration: 0.9, stagger: 0.035 }, 0)
          .to(".pl-bar span", { scaleX: 1, duration: total, ease: "power2.inOut" }, 0.1)
          .to(counter, {
              v: 100, duration: total, ease: "power2.inOut",
              onUpdate: () => { if (count) count.textContent = Math.round(counter.v); },
          }, 0.1)
          .to(".pl-name span", { yPercent: -230, duration: 0.7, stagger: 0.02, ease: "power3.in" }, total + 0.1)
          .to(".pl-bar, .pl-meta", { opacity: 0, duration: 0.3 }, total + 0.1)
          .add(() => { finishLoading(); introFinished(); }, total + 0.55)
          .to(".pl-top", { yPercent: -100, duration: 1.1, ease: "expo.inOut" }, total + 0.45)
          .to(".pl-bottom", { yPercent: 100, duration: 1.1, ease: "expo.inOut" }, total + 0.45);
    } else {
        finishLoading();
        introFinished();
    }

    // ------------------------------------------- Transition de sortie (rideau)
    document.addEventListener("click", (e) => {
        const a = e.target.closest("a[href]");
        if (!a || e.defaultPrevented || e.button !== 0) return;
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        if (a.target && a.target !== "_self") return;
        if (a.hasAttribute("download")) return;
        const url = new URL(a.href, location.href);
        if (url.origin !== location.origin) return;
        if (url.pathname.startsWith("/admin")) return;
        if (url.pathname === location.pathname && url.hash) return;
        e.preventDefault();
        sessionStorage.setItem("fx-transition", "1");
        gsap.set(curtain, { transformOrigin: "bottom" });
        gsap.to(curtain, {
            scaleY: 1, duration: 0.6, ease: "power4.inOut", stagger: 0.07,
            onComplete: () => { location.href = url.href; },
        });
    });
    window.addEventListener("pageshow", (e) => {
        if (e.persisted) { gsap.set(curtain, { scaleY: 0 }); finishLoading(); }
    });

    // ------------------------------------------------- Bouton retour en haut
    const ring = document.getElementById("progress-ring");
    const ringFg = ring && ring.querySelector(".ring-fg");
    if (ring) {
        ring.addEventListener("click", () => scrollToY(0, { duration: 1.8 }));
        ScrollTrigger.create({
            start: 0, end: "max",
            onUpdate: (self) => {
                ringFg.style.strokeDashoffset = 132 * (1 - self.progress);
                ring.classList.toggle("is-shown", self.scroll() > 600);
            },
        });
    }
    const toTop = document.getElementById("to-top");
    if (toTop) toTop.addEventListener("click", (e) => { e.preventDefault(); e.stopImmediatePropagation(); scrollToY(0, { duration: 1.8 }); }, true);

    /*
     * Curseur « morphing » :
     *  - au repos, un petit disque lumineux suivi d'une traîne de comète ;
     *  - sur un lien ou un bouton, il se transforme en cadre arrondi qui épouse
     *    exactement l'élément (légèrement attiré vers la souris) : la cible est
     *    encadrée, jamais masquée, même quand elle est petite ;
     *  - sur une zone à libellé (photo, carte), il devient un grand disque avec
     *    un mot (« Voir », « Admirer »…) ;
     *  - au clic, une gerbe d'étincelles.
     *
     * Couleurs : variables CSS --k1, --k2, --k3 posées sur l'élément racine.
     * Renvoie une fonction de nettoyage.
     */

    const LIENS = "a, button, summary, label, select, [role='button'], [role='tab'], [data-aimant]";
    const TRAINE = 7;
    const BASE = 12; // diamètre du disque au repos (px)
    function mountMorph(root, { labelSelector, labelOf, htmlClass }) {
        const html = document.documentElement;
        html.classList.add(htmlClass);
        root.classList.add("m-curseur");
        root.innerHTML =
            Array.from({ length: TRAINE }, () => '<span class="m-trace"></span>').join("") +
                '<div class="m-forme"><span class="m-label"></span></div>';
        const forme = root.querySelector(".m-forme");
        const label = root.querySelector(".m-label");
        const traces = Array.from(root.querySelectorAll(".m-trace"));
        gsap.set(forme, { xPercent: -50, yPercent: -50, x: -100, y: -100, width: BASE, height: BASE, borderRadius: BASE });
        traces.forEach((t, i) => gsap.set(t, { xPercent: -50, yPercent: -50, x: -100, y: -100, scale: 1 - i / TRAINE, opacity: 0.55 * (1 - i / TRAINE) }));
        const fx = gsap.quickTo(forme, "x", { duration: 0.18, ease: "power3" });
        const fy = gsap.quickTo(forme, "y", { duration: 0.18, ease: "power3" });
        const setTx = traces.map((t) => gsap.quickSetter(t, "x", "px"));
        const setTy = traces.map((t) => gsap.quickSetter(t, "y", "px"));
        const souris = { x: -100, y: -100 };
        const pts = traces.map(() => ({ x: -100, y: -100 }));
        let mode = "libre";
        let cible = null;
        let enfonce = false;
        const taille = (w, h, r, d = 0.45) => gsap.to(forme, { width: w, height: h, borderRadius: r, duration: d, ease: "expo.out", overwrite: "auto" });
        // Le cadre suit l'élément survolé (même s'il bouge pendant le défilement)
        const coller = () => {
            if (!cible)
                return;
            const r = cible.getBoundingClientRect();
            const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
            fx(cx + (souris.x - cx) * 0.12);
            fy(cy + (souris.y - cy) * 0.12);
        };
        const tick = () => {
            // Traîne de comète : chaque point rattrape le précédent
            let px = souris.x, py = souris.y;
            pts.forEach((p, i) => {
                p.x += (px - p.x) * 0.42;
                p.y += (py - p.y) * 0.42;
                setTx[i](p.x);
                setTy[i](p.y);
                px = p.x;
                py = p.y;
            });
            if (mode === "colle")
                coller();
        };
        gsap.ticker.add(tick);
        const passer = (m, el) => {
            if (m === mode && el === cible)
                return;
            mode = m;
            cible = el;
            root.dataset.mode = m;
            if (m === "colle" && el) {
                const r = el.getBoundingClientRect();
                const rayon = parseFloat(getComputedStyle(el).borderTopLeftRadius) || 8;
                const h = r.height + 12;
                taille(r.width + 16, h, Math.min(rayon + 6, h / 2), 0.5);
                coller();
            }
            else if (m === "vue") {
                taille(88, 88, 88);
                fx(souris.x);
                fy(souris.y);
            }
            else if (m === "grand") {
                taille(44, 44, 44);
                fx(souris.x);
                fy(souris.y);
            }
            else if (m === "texte") {
                taille(3, 26, 2, 0.3);
                fx(souris.x);
                fy(souris.y);
            }
            else {
                taille(BASE, BASE, BASE);
                fx(souris.x);
                fy(souris.y);
            }
        };
        const move = (e) => {
            souris.x = e.clientX;
            souris.y = e.clientY;
            if (mode !== "colle") {
                fx(e.clientX);
                fy(e.clientY);
            }
            root.style.opacity = "1";
        };
        const over = (e) => {
            const t = e.target;
            const zone = t.closest(labelSelector);
            if (zone) {
                label.textContent = labelOf(zone);
                passer("vue", zone);
                return;
            }
            if (t.closest("input, textarea, [contenteditable]")) {
                passer("texte", null);
                return;
            }
            const lien = t.closest(LIENS);
            if (lien) {
                const r = lien.getBoundingClientRect();
                // Grandes zones cliquables (cartes entières) : simple disque agrandi
                if (r.width > 360 || r.height > 140) {
                    passer("grand", lien);
                    return;
                }
                passer("colle", lien);
                return;
            }
            passer("libre", null);
        };
        const leave = () => { root.style.opacity = "0"; };
        const down = (e) => {
            enfonce = true;
            gsap.to(forme, { scale: 0.86, duration: 0.2, ease: "power2.out" });
            // Gerbe d'étincelles
            for (let i = 0; i < 8; i++) {
                const s = document.createElement("span");
                s.className = "m-etincelle";
                root.appendChild(s);
                const a = (i / 8) * Math.PI * 2 + Math.random() * 0.4;
                const d = 26 + Math.random() * 22;
                gsap.set(s, { x: e.clientX, y: e.clientY, xPercent: -50, yPercent: -50, rotation: (a * 180) / Math.PI });
                gsap.to(s, {
                    x: e.clientX + Math.cos(a) * d, y: e.clientY + Math.sin(a) * d,
                    scaleX: 0.2, opacity: 0, duration: 0.65, ease: "expo.out", onComplete: () => s.remove(),
                });
            }
        };
        const up = () => { if (enfonce)
            gsap.to(forme, { scale: 1, duration: 0.5, ease: "elastic.out(1, 0.5)" }); enfonce = false; };
        window.addEventListener("mousemove", move, { passive: true });
        document.addEventListener("mouseover", over);
        document.addEventListener("mouseleave", leave);
        window.addEventListener("mousedown", down);
        window.addEventListener("mouseup", up);
        return () => {
            gsap.ticker.remove(tick);
            window.removeEventListener("mousemove", move);
            document.removeEventListener("mouseover", over);
            document.removeEventListener("mouseleave", leave);
            window.removeEventListener("mousedown", down);
            window.removeEventListener("mouseup", up);
            html.classList.remove(htmlClass);
            root.classList.remove("m-curseur");
            delete root.dataset.mode;
            root.innerHTML = "";
        };
    }

    function mountCursor(root) {
        const viewText = (root.querySelector(".cursor-label") || {}).textContent || "Voir";
        mountMorph(root, { labelSelector: '[data-cursor="view"]', labelOf: (el) => el.dataset.cursorLabel || viewText, htmlClass: "fx-cursor" });
    }

    // ------------------------------------------------------ Curseur sur mesure
    if (fine) {
        const cursor = document.getElementById("cursor");
        if (cursor) mountCursor(cursor);

        // Profondeur au mouvement de la souris
        const depthEls = gsap.utils.toArray("[data-depth]");
        if (depthEls.length) {
            const movers = depthEls.map((el) => ({
                d: parseFloat(el.dataset.depth) || 0.03,
                x: gsap.quickTo(el, "x", { duration: 1.2, ease: "power3" }),
                y: gsap.quickTo(el, "y", { duration: 1.2, ease: "power3" }),
            }));
            window.addEventListener("mousemove", (e) => {
                const cx = e.clientX - window.innerWidth / 2, cy = e.clientY - window.innerHeight / 2;
                movers.forEach((m) => { m.x(cx * m.d); m.y(cy * m.d); });
            });
        }

        // Cartes 3D avec reflet
        document.querySelectorAll("[data-tilt-glare]").forEach((el) => {
            const glare = document.createElement("span");
            glare.className = "glare";
            el.appendChild(glare);
            el.addEventListener("mouseenter", () => { el.style.transition = "opacity 0.3s ease"; });
            el.addEventListener("mousemove", (e) => {
                const r = el.getBoundingClientRect();
                const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
                el.style.setProperty("--gx", `${px * 100}%`);
                el.style.setProperty("--gy", `${py * 100}%`);
                gsap.to(el, { rotationY: (px - 0.5) * 14, rotationX: (0.5 - py) * 14, y: -8, transformPerspective: 900, duration: 0.5, ease: "power3" });
            });
            el.addEventListener("mouseleave", () => gsap.to(el, { rotationX: 0, rotationY: 0, y: 0, duration: 0.9, ease: "elastic.out(1, 0.5)" }));
        });

        // Remplissage circulaire des boutons depuis la souris
        document.querySelectorAll(".btn-primary").forEach((b) => {
            b.addEventListener("mouseenter", (e) => {
                const r = b.getBoundingClientRect();
                b.style.setProperty("--bx", `${e.clientX - r.left}px`);
                b.style.setProperty("--by", `${e.clientY - r.top}px`);
            });
        });

        // Lettres brouillées au survol du menu
        const glyphs = "ABCDEFGHIJKLMNOPQRSTUVWXYZ#%&*+=<>/";
        document.querySelectorAll(".nav-pill, .link-underline").forEach((el) => {
            const original = el.textContent;
            let frame = null;
            el.addEventListener("mouseenter", () => {
                let i = 0;
                cancelAnimationFrame(frame);
                const run = () => {
                    el.textContent = original.split("").map((c, k) =>
                        k < i / 2 || c === " " ? c : glyphs[Math.floor(Math.random() * glyphs.length)]
                    ).join("");
                    i++;
                    if (i / 2 < original.length) frame = requestAnimationFrame(run);
                    else el.textContent = original;
                };
                run();
            });
        });
    }

    // --------------------------------------- Tout ce qui dépend des polices
    const ready = document.fonts && document.fonts.ready ? Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 1500))]) : Promise.resolve();
    ready.then(() => {
        const hasSplit = !!window.SplitText;

        // Titre du hero : lettres en 3D, puis lettres qui sautent au survol
        const heroTitle = document.getElementById("hero-title");
        if (heroTitle) {
            const parts = heroTitle.querySelectorAll(".split-chars");
            const chars = hasSplit ? parts.length && SplitText.create(parts, { type: "chars,words", charsClass: "char" }).chars : [];
            gsap.set(heroTitle, { visibility: "visible" });
            if (chars && chars.length) {
                gsap.set(chars, { yPercent: 120, rotationX: -90, opacity: 0, transformOrigin: "50% 100%" });
                whenOrNow(() => {
                    gsap.to(chars, {
                        yPercent: 0, rotationX: 0, opacity: 1, duration: 1.2, ease: "expo.out", stagger: 0.028,
                        // Une fois en place, on retire toute transformation : texte net.
                        onComplete: () => gsap.set(chars, { clearProps: "transform,opacity,transformOrigin" }),
                    });
                    gsap.from(".typewriter, #hero-title .caret", { opacity: 0, y: 30, duration: 1, delay: 0.35, ease: "expo.out", clearProps: "transform,opacity" });
                });
                if (fine) chars.forEach((c) => c.addEventListener("mouseenter", () => {
                    gsap.fromTo(c, { y: 0 }, { y: -16, rotation: gsap.utils.random(-10, 10), duration: 0.22, yoyo: true, repeat: 1, ease: "power2.out", onComplete: () => gsap.set(c, { clearProps: "transform" }) });
                }));
            }

            // Le hero s'éloigne en profondeur pendant qu'on descend
            // Pas de scale ni de décalage au repos : le texte reste net (pixels entiers).
            // Seulement l'opacité au défilement : aucune transformation sur le texte.
            gsap.fromTo(".hero-content > div:first-child", { opacity: 1 }, {
                opacity: 0.15, ease: "none", immediateRender: false,
                scrollTrigger: {
                    // Ancré sur le défilement réel : opacité 1 garantie tout en haut.
                    trigger: ".hero", start: 0, end: () => document.querySelector(".hero").offsetHeight,
                    scrub: true, invalidateOnRefresh: true,
                    onLeaveBack: () => gsap.set(".hero-content > div:first-child", { clearProps: "opacity" }),
                },
            });
        }

        // Titres : lignes qui sortent d'un masque
        document.querySelectorAll("[data-split]").forEach((el) => {
            gsap.set(el, { visibility: "visible" });
            if (!hasSplit) return;
            const split = SplitText.create(el, { type: "lines", mask: "lines", linesClass: "split-line" });
            const inHead = !!el.closest(".page-head");
            const anim = () => gsap.from(split.lines, {
                yPercent: 115, rotation: 2, duration: 1.2, ease: "expo.out", stagger: 0.1,
                scrollTrigger: inHead ? undefined : { trigger: el, start: "top 88%", once: true },
            });
            if (inHead) whenOrNow(anim); else anim();
        });

        // Manifeste : les mots s'allument au fil du défilement
        document.querySelectorAll(".manifesto").forEach((el) => {
            if (!hasSplit) { gsap.set(el, { opacity: 1 }); return; }
            const split = SplitText.create(el, { type: "words", wordsClass: "word" });
            const hl = /^(produits?|products?|interfaces?|code|donnée|data|détail|detail|idées|ideas)/i;
            split.words.forEach((w) => { if (hl.test(w.textContent.replace(/[^\p{L}]/gu, ""))) w.classList.add("hl"); });
            gsap.to(split.words, {
                opacity: 1, ease: "none", stagger: 0.1,
                scrollTrigger: { trigger: el, start: "top 80%", end: "bottom 40%", scrub: 0.6 },
            });
        });

        // Bandeau géant : deux rangées en sens contraire
        document.querySelectorAll(".giant-band").forEach((band) => {
            const [a, b] = band.querySelectorAll(".giant-band-row");
            const st = { trigger: band, start: "top bottom", end: "bottom top", scrub: 1 };
            gsap.fromTo(a, { xPercent: 0 }, { xPercent: -30, ease: "none", scrollTrigger: st });
            gsap.fromTo(b, { xPercent: -30 }, { xPercent: 0, ease: "none", scrollTrigger: { ...st } });
        });

        // Bandeaux techno : vitesse, sens et inclinaison suivent le défilement
        document.querySelectorAll(".velocity-marquee").forEach((wrap) => {
            const rows = gsap.utils.toArray(wrap.querySelectorAll(".marquee"));
            const tweens = rows.map((row) => {
                const rev = row.classList.contains("reverse");
                const t = gsap.fromTo(row, { xPercent: rev ? -50 : 0 }, { xPercent: rev ? 0 : -50, duration: rev ? 46 : 40, ease: "none", repeat: -1 });
                t.totalTime(t.duration() * 50); // permet de jouer à l'envers sans s'arrêter
                return t;
            });
            const skew = gsap.quickTo(rows, "skewX", { duration: 0.4, ease: "power3" });
            let dir = 1, idle;
            ScrollTrigger.create({
                trigger: wrap, start: "top bottom", end: "bottom top",
                onUpdate: (self) => {
                    const v = self.getVelocity();
                    dir = self.direction;
                    const boost = 1 + Math.min(Math.abs(v) / 250, 8);
                    tweens.forEach((t) => gsap.to(t, { timeScale: dir * boost, duration: 0.2, overwrite: true }));
                    skew(gsap.utils.clamp(-12, 12, v / -120));
                    clearTimeout(idle);
                    idle = setTimeout(() => {
                        tweens.forEach((t) => gsap.to(t, { timeScale: dir, duration: 1.2, overwrite: true }));
                        skew(0);
                    }, 120);
                },
            });
        });

        // Galerie horizontale épinglée (grand écran) / glissée (mobile)
        const gallery = document.querySelector(".h-gallery");
        if (gallery) {
            const track = gallery.querySelector(".h-gallery-track");
            const bar = gallery.querySelector(".h-gallery-progress span");
            const mm = gsap.matchMedia();
            mm.add("(min-width: 1024px)", () => {
                gallery.classList.add("is-pinned");
                const distance = () => Math.max(0, track.scrollWidth - window.innerWidth);
                const tween = gsap.to(track, {
                    x: () => -distance(), ease: "none",
                    scrollTrigger: {
                        trigger: gallery, pin: true, start: "top top", end: () => `+=${distance()}`,
                        scrub: 1, invalidateOnRefresh: true,
                        onUpdate: (self) => bar && gsap.set(bar, { scaleX: self.progress }),
                    },
                });
                track.querySelectorAll(".h-card").forEach((card) => {
                    const mark = card.querySelector(".cover-mark");
                    if (mark) gsap.fromTo(mark, { xPercent: -25 }, {
                        xPercent: 25, ease: "none",
                        scrollTrigger: { trigger: card, containerAnimation: tween, start: "left right", end: "right left", scrub: true },
                    });
                    gsap.from(card, {
                        y: 80, rotation: 4, opacity: 0, duration: 1, ease: "expo.out",
                        scrollTrigger: { trigger: card, containerAnimation: tween, start: "left 95%", toggleActions: "play none none reverse" },
                    });
                });
                return () => { gallery.classList.remove("is-pinned"); gsap.set(track, { clearProps: "x" }); };
            });
            mm.add("(max-width: 1023px)", () => {
                const onScroll = () => {
                    const max = track.scrollWidth - track.clientWidth;
                    if (bar) gsap.set(bar, { scaleX: max > 0 ? track.scrollLeft / max : 0 });
                };
                track.addEventListener("scroll", onScroll, { passive: true });
                return () => track.removeEventListener("scroll", onScroll);
            });
        }

        // Couverture de la page projet : ouverture en iris
        const cover = document.querySelector(".parallax-cover");
        if (cover) {
            gsap.set(cover, { clipPath: "inset(18% 12% 18% 12% round 2rem)" });
            whenOrNow(() => gsap.to(cover, { clipPath: "inset(0% 0% 0% 0% round 2rem)", duration: 1.6, ease: "expo.inOut", delay: 0.2 }));
        }

        // Nom géant du footer : lettres qui montent
        const giant = document.querySelector(".giant-name");
        if (giant) {
            gsap.from(giant.children, {
                yPercent: 100, ease: "power3.out", stagger: 0.06,
                scrollTrigger: { trigger: giant, start: "top bottom", end: "bottom bottom", scrub: 1 },
            });
        }

        // Cartes de la méthode : arrivée en éventail
        const steps = gsap.utils.toArray(".process > .reveal");
        if (steps.length) {
            steps.forEach((s) => s.classList.remove("reveal"));
            gsap.from(steps, {
                y: 120, rotation: (i) => (i - 1.5) * 6, opacity: 0, duration: 1.2, ease: "expo.out", stagger: 0.12,
                scrollTrigger: { trigger: ".process", start: "top 85%", once: true },
            });
        }

        ScrollTrigger.refresh();
    });

    // Exécute après l'intro si elle n'est pas finie, sinon tout de suite.
    function whenOrNow(fn) {
        if (onIntroDone) whenIntroDone(fn); else fn();
    }
})();
