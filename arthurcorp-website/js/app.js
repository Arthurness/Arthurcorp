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
  { threshold: 0.1 }
);

document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

// ── Counter animation ───────────────────────────────────────────────
function initCounters() {
  const counters = document.querySelectorAll(".stat-value");
  const counterObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const target = +el.getAttribute("data-target");
          if (!target) return;
          let current = 0;
          const increment = target / 60;
          const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
              current = target;
              clearInterval(timer);
            }
            el.textContent = Math.floor(current);
          }, 16);
          counterObserver.unobserve(el);
        }
      });
    });
  counters.forEach((c) => counterObserver.observe(c));
}
initCounters();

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
  toggles.forEach((toggle) => {
    toggle.addEventListener("click", () => {
      const active = toggle.classList.toggle("active");
      const key = toggle.closest(".feature-toggle").querySelector("h4").textContent.trim();
      try {
        localStorage.setItem("feature:" + key, active);
      } catch (e) {}
    });
    try {
      const key = toggle.closest(".feature-toggle").querySelector("h4").textContent.trim();
      const saved = localStorage.getItem("feature:" + key);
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

// ── Feature toggles section ─────────────────────────────────────────
(function initFeatureTogglesSection() {
  const toggles = document.querySelectorAll(".toggle-switch");
  toggles.forEach((toggle) => {
    toggle.addEventListener("click", () => {
      toggle.classList.toggle("active");
    });
  });
})();

// ── Confetti on button clicks ───────────────────────────────────────
(function initConfetti() {
  const canvas = document.createElement("canvas");
  canvas.id = "confetti-canvas";
  canvas.style.position = "fixed";
  canvas.style.top = "0";
  canvas.style.left = "0";
  canvas.style.width = "100%";
  canvas.style.height = "100%";
  canvas.style.pointerEvents = "none";
  canvas.style.zIndex = "9999";
  document.body.appendChild(canvas);

  const ctx = canvas.getContext("2d");
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  window.addEventListener("resize", () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  });

  const particles = [];
  const colors = ["#22d3ee", "#c084fc", "#f472b6", "#4ade80", "#fbbf24"];

  class Particle {
    constructor() {
      this.x = Math.random() * canvas.width;
      this.y = Math.random() * canvas.height;
      this.vx = (Math.random() - 0.5) * 10;
      this.vy = (Math.random() - 0.5) * 10;
      this.size = Math.random() * 6 + 2;
      this.alpha = Math.random() * 0.5 + 0.5;
      this.color = colors[Math.floor(Math.random() * colors.length)];
    }
    update() {
      this.x += this.vx;
      this.y += this.vy;
      this.alpha -= 0.02;
    }
    draw() {
      ctx.globalAlpha = this.alpha;
      ctx.fillStyle = this.color;
      ctx.fillRect(this.x, this.y, this.size, this.size);
    }
  }

  function triggerConfetti(x, y) {
    for (let i = 0; i < 30; i++) {
      particles.push(new Particle());
      particles[particles.length - 1].x = x || canvas.width / 2;
      particles[particles.length - 1].y = y || canvas.height / 2;
    }
    animateConfetti();
  }

  function animateConfetti() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    particles.forEach((p, i) => {
      p.update();
      p.draw();
      if (p.alpha <= 0) particles.splice(i, 1);
    });
    if (particles.length > 0) requestAnimationFrame(animateConfetti);
  }

  document.addEventListener("click", (e) => {
    if (e.target.closest(".btn")) {
      const rect = e.target.closest(".btn").getBoundingClientRect();
      triggerConfetti(rect.left + rect.width / 2, rect.top + rect.height / 2);
    }
  });
})();