/* RENANT N. MATILLANO — Editorial Personal Portfolio (Vanilla JavaScript) */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- 1. Hero Entrance Reveal ---------- */
  const heroImg = $("#portraitFrame img");
  const markReady = () => root.classList.add("ready");
  const decoded =
    heroImg && heroImg.decode ? heroImg.decode().catch(() => {}) : Promise.resolve();
  Promise.race([decoded, new Promise((r) => setTimeout(r, 900))]).then(markReady);

  /* ---------- 2. Scroll-Spy Navigation & Mobile Drawer ---------- */
  const menu = $("#navMenu");
  const menuBtn = $("#menuBtn");
  const navLinks = $$(".nav-links a");
  const trackedSections = ["home", "about", "work", "toolkit", "contact"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);
  let activeId = "home";

  function updateActiveNav() {
    const marker = window.innerHeight * 0.4;
    let current = "home";
    trackedSections.forEach((sec) => {
      if (sec.getBoundingClientRect().top <= marker) {
        current = sec.id;
      }
    });
    if (current !== activeId) {
      activeId = current;
      navLinks.forEach((a) => {
        a.setAttribute("aria-current", String(a.getAttribute("href") === "#" + current));
      });
    }
  }
  window.addEventListener("scroll", updateActiveNav, { passive: true });
  updateActiveNav();

  if (menu && menuBtn) {
    const setMenu = (open) => {
      menu.classList.toggle("open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
    };
    menuBtn.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
    navLinks.forEach((a) => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") setMenu(false);
    });
    document.addEventListener("click", (e) => {
      if (
        menu.classList.contains("open") &&
        !menu.contains(e.target) &&
        !menuBtn.contains(e.target)
      ) {
        setMenu(false);
      }
    });
  }

  /* ---------- 3. IntersectionObserver Scroll Reveals ---------- */
  const reveals = $$("[data-reveal]");
  if ("IntersectionObserver" in window && !reduce) {
    const io = new IntersectionObserver(
      (entries) =>
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            io.unobserve(entry.target);
          }
        }),
      { threshold: 0.1, rootMargin: "0px 0px -4% 0px" }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  /* ---------- 4. Interactive Hobbies Cards & Spotlight Switcher ---------- */
  const hobbyCards = $$("[data-hobby-card]");
  const hobbyPills = $$("[data-hobby-pill]");
  const spotlight = $("#hobbySpotlight");

  function selectHobby(hobbyId) {
    const card = hobbyCards.find((c) => c.dataset.hobbyCard === hobbyId);
    if (!card || !spotlight) return;

    hobbyCards.forEach((c) => {
      const match = c === card;
      c.classList.toggle("is-active", match);
      c.setAttribute("aria-pressed", String(match));
    });
    hobbyPills.forEach((p) => {
      p.classList.toggle("active", p.dataset.hobbyPill === hobbyId);
    });

    const hsImg = $("#hsImage");
    const hsTag = $("#hsTag");
    const hsNum = $("#hsNum");
    const hsName = $("#hsName");
    const hsSub = $("#hsSubtitle");
    const hsText = $("#hsText");

    if (hsImg) {
      hsImg.src = card.dataset.image;
      hsImg.alt = card.dataset.name + " spotlight illustration";
    }
    if (hsTag) hsTag.textContent = card.dataset.tag;
    if (hsNum) hsNum.textContent = "Hobby " + card.dataset.num + " / 04";
    if (hsName) hsName.textContent = card.dataset.name;
    if (hsSub) hsSub.textContent = card.dataset.subtitle;
    if (hsText) hsText.textContent = card.dataset.text;

    spotlight.classList.remove("swap");
    void spotlight.offsetWidth;
    spotlight.classList.add("swap");
  }

  hobbyCards.forEach((card) => {
    card.addEventListener("click", () => selectHobby(card.dataset.hobbyCard));
    card.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        selectHobby(card.dataset.hobbyCard);
      }
    });
  });

  hobbyPills.forEach((pill) => {
    pill.addEventListener("click", () => selectHobby(pill.dataset.hobbyPill));
  });

  /* ---------- 5. Work Category Filter ---------- */
  const filterBtns = $$(".filter-btn");
  const workCards = $$(".work-card");
  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const cat = btn.dataset.filter;
      filterBtns.forEach((b) => b.classList.toggle("active", b === btn));
      workCards.forEach((card) => {
        card.hidden = cat !== "all" && card.dataset.category !== cat;
      });
    });
  });

  /* ---------- 6. Project Case Study Modal ---------- */
  const dlg = $("#projectDialog");
  if (dlg && typeof dlg.showModal === "function") {
    $$(".project-trigger").forEach((btn) => {
      btn.addEventListener("click", () => {
        const d = btn.dataset;
        $("#pdName").textContent = d.name || "";
        $("#pdRole").textContent = d.role || "";
        $("#pdText").textContent = d.text || "";
        const img = $("#pdImage");
        img.src = d.image || "";
        img.alt = d.name ? "Preview of " + d.name : "";

        const tags = $("#pdTags");
        tags.textContent = "";
        (d.tech || "")
          .split(",")
          .map((t) => t.trim())
          .filter(Boolean)
          .forEach((t) => {
            const li = document.createElement("li");
            li.textContent = t;
            tags.appendChild(li);
          });

        const links = $("#pdLinks");
        links.textContent = "";
        if (d.live) {
          const a = document.createElement("a");
          a.className = "btn btn-navy btn-sm";
          a.href = d.live;
          a.textContent = d.live === "/" ? "Viewing Live Portfolio" : "Visit Project";
          if (d.live === "/") {
            a.addEventListener("click", (e) => {
              e.preventDefault();
              dlg.close();
              window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
            });
          }
          links.appendChild(a);
        }
        const ask = document.createElement("a");
        ask.className = "btn btn-outline btn-sm";
        ask.href = "#contact";
        ask.textContent = "Inquire About This Project";
        ask.addEventListener("click", () => dlg.close());
        links.appendChild(ask);

        dlg.showModal();
      });
    });
    $("#pdClose").addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => {
      if (e.target === dlg) dlg.close();
    });
  }

  /* ---------- 7. Copy Contact Info Helper ---------- */
  $$(".copy-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(btn.dataset.copy);
        const orig = btn.textContent;
        btn.textContent = "Copied!";
        setTimeout(() => {
          btn.textContent = orig;
        }, 1600);
      } catch {
        /* fallback if clipboard blocked */
      }
    });
  });

  /* ---------- 8. Async Django Contact Form Submission ---------- */
  const form = $("#contactForm");
  if (form && window.fetch) {
    const status = $("#formStatus");
    const submitBtn = $("button[type=submit]", form);
    const origHTML = submitBtn.innerHTML;

    const setStatus = (text, cls) => {
      status.textContent = text;
      status.className = "form-status" + (cls ? " " + cls : "");
    };

    const markInvalid = (names) => {
      $$("input, textarea", form).forEach((el) => {
        el.setAttribute("aria-invalid", String(names.includes(el.name)));
      });
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const name = (fd.get("name") || "").trim();
      const email = (fd.get("email") || "").trim();
      const subject = (fd.get("subject") || "").trim();
      const message = (fd.get("message") || "").trim();

      const bad = [];
      if (name.length < 2) bad.push("name");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) bad.push("email");
      if (message.length < 5) bad.push("message");
      markInvalid(bad);

      if (bad.length) {
        setStatus("Please provide your name, a valid email address, and a message.", "err");
        $(`[name=${bad[0]}]`, form).focus();
        return;
      }

      submitBtn.disabled = true;
      submitBtn.textContent = "Sending…";
      setStatus("");

      try {
        const res = await fetch(form.action, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": fd.get("csrfmiddlewaretoken") || "",
            "X-Requested-With": "XMLHttpRequest",
          },
          credentials: "same-origin",
          body: JSON.stringify({
            name,
            email,
            subject,
            message,
            website: fd.get("website") || "",
          }),
        });
        const out = await res.json().catch(() => ({}));
        if (res.ok && out.ok) {
          form.reset();
          markInvalid([]);
          setStatus(
            "Thank you for reaching out! Your message has been saved and I'll reply soon.",
            "ok"
          );
        } else {
          if (out.errors) markInvalid(Object.keys(out.errors));
          setStatus(
            out.error ||
              (res.status === 403
                ? "Session expired. Please refresh the page and try again."
                : "Could not send message. Please try again."),
            "err"
          );
        }
      } catch {
        setStatus("Network error. Please try again or email me directly.", "err");
      }

      submitBtn.disabled = false;
      submitBtn.innerHTML = origHTML;
    });
  }
})();
