(() => {
  "use strict";

  const header = document.querySelector(".site-header");
  const navToggle = document.querySelector(".nav-toggle");
  const navLinks = document.querySelector(".nav-links");

  // Sticky header border/surface transition on scroll
  if (header) {
    const syncScroll = () => {
      header.classList.toggle("scrolled", window.scrollY > 12);
    };
    window.addEventListener("scroll", syncScroll, { passive: true });
    syncScroll();
  }

  // Accessible mobile navigation
  if (navToggle && navLinks) {
    const closeNav = () => {
      navLinks.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    };

    navToggle.addEventListener("click", () => {
      const open = navLinks.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(open));
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closeNav();
    });

    document.addEventListener("click", (event) => {
      if (
        navLinks.classList.contains("open") &&
        !navLinks.contains(event.target) &&
        !navToggle.contains(event.target)
      ) {
        closeNav();
      }
    });
  }

  // Progressive scroll reveal (option 1):
  // CSS keeps .reveal visible by default so JS-disabled or 404ing app.js
  // never hides content. Only below-the-fold elements opt into .will-reveal
  // at runtime and transition to .is-visible on intersect.
  const reveals = document.querySelectorAll(".reveal");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reveals.length > 0 && !reducedMotion && "IntersectionObserver" in window) {
    const foldLine = window.innerHeight * 0.96;
    const toObserve = [];

    reveals.forEach((el) => {
      const rect = el.getBoundingClientRect();
      if (rect.top >= foldLine) {
        el.classList.add("will-reveal");
        toObserve.push(el);
      } else {
        el.classList.add("is-visible");
      }
    });

    if (toObserve.length > 0) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              entry.target.classList.remove("will-reveal");
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.08 }
      );
      toObserve.forEach((el) => observer.observe(el));
    }
  } else {
    reveals.forEach((el) => el.classList.add("is-visible"));
  }

  // Generic filter bars (used on team.html and projects.html)
  document.querySelectorAll("[data-filter-group]").forEach((bar) => {
    const group = bar.getAttribute("data-filter-group");
    const targets = document.querySelectorAll(`[data-filter-item="${group}"]`);
    const buttons = bar.querySelectorAll(".filter-btn");

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const value = btn.getAttribute("data-filter") || "all";
        buttons.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        targets.forEach((item) => {
          const tags = (item.getAttribute("data-tags") || "").split(/\s+/).filter(Boolean);
          const match = value === "all" || tags.includes(value);
          item.classList.toggle("hidden", !match);
        });
      });
    });
  });

  // Honest static contact form (no backend on GitHub Pages)
  const form = document.getElementById("contact-form");
  const statusEl = document.getElementById("form-status");
  if (form && statusEl) {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const nameInput = form.querySelector("#name");
      const emailInput = form.querySelector("#email");
      const messageInput = form.querySelector("#message");
      const name = (nameInput?.value || "").trim();
      const email = (emailInput?.value || "").trim();
      const message = (messageInput?.value || "").trim();

      statusEl.className = "form-status show";
      if (!name || !email || !message) {
        statusEl.classList.add("error");
        statusEl.textContent = "Please fill in your name, email, and message.";
        return;
      }

      if (emailInput && !emailInput.validity.valid) {
        statusEl.classList.add("error");
        statusEl.textContent = "Please enter a valid email address.";
        emailInput.focus();
        return;
      }

      statusEl.classList.add("info");
      statusEl.textContent =
        "Draft validated locally. Because this site is hosted statically on GitHub Pages, nothing was sent over the network — share your brief directly with Arthur or via the ARTHURCORP repository.";
      form.reset();
    });
  }
})();
