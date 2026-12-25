/* ======================================================================
   ARTHURCORP — Site Behaviour
   ====================================================================== */

// ── Reveal-on-scroll ────────────────────────────────────────────────
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("active");
      }
    });
  },
  { threshold: 0.12 }
);

document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

// ── Navbar scroll & mobile toggle ───────────────────────────────────
const navbar = document.getElementById("navbar");
const navLinks = document.getElementById("nav-links");
const navToggle = document.getElementById("nav-toggle");

window.addEventListener("scroll", () => {
  if (window.scrollY > 40) {
    navbar.classList.add("scrolled");
  } else {
    navbar.classList.remove("scrolled");
  }
});

navToggle.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  navToggle.setAttribute("aria-expanded", open);
});

document.querySelectorAll(".nav-links a").forEach((a) => {
  a.addEventListener("click", () => {
    navLinks.classList.remove("open");
    navToggle.setAttribute("aria-expanded", "false");
  });
});

// ── Theme toggle ────────────────────────────────────────────────────
const themeToggle = document.getElementById("theme-toggle");
const html = document.documentElement;

function setTheme(theme) {
  if (theme === "light") {
    html.classList.add("light-theme");
    localStorage.setItem("theme", "light");
  } else {
    html.classList.remove("light-theme");
    localStorage.setItem("theme", "dark");
  }
}

const saved = localStorage.getItem("theme");
if (saved === "light") {
  setTheme("light");
} else if (window.matchMedia("(prefers-color-scheme: light)").matches) {
  setTheme("light");
}

themeToggle.addEventListener("click", () => {
  const isLight = html.classList.contains("light-theme");
  setTheme(isLight ? "dark" : "light");
});

// ── Feature toggles that actually work ─────────────────────────────
(function initFeatureToggles() {
  const toggles = document.querySelectorAll(".toggle-switch");
  toggles.forEach(toggle => {
    toggle.addEventListener("click", () => {
      const active = toggle.classList.toggle("active");
      const key = toggle.closest(".feature-toggle").querySelector("h4").textContent.trim();
      try {
        localStorage.setItem(`feature:${key}`, active);
      } catch (e) {}
    });
    // Restore saved state
    try {
      const key = toggle.closest(".feature-toggle").querySelector("h4").textContent.trim();
      const saved = localStorage.getItem(`feature:${key}`);
      if (saved === "true") toggle.classList.add("active");
    } catch (e) {}
  });
})();

// ── Contact form ────────────────────────────────────────────────────
const form = document.getElementById("contact-form");
const submitBtn = document.getElementById("submit-btn");
const btnText = document.getElementById("btn-text");
const btnLoading = document.getElementById("btn-loading");
const formMessage = document.getElementById("form-message");

const FORMSPREE_ACTION = "";

function saveLocally(data) {
  try {
    const existing = JSON.parse(localStorage.getItem("arthurcorp_messages") || "[]");
    existing.push({ ...data, receivedAt: new Date().toISOString() });
    localStorage.setItem("arthurcorp_messages", JSON.stringify(existing));
  } catch (e) {
    console.warn("localStorage save failed:", e);
  }
}

function showMessage(text, kind) {
  formMessage.textContent = text;
  formMessage.className = `form-message ${kind}`;
  formMessage.style.display = "block";
  setTimeout(() => { formMessage.style.display = "none"; }, 8000);
}

if (form) {
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
      name: form.name.value.trim(),
      email: form.email.value.trim(),
      project: form.project.value.trim(),
      priority: form.priority.value,
    };

    submitBtn.disabled = true;
    btnText.style.display = "none";
    btnLoading.style.display = "inline";
    showMessage("", "");

    let sent = false;

    if (FORMSPREE_ACTION) {
      try {
        const res = await fetch(FORMSPREE_ACTION, {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(data),
        });
        if (res.ok) {
          sent = true;
          showMessage("Message routed to Hermes. Arthur will review it shortly.", "success");
          form.reset();
        }
      } catch (err) {
        console.warn("Formspree send failed:", err);
      }
    }

    saveLocally(data);
    if (!sent) {
      showMessage("Saved locally — configure FORMSPREE_ACTION in js/app.js to forward to Hermes.", "error");
    }

    submitBtn.disabled = false;
    btnText.style.display = "inline";
    btnLoading.style.display = "none";
  });
}

// ── Highlight active nav link based on current page ─────────────────
(function setActiveNav() {
  const path = window.location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav-link").forEach((link) => {
    if (link.getAttribute("href") === path) {
      link.classList.add("active");
    }
  });
})();

// ── Newsletter ──────────────────────────────────────────────────────
(function initNewsletter() {
  const form = document.getElementById("newsletter-form");
  const message = document.getElementById("newsletter-message");
  if (!form) return;

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const email = form.email.value.trim();
    try {
      const existing = JSON.parse(localStorage.getItem("arthurcorp_newsletter") || "[]");
      existing.push({ email, subscribedAt: new Date().toISOString() });
      localStorage.setItem("arthurcorp_newsletter", JSON.stringify(existing));
    } catch (err) {
      console.warn("localStorage save failed:", err);
    }
    message.textContent = "Subscribed to the ARTHURCORP Bulletin.";
    message.className = "form-message success";
    message.style.display = "block";
    form.reset();
    setTimeout(() => { message.style.display = "none"; }, 6000);
  });
})();

// ── FAQ accordion ───────────────────────────────────────────────────
(function initFaq() {
  const toggles = document.querySelectorAll(".faq-toggle");
  toggles.forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".faq-card");
      const answer = card.querySelector(".faq-answer");
      const isOpen = answer.classList.contains("open");

      card.parentElement.querySelectorAll(".faq-answer.open").forEach((a) => {
        a.classList.remove("open");
        const otherBtn = a.previousElementSibling.querySelector(".faq-toggle");
        if (otherBtn) otherBtn.textContent = "▼";
      });

      if (!isOpen) {
        answer.classList.add("open");
        btn.textContent = "▲";
      } else {
        btn.textContent = "▼";
      }
    });
  });
})();

// ── Interactive card clicks ─────────────────────────────────────────
(function initInteractiveCards() {
  document.querySelectorAll(".feature-toggle, .feature-card, .service-card, .project-card, .blog-card").forEach(el => {
    el.addEventListener("click", (e) => {
      // Don't trigger on links
      if (e.target.tagName === "A") return;
      const link = el.querySelector("a") || el.closest("a");
      if (link && link.getAttribute("href")) {
        window.location.href = link.getAttribute("href");
      } else {
        // Visual feedback for interactive cards
        el.style.transform = "scale(0.98)";
        setTimeout(() => { el.style.transform = ""; }, 150);
      }
    });
  });
})();
